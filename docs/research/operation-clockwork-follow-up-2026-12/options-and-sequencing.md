---
okf_version: "0.2"
title: "Clockwork follow-up: options, dependencies, sequencing and questions"
description: "What can stay, what is small to change, what would need rebuilding; a candidate sequence; questions for the Architect; corrections. Not a decision."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, clockwork, core, events, charter, definition-driven, options, sequencing, recommendation]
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
    guidance_text: Start with sections 6 and 7. Everything here is the research's recommendation or question; nothing is decided, and no release prerequisite is proposed.
  - profile: kitty-maintainer
    guidance_text: Sections 2 to 5 sort the findings by how little would have to change; section 8 lists texts in other repositories that the evidence contradicts.
---

# Clockwork follow-up: options, dependencies, sequencing and questions

*A research recommendation, 22 December 2026. It decides nothing, authorises
no implementation, proposes no release prerequisite and selects no
technology. It stays inside the dispositions of 22 December: the destination
is definition-driven execution; no second executor and no further
comparative experiments; the route is chosen from concrete findings on
supply and consumption.*

Evidence for each statement is on the page linked in its row:
[the seam](./receiving-seam.md), [the map](./responsibility-map.md),
[Events](./events-coupling.md), [journeys](./journeys.md),
[the Orchestrator](./orchestrator.md).

## 1. What the surviving machinery is, in four sentences

Core after Saving Grace executes a **recorded list of steps** from a
supplied definition and, for one family of definitions, a **work-package
machine whose states, edges, guards, roles and endings are in code**. The
definition reaches the first and not the second. Governance reaches the
prompt a performer is handed and no transition. Everything that says an
undertaking is over is derived from lane names and a merge.

The parts that both of Crossroads' advocates kept are the parts this
follow-up found generic too: the frozen record, the closed-world loader, the
step planner, the one locked write door, the union merge, the rollback and
git-safety of landing, the Op record and the provider seam. "Make the
surviving executor earn its place" is therefore a question about the
work-package machine and the readers built on its vocabulary, not about
those.

## 2. What can remain unchanged

| What | Why |
|---|---|
| The write door, the locked append and the read-back | lifecycle-neutral in mechanism; the vocabulary it carries is the only method content |
| The union merge of status logs | neutral; no row is lost |
| The landing: rollback authority, approval bound, origin freshness | they protect any landing of reviewed commits. Their inputs are lane names and review-window stamps, which is a reader question (section 4), not a reason to rebuild them |
| The closed-world loader's rule, "available means executed" | it is the honest rule; the governed door should meet it, not the other way round |
| The step planner | it names no step |
| The provider seam's three answers | they already separate not established, refused and unavailable |
| The Events library at 12.0.0, and Core's pin | for a supplied lifecycle with the incumbent's names (steps A and B of [the Events page](./events-coupling.md#3-three-steps-and-what-each-needs-from-events)) |
| The Orchestrator | it shares no code with Core and nothing in Core depends on it |
| Both Events services | unbound; nothing here asks for either |

## 3. What a small, coherent adaptation or removal would make generic

Each row is a candidate, sized by what it touches. None was tried.

| # | Candidate | Touches | Removes or protects |
|---|---|---|---|
| S1 | **The governed door refuses, or states, a served member it does not carry** | `charter_provider.py` | the silent loss of lifecycle members at the next contract adoption; independent of any lifecycle design |
| S2 | Compare the recorded digest on read and report a difference | `mission_definition.py::frozen_definition` | the unchecked-digest finding; a report meets Crossroads' objection to a refusal |
| S3 | Record the effective read's `ETag` beside the fingerprints once the contract has it | provenance | a revision identity per read |
| S4 | **Declare in the pack the file a named step demands, then retire the guard keyed on its name** | Open Packs definitions; `STEP_GUARDS` | 12 of the 19 named guards demand one fixed file. The generic mechanism (declared blocking outputs) already exists and is the one check the definition selects |
| S5 | Replace "a step named `review`" by a declared completion condition | Charter's `completes_when`, when served; `non_wp_runtime.py` | acceptance decided by a name |
| S6 | Write step-named Mission facts only for steps the definition has | `mission_creation_events.py` | `SpecifyStarted` for types that never specify |
| S7 | Name the inline guards of the work-package machine after the built-in ids the guard schema already has, in the existing gate registry | `wp_state.py`, `review/gate_registry.py` | makes a guard reference resolvable for the incumbent lifecycle; five of six ids have no handle today |
| S8 | Core computes `force` from its own decision and stops asking Events | `tasks_transition_core.py` | the legality answer leaking into continuity. On 12.0.0 it changes which rows survive one fork, so it belongs with the Events 13 question (section 7, B2) |
| S9 | Print the unavailable-governance notice on the work-package path of `next` too | `runtime_bridge.py` | the gap between the guide and the behaviour |

S1 is the one the research would press: it is small, it has no design
content, and without it the first adoption of a lifecycle-bearing contract
records definitions that look complete and are not.

## 4. What needs decoupling

**From Events.**

| Coupling | Decoupled by | When it matters |
|---|---|---|
| `force` taken from Events' table | Core alone (S8) | as soon as a definition allows a backward edge the table lacks |
| The fold ranks by lane name | adopting 13.0.0 | for continuity that does not depend on what a move means |
| Claim and verdict slots written by lane name | the writer stating its own slots; the annotation seam exists | when a lifecycle claims or reviews in another state |
| The lane vocabulary, Core's taken from the library's enum | a contract decision (section 7, B1) | only for state names outside the ten |
| The fork check ranked by the enum's order | the definition saying what is a stop or an undo | with the vocabulary |

**From the provider's live answer.** `next` asks the live activation about a
recorded step id. Recorded execution semantics and live applicable guidance
share that one key, so a change of the activation can stop work in flight
whose recorded definition is intact (section 7, A3).

**Inside Core, between two answers to "where are we".** The run answers for
definition steps; the board, by lane counts, answers for work-package steps
and pre-empts the run. A definition-driven executor needs one.

## 5. What would warrant selective reconstruction, and what guided actors already cover

**Reconstruction is warranted where adaptation has nothing to adapt.**

| Capability | Why adaptation does not reach it |
|---|---|
| An undertaking's own completion, closure and outcome | there is no record of it. Three readers derive it from different rules and disagree; a Mission without work packages has no terminal state at all. The direction's distinctions (terminality, fulfilment, acceptance, outcome) have no place to be written |
| The record of a refusal, a guard evaluation and an override | no row kind; one boolean carries five meanings |
| Progression of an undertaking as a graph with guards | the definition becomes a strict sequence; there is no slot for an event, a guard, a back edge or an end |
| The role of an actor | derived from lane names; identity is an asserted string |
| Resolving and running a pack-supplied guard under trust | absent, in Core and in the contract's trust members |

These are the places where "selective reconstruction" in the sense of the
Q1 disposition would apply. They are missing capabilities more than faulty
ones. Each waits on a decision that is already listed as open.

**The work-package machine itself is a candidate for adaptation first.**
Crossroads' adaptation experiment ran a supplied lifecycle through the one
validation site after 19 changed hunks. This follow-up adds that step A
needs nothing from Events, and that the supplied lifecycle file is 27 of the
machine's 29 edges with guards named on 10 of 15. What the experiment left
standing, the readers keyed on names, is the larger part and is where a
choice between adapting and rebuilding would be made, reader by reader.

**Guided actors already cover higher-level coordination.** `next` does not
carry a Mission by itself: it issues prompts, and every move comes from an
actor running a command. The guided form of the implement and review loop
ships with Core as a skill with a distinct identity per role. The
Orchestrator's one capability that Core lacks, assigning performers and
bounding parallel attempts for one Mission, is not needed by any journey
run here. No dedicated coordination machinery is indicated by this evidence,
which is what the worklist's deferral already says.

## 6. A candidate sequence

The decided order is: Charter's provision; Core's receiving end; real
undertakings qualify the composition; retention or reconstruction decided
from the evidence. Within the second step the findings suggest this order,
each stage useful when it stops there.

| Stage | Content | Needs from elsewhere | Events |
|---|---|---|---|
| 0. Before the first lifecycle-bearing contract is adopted | S1, so that nothing is lost in silence. S9 and the documentation corrections of section 8 are independent of everything | nothing | none |
| 1. **Connect** | Core carries and records the lifecycle Charter serves, with its revision identity, and accepts it **only when it equals the lifecycle Core executes**; otherwise it refuses, by name. Software delivery stated as a definition is thereby checked against the incumbent in the product, not in a spike | a released read; an Open Packs Mission Type that references the lifecycle; the file reconciled with the machine (it has no `genesis` edges and names no guard on five guarded edges); a decision on the recorded form (A1) | none |
| 2. **Interpret, same names** | the edge decision and the named guards come from the recorded lifecycle (S7); the machine's table goes | stage 1 | none (step A) |
| 3. **Let the definition differ** | readers take meanings from the definition: terminal, reviewed, started, stop and undo; `force` from Core's own decision (S8) | stage 2; terminal flags and outcome in the served shape | adopt 13.0.0 if neutral continuity is wanted (B2) |
| 4. **Other state names** | the vocabulary decision and whatever it implies for every reader | stage 3 | a contract change (B1) |
| Beside 1 to 4: the undertaking's own progression | step transitions with guards replace the named-step guards (S4, S5); an undertaking's completion and outcome get a record | Charter issue 434's step transitions; the decision on where completion is recorded (A2) | a new record kind at most |

Why stage 1 as drawn. It is the smallest change that makes the provider's
capability and its consumer meet, it keeps "available means executed" true
(Core executes exactly the lifecycle it accepted), and it turns the first
qualifying journey with a lifecycle into a comparison of two statements of
the same method. It commits to nothing about stages 2 to 4. Its cost is
that it adds a comparison that stage 2 removes; whether that is worth doing
or stage 2 should be the first consumption is question A4.

**For 4.0.0.** Nothing in stages 1 to 4 is needed for it, and the research
proposes no addition to its conditions. The observations that bear on the
governed path as it will ship are listed for the release's owners in
section 8 and on [the journeys page](./journeys.md#10-provider-unavailable-run-w-lead).

## 7. Questions for the Architect

Each is asked because a stage above cannot be designed without it. Where a
worklist entry already holds the question, it is named and nothing new is
opened.

**A. On supply, recording and governance in flight**

| # | Question | What turns on it |
|---|---|---|
| A1 | **In what form is a resolved definition recorded?** Charter's read answers a resolved form; the packs contract and the ungoverned door have the authored form; a lifecycle and its guards are separate files that may cross packs. Is the record the resolved answer, the authored files, or both, and what does explicit supply hand over when no Charter resolves the reference? | Stage 1 cannot record a lifecycle without it. It also fixes what the digest covers |
| A2 | **Where is an undertaking's completion, closure and outcome recorded, and which reader is authoritative for "over"?** Today: two `meta.json` fields, derived lane sets, and clone-local run state. Adds evidence to "how work units come into being, and an undertaking's own completion", which the reference lists as not decided by any record | every type without work packages; the outcome token of the ruling of 22 December |
| A3 | **Does a live activation that no longer puts a Mission's type in force stop that Mission?** It does today, by refusal, under `report` too. Adds a case to "who holds the authority to move running work" | whether Core's consultation should be keyed on the recorded definition or on the live one |
| A4 | Is a first consumption that **accepts a supplied lifecycle only when it equals the built-in one** wanted as a stage, or should the first consumption already interpret? | the shape of the receiving-side commission |

**B. On Events, for an explicit decision when one is wanted. None is needed
for 4.0.0.**

| # | Question | Evidence |
|---|---|---|
| B1 | For state names outside the ten: **open the lane fields**, a major change by Events' own contract under which one such row makes a Mission unreadable to every older reader, **or a new record family**, a minor change under which older readers skip and keep the rows and see no units? | [compatibility](./events-coupling.md#7-compatibility). Not needed before stage 4. Adds to "who describes the Events contract" |
| B2 | When does Core adopt Events 13.0.0, and does it stop forcing rejections at the same time? Neutral continuity needs the first; the second changes which rows survive a fork | [release allocation](./events-coupling.md#9-release-allocation-evidence-for-an-explicit-decision-if-one-is-wanted). This is the event the deferred entry "reconciling diverging records of progression" waits on |
| B3 | Should a recorded fact name the definition and revision it was decided under? Room exists in `policy_metadata` with no contract change | needed by any reader that holds only the log; and by A3 if a definition may change in flight |

**C. For the Operator, on release content. Not a gate.**

| # | Question |
|---|---|
| C1 | Open Packs v0.3.0 ships `research`, `plan` and `documentation`. On the composition run here, `research` needs two events no command writes, two of the three cannot be accepted, and none reaches a terminal state. Should 4.0.0 say so, or is one of them to work? The disposition of 22 December (Q7) keeps the general model; the Operator's earlier instruction is that such findings must not commit us to repairing the incumbent |

## 8. Corrections to current descriptions, kept apart from interpretation

These are statements of fact in current documents that the evidence
contradicts or completes. They are listed for the documents' owners; this
research changed none of them.

**Wayfinder, [observed implementation](../../architecture/observed-implementation.md), "Definition supply and consumption after Saving Grace".**

| Text | Correction offered |
|---|---|
| "no such Mission has been shown accepted" | One has: a Mission without work packages, with a step named `review`, a declared blocking output and every step complete, was accepted at `fc3e5231`, governed and ungoverned. Its twin without the name was refused. Nothing after acceptance leads to an end |
| the row on step names | `next` finishes an unfamiliar type; it is acceptance that refuses. The 19 names are tabled with the file each demands in [the delta record](./evidence/delta-and-decision-points.md) |
| "Limits ... no Charter service" | still true of Crossroads. A governed run now exists on an unreleased Core build with the released service rc.7, with its own limits |
| "Core uses Events' legality answer only to mark a move `force`" | true, and the mark has an effect in the record: the fold never drops a forced row |
| "Charter validates a lifecycle but cannot bind or serve it" (the incumbent note under the supply chain) | observed by run against the released rc.7; binding exists on Charter pull request 845 and the read on an unmerged branch |

**Wayfinder, the commission's and the record's use of "U1".** Crossroads'
"U1" is the recovery of needs from journeys, the yardstick, not a probe
definition; its probe definitions are `software-delivery`,
`architectural-research` and `retirement`.

**Core.**

| Text | Evidence |
|---|---|
| The connection guide: under `report`, `next` prints a `Warning:` line | not at a work-package step |
| The command help of `dispatch`: "governed Op" | the Op records `governance_context_available: false` and no provider is asked |
| The Orchestrator guide: install 0.1.3 from the index | 0.1.3 is not released; the index serves 0.1.0 to 0.1.2 |

**Charter.** Its README says Core does not call the service yet; Core's
governed create does. ADR-0089 decision 11 on `main` still lists actions;
"guards but no actions" is recorded on the branch of pull request 845.

**Events.** `COMPATIBILITY.md` says Core pins `>=11.5.0,<12`; Core pins
`>=12.0.0,<13`. `contracts/lane-vocabulary.md` states one canonical
vocabulary owned by the package, which the direction of 18 December and
Charter ADR-0089 decision 9 no longer hold as intended; it is correct as a
description of the library.

**The Orchestrator.** Its README states seven things its code does not do;
they are listed in [the delegate's record](./evidence/orchestrator-source-reading.md).

## 9. What this page does not do

- It chooses neither retention nor reconstruction. Section 5 says where each
  would apply; the choice follows the evidence of a real lifecycle-bearing
  composition, which does not exist yet.
- It designs no state machine, record kind, contract member or trust
  mechanism. Candidates are named by what they touch.
- It proposes nothing for the Orchestrator or for the Events services.
- It adds no condition to 4.0.0.
