---
okf_version: "0.2"
title: Operation Clockwork, follow-up, December 2026
description: "Core's surviving execution machinery after Saving Grace: what it does, its coupling to Events, its readiness for Charter's lifecycle contract, the Orchestrator. Evidence."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Hub
tags: [research, clockwork, core, events, charter, orchestrator, definition-driven, saving-grace]
related:
  - research
  - research/operation-clockwork-follow-up-2026-12/commission
  - research/operation-clockwork-follow-up-2026-12/responsibility-map
  - research/operation-clockwork-follow-up-2026-12/receiving-seam
  - research/operation-clockwork-follow-up-2026-12/events-coupling
  - research/operation-clockwork-follow-up-2026-12/journeys
  - research/operation-clockwork-follow-up-2026-12/orchestrator
  - research/operation-clockwork-follow-up-2026-12/options-and-sequencing
  - research/operation-clockwork-2026-12
  - research/operation-crossroads-2026-12
  - research/crossroads-synthesis-2026-12
  - research/keystone-dispositions-2026-12
  - architecture/domain/operational-coordination
  - plans/open-decisions
audience:
  - profile: architect
    guidance_text: Start with the short answer and section 7; the options page holds the candidate sequence and the questions put to you.
  - profile: kitty-maintainer
    guidance_text: The responsibility map says who decides what in Core today; the seam and Events pages say what a supplied lifecycle would meet.
---

# Operation Clockwork, follow-up, December 2026

*Research evidence and a recommendation, 22 December 2026. It is not
architecture and not a decision, and it authorises nothing. The work was done
by one research session in the Custodian Lab's cloud environment, as a
governed Op, and by delegates it started. The delegates are separate from
the session and not independent of it ([section 5](#5-method-standing-and-independence)).
Trials ran in scratch; no repository but this one was changed.*

| Page | Holds |
|---|---|
| This page | The question, what was already known, the short answer, the composition, method and limits |
| [The commission, as relayed](./commission.md) | The Operator's instructions and the commission |
| [Responsibility and dependency map](./responsibility-map.md) | Per capability: who decides, from what, what is recorded; the inventory of generic, transitional, duplicated and hard-coded semantics |
| [The receiving seam](./receiving-seam.md) | Charter's lifecycle contract against Core's intake, record, identity and guards |
| [The coupling with Events](./events-coupling.md) | The hypothesis tested against its opposite; histories; compatibility; release-allocation evidence |
| [Representative journeys](./journeys.md) | Governed Missions on Core main, the released Charter service, Open Packs and Events, with exact composition |
| [The Orchestrator](./orchestrator.md) | The separate repository as it is, and its collaboration with Core |
| [Options, sequencing and questions](./options-and-sequencing.md) | What can stay, what is small to change, what would need rebuilding; a candidate sequence; questions for the Architect; corrections to current descriptions |
| [Evidence](./evidence/) and [probe files](./probes/README.txt) | Each delegate's record as returned; scripts, transcripts and the census |

## 1. The question

[The commission](./commission.md#the-commission): "What does the remaining
machinery actually do, what responsibilities does it embody, what warrants
preservation, and what must change to realise definition-driven execution?"
It asks for the provider's capability and its consumer to be connected, and
forbids choosing retention or replacement in advance.

## 2. What was already known, and what was left

Recovered first, and not repeated:

| From | Established | At |
|---|---|---|
| [Clockwork](../operation-clockwork-2026-12/implementation-archaeology.md) | the work-package lifecycle is fixed in code; twenty representations of it; the coupling with Events, by source reading | RC9 and the Saving Grace branch; nothing run |
| [Crossroads](../operation-crossroads-2026-12/README.md) | Core after Saving Grace traced and run; the six findings the commission names; state, events and recovery; 41 assets; five experiments; the Orchestrator read and run with fake agents | Core `e7ad884e`, Events 12.0.0; **no Charter service** |
| The reference and its source records | the destination (D8), the supply, consumption and recording chain, the dispositions and ruling of 22 December, the worklist homes | Wayfinder `a2c93a2` |

What genuinely remained, and is what this record holds:

1. Core's intake against the lifecycle contract that now exists on Charter's
   side. Crossroads read Charter before any of it was written.
2. Governed journeys on a real composition, never run in this line of
   research.
3. The consequence of the coupling with Events: which change, if any, each
   step toward definition-driven execution forces there.
4. The state of Crossroads' findings at Core's current revision.
5. One consolidated map of who decides, records, folds and presents.

"Shattered Glass", named in the Operator's instructions, has no research
record in Wayfinder; in Core it names the removal of dead code under issue
8399. Nothing of it was needed here.

## 3. The short answer

**The definition reaches a list of steps and nothing else.** Core records a
supplied definition faithfully and runs its steps. The work-package machine,
acceptance, integration and every answer to "is it over" take their states,
edges, guards, roles and endings from code. Governance reaches the prompt a
performer is handed, at create and when a step is handed on, and reaches no
transition: a work package was approved and a Mission accepted, merged and
closed with the provider unreachable, as Core's guide says it would be.

**The provider's capability and its consumer do not meet yet, on either
side.** No released Charter serves a lifecycle; the read is on an unmerged
branch. Core reads one exact contract version, its governed door writes a
fixed list of fields, and its loader refuses a declared lifecycle by name.
The consequential detail is the middle one: after a routine client bump and
no other change, Core would record a lifecycle-bearing definition without
its lifecycle and run it on the built-in machine, with no message.

**The coupling with Events is real and narrower in consequence than the
hypothesis.** A supplied lifecycle with the incumbent's state names needs no
change in Events at all, and one with other edges needs none to be recorded.
An event-related change becomes necessary at two points: for continuity that
does not depend on what a move means, which unreleased Events 13.0.0 has;
and for any state name outside the ten, which nothing has. Opening the lane
fields is a major change that makes a Mission unreadable to every older
reader; a new record family is a minor one under which older readers skip
the rows and keep them.

**What is missing is larger than what is wrong.** An undertaking's own
completion, closure and outcome have no record. A refusal, a guard
evaluation and an override have no row. A Mission without work packages can
be accepted only if a step is literally named `review`, and then has no way
to end. These are absent capabilities, and each waits on a decision already
listed as open.

**The Orchestrator** drives one planned Mission's work packages by starting
agent tools and calling eight verbs of Core's interface. Its central loop is
the incumbent order of moves; acceptance refuses the Missions it drives, and
Core's refusal is correct. Its 0.1.3 was never released. Nothing in Core
depends on it, and no journey run here needed it.

**For 4.0.0:** nothing found here is proposed as a condition. Observations
that bear on the governed path as it will ship went to the dispatcher for
the sessions that own them, and are on [the journeys page](./journeys.md).

## 4. Composition and qualification

Every run on [the journeys page](./journeys.md#1-composition) used: a wheel
built from Core `main` at `fc3e5231` (reports `4.0.0rc10`, **unreleased**);
`spec-kitty-events` 12.0.0; `openkitty-charter-client` 0.2.0rc7; the
released Charter service jar `service-v0.1.0-rc.7`, its digest equal to
Core's pin; the release archives of Open Packs `v0.3.0`.

**None of it qualifies Core issue 8410.** The Core build is not a release;
rc.7 is not the composition that issue names; runs are single, scripted and
on one platform. Trials in which Core receives a lifecycle from Charter
could not run and wait for a release that serves one.

Revisions read: Core `fc3e5231` and pull request 8446 at `f876d187`; Charter
`main` `203b78a4`, pull request 845 at `2caef3fc`, branch
`wp04/lifecycle-reads` at `4cca5df5`; Events `main` `2cc55e8e` (declares
13.0.0, untagged) and tag `v12.0.0`; Open Packs `c29d6da3`; the Orchestrator
`55df93b1`.

## 5. Method, standing and independence

The order: recover; say what remains; then five lenses on what remained,
two trial runners, the lead's own probes and checks, an opposed review and a
claims check.

| Role | What it did | Relationship to the lead |
|---|---|---|
| Six recovery readers | digested Clockwork, Crossroads, the direction, the provider and Events contract state, and read the Orchestrator's source | separate context; the lead's brief |
| Receiving-seam analyst | Core's intake against the contract | the same |
| Delta verifier | Crossroads' findings and decision points at the current revision; the census | the same |
| Events analyst | **briefed to argue the opposite of the hypothesis first** and to try to break it, with probes on two Events versions | the same; its result contradicted the lead's expectation in part, and the lead re-ran two of its four probe sets |
| Two trial runners | the governed journeys | the same; the lead read the logs and decisive transcript lines, and re-ran one disputed observation |
| Opposed reviewer and claims verifier | section 6 | the same |

All delegates share the session's harness and model family and were briefed
by it. **None is independent corroboration.** What the arrangement gave is
separate context, one delegate briefed against the hypothesis, and a lead
who checked decisive claims at source: every row marked "Lead" on the pages
was re-read or re-run by the session itself.

Everything here is evidence or recommendation. Where a page cites direction
it cites the Wayfinder record and its standing; a relayed disposition is
called relayed.

## 6. What the challenge changed

*To be completed after the opposed review and the claims check.*

## 7. For the Architect

The questions are on
[the options page](./options-and-sequencing.md#7-questions-for-the-architect).
Four are new or sharpened by this evidence: the recorded form of a resolved
definition; where an undertaking's completion and outcome are recorded;
whether a live activation that drops a type stops work in flight; and, for
later and not for 4.0.0, how state names outside the ten are to be recorded.
The others add evidence to entries the worklist already holds.

## 8. Limits

- One session, one day, agents of one harness. Single runs unless a page
  says otherwise.
- The governed journeys used an unreleased Core build and a scripted
  performer. No model followed a prompt.
- The provider's lifecycle read was read on a moving, unmerged branch.
  Statements about it will go stale.
- No Java was run. The Events services were read, not started.
- Core's tracker could not be read from the session. "No tracked fix found"
  means none in the tree, the changelog fragments or commit messages.
- The Orchestrator was read and not run; Crossroads' runs of it are quoted.
- Work outside the Op: none. The Op is `01MAF9V98VVQ7T49JWX5FFJ3SR`, opened
  before the work began, on the branch that carries this record.
