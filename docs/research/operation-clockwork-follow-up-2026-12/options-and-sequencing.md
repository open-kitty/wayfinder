---
okf_version: "0.2"
title: "Clockwork follow-up: options, dependencies and open points"
description: "What this evidence does not show to need change, where a hard-coded name could give way to a declared input, what binds what, and the points left for decision. Not a decision."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, clockwork, core, events, charter, definition-driven, options, dependencies, open-points]
related:
  - research/operation-clockwork-follow-up-2026-12
  - research/operation-crossroads-2026-12/comparison
  - context/architect-disposition-2026-12-22-crossroads
  - context/architect-ruling-2026-12-22-lifecycle-outcomes-and-executable-capabilities
  - architecture/domain/operational-coordination
  - plans/open-decisions
  - plans/roadmap
audience:
  - profile: architect
    guidance_text: Start with sections 6 and 7. Everything here is the research's reading; nothing is decided, and no release prerequisite is proposed. Section 9 says what an opposed review removed.
  - profile: kitty-maintainer
    guidance_text: Sections 2 to 5 sort the findings by what they would touch; section 8 lists texts the evidence contradicts.
---

# Clockwork follow-up: options, dependencies and open points

*A research reading, 22 December 2026. It decides nothing, authorises no
implementation, proposes no release prerequisite and selects no technology.
It chooses neither retention nor reconstruction, and neither of the two
routes Crossroads left open, converting the incumbent in place or building
beside it and switching. No trial in which Core receives a lifecycle could
run, so nothing here discriminates between them.*

*This page was rewritten after the opposed review. What that review removed
is in [section 9](#9-what-the-opposed-review-removed-from-this-page).*

Evidence for each statement is on the page linked in its row:
[the seam](./receiving-seam.md), [the map](./responsibility-map.md),
[Events](./events-coupling.md), [journeys](./journeys.md),
[the Orchestrator](./orchestrator.md).

## 1. What the surviving machinery is, in four sentences

Core after Saving Grace executes a **recorded run of steps** from a
supplied definition (their order, prompts, declared outputs and path
conventions) and, for one family of definitions, a **work-package
machine whose states, edges, guards, roles and endings are in code**. The
definition reaches the first and not the second: no guard supplied by a
definition reaches a transition. Live governance is asked where a prompt is
handed to a performer, which is what Core's guide describes and what the
commission states of Charter: it "does not execute the lifecycle or evaluate
the guards". Everything that says an undertaking is over is derived from
lane names and a merge.

## 2. What this evidence does not show to need change

"Not shown to need change" is weaker than "generic". Each row names no step,
lane or Mission Type. None was exercised by a definition that departs from
a linear list of steps or from the incumbent's lane names, because none
could be supplied.

| What | What was shown | What was not |
|---|---|---|
| The locked append and the union merge of status logs | no row is lost; neither reads a state name | how they behave for other state names end to end: Core's typed read-back refuses such a row |
| The landing's rollback authority, approval bound and origin freshness | they protect a landing of reviewed commits | any landing that is not of work packages: `consolidate` refuses a Mission without them |
| The loader's rule, "available means executed" | it refuses what Core does not execute, by name | — |
| The provider seam's three answers | not established, refused and unavailable are kept apart | — |
| The Events library at 12.0.0 and Core's pin | sufficient for a supplied lifecycle that restates the incumbent ([step A](./events-coupling.md#3-three-steps-and-what-each-needs-from-events)) | anything that changes a recorded row |
| Both Events services | unbound | — |

The step planner, the frozen record and the write door are **not** in this
table. The planner turns a definition into a strict sequence and has no
place for an event, a guard, a back edge or an end. The record holds only files
the definition names, and its digest is compared with nothing. The write
door's vocabulary is closed, and under clock skew it returns success for a
move that does not apply. Each contains no method literal; each would need
change for a definition unlike software delivery.

Crossroads' two advocates kept many of the same parts. That agreement is, in
the words of the [handover of 22 December](../../context/architect-disposition-2026-12-22-crossroads.md),
as relayed, Crossroads' lead's "unconfirmed classification" and "not a
mandate to retain".

## 3. Places where a hard-coded name could give way to a declared input

Listed because the commission asks what a small, coherent adaptation or
removal would make generic. They are places, not work orders. None was
tried. Several touch a matter the worklist holds open or deferred, and the
column says so. Core's tracker could not be read from this session, so any
row may already be an issue there.

| # | Place | What stands there today | Bears on |
|---|---|---|---|
| 1 | The governed door (`core/charter_provider.py`) | it writes named members of the served definition; a member it does not name is not written and nothing says so | the next contract adoption. Relayed to the dispatcher for the session that owns it. Which members would count, and whether to refuse or to state, is design |
| 2 | The recorded digest | written, compared with nothing | row Q5 of the [dispositions of 22 December](../../context/architect-disposition-2026-12-22-crossroads.md), as relayed: the guarantee is to be established before any mechanism. The Operator's [instruction on that finding](../operation-crossroads-2026-12/commission.md), as relayed, was to investigate it as a guarantee and not to propose enforcement at once |
| 3 | Twelve of the nineteen step-name guards | each demands one fixed file, which Core looks at only if the definition declares it | the [worklist's](../../plans/open-decisions.md#the-ruling-key-guards-on-step-ids-and-its-standing) "what replaces a guard that a step's name brings with it", left open. The mechanism the Architect's [ruling of 22 December](../../context/architect-ruling-2026-12-22-lifecycle-outcomes-and-executable-capabilities.md) describes, a declared artefact checked because the definition says so, already exists as the declared blocking output |
| 4 | Acceptance without work packages | decided by a step named `review` | a declared completion condition, which exists on Charter's side only on a pull request |
| 5 | Step-named Mission facts at create | `SpecifyStarted` for every type | a tracker item |
| 6 | The work-package machine's inline guards | only one of the guard schema's six built-in ids has a handle in Core; two ids name different checks on different edges | whether the built-in guards are a closed list in Charter's contract, which is not ruled. Giving the inline checks those names would be a decision about their meaning |
| 7 | `force` on a backward move | taken from Events' table | the deferred entry on [reconciling diverging records](../../plans/open-decisions.md#reconciling-diverging-records-of-progression): the Architect's selection there was to accept the interim risk, with no new work, until Core adopts Events 13 |
| 8 | The unavailable-governance notice of `next` | printed at a definition step, not at a work-package step | a tracker item: the guide says it is printed |

## 4. Where the coupling binds

**With Events.** From [the Events page](./events-coupling.md):

| Coupling | Sits in | Binds when |
|---|---|---|
| `force` taken from Events' table | Core's call into the library | as soon as a definition allows a backward edge the table lacks; on 12.0.0 already for two edges the shipped lifecycle file declares as ordinary |
| The fold ranks a rejection by lane name | Events 12.0.0; removed in unreleased 13.0.0 | for continuity that does not depend on what a move means |
| Claim and verdict slots written by lane name | Events, both versions | when a lifecycle claims or reviews in another state. An annotation can carry the claim; nothing was shown for the verdict |
| Departures other than from `approved` dropped under clock skew | Events, both versions | always. Core's decision record on ordering names it as what that decision leaves unrepaired |
| The lane vocabulary | Events' enum, from which Core derives its own | for any state name outside the ten of that enum |
| The fork check ranked by the enum's order | Core | with the vocabulary |

**Inside Core, between two answers to "where are we".** The run answers for
definition steps. The board, by lane counts, answers for work-package steps
and pre-empts the run.

## 5. What is absent, and what guided actors do

**Absent capabilities.** These are not faults of something that exists; the
evidence found nothing in their place.

| Capability | What the evidence shows |
|---|---|
| A record of an undertaking's completion, closure and outcome | none. Three readers derive "over" from different rules and disagreed in two runs. A Mission without work packages reached no terminal state through the four commands tried; `mission close --discard` deletes it |
| A record of a refusal, of a guard evaluation, of an override as distinct from a tool's mark | no row kind; one boolean carries five meanings |
| Progression of an undertaking as a graph with guards | the definition becomes a strict sequence |
| A role for an actor that is not derived from lane names | identity is an asserted string |
| Resolving and running a pack-supplied guard under trust | absent in Core; the rc.7 contract has no member for the trust mark |

Whether any of them is met by changing what exists or by building anew is
not something this evidence can say. Trust for pack-supplied guards is
decided in direction with a solution-design residue; the others touch
entries the worklist holds.

**The work-package machine.** Crossroads' adaptation experiment ran a
supplied lifecycle through the one validation site after 19 changed hunks
and left the name-keyed readers standing. This follow-up adds three facts,
which bear on either route: a restatement of the incumbent needs nothing
from Events; the supplied lifecycle file has 27 of the machine's 29 edges
and names guards on 10 of the 15 edges the machine guards; and the readers
keyed on names are where most of the names decide
([the census](./responsibility-map.md#4-where-the-names-decide)).

**Coordination.** `next` does not carry a Mission: it issues prompts, and
every move comes from an actor running a command. Core ships the guidance
form of the implement and review loop as a skill, with a distinct identity
per role. **No run of that form was observed**, here or in the prior record,
and in the journeys no model followed a prompt. So this evidence says
neither that guidance suffices nor that dedicated coordination machinery is
needed. It says only that the journeys run here did not use the
Orchestrator. The worklist's deferral stands as written.

## 6. Dependencies, in the order they bind

The commission gives the order of the work as: Charter's provision; Core's
receiving end; real undertakings qualify the composition; retention or
reconstruction decided from the evidence. That is the commission's text, as
relayed. What the findings add is which thing waits for which. It holds for
either route and is not a plan.

| # | What | Waits for | Events |
|---|---|---|---|
| 1 | A lifecycle can be obtained | a Charter release that serves the read (today: an unmerged branch); an Open Packs Mission Type that references a lifecycle (today: none does) | — |
| 2 | Core can talk to that release | a deliberate change of Core's client pin: the exact-version rule makes every adoption one. At the one adoption so far, the new member was carried in the same change | — |
| 3 | Core can record a lifecycle | the recorded form of a resolved definition ([section 7](#7-open-points), point 1); a place in the record and its digest for referenced files | — |
| 4 | Core can refuse a lifecycle it does not execute | nothing: it is the loader's existing rule, and what Charter ADR-0089 decision 11 asks of an executor, to check when it obtains the definition and fail closed | — |
| 5 | Core executes a supplied lifecycle that restates the incumbent | 1 to 3; the difference between the file and the machine settled on the pack's side or on Core's, which is not this research's to say | none |
| 6 | Core executes a lifecycle with other edges or guards | 5; Core's name-keyed readers; where `force` comes from | 13.0.0 if continuity is to be free of lane-named ranking; slots and ordering are in no version |
| 7 | Core executes a lifecycle with other state names | 6; a decision on how such states are recorded | a contract change; the two forms and their bump classes are on [the Events page](./events-coupling.md#7-compatibility) |
| 8 | An undertaking's own progression and completion are driven by its definition | Charter's step transitions (issue 434); a record for completion and outcome | at most a new record kind |

Rows 5 to 7 are the grading of [the Events page](./events-coupling.md#3-three-steps-and-what-each-needs-from-events).
Row 8 is independent of rows 5 to 7: the reference keeps work-package
lifecycles apart from an undertaking's own progression.

**For 4.0.0.** Nothing above is needed for it, and this research proposes no
addition to its conditions. If the lifecycle read were to join the release
candidate that 4.0.0 is qualified on, row 2 would be the point at which
Core's intake meets lifecycle members for the first time. Wayfinder records
that composition as relayed and not yet on the issue
([roadmap](../../plans/roadmap.md)); this page draws no consequence from
it.

## 7. Open points

One observation is new and has no home. The rest add evidence to entries the
worklist already holds, and are listed so that whoever reconciles the
reference can place them.

**New.**

1. **The provider answers a resolved definition; the packs contract and
   Core's ungoverned door have the authored form.** The branch read expands
   transitions, attaches each guard's source and names packs. The authored
   form is a Mission Type file that names a lifecycle by reference, a
   lifecycle file and guard files, which may cross packs. Core's record is,
   in its own docstring, "the packs-contract layout Core's executor reads"
   (`core/charter_provider.py` at `fc3e5231`). So a record of what was served and a record
   in the layout explicit supply provides are two different things, and
   nothing resolves a reference without Charter. The reference leaves field
   names and representation to solution design, and Crossroads Q5, as
   relayed, says to address integrity "when recording and adopting supplied
   definitions". The point is raised because it spans Charter's contract,
   Open Packs' layout and Core's record, and the first consumption work
   meets it at its first step.

**Evidence for entries that exist.**

| Entry | What this record adds |
|---|---|
| [How work units come into being, and an undertaking's own completion](../../architecture/domain/operational-coordination.md#supply-consumption-and-recording) (not decided by any record); [who owns step position](../../plans/open-decisions.md#who-owns-step-position); [what operational history is authoritative for](../../plans/open-decisions.md#what-operational-history-is-authoritative-for) | Core has no completion or closure event. Acceptance, the lifecycle view and archiving answer "over" from different rules; they disagreed on an all-canceled Mission and on an accepted Mission without work packages ([journeys](./journeys.md#7-completion-integration-acceptance-fulfilment-terminality)) |
| [Whether work in flight keeps its definition](../../plans/open-decisions.md#whether-work-in-flight-keeps-its-definition): who holds the authority to move running work | one advancing `next` was refused, as Core's guide says a provider refusal is, once the live activation no longer selected the Mission's type; the recorded definition was intact; moves, acceptance and consolidation ask the provider nothing. Whether a live activation that drops a type is meant to hold work in flight is not stated in any record read |
| [Who holds the legality of a change of standing](../../plans/open-decisions.md#who-holds-the-legality-of-a-change-of-standing): the representation of a progression fact, of an override and of a refusal | the list of what the present record cannot represent ([Events](./events-coupling.md#5-what-the-record-holds-for-each-kind-of-history)); the bump class of each form for state names outside the ten. Crossroads left the form to Events' owners |
| [Reconciling diverging records of progression](../../plans/open-decisions.md#reconciling-diverging-records-of-progression), deferred until Core adopts Events 13 | which rows 13.0.0 changes, what it leaves keyed on names, and that `force` decides which rows can never be dropped |
| Who describes the Events contract ([the contracts Core adapts to](../../plans/open-decisions.md#the-contracts-core-adapts-to)) | the library's vocabulary contract states one canonical lane vocabulary owned by the package; the reference's [transition authority](../../architecture/domain/operational-coordination.md#transition-authority) says state names are open identifiers. No status row carries a reference to its definition, which the same passage says the record includes |
| [The ruling "Key guards on step ids", and its standing](../../plans/open-decisions.md#the-ruling-key-guards-on-step-ids-and-its-standing) | the nineteen names with what each demands; acceptance granted and refused on the name `review` alone |
| [How higher-level coordination is realised, and the Orchestrator](../../plans/open-decisions.md#how-higher-level-coordination-is-realised-and-the-orchestrator) | [the Orchestrator page](./orchestrator.md#9-what-this-adds-to-the-deferred-question) |
| [Whether, and how, pack-supplied executable code is trusted](../../plans/open-decisions.md#whether-and-how-pack-supplied-executable-code-is-trusted) | the trust semantics named in the records against what Core and the rc.7 contract hold ([the seam](./receiving-seam.md#6-guards-and-executable-assets)) |

**For the release's owners, relayed and not put as a question.** Core's 4.0
upgrade guide already has a section on the limitations of supplied Mission
Types, which states the step-name guards and the `research` limitations. It
does not state that a Mission without work packages is accepted only if a
step is named `review`, or that such a Mission reached no end in the runs
here.

## 8. Corrections of fact offered to current descriptions

Statements of fact in current documents that the evidence contradicts. This
research changed none of them. Completions and readings are kept apart in
the second table.

| Where | Text | Evidence |
|---|---|---|
| Wayfinder, [observed implementation](../../architecture/observed-implementation.md), "Definition supply and consumption after Saving Grace" | "no such Mission has been shown accepted" | one has, in one scripted pair of runs on an unreleased build: with a step named `review`, a declared blocking output and every step complete; its twin without the name was refused |
| The same section, "Limits" | "no Charter service" | true of Crossroads. A governed run now exists, on an unreleased Core build with the released service rc.7, with its own limits |
| Core, the Charter connection guide | under `report`, `next` prints a `Warning:` line | not at a work-package step: two runs and the source |
| Charter, `README.md` | Core does not call the service yet | Core's governed create does |
| Events, `COMPATIBILITY.md` | Core pins `>=11.5.0,<12` | Core pins `>=12.0.0,<13` |
| The Orchestrator, `README.md` | "0.1.3 and earlier remain on PyPI" | no `v0.1.3` tag exists, and by the delegate's reading the index serves 0.1.0 to 0.1.2 |

Completions and readings, offered as such:

- Wayfinder's row "Core uses Events' legality answer only to mark a move
  `force`" is true; the mark also has an effect in the record, since the
  fold never drops a forced row.
- Wayfinder's row on step names: `next` finishes an unfamiliar type, and it
  is acceptance that refuses.
- The commission's "Crossroads' U1 and materially different probe
  definitions" was read here as two things: the needs recovered from
  journeys, and the three probe definitions.
- Core's `dispatch` help says "governed Op"; the Op it writes records
  `governance_context_available: false`. Whether that is a contradiction
  depends on what the tool means by the word.
- Events' `contracts/lane-vocabulary.md` describes the library correctly and
  differs from the reference's [transition authority](../../architecture/domain/operational-coordination.md#transition-authority).
- Wayfinder's worklist entry on reconciling diverging records says the
  research "found Core pinned to `spec-kitty-events>=11.5.0,<12`". That is a
  dated report and was true then; Core now pins `>=12.0.0,<13`.

## 9. What the opposed review removed from this page

The first draft of this page (commit `85b5a7f`) went further. An opposed
reviewer, briefed to argue against it, showed with sources that it
overstepped. Its record is [kept as returned](./evidence/opposed-review.md).
Withdrawn on its showing:

| In the draft | Why it was withdrawn |
|---|---|
| A first stage in which Core "accepts a supplied lifecycle only when it equals the lifecycle Core executes" | a compensating mechanism: two statements of the lifecycle and an equality gate. The worklist records as decided that generating synchronised copies of the transition table is rejected ([who holds the legality of a change of standing](../../plans/open-decisions.md#who-holds-the-legality-of-a-change-of-standing)), and the Operator's clarification in the [handover of 20 December](../../context/architect-handover-2026-12-20-keystone-clockwork.md) asks that current Core not take over the successor design. The stage would have had the pack conform to the incumbent; it was incoherent on guards, 10 named against 15 checked; and it was not shown to be smaller than interpreting |
| A staged sequence from that stage to open state names | it was Crossroads' in-place route, presented without saying so. The commission forbids choosing retention or replacement in advance |
| "What can remain unchanged" and "generic today" | overclaimed for the planner, the record and the write door, which this record's own pages show would refuse or misread a definition unlike software delivery |
| "What is missing is larger than what is wrong" | unmeasured, and a framing that favours keeping the machine |
| Nine "small adaptations", one of them pressed | several pre-empted open or deferred matters; one was said to have no design content and has some; pressing it before the next contract adoption could have amounted to a condition on a release |
| Eight questions for the Architect | all but one were already answered in direction, already on the worklist, or solution design; one put a release requirement as a question |
| Five of nine "corrections" | they were completions or readings |

The reviewer's dissent, written against that draft, would hold even the
dependency table and the list of places until a released contract serves a
lifecycle and one undertaking has run on it. The lead keeps both, as
dependencies and places and not as a plan, because the commission asks for
options, dependencies and sequencing. That difference is not resolved here.

## 10. What this page does not do

- It chooses neither retention nor reconstruction, and neither route.
- It designs no state machine, record kind, contract member or trust
  mechanism.
- It proposes nothing for the Orchestrator or for the Events services.
- It adds no condition to 4.0.0.
