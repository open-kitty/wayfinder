---
okf_version: "0.2"
title: "Core runs Mission definitions it has never seen: 17 runs"
description: "17 runs of 30 December 2026 on definitions Core had never seen: what landed, what was refused and why, and what was not tried. Evidence, not direction."
doc_status: draft
updated: 2026-12-31T00:00:00Z
type: Context
kind: Reference
tags: [research, core, missions, lifecycle, definition-driven-execution]
audience:
  - profile: architect
    guidance_text: What Core was observed to do with unfamiliar definitions, and the limits of that observation.
  - profile: kitty-maintainer
    guidance_text: Which definitions were run, how to run them again, and which cases remain untried.
related:
  - research
  - ref: architecture/domain/operational-coordination
    note: The intended architecture these observations can be compared with.
---

# Core runs Mission definitions it has never seen: 17 runs

*Research evidence, 30 December 2026. It describes Core as observed at pinned
commits. It is not intended architecture, and it decides nothing. The intended
architecture is on
[definition-driven execution](../architecture/domain/operational-coordination.md#definition-driven-execution).*

## Conclusion

**Observed** (transcripts of the final runs not kept; see below): Core ran every one of these definitions step by step, without
`--force`. Twelve of the 17 runs landed. The other five were
accepted, and `consolidate` then refused to land them, because their lifecycle
does not say how work lands. Renaming steps or states changed nothing but the
names.

A day earlier, before these changes, Core could not get the same
work-package Mission past its first work package.

**Limits that matter most:** the author of the change also wrote and ran the
experiments. All runs were small, on one branch, with one performer at a time.
See [what is unverified](#what-is-unverified).

## The question

A Mission Type carries its own steps, transitions, guards and work-package
lifecycle. The Architect challenged Core's progress towards executing it: taking
away special treatment by Mission Type, while keeping it by step name, does not
solve the underlying problem.

The experiments therefore used definitions that share no assumptions with
software development, and ran the same definitions again under other names.

## What was run

- **Tool:** the real `spec-kitty` CLI, in a new disposable Git repository per
  run. No mocks.
- **Core:** pull request [8744](https://github.com/open-kitty/spec-kitty/pull/8744)
  at its final head, [`f3dd6a59`](https://github.com/open-kitty/spec-kitty/commit/f3dd6a598dbbeaebb6d45395f3112d2898713ffd).
  It landed on `main` as
  [`ef99e356`](https://github.com/open-kitty/spec-kitty/commit/ef99e356059fe844eeaec8fbad6a5c6ac4817921).
  That commit also contains Core 8751, a change to how a failed Mission creation
  is cleaned up. **The runs did not include 8751.**
- **Charter:** the 0.2.0 service, running locally, for the 15 gallery runs. The
  two `research-inquiry` runs had no Charter: they show an ungoverned project.
- **Place:** one cloud session's container.

| Definition | Shape | Runs |
| --- | --- | --- |
| `glaze-trial` | A potter's trial. No work packages; two loops, two ends, one guard | 1, plus 9 with other step names |
| `museum-show` | Hanging a show. The pieces are work packages with a four-state lifecycle, and a damp night sends the show back | 1, plus 4 variants: two renamed, one with an extra `claimed` state, one with state names of its own (`crated`, `hanging`, `hung`, `lit`) |
| `research-inquiry` | Open Packs' own Mission Type, not written for this test. Work packages are lines of inquiry that are accepted or rejected | 2: mixed outcomes, and every line out of scope |

One of the two renamed `museum-show` variants also has the extra `claimed` state.

## What landed, and what was refused

| Runs | Result |
| --- | --- |
| `glaze-trial`, all 10 | Accepted and landed |
| `research-inquiry`, both | Accepted and landed. In the mixed run, one line was accepted, one rejected after its challenge, and one rejected as out of scope without a commit. All three ended in the definition's own state `consolidated` |
| `museum-show`, all 5 | Every step ran and the Mission was accepted. `consolidate` refused with `LANDING_NOT_DECLARED` before any branch moved |

**Why the five were refused.** Their lifecycle marks no transition as the one
that lands accepted work (`executor_action: land`). Core says so and does not
guess one. The gap is in the experiment's definition, which was left unchanged
on purpose.

**One manual step before those five acceptances.** `finalize-tasks` writes a
placeholder acceptance criterion, and `accept` refuses until it has a verdict.
The script recorded it as passed, so the acceptance shows that the command
works, not that the show was judged.

The runs also provoked refusals along the way. Each named its cause and left the
Mission where it stood:

| Refusal | Provoked by |
| --- | --- |
| `NEXT_EVENT_REQUIRED` | Completing a step that has declared events, without naming one |
| `NEXT_EVENT_NOT_DECLARED` | Naming an event the step does not declare |
| `STEP_TRANSITION_NO_GUARD_PASSES` | Leaving a step while its authored guard fails: the kiln log was not signed |
| `GUARD_FAILED` | Moving a work package while its authored guard fails: no label, no evidence note, no opposed review |
| "not an edge of the lifecycle" | A move the lifecycle does not declare |

Two more observations, from the `museum-show` runs:

- **A work package's state does not move the Mission.** With one piece finished
  early, the Mission stayed at its step.
- **The Mission can go back while its work packages are finished.** After the
  damp night it returned to the hanging step, and a fresh clone resumed there.

## Before and after

| Mission | 29 December, Core [`2f45e79a`](https://github.com/open-kitty/spec-kitty/commit/2f45e79a9db5a59f37515456d11e7f39b7a2b44a) | 30 December, `f3dd6a59` |
| --- | --- | --- |
| `glaze-trial` | Landed | Landed |
| `glaze-trial`, renamed | Some names added demands: a step called `analyze` had to deliver `analysis-report.md` | Same as `glaze-trial` |
| `museum-show` | Stopped at the first work package: the command Core printed was refused | All steps ran; landing refused, as above |
| `museum-show` with its own state names | Refused at creation (`LIFECYCLE_NOT_RECORDABLE`) | Same as `museum-show` |
| `research-inquiry` | Not run | Landed |

The comparison spans several Core changes, not 8744 alone. The way landing
follows the definition came with Core 8734
([`372a5027`](https://github.com/open-kitty/spec-kitty/commit/372a50276ed2d0475323c82adcc9d0a0126776bc)).

`research-inquiry` earned its place: it exposed six faults that the
purpose-made definitions had missed, all repaired in 8744 before it landed. For
example, `accept` demanded an implementer for a line that was settled before
anyone worked on it.

## Where this is in Core

At `ef99e356`:

| What | Path |
| --- | --- |
| The one reading of a recorded definition: what each step does with a work package | [`src/runtime/next/lifecycle_definition.py`](https://github.com/open-kitty/spec-kitty/blob/ef99e356059fe844eeaec8fbad6a5c6ac4817921/src/runtime/next/lifecycle_definition.py) (`MissionWork`, `StepWork`) |
| Progress stages read from the steps, not from state names | [`src/specify_cli/status/standing.py`](https://github.com/open-kitty/spec-kitty/blob/ef99e356059fe844eeaec8fbad6a5c6ac4817921/src/specify_cli/status/standing.py) (`WorkStage`, `Standing`) |
| The landing refusal | [`src/specify_cli/consolidation/preflight.py`](https://github.com/open-kitty/spec-kitty/blob/ef99e356059fe844eeaec8fbad6a5c6ac4817921/src/specify_cli/consolidation/preflight.py) (`LANDING_NOT_DECLARED`) |
| An automated test with state names of its own | [`tests/integration/test_lifecycle_in_its_own_words.py`](https://github.com/open-kitty/spec-kitty/blob/ef99e356059fe844eeaec8fbad6a5c6ac4817921/tests/integration/test_lifecycle_in_its_own_words.py) |
| Core's own description | [`docs/architecture/definition-driven-execution.md`](https://github.com/open-kitty/spec-kitty/blob/ef99e356059fe844eeaec8fbad6a5c6ac4817921/docs/architecture/definition-driven-execution.md) |

The definitions, the scripts, the transcripts and the full account, failures
included, are on Core's `main` at
[`c4ae9ceb`](https://github.com/open-kitty/spec-kitty/tree/c4ae9ceb2040d6707b2a516091498a98ca59bfe2/kitty-ops/research/01MB1Y1ZCJPN6NHEBGP06Y11V9)
([Core 8767](https://github.com/open-kitty/spec-kitty/pull/8767)). Its README
says how to run them again.

- **The landed copy is not byte for byte the one that was run.** The runs used
  the kit on an unmerged branch (`97ee9514`). In the landed copy the README was
  revised, `inquiry.py` gained a lint comment, `walk.py` now refuses a directory
  that already exists, and one temporary path in
  `transcripts/slice-d-after-8734/research-inquiry.txt` differs. The README's
  introduction says the last runs used Core `ef99e356`; they used `f3dd6a59`,
  the final head of 8744, without 8751, as above and in its last section.
- **The transcripts of the final runs were not kept.** The newest ones there are
  from the afternoon run on Slice D rebased locally onto 8734 before it landed
  (`0e19eaa7`), not from a head of 8744. The final 15 gallery transcripts matched
  them apart from generated ids, times and process ids. The two
  `research-inquiry` runs differed in what is stored, since the event ledgers
  and `mission-events.jsonl` no longer land with the Mission, and also in
  behaviour: a line out of scope now lands without a review record, and the
  merge gate's wording changed.

## What is unverified

**Not tried:**

- Several code lanes, or a coordination branch. All work ran on the Mission
  branch.
- Two performers working at once.
- A `museum-show` lifecycle that does declare its landing. With work packages,
  only `research-inquiry` showed a landing.
- `research-inquiry` under a running Charter.
- Authored actions on transitions, other than landing.
- A Mission of realistic size, or one run by someone who did not know the answer.
- The definition of `research-inquiry` from a merged Open Packs. The runs used
  the branch of [Open Packs 578](https://github.com/open-kitty/open-packs/pull/578)
  before it merged, at
  [`12c9fff6`](https://github.com/open-kitty/open-packs/tree/12c9fff6a7ceebddfedc7f3ce2fc9fb94d03f160/packs/analysis-research/missions/research-inquiry).
  Its mission-type and lifecycle files have the same content as on Open Packs'
  `main` at `9eef1235` (evidence), so only the run itself is untried.

**Not independent.** One agent session wrote the change, the gallery definitions
and the scripts, and judged the results. Pull request 8744 had reviews of its
own; nobody else has repeated these runs.

**Not a proof that no fixed names remain.** After landing, a search for the known
step and state names covered `src/runtime/next/` only
([Core issue 8712](https://github.com/open-kitty/spec-kitty/issues/8712), still
open). Core also keeps names of its own on purpose, such as the results
`success`, `failed` and `blocked`.

**Software-development wording remains.** In these runs `agent mission create`
still pointed to a `spec.md` that the definition never asked for, and the
acceptance table listed Core's nine usual states with a count of zero.

**Not a qualification.** Whether these runs count towards the
[decided qualification](../plans/roadmap.md#8-a-future-undertaking-definition-driven-transition-execution),
that materially different lifecycles are demonstrated, is for the Architect to
judge.
