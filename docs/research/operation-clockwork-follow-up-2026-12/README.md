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
    guidance_text: Start with the short answer and section 6, which says what an opposed review changed; the options page holds the dependencies and the open points.
  - profile: kitty-maintainer
    guidance_text: The responsibility map says who decides what in Core today; the seam and Events pages say what a supplied lifecycle would meet.
---

# Operation Clockwork, follow-up, December 2026

*Research evidence and a reading of it, 22 December 2026. It is not
architecture and not a decision, and it authorises nothing. The work was done
by one research session in the cloud environment of the lab of [the
Architect's delegate], as a governed Op, and by delegates it started. On
these pages "the lead" is that session. The delegates are separate from
the session and not independent of it ([section 5](#5-method-standing-and-independence)).
Trials ran in scratch. No ref, index or working file of any other repository
was changed; one delegate's `git merge-tree` left unreferenced objects in
the session's local clone of Core.*

| Page | Holds |
|---|---|
| This page | The question, what was already known, the short answer, the composition, method and limits |
| [The commission, as relayed](./commission.md) | The Operator's instructions and the commission |
| [Responsibility and dependency map](./responsibility-map.md) | Per capability: who decides, from what, what is recorded; the inventory of generic, transitional, duplicated and hard-coded semantics |
| [The receiving seam](./receiving-seam.md) | Charter's lifecycle contract against Core's intake, record, identity and guards |
| [The coupling with Events](./events-coupling.md) | The hypothesis tested against its opposite; histories; compatibility; release-allocation evidence |
| [Representative journeys](./journeys.md) | Governed Missions on Core main, the released Charter service, Open Packs and Events, with exact composition |
| [The Orchestrator](./orchestrator.md) | The separate repository as it is, and its collaboration with Core |
| [Options, dependencies and open points](./options-and-sequencing.md) | What the evidence does not show to need change; places where a hard-coded name could give way to a declared input; what binds what; open points; corrections of fact; what an opposed review removed |
| [Evidence](./evidence/) and [probe files](./probes/README.txt) | The records of seven delegates, of the opposed reviewer and of the claims verifier, as returned; notes on the reviews; scripts, transcripts and the census. The recovery readers' digests of existing Wayfinder pages were not kept: the pages are the record |

## 1. The question

[The commission](./commission.md#the-commission-as-relayed): "What does the remaining
machinery actually do, what responsibilities does it embody, what warrants
preservation, and what must change to realise definition-driven execution?"
It asks for the provider's capability and its consumer to be connected, and
forbids choosing retention or replacement in advance.

## 2. What was already known, and what this record adds

Recovered first, and not repeated:

| From | Established | At |
|---|---|---|
| [Clockwork](../operation-clockwork-2026-12/implementation-archaeology.md) | the work-package lifecycle is fixed in code; twenty representations of it; the coupling with Events, by source reading | RC9 and the Saving Grace branch; nothing run |
| [Crossroads](../operation-crossroads-2026-12/README.md) | Core after Saving Grace traced and run; the six findings the commission names; state, events and recovery, with every door's answer to an unknown state; 41 assets; five experiments; the Orchestrator read and run with fake agents | Core `e7ad884e`, Events 12.0.0; **no Charter service** |
| The reference and its source records | the destination (Keystone D8, decided; [definition-driven execution](../../architecture/domain/operational-coordination.md#definition-driven-execution)), the supply, consumption and recording chain, the [handover](../../context/architect-disposition-2026-12-22-crossroads.md) and [ruling](../../context/architect-ruling-2026-12-22-lifecycle-outcomes-and-executable-capabilities.md) of 22 December, the worklist homes | Wayfinder `a2c93a2` |

**What this record adds:**

1. Charter's lifecycle contract as it now stands, and what each of its
   members would meet at Core's intake. Crossroads read Charter before any
   of it was written.
2. Governed journeys on a real Charter service, never run in this line of
   research.
3. A grading of which change on the Events side each step toward
   definition-driven execution forces, with the bump class of each under
   Events' own contract.
4. The state of Crossroads' findings at Core's current revision, and where
   in the code the names decide.
5. The release state of the Orchestrator.
6. One table of who decides, records, folds and presents.

**What it restates**, because a reader needs it in one place: that the six
findings hold; that a state name outside the ten is refused at decode and
blocks the whole Mission; the Orchestrator's verbs, handshake, declared
policy and acceptance refusal. Each is marked as prior where it appears.

Operation Ancestral Debt, commissioned with this follow-up, traces the
history of what Saving Grace removed; this record traces only what survives.
Its draft is [Wayfinder pull request 141](https://github.com/open-kitty/wayfinder/pull/141).
It was published after this record was written, and nothing here rests on
it.

"Shattered Glass", named in the Operator's instructions, has no research
record in Wayfinder; in Core it names the removal of dead code under issue
8399. Nothing of it was needed here.

## 3. The short answer

**The definition reaches the run of steps and no further.** Core records a
supplied definition and runs its steps: their order, prompts, declared
outputs and path conventions. The work-package machine, acceptance,
integration and every answer to "is it over" take their states, edges,
guards, roles and endings from code. No guard supplied by a
definition reaches a transition. Live governance is asked at create and
where a prompt is handed to a performer. That it is not asked at a
transition is what Core's guide describes and what the commission states of
Charter, which "does not execute the lifecycle or evaluate the guards".

**The provider's capability and its consumer do not meet yet, on either
side.** No released Charter serves a lifecycle; the read is on an unmerged
branch, and no Open Packs Mission Type references one. Core reads one exact
contract version, its governed door writes named members of what is served,
and its loader refuses a declared lifecycle by name. The first consumption
work will meet one point that has no home yet: Charter answers a resolved
definition, while the packs contract and Core's record hold the authored
form.

**The commission's hypothesis about Events holds, and can now be graded.**
Only a supplied lifecycle that restates the incumbent, same names and same
edges, needs nothing from Events, and it changes no recorded row. A
lifecycle with other edges can be recorded on the present library; it
cannot be read correctly by Core's acceptance, and its continuity is not
free of lane-named rules. Unreleased Events 13.0.0 removes one of them, the
ranking of a rejection; the rules that write claim and verdict by lane name
and the ordering rule keyed on `approved` are in both versions. A lifecycle with other state names is
refused at decode by both versions; "other" means outside the ten names of
the library's lane enum. For that last step Events' own contract
gives two forms: opening the lane fields is a major change that leaves a
Mission unreadable to every older reader; a new record family is a minor one
under which older readers skip the rows and keep them.

**Several needed capabilities are absent, not faulty.** No event states an
undertaking's completion, closure or outcome; the only tracked trace is the
line of the `next` call that answered `terminal`. Three readers that derive
"over" from different rules disagreed in two runs. A refusal, a guard
evaluation and an override have no row. A Mission without work packages was
accepted in the one run where a step was literally named `review` and
refused in its twin without the name; none of the four commands then tried
brought it to an end.

**The Orchestrator** drives one planned Mission's work packages by starting
agent tools and calling eight verbs of Core's interface. Its central loop is
the incumbent order of moves; acceptance refuses the Missions it drives, and
Core's refusal is correct. Its 0.1.3 has no tag and is on no index read.
Nothing in Core imports it, and no journey run here used it.

**For 4.0.0:** nothing found here is proposed as a condition. Observations
that bear on the governed path as it will ship went to the dispatcher for
the sessions that own them, and are on [the journeys page](./journeys.md).

**On retention or reconstruction:** not chosen, and not choosable from this
evidence. No trial in which Core receives a lifecycle could run.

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

Revisions read:

| What | Repository | Commit |
|---|---|---|
| Core `main` | `open-kitty/spec-kitty` | `fc3e52318e202c16074e7ad3d464f53d13a21107` |
| Core pull request 8446, head | `open-kitty/spec-kitty` | `f876d187618a31fd2b677cfc2c8397902cea038b` |
| Core, Crossroads' baseline | `open-kitty/spec-kitty` | `e7ad884e81fc68688d7131fc9a81c4669f154c2f` |
| Charter `main` | `open-kitty/spec-kitty-charter` | `203b78a47f273fd8202450c03e621db70af07ee4` |
| Charter pull request 845, head | `open-kitty/spec-kitty-charter` | `2caef3fc1d26006c30686af590b38955fa299d74` |
| Charter branch `wp04/lifecycle-reads`, as read | `open-kitty/spec-kitty-charter` | `4cca5df53b700eeb726c068bfa199c7c0cb4a6ed` |
| Charter release `service-v0.1.0-rc.7` | `open-kitty/spec-kitty-charter` | `40c66b7e1f1e4668276b15462c84c90f44e14f52` |
| Events `main` (declares 13.0.0, untagged) | `open-kitty/spec-kitty-events` | `2cc55e8ea4a9f156a1dc4f739a57c367136cfab9` |
| Events tag `v12.0.0` | `open-kitty/spec-kitty-events` | `fa612e6e617446ee171dd0c1844168a077b38158` |
| Open Packs `main` | `open-kitty/open-packs` | `c29d6da301ebc2ce5f590786ef6ab33b5ecdd61e` |
| The Orchestrator | `open-kitty/spec-kitty-orchestrator` | `55df93b12bb8afea93ad1729681b8646685915eb` |

Pull-request state was read from git refs: a pull request with a merge ref
is open. Core's tracker could not be read, so no issue text was seen.

## 5. Method, standing and independence

The order: recover; say what remains; then three lenses on what remained
and two trial runners, with the lead's own probes and checks; then a draft;
then three reviews of the draft.

| Role | What it did | Relationship to the lead |
|---|---|---|
| Six recovery readers | digested Clockwork, Crossroads, the direction, the provider and Events contract state, and read the Orchestrator's source | separate context; the lead's brief |
| Receiving-seam analyst | Core's intake against the contract | the same |
| Delta verifier | Crossroads' findings and decision points at the current revision; the census | the same |
| Events analyst | **briefed to argue the opposite of the hypothesis first** and to try to break it, with probes on two Events versions | the same; the lead re-ran two of its four probe sets and kept the transcripts |
| Two trial runners | the governed journeys | the same; the lead read the logs and decisive transcript lines, and ran the other half of one disputed observation |
| Opposed reviewer | briefed to argue against the draft's conclusions and to say where it overstepped | the same; [its record](./evidence/opposed-review.md) |
| Claims verifier and editorial reviewer | checked the draft's statements against sources, and its language against the ways of working | the same; no side to argue |

All delegates share the session's harness and model family and were briefed
by it. **None is independent corroboration.** What the arrangement gave is
separate context, two delegates briefed against the lead's expectation, and
a lead who checked decisive claims at source: every row marked "Lead" on the
pages was re-read or re-run by the session itself.

Everything here is evidence or a research reading. Where a page cites
direction it cites the Wayfinder record and its standing. The dispositions
of 22 December on Crossroads' questions reached Wayfinder relayed, through
the Architect's delegate and endorsed by the Operator; their rows Q3 to Q11
are directions on handling a queue. They are cited here as relayed.

## 6. What the challenge changed

The draft of this record (commit `85b5a7f`) leaned further than its evidence.

**The lead expected the Events analyst to confirm the hypothesis whole.** It
came back graded: a restatement of the incumbent needs nothing from Events.
The lead then overstated that as "narrower in consequence than the
hypothesis". The opposed reviewer showed from the record's own tables that
the one step needing nothing changes no recorded row, and that the
restrictions of the next step sit in Events. The short answer now says the
hypothesis holds and gives the grading.

**The lead proposed a first stage** in which Core would accept a supplied
lifecycle only when it equalled its built-in one, and a staged sequence
after it. The opposed reviewer showed it to be a compensating mechanism of
the kind direction rejects, incoherent on guards, not shown to be smaller
than interpreting, and, with the stages after it, a choice of the in-place
route that the commission forbids making in advance. **The stage and the
sequence are withdrawn.** [The options page](./options-and-sequencing.md#9-what-the-opposed-review-removed-from-this-page)
lists what was removed and keeps a table of dependencies.

**Classes and framing corrected:**

| Draft | Now |
|---|---|
| "Generic today"; "what can remain unchanged" | "contains no step, lane or type literal; not exercised by a definition unlike software delivery"; the planner, the record and the write door taken out |
| The clock-skew result as a new "demonstrated defect" | a confirmed limitation: the residual named in Core's own ordering decision, re-observed at the write function |
| A stale rejection reopening a `done` unit on 12.0.0 as a "demonstrated defect" | the rollback exemption that the direction of 18 December had removed in 13.0.0, present in the pinned version, with the interim risk accepted |
| "Governance reaches the prompt and no transition", placed like a finding | the design; the finding is that no definition-supplied guard reaches a transition |
| "A live change of the activation stops work in flight" | one advancing `next` was refused, as the guide says a refusal is; moves, acceptance and consolidation ask nothing |
| Eight questions for the Architect | one new observation; the rest placed as evidence against entries the worklist holds |
| The Orchestrator "can remain unchanged" | leaving it alone breaks nothing in Core; as a documented route it carries three of this record's own findings |

**What stays contested.** The opposed reviewer would publish the
observations and hold the dependency table and the list of places until a
released contract serves a lifecycle and one undertaking has run on it. The
lead keeps both, because the commission asks for options and dependencies.
The reviewer's dissent is in its record.

The claims check and the editorial review are reported in
[the review notes](./evidence/review-notes.md).

## 7. For the Architect

[The options page](./options-and-sequencing.md#7-open-points) holds the
open points. One is new: the provider answers a resolved definition and the
packs contract and Core's record hold the authored form, so the first
consumption work has to settle what is recorded. The others add evidence to
entries the worklist already holds: an undertaking's own completion; who may
move running work; the representation of progression, override and refusal;
reconciling diverging records; who describes the Events contract; the
step-id guards; the Orchestrator; trust for pack-supplied code. None needs
an answer for 4.0.0.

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
- Absence claims ("no command writes", "no command ends") are searches by
  one scripted runner over the commands it tried.
- The Op is `01MAF9V98VVQ7T49JWX5FFJ3SR`, on the branch that carries this
  record. It was opened at 16:37 UTC, before any research. Done before it,
  and so outside it: cloning the six repositories, reading Wayfinder's and
  Open Packs' guidance, checking pull-request refs, and two fetches of
  GitHub pages that were refused.

## 9. History supplied by Operation Ancestral Debt

*Added after this record was pushed.* The parallel research answered five
history questions this session had put to it. The answers are its own,
traced by one of its delegates in about 25 minutes and spot-checked by its
session on the dated commits only; they are
[kept in its record](https://github.com/open-kitty/wayfinder/blob/d83b8598afb6b5074095091c0c13e854d705af9d/docs/research/operation-ancestral-debt-2026-12/evidence/boundary-questions.md),
which was a draft pull request when this was written. They change no
finding here. They say where four of them come from:

- **The two research gates never had a writer.** The gates date from
  February 2026. At no revision of Core's main did any code write the
  `source_documented` or `gate_passed` rows they wait for, and Saving Grace
  removed neither a writer nor an instruction. So the finding on
  [the journeys page](./journeys.md#4-undertakings-without-work-packages-run-n)
  is not a regression of the removal. It names Core issue 4221, open since
  September, as tracking it.
- **The rule that marks a review rejection `force`** was introduced on
  15 August 2026 for rows the hosted ingestion endpoint had refused. The
  endpoint left Core in August and October; the rule stayed and was extended
  in November. Its removal was decided in principle on 13 December and is
  not implemented.
- **A Mission closure event existed only on the hosted path** and went with
  it in August 2026. The local log never had one. The step-named Mission
  facts date from May 2026.
- **The fold was replaced by an import from the Events library on 31 August
  2026.** The lane table never left Core. The origin of the library's mirror
  of that table is in the Events repository, which that research did not
  read.

Its fifth answer, on the definition hash, led to one addition on
[the seam page](./receiving-seam.md#5-identity-revision-and-continuity): an
older drift check survives in the run engine and does not reach a recorded
definition.
