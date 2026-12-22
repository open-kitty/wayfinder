---
okf_version: "0.2"
title: "Operation Crossroads: capabilities and recoverable capital"
description: "Inventory of the capabilities and recoverable capital in Core after Saving Grace, with the tracers' candidate dispositions and the case against each. Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, crossroads, core, capital, inventory, dispositions, evidence]
related:
  - research/operation-crossroads-2026-12
  - research/operation-crossroads-2026-12/surviving-implementation
  - research/operation-crossroads-2026-12/needs-and-definition-semantics
  - research/operation-crossroads-2026-12/comparison
  - research/operation-crossroads-2026-12/experiments
  - handbook/evolutionary-assessment
audience:
  - profile: architect
    guidance_text: Which assets are worth recovering whatever is decided, which ones the choice between the options turns on, and what is lost if an asset is retired.
  - profile: kitty-maintainer
    guidance_text: What each surviving part of Core is for, the evidence that it is used, what it costs to keep, and the rules that are written down only in its code.
  - profile: software-engineer
    guidance_text: Measured coupling of each part, by import and by source, and which parts were actually reused outside Core and in what form.
---

# Operation Crossroads: capabilities and recoverable capital

*Research evidence, 21 December 2026, for commission §4 and the second and third
deliverables of §7. The subject is Core after Operation Saving Grace, at
[`e7ad884e`](https://github.com/open-kitty/spec-kitty/tree/e7ad884e81fc68688d7131fc9a81c4669f154c2f),
called "the baseline" here. The page merges the capability cards of four code
traces, three experiments and the counted record of use. It adds import and
source measurements made for this page. The dispositions are the tracers'
candidates; the lead's recommendation follows them in section 2. It is not architecture
and not a decision.*

## How to read this page

**The idea it applies**, in the Architect's words [as relayed](./commission.md#the-architects-dispositions-of-21-december-as-relayed):
"the system is not the asset; it is the current arrangement of assets. Recover
and evaluate intellectual and engineering capital independently of that
arrangement." The commission adds: "Historical investment is context, not
justification for retention." So an asset's cost to build is not used here as an
argument for keeping it, and its age is not used as an argument against.

**The verbs** are Wayfinder's
[seven alternatives](../../handbook/evolutionary-assessment.md#seven-alternatives):
retain, adapt, compose, extract, replace, introduce, retire. "Neither
preservation nor replacement is presumed."

**The options.** Option A evolves the surviving Core in place. Option B builds a
substantially smaller successor and recovers what is valuable. They are read as two
arrangements of the same assets.

**Labels.** [Run]: executed on a build of the baseline. [Read]: read at source.
[Measured]: counted by a script. [Inferred]: a conclusion, the tracer's unless
the text says "this page". An asset called "not tried" was not extracted by anybody.

**Where the evidence is.**

| Short name | Record |
|---|---|
| T1 | [Interaction surface and definition intake](./evidence/trace-surface-and-intake.md) |
| T2 | [Progression, lifecycle and decomposition](./evidence/trace-progression-and-lifecycle.md) |
| T3 | [State, Events, continuity and recovery](./evidence/trace-state-events-recovery.md) |
| T4 | [Places, landing, composition and verification](./evidence/trace-places-landing-composition.md) |
| X-B | [The reuse experiment](./evidence/x-b-record.md), phase 2: five parts of Core put under an executor that is not Core |
| X-A | [The adaptation experiment](./evidence/x-a-record.md): one real change to a copy of Core, so that a supplied lifecycle decides moves |
| X-D | [The test-sample experiment](./evidence/x-d-record.md): 90 tests read and classified, nine breaks planted |
| J | [Journeys](./evidence/rc9-journeys.md), Part B: the RC9 journeys run again on the baseline |
| Use | [Recorded use](./evidence/recorded-use.md): 1,062 Missions, 38,050 moves, 749 requested Governed Operations (Ops) |

Row numbers such as R4, S13, E9, I-08 or U-1 are those of
[the yardstick](./needs-and-definition-semantics.md). The R rows are requirements
that direction holds, S rows what a definition must be able to say, E rows what whatever
carries the work must provide, and U rows unresolved questions.

**Coupling is given in two measures, because they answer different questions**
[Measured, for this page]:

- **Import**: how many of Core's own modules, and lines, load when the part is imported in a
  fresh interpreter. This is the cost of using it *as a dependency*. X-B's script was used
  for every part, on X-B's installed build of the baseline, so the figures compare with each
  other.
- **Source**: the modules a part reaches through its module-level import statements, followed
  transitively, leaving out the start-up code of the packages it sits in. This is roughly the
  least that a *copy* would have to carry. Imports made inside functions are not counted, so
  it is a floor. T4's script was used.

**The floor** in the picture and the cards is what loads with any module of `specify_cli.status` (161 modules,
57,902 lines), and with the parts measured here that import it, such as `core.dependency_graph`, the
definition reader and the planner. It is not a property of every package: `specify_cli.core` alone loads 31 modules and 6,103
lines, and the governance seam, which sits in it, 33 and 6,535 [Measured].

The tracers used three methods, so their figures differ for the same module. Section 6
reconciles them. The baseline has 961 source files and 372,964 lines.

## The picture

```mermaid
flowchart TB
  subgraph LOW["Import loads under 25,000 lines"]
    direction LR
    n10["10 Locked append<br/>FITS"]
    n3["3 Governance seam<br/>FITS"]
    n14["14 Op record<br/>FITS"]
    n19["19 Git safety<br/>FITS"]
  end
  subgraph FLOOR["Import loads 57,000 to 70,000 lines: the package floor"]
    direction LR
    n1["1 Definition intake<br/>AFTER CHANGE"]
    n4["4 Step planner and engine<br/>AFTER CHANGE"]
    n23["23 Dependency graph<br/>AFTER CHANGE"]
    n24["24 Scope grouping<br/>AFTER CHANGE"]
    n25["25 Union of logs: FITS<br/>fork check: AFTER CHANGE"]
    n28["28 Step-guard meanings<br/>AFTER CHANGE"]
    n6["6 Work-package state machine<br/>content CONTRADICTS"]
    n21["21 Record routing<br/>CONTRADICTS in part"]
  end
  subgraph HIGH["Import loads over 79,000 lines"]
    direction LR
    n18["18 Approval bound to content<br/>FITS"]
    n8["8 Review evidence<br/>AFTER CHANGE"]
    n13["13 Upgrade runner<br/>FITS except state names"]
    n17["17 Landing<br/>AFTER CHANGE"]
    n20["20 Worktree allocation<br/>AFTER CHANGE"]
    n16["16 Machine interface<br/>AFTER CHANGE"]
    n7["7 Move pipeline<br/>AFTER CHANGE"]
    n5["5 The next bridge<br/>CONTRADICTS"]
  end
  LOW ~~~ FLOOR ~~~ HIGH
```

*How to read it: numbers are the assets of section 1. The three bands are measured import
coupling, least at the top. The word in each box is the fit to the intended model that the
tracers gave (for 16, this page gave it). Assets without both kinds of evidence are left
out. Position inside a band means nothing.*

## 1. The inventory

Each card answers the commission's eight questions, in its order: purpose, relevant
guarantees, evidence of utility, architectural fit, coupling, cost to keep and adapt,
extraction, consequences of retirement. Cards for one asset from several traces are merged.
Disagreements are named in the card or in section 6.
Assets 38 to 41 were added after X-D and sit in the group they belong to, so the numbers are not in order.

### Production code

#### 1. Definition intake and supply

[`runtime/next/mission_definition.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/runtime/next/mission_definition.py), 827 lines. T1 §7.1; X-B capability 1.

- **Purpose.** Turn an authored description of an undertaking into something that can be run, or refuse it by name.
- **Guarantees.** R10 (explicit refusal); the intake half of E8; S1; part of S23.
- **Utility.** Accepted every definition in Open Packs at `d62f6a7` that has a definition file, and the three experiment definitions; refused each unsupported field by name [Run]. It refuses five of the six types in the released Open Packs v0.3.0, over one field (`requirement_kinds`) [Run]. RC9 ignored unknown keys [Read]. Refusal is by *field*: a folder of lifecycle and guard files placed beside the definition was copied into the project without comment, then left out of the digest and of the Mission's record [Run, X-A].
- **Fit.** Fits after change. It expresses a sequence of steps with files. It has no transitions (S3), lifecycle (S8), guards (S16), declared dependencies (S6) or completion. It accepts four things that nothing acts on: `role`, `content`, `substeps`, and a blocking *input*, which is never checked. A fifth, `requires_substantive_spec`, only sets a flag in one readiness report and gates no step [Read, in part Run].
- **Coupling.** Import 176 modules, 61,921 lines. Source 5 modules, 1,386 lines. The size is package layout, not logic [Measured].
- **Cost.** One file for the reader. An executed field also touches the Charter client. A progression that is not a line means replacing `to_template` [Read].
- **Extraction.** X-B: works behind a 65-line adapter, for the mission-type part only. The evidence favours import or copy [Run].
- **If retired.** Strict refusal, archive safety and all-or-nothing supply lapse. Any executor needs an equivalent.

#### 2. The recorded definition, and late recording

Same module, `freeze_definition` and `frozen_definition`. T1 §7.2; T3 §6.2; X-B capability 1.

- **Purpose.** An undertaking keeps the definition it was started with, and a late record says that it is late.
- **Guarantees.** E8 (Decided).
- **Utility.** Edits to the project's copy do not reach a running Mission [Run]. An unfinished RC9 Mission had its definition recorded late and went on to land (J) [Run]. Late recording outside this research: none found.
- **What holds the guarantee today.** Core never replaces a recorded copy, git shows an edit to whoever looks, and a run already started walks its own copy of the step order. That last layer is held by one test: with it broken, 1 test failed and none of 129 neighbours did [Run, X-D].
- **What does not.** An edit to the recorded prompt, or to what a step must produce, takes effect with no notice: seen by T1, by X-A and by the lead [Run]. The digest is written, and nothing found compares it.
- **Fit.** Fits after change. No lifecycle is recorded, and there is no authorised move to another definition (S21). What the guarantee should mean when a recorded copy changes (refuse, warn, or treat as a correction) is a question about the guarantee, and no record answers it.
- **Coupling.** Plain files beside the Mission, readable without Core; about 20 call sites [Read].
- **Cost.** Every read passes through one function [Read]. An authorised move is new work. In X-A's copy, recording a lifecycle with the definition took one site and changed the definition's digest [Run].
- **Extraction.** As asset 1. X-B's adapter added the missing digest comparison in its own lines [Run].
- **If retired.** Work in flight follows whatever the project's copy says now: a Decided guarantee lapses.

#### 3. The governance seam

[`governance_provider.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/core/governance_provider.py) (371 lines) and the client, [`charter_provider.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/core/charter_provider.py) (498). T1 §7.3.

- **Purpose.** Ask whoever governs the project what applies, and never confuse silence with "nothing applies".
- **Guarantees.** Truthful resolution (yardstick section 7, Decided); R12; R14.
- **Utility.** Its unavailable cases ran through the real CLI [Run]. No Charter service ran in the trace. New in 4.0, so no recorded use can exist.
- **Fit.** Fits [ADR-0007 §3](../../adr/0007-core-executes-work-and-consumes-established-governance.md#3-governance-provider-availability-d-3). Departs from D7 under `report`, as the Architect has decided for 4.0.0.
- **Coupling.** Seam: import 33 modules, 6,535 lines; source 3 modules, 539 lines. Client: import 178 modules, 62,790 lines, because of one constant imported from asset 1 [Measured].
- **Cost.** Small. Governing Ops, the machine interface and landing is one call each. A durable record of a governance gap has no place to go yet [Read].
- **Extraction.** Not tried. The seam is small by either measure.
- **If retired.** The five-way distinction lapses. "Easy to rewrite, easy to get wrong" (T1).

#### 4. The step planner, the run engine and its cursor

[`_internal_runtime/planner.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/runtime/next/_internal_runtime/planner.py) and [`engine.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/runtime/next/_internal_runtime/engine.py), 722 lines. T2 §9.1; T3 §10.7.

- **Purpose.** From a frozen list of steps and a remembered position, decide which step is next and record its issue and completion once.
- **Guarantees.** R1 (plan and commit under one lock; a stale plan is refused); E8. **E2, continuity, is held in one clone only**, for a Mission without work packages, because the position lives in a git-ignored directory. With that directory lost, or in a fresh clone, Core answers `not_started` and issues the first step again, with no notice. With only the run's own folder lost, it refuses [Run, the [lead's check](./probes/lead-checks/)]. No committed work was lost. A later session or a second clone is who relies on this.
- **Utility.** Every `next` call. Walked three unfamiliar definitions to their last step [Run]. For a Mission that produces code, the cursor drives the planning steps; once its work packages are finalised, the board decides instead (T2, T3).
- **Fit.** Fits after change. It holds no step, state or type names. It has no back-edge, branch or early end (S3), although it can already evaluate a graph [Read].
- **Coupling.** Imported by 15 files. Import 174 modules, 61,075 lines. Source, planner alone: 133 modules, 51,609 lines, of which all but 3 modules and 590 lines come through one imported enumeration (`DecisionKind`) [Measured].
- **Cost.** Two files. The cost lies in the bridge that calls it. **X-A** left both files alone: it supplied states, moves and guards. The step list ran as it was. Progression, completion and actions were not touched, so their cost is still not sized. The run reported "All mission steps completed" while work units were open [Run].
- **Extraction.** Not tried. It once shipped as a separate package, by its own comment.
- **If retired.** The concurrency lessons (issues 5682, 5854, 5884) have to be specified again.

#### 5. The `next` bridge

`runtime_bridge*.py`, `decision.py`, `discovery.py`, `board_status.py`, `committed_authority.py` under [`runtime/next`](https://github.com/open-kitty/spec-kitty/tree/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/runtime/next), about 9,300 lines. T1 §7.4; T2 §9.2.

- **Purpose.** Turn the state of an undertaking into one instruction for a performer, in any agent tool, or say why there is none.
- **Guarantees.** R12 (same prompt for every harness); R1 in part (never advance into a step whose place cannot be resolved).
- **Utility.** `next` is recorded in 173 Missions (1,499 calls) (Use). Ran three unfamiliar types to their last step [Run]. A step named `implement` in an unfamiliar type was passed over, its prompt never issued [Run]. Once work units exist, `next` issues `implement` for a definition with no such step, and goes on doing so [Run, X-A, repeated by the lead].
- **Fit.** Contradicts D8's "must not infer undertaking semantics from hard-coded Mission Type, step or state identifiers": step names decide control flow [Read] [Run].
- **Coupling.** Import 210 modules, 79,912 lines. `runtime.next` is imported by 44 files outside it [Measured].
- **Cost.** 98 unambiguous and 85 ambiguous name sites, five functions that branch on `implement` or `review`, and three behaviours that need a declared equivalent the contract lacks [Measured, T2]. **X-A** got past it with one edit that switches the board's decision off when a lifecycle is supplied. That is a way round and not an adaptation: nothing then connects the steps to the units. What a real one costs is unknown, and it waits on contract gaps that bind a successor too (which step performs which move; when a step, and the whole, is complete).
- **Extraction.** Not tried; low, on the import evidence.
- **If retired.** Software delivery loses its dispatcher and its edge cases. An unfamiliar type loses only the walk of its steps (T2).

#### 6. The work-package state machine

[`status/wp_state.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/status/wp_state.py), `transitions.py`, and `Lane` and `GuardContext` in `models.py`, about 1,300 lines. T2 §9.4; T3 §10.4; X-B capability 5.

- **Purpose.** Decide whether one piece of work may change standing, and say why not.
- **Guarantees.** R1; S19; it carries the review evidence that an approval must have.
- **Utility.** Every move requested through a command passes it. 38,050 moves are recorded under it or its predecessors; 12.4% were forced past it (Use). Refused races and illegal moves [Run]. Its tests hold: broken on purpose, "no return without a reason" was caught by 5 tests [Run, X-D].
- **Fit.** The shape fits (state, target, context, decision with a reason). The content contradicts "State vocabulary belongs to the authored lifecycle definition" (Decided). A definition that names its own lifecycle is refused at supply [Run].
- **Coupling.** Import 161 modules, 57,902 lines. `Lane` is imported in 95 files; 638 uses in 74 files by T2's count of `Lane.` members in the syntax tree. T3 and X-A, each with its own script, got 619 and 615 [Measured].
- **Cost.** The class file is the small part. The names are used as concepts (terminal, reviewed, forward, weight) across the tree (T2 §5.5). **X-A** left the eleven state classes and their moves as they were. In the same file it added one state class and a branch in `wp_state_for`, for states that a supplied lifecycle declares. The moves themselves were decided in a new 265-line module, by a branch at one door. See [what the adaptation cost](#what-the-adaptation-cost-x-a).
- **Extraction.** X-B: the decisions are callable behind a 59-line adapter, for the incumbent lifecycle only. The facts they decide on are not. The evidence favours knowledge and tests [Run].
- **If retired.** Nothing visible, if a declared lifecycle reproduces the 29 moves and the guards' meanings. Otherwise the refusals and their reasons are lost.

#### 7. The move pipeline and its command-level guards

`tasks_transition_core.py`, `tasks_move_task*.py`, `transition_pipeline.py`, `work_package_lifecycle.py`, `emit.py`, about 6,000 lines. T2 §9.5.

- **Purpose.** Take a requested move, establish the facts its conditions need, decide, record it whole, and carry out what follows.
- **Guarantees.** E3 (attribution); R1 (facts re-read inside the lock).
- **Utility.** Every `move-task` in the journeys [Run]. The issue numbers in its comments record failures of attribution and of resuming after rework [Read].
- **Fit.** Fits after change for the shape. The 12 ordered guards and the per-state ladders are specialised.
- **Coupling.** `tasks_transition_core` alone: import 617 modules, 262,108 lines, because it sits in the command package [Measured]. The densest state names in the tree: 324 sites.
- **Cost.** High in sites. **X-A** found the door itself narrow: every validated move passes `prepare_transition`, and one branch there let a supplied lifecycle decide, on Core's own locks, store and snapshot [Run]. The command-level guards do not follow. The ownership check had to be disabled, and every check keyed on a state name (review independence, dependencies, subtasks, evidence) is silently absent for a supplied state [Run].
- **Extraction.** Not tried as a whole. X-B found that the fact-gathering, where most of the guards' meaning lives, could not be had from outside [Run]. Actor classification looks separable (T2).
- **If retired.** The rules on who owns a claim, and on resuming after rework, have to be found again.

#### 8. Review evidence and independence

[`consolidation/wp_evidence.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/consolidation/wp_evidence.py), the check in `move-task`, and `preflight.py`. T2 §9.8; T4 C6.

- **Purpose.** Stop work being recorded or landed as reviewed when nobody else reviewed it, or when there is nothing behind the review.
- **Guarantees.** "Work is not landed as reviewed without an independent review of record" (section 7, the Operator's ruling); R4 in part.
- **Utility.** Refused a self-approval, and refused acceptance after a forced one [Run]. Refused the Orchestrator's Mission on RC9 and on the baseline, because one identity is recorded for both roles [Run]. The best protected of the guarantees X-D broke: 17 tests failed, some through the real command line [Run]. It also accepted the same caller under a changed profile name [Run]. 216 approvals (4.7%) carry the implementer's own identity string (Use).
- **Fit.** Fits after change. The guarantee stays; the mechanism, comparing strings the caller asserts, is incidental by the yardstick.
- **Coupling.** `wp_evidence`: import 215 modules, 82,107 lines [Measured]. Checked in three places with three strictnesses [Read].
- **Cost.** Not sized; it depends on what a recorded identity becomes. Under X-A's supplied lifecycle the rule did not apply at all, because it is keyed on state names [Run].
- **Extraction.** Not tried.
- **If retired.** A named guarantee lapses, which needs an explicit decision. Nothing else enforces it today.

#### 9. The pre-review gate binding

[`review/gate_bindings.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/review/gate_bindings.py), 98 lines. T2 §9.6.

- **Purpose.** Run a regression check when work is submitted.
- **Guarantees.** None by name; it lets work through when it cannot run (S17a not met).
- **Utility.** Fired in a run and skipped, for want of changed files [Run]. 4,361 recorded submissions carry its result, usually "skipped" (Use).
- **Fit.** The form (a move bound to a named check) is the nearest thing in the baseline to a declared guard. The content is one constant.
- **Coupling.** Import 203 modules, 72,457 lines, for one constant and one predicate [Measured].
- **Cost.** Small; its own docstring schedules its removal.
- **Extraction.** Not tried; X-B located the gate and did not call it.
- **If retired.** Projects that declare the check lose it at submission.

#### 10. The write discipline

[`status/store.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/status/store.py), `locking.py`, `mission_write.py`, `coordination/transaction.py`; and separately [`kernel/event_log_append.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/kernel/event_log_append.py) (336 lines). T3 §10.1; X-B capability 4, layer A.

- **Purpose.** One fact is recorded once, whole, or not at all.
- **Guarantees.** R1 within one repository; E4.
- **Utility.** Eight processes raced for one work package: one won, seven were refused, one row landed [Run]. X-B's own store forked 107 times in 300 rounds; on the kernel append, none in 60 [Run].
- **Fit.** Fits.
- **Coupling.** Kernel append: import 8 modules, 2,036 lines, no third-party package. `status.store`: 161 modules, 57,902 lines, through the package's start-up code [Measured].
- **Cost.** Low for the lock and append. The read-back check is typed to the incumbent's states [Read].
- **Extraction.** X-B: the kernel append is reusable as it is, the only one of five that met the closure condition as written. Its header says it is interim and retires when the write service takes over; the status log itself does not go through it.
- **If retired.** Lost or doubled records under concurrency return. One repository on one machine is all it was built for.

#### 11. The fold: what the record says now

Events' `diary` module, called by [`status/reducer.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/status/reducer.py). T3 §10.2 and §4.

- **Purpose.** One answer to "what does the record say", whatever order the entries arrive in.
- **Guarantees.** E4; R5 (admissibility); E9.
- **Utility.** Folded all 863 of Core's logs, identically under Events 12.0.0 and the unreleased 13 [Run].
- **Fit.** Fits after change. Continuity belongs to the record's keeper. The parser knows eleven names and the summary counts nine, and one rule ranks a rejection above an approval by name.
- **Coupling.** Already in another package; Core has no second fold [Read].
- **Cost.** Small in the fold (T3). The parser and row types are closed on both sides: X-A had to patch the released package's two state lists in memory to record anything [Run]. A record so written cannot be read by an unpatched build [Run].
- **Extraction.** Done, as a package. Its inner form folded two states Core does not know [Run, a probe of three rows, two of them with unknown names].
- **If retired.** Every reader of the recorded Missions needs a replacement that handles clock skew and reconstructed rows.

#### 12. Core's typed event model and status store

`StatusEvent` in `status/models.py`, `store.py`, `reducer.py`. X-B capability 4, layer B; T3 §4.

- **Purpose.** Give the program a checked view of the record.
- **Guarantees.** E4 in part: a damaged line is detected and named.
- **Utility.** Every board and check reads through it [Read]. For the software control, its fold matched X-B's [Run].
- **Fit.** Contradicts open state names: it refused every move of the research and retirement definitions [Run]. One row with an unknown name makes the whole Mission unreadable to nearly every command [Run].
- **Coupling.** The package floor: 161 modules, 57,902 lines [Measured]. 201 files outside import `status` [Measured].
- **Cost.** X-A admitted supplied names by a trick it calls "not shippable": the board, the snapshot summary and progress then show zeros and report no error [Run]. An honest change passes 58 importing files, 63 places that build a state from text and 615 references, or makes every summary read the lifecycle [Measured, X-A].
- **Extraction.** X-B: "not reusable for a non-incumbent lifecycle without changing it". Tests and knowledge only.
- **If retired.** Its damage behaviour has to be specified for whatever replaces it. It is well tested: 19 tests failed when a damaged entry was skipped [Run, X-D]. In two places it should do better: a removed line drops later entries unreported.

#### 13. Upgrade, salvage and format repair

[`upgrade/`](https://github.com/open-kitty/spec-kitty/tree/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/upgrade) (11,711 lines), `migration/` (11,529), `compat/` (5,171). T3 §10.8 and §6.

- **Purpose.** Old projects and records keep working, and unfinished work is not stranded.
- **Guarantees.** E9; E8; the upgrade guarantee of section 7.
- **Utility.** J upgraded two real RC9 projects made earlier in this research [Run]. The finished one kept a byte-identical log, and every reader gave the same answers. The unfinished one was stopped and named, left alone when told to wait, and then salvaged, recorded and carried to a landing. T3 salvaged another copy [Run]. Not run: lanes, custom types, or several Missions at once. The five repositories' logs hold 2,391 migrated moves (Use). How many projects still need the old formats: none found.
- **Fit.** Independent of the executor, except where it names states (`_SETTLED_LANES`).
- **Coupling.** `upgrade.runner`: import 245 modules, 79,922 lines [Measured].
- **Cost.** Retention is the cost: 28 migrations and three packages. Adaptation not sized.
- **Extraction.** Not tried. The readers of old formats could stand alone as a one-time converter (T3). Of X-D's nine groups of tests, this one asserts guarantees most often (6 of 10).
- **If retired.** Projects from 3.2.7 on cannot move, and history older than the current format becomes unreadable.

#### 14. The Op: work under no definition

[`invocation/`](https://github.com/open-kitty/spec-kitty/tree/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/invocation), 2,722 lines, `dispatch`, `profile-invocation`. T1 §7.5; T3 §10.9.

- **Purpose.** Leave an attributable record, with one ending, of work that needs no definition.
- **Guarantees.** S0 (Decided); E3, as stated by the caller and marked unverified.
- **Utility.** 749 requested Ops in six repositories; 126 in December against 12 Missions created (Use).
- **Fit.** Fits S0. It does not fit its own help text: `dispatch` consults no governance [Run]. No Op is linked to a Mission (0 of 749), and none gets a place to work (T4).
- **Coupling.** `writer`: import 41 modules, 9,138 lines; source 13 modules, 3,380 lines. `executor`: import 76 modules, 23,992 lines [Measured].
- **Cost.** One consultation call. A list of delivery phase names decides the evidence rules.
- **Extraction.** Not tried; the most separable record in Core by measurement.
- **If retired.** Research and documentation undertakings, which run as Ops, lose their only record.

#### 15. Delivery to agent harnesses

`skills/`, `session_presence/`, `shims/`, about 8,000 lines. T1 §7.6.

- **Purpose.** Put commands and guidance where each agent tool natively looks.
- **Guarantees.** R12, last clause ([ADR-0007 responsibility 5](../../adr/0007-core-executes-work-and-consumes-established-governance.md#1-cores-responsibility-d-1)).
- **Utility.** Installed for 16 harness keys [Run]. No harness was started to see them load.
- **Fit.** The mechanism fits. The content is software delivery's.
- **Coupling.** `command_installer`: import 205 modules, 69,000 lines. `session_presence.manager`: 69 modules, 11,377 lines [Measured].
- **Cost.** Two registries of names and one orientation text [Read].
- **Extraction.** Not tried. The per-harness table (paths, formats, argument syntax) in [`core/config.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/core/config.py) is knowledge already held as data.
- **If retired.** That table, and the rules for not overwriting a user's files, have to be learned again.

#### 16. The machine interface and the external authoring interface

[`orchestrator_api/`](https://github.com/open-kitty/spec-kitty/tree/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/orchestrator_api) (6,230 lines); `design/` and `decisions/` (4,683). T1 §7.7; [orchestration](./orchestration.md#coupling-to-cores-interface-across-revisions).

- **Purpose.** Let a program drive or read an undertaking without an agent command line.
- **Guarantees.** S22 (an unanswered question is recorded). The verb set is not a guarantee on the yardstick's evidence.
- **Utility.** The Orchestrator uses eight of its verbs and drove a one-package Mission to `done` on RC9 and on the baseline [Run]. All ten tests X-D sampled here assert an outcome, and four would transfer [Read]. T1 names a consumer of the authoring interface outside its lane and did not trace it. 1,591 decision points are recorded (Use).
- **Fit.** After change (this page) [Inferred]: a versioned contract is needed; its meaning is incumbent states and three delivery phases. Its start of implementation meets no governance check, where the command does [Read].
- **Coupling.** `orchestrator_api.commands`: import 324 modules, 126,408 lines [Measured].
- **Cost.** Not sized; it follows assets 6 and 7.
- **Extraction.** Not tried.
- **If retired.** The Orchestrator stops, and programmatic decisions lose their record.

#### 17. Landing accepted work

[`consolidation/`](https://github.com/open-kitty/spec-kitty/tree/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/consolidation), 39,995 lines. T4 C1 and §2.

- **Purpose.** Land accepted work so that what lands is what was approved, nothing else is reversed, and a failure leaves things as they were.
- **Guarantees.** R4; I-02, I-03 and I-08; part of R1.
- **Utility.** Refused changed content before touching anything, rolled back a conflict, and landed after repair; J landed a delivery Mission and a lanes Mission on the baseline [Run]. 393 Missions are recorded as accepted and merged. About 400 forced moves record landings made outside it, in at least 49 Missions by a narrower count (Use; T4).
- **Fit.** Fits after change. The questions belong to incorporation. It is bound to git, to lanes, to state names and to where the record is stored.
- **Coupling.** `executor`: import 294 modules, 119,003 lines; source 241 modules, 108,620 lines [Measured].
- **Cost.** High: about 250 literal sites, and inputs derived from the incumbent's event shapes (T4).
- **Extraction.** Not tried, and T4 judges the whole not plausible. The method is asset 26.
- **If retired.** Silent loss of approved work, and landing of cancelled or late work, return. A forge's branch protection covers part of it. **Not met today either way:** a landing made outside the tool cannot be recorded truthfully (S24) [Run].

#### 18. Approval bound to content, and the range a reviewer must read

[`approved_bound.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/consolidation/approved_bound.py) (996 lines), `write_branch_bound.py` (483), [`review/wp_range.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/review/wp_range.py). T4 C2.

- **Purpose.** Say which content an approval covered, show it to the reviewer, and notice when it changed.
- **Guarantees.** R4, directly.
- **Utility.** Content changed under a standing approval was refused at landing, with the commit and file named. The second review of a conflict was aimed at the resolution itself [Run].
- **Fit.** Fits. It needs an identity for content and a reachability question.
- **Coupling.** Import 213 modules, 81,298 lines; source 142 modules, 57,681 lines [Measured].
- **Cost.** Medium (T4): widen "commit" to "content identity", let an approver state a range, and let an approval be renewed without moving the work (S13).
- **Extraction.** Not tried. T4 expects a small core; the source measure shows it is not small as written.
- **If retired.** R4 lapses.

#### 19. Git safety primitives

[`git/destructive_guard.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/git/destructive_guard.py) (1,423 lines) and [`git/ref_advance.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/git/ref_advance.py) (1,239). T4 C3.

- **Purpose.** Never destroy the only copy of work; never move a branch that somebody else moved.
- **Guarantees.** E2; I-08; one of the five takeover rules (R6) in part.
- **Utility.** Rollback and cleanup worked in the conflict journey [Run]. X-B's adapter called the guarded removal: a place with uncommitted work was kept [Run].
- **Fit.** Fits as it is: no type, state or step names.
- **Coupling.** Source 16 modules, 5,653 lines, and 14 modules, 4,115 lines. Import 63 modules, 21,181 lines, and 61 modules, 19,643 lines [Measured].
- **Cost.** Low.
- **Extraction.** Not tried on its own. Feasible as a copy by the source measure.
- **If retired.** Loss of uncommitted or unmerged work returns.

#### 20. Places to work

[`lanes/`](https://github.com/open-kitty/spec-kitty/tree/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/lanes), 17,101 lines; [`worktree_allocator.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/lanes/worktree_allocator.py), 2,205. T4 C4; X-B capability 3.

- **Purpose.** Give a piece of work a place that does not collide with others, and keep custody of what is left there.
- **Guarantees.** E1; E2, for committed work in one clone.
- **Utility.** 945 of 1,062 Missions carry a lane plan (Use). Allocation, refusal of a destroyed lane, and recovery all ran [Run].
- **Fit.** Fits after change. The rule fits (overlapping scopes serialise). The realisation assumes a branch per lane and a merge as delivery. An Op gets no place.
- **Coupling.** Import 330 modules, 122,387 lines [Measured].
- **Cost.** Medium (T4): a place requested per piece of work, and separated from landing.
- **Extraction.** X-B: works behind a 76-line adapter, for retirement as well as software units. It takes a third of the package and leaves hooks and branches behind. Import if Core may be a dependency; otherwise knowledge and tests [Run].
- **If retired.** Parallel work needs hand-made worktrees, and a lost lane goes unnoticed. Agent tools increasingly make isolated worktrees themselves (T4's counter-argument; unsourced).

#### 21. Routing the operational record

[`coordination/`](https://github.com/open-kitty/spec-kitty/tree/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/coordination), 15,802 lines. T4 C5 and §1.4.

- **Purpose.** Keep the record in one place while work happens in others.
- **Guarantees.** E4; R12 in part (works with no service).
- **Utility.** Its one commit entry serves every Mission's record [Read]. In one clean three-package run, about 54 of 62 commits were bookkeeping by the tool or the fixture [Run].
- **Fit.** Contradicts in part: where the record lives is entangled with where the work lives.
- **Coupling.** `transaction`: import 184 modules, 67,256 lines. 118 files outside import the package [Measured].
- **Cost.** High either way (T4).
- **Extraction.** The append-and-commit transaction: possible, not tried.
- **If retired.** The record needs another home with the same no-loss guarantee, and 1,062 Missions need a path to it (E9).

#### 22. Service ports, clients and pins

`events/event_bridge.py`, `write_service_protocol.py` (786 lines), [`services/`](https://github.com/open-kitty/spec-kitty/tree/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/services) (2,067), pins. T3 §10.6; T4 C8.

- **Purpose.** Let another writer take over the record; fetch and run verified service builds.
- **Guarantees.** None that a user has today.
- **Utility.** None found for a consumer: nothing binds the port, no write service is pinned, and the pinned ones are never launched by the CLI [Read].
- **Fit.** The port fits. A service that decided legality would contradict [ADR-0008](../../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md) (Proposed). The launcher is product composition, not execution.
- **Coupling.** `services` is imported by one command outside itself [Measured].
- **Cost.** Small to keep.
- **Extraction.** Not tried.
- **If retired.** Attestation and pin verification have to be rebuilt for a composed product.

### Algorithms and methods

#### 23. The dependency graph and readiness

[`core/dependency_graph.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/core/dependency_graph.py), 456 lines. T2 §9.7; X-B capability 2.

- **Purpose.** Keep work from starting before what it depends on is accepted.
- **Guarantees.** R8, for ordering inside one Mission.
- **Utility.** 816 of 1,026 Missions with work packages declare a dependency (Use). Direct starts were refused; the route through `blocked` was not (Core issue 8382) [Run].
- **Fit.** Fits after change. Cycles, ordering and dependants work on any ids. Readiness is a rule over fixed state names.
- **Coupling.** 23 importing files. Import 162 modules, 58,358 lines, for about 150 lines of neutral algorithm [Measured].
- **Cost.** One predicate for the rule. The guard hangs on two edges instead of on the fact it protects, which is why 8382 exists (T2).
- **Extraction.** X-B: reusable behind a 48-line adapter. Copy the three graph functions; keep the readiness rule as knowledge [Run].
- **If retired.** Ordering lapses, and lane computation loses its input.

#### 24. Grouping work by overlapping scope

`compute_lanes` in [`lanes/compute.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/lanes/compute.py), 1,337 lines. T4 §1.2 and C4.

- **Purpose.** Decide which pieces of work must share a place, and so be done in turn.
- **Guarantees.** E1.
- **Utility.** Ran in the lane journeys [Run]. Saving Grace ran one package at a time because scopes overlapped (yardstick E1).
- **Fit.** The rule fits. One of its three inputs, a keyword guess at a package's topic, does not (section 5).
- **Coupling.** Import 164 modules, 60,059 lines [Measured].
- **Cost.** Low for the rule.
- **Extraction.** Not tried; "easily restated" (T4).
- **If retired.** Overlaps are found by git at landing, late.

#### 25. Combining two records, and catching a dangerous fork

[`status/event_log_merge.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/status/event_log_merge.py), 216 lines. T3 §10.3.

- **Purpose.** Combine two people's records without losing a decision.
- **Guarantees.** E4; R6 in part.
- **Utility.** A cancellation against a start left a conflict for a person [Run]. Issue 5967 records a cancelled package that landed. No count of firings was found.
- **Fit.** The union fits and is neutral. The fork check ranks moves by the order of Events' state list, and missed the same fork in other words [Run].
- **Coupling.** Import 161 modules, 57,902 lines, through its package [Measured].
- **Cost.** None for the union. For the check, a definition must say which moves stop or undo work.
- **Extraction.** Plausible, not tried.
- **If retired.** Rejected or cancelled work can land unnoticed. The check covers only git's merge driver today.

#### 26. The method of a safe landing

Claim, verify, restore, attest: the protocol inside asset 17. T4 §2.2.

- **Purpose.** Prove what is about to land, prove what landed, and undo without harming others.
- **Guarantees.** R4, I-08; S20 in the attestations, which name a person, a reason and a scope.
- **Utility.** Refusal before change, verification before teardown and rollback all ran [Run].
- **Fit.** Fits. T4 finds eleven of its twelve points valid for any landing in git. It calls three of the twelve particular to git or Python, and two of those three are among the eleven.
- **Coupling.** As knowledge, none.
- **Cost.** To write it down: section 3 begins to.
- **Extraction.** As a method and a case list, plausible (T4). Not tried.
- **If retired.** The questions a landing must answer are learned again by incident.

### A protection the yardstick does not name

#### 41. Confidentiality of the record and of the project

[`events/sanitizer.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/events/sanitizer.py) (175 lines), called before a row is written, and an [architectural gate](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/tests/architectural/test_egress_consent_boundary.py) on files that may send data. X-D.

- **Purpose.** Keep personal data out of a record that git spreads, and keep project data on the machine unless somebody agreed.
- **Guarantees.** **None in the yardstick: a gap for the Architect**, not a new requirement ([section 7](#what-could-be-lost-without-anybody-deciding-to)).
- **Utility.** The gate's text records 1,322 events of five projects sent without consent (issue 3030). A sampled test asserts that machine name and home path never reach the log [Read].
- **Fit.** Not judged; the intended model says nothing on it that this research found.
- **Coupling.** One function called from the store. The gate reads source files.
- **Cost.** Low for the function. The gate fits only this code; its purpose is what carries.
- **Extraction.** Not tried; the function is pure by its own text.
- **If retired.** Names, addresses and machine details enter committed history, which cannot be recalled. Its limit: a planted raw network connection passed both of Core's network gates, which look for known senders [Run, X-D].

### Contracts

#### 27. The refusal vocabulary

Named, coded refusals: the definition reader's, the governance seam's five results, and about 190 codes in six packages (T4, approximate). T1 §3.1; T3 §5.

- **Purpose.** Tell a caller what was refused, on what ground, and what to do.
- **Guarantees.** S19; R10; truthful resolution.
- **Utility.** Most refusals met in the journeys named a condition [Run]. The record does not say which guard refused: 511 forced reasons name none (Use).
- **Fit.** Fits. It is uneven: one illegal move gets two different reasons by two commands, and an unknown state ends in a traceback on two interfaces [Run].
- **Coupling.** Spread through every package.
- **Cost.** Not sized.
- **Extraction.** Not tried; a list could be generated from source.
- **If retired.** Users meet failures without remedies.

The other contracts are held elsewhere on this page: the definition format as read (1), the
governance result (3), the machine interface (16) and the row format of the record (35).

### Domain knowledge

#### 28. What must be true before a planning step counts as finished

`STEP_GUARDS`, `GUARD_COVERS` and the `tasks` guards in [`runtime_bridge_cores.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/runtime/next/runtime_bridge_cores.py). T2 §9.3.

- **Purpose.** Hold a step open until its result is good enough to build on.
- **Guarantees.** None promised by name; S7 and S23 for software delivery.
- **Utility.** Held steps open in runs [Run]. Real rules: every requirement is covered; every dependency exists; an analysis is current [Read].
- **Fit.** Fits after change. The meanings are legitimate specialised behaviour. Attaching them to 19 step names is not. T1, T2, J and X-A each met it with a different step name; a type with a step called `publish` could never finish, even with the demanded file present [Run].
- **Coupling.** Pure functions over a snapshot. Import 167 modules, 60,221 lines [Measured].
- **Cost.** An id to call each by, and a place to declare it. **X-A** did not touch these. It showed the neighbouring case: a condition on a *move*, declared in a definition and decided by a script the definition supplies, ran with no name for it in Core [Run]. Built-in names did not map one to one: the code's condition depends on the move as well as on the name.
- **Extraction.** Plausible, not tried.
- **If retired.** Software delivery loses requirement coverage and analysis currency at planning.

#### 29. The software-delivery lifecycle as a statement

The 29 moves, the guards' meanings and the endings held in asset 6, taken as knowledge and not as code. T2 §9.4.

- **Purpose.** Say how a reviewed piece of software work may move.
- **Guarantees.** S9, S10, S12, for one kind of undertaking.
- **Utility.** The best-exercised lifecycle on record (Use). A derived table exists in the code for tests; T2 confirmed 29 edges [Run].
- **Fit.** Fits as one definition among several. It contradicts as the only one.
- **Coupling.** None as a statement.
- **Cost.** The definition file is not yet a full statement. X-A compared it with the code [Run]: the same 27 moves (the code adds two that create a package), but 15 guarded in the code against 10 in the file. Five are missing: `for_review → in_review`, `in_progress → planned`, and `in_review` to `blocked`, `canceled` and `planned`. X-B had met three such gaps by running.
- **Extraction.** Open Packs already ships a [`work-package.lifecycle.yaml`](https://github.com/open-kitty/open-packs/blob/d62f6a765c7a60f15ab2d0adab1b1b80b43ce98f/packs/foundation/lifecycles/work-package.lifecycle.yaml). Nothing in Core reads it. Core's tests can check it. Run from the file, 50 did not pass, and X-A classed 46 of those as guarantees. In 23, the file omits a refusal that the code makes. In the other 23, a legitimate verdict is refused, or refused for another reason, because the file names a different condition; the way X-A bound the guard names is partly responsible for those. With that caution, the tests are a conformance check for the definition, whoever runs it.
- **If retired.** There is nothing to compare a replacement with.

Section 3 lists the rules that exist only in code.

### User journeys

#### 30. Journeys as runnable statements

**X-D's best asset found.** Core's 72 plain-language scenarios in 21 files under [`tests/scenarios`](https://github.com/open-kitty/spec-kitty/tree/e7ad884e81fc68688d7131fc9a81c4669f154c2f/tests/scenarios); `tests/_support/default_mission_journey.py`; this research's [journey scripts](./probes/journeys/README.txt) and [three definitions](./probes/definitions/README.txt). T4 §5.

- **Purpose.** Say what a user can do, in a form that can be run against any build.
- **Guarantees.** Whatever each journey exercises; R13, for the two definitions that are not software delivery.
- **Utility.** The scripts gave the RC9 and baseline comparisons on which this record rests [Run]. The scenarios run nightly (4 are marked work in progress) [Read]; they were not run here.
- **Fit.** Fits: they enter through the command line. In the scenarios only the driver knows the technology, which is Wayfinder's separation of intent from binding ([assurance](../../architecture/assurance.md)), already built.
- **Coupling.** To the command names. Every script that creates a Mission needed one added step on the baseline (T3, T4).
- **Cost.** Low while the commands stay; one adapter per new surface.
- **Extraction.** Already outside the code.
- **If retired.** The only means of comparing two implementations on behaviour.

### Test fixtures and behavioural tests

**31. The verification estate** as a whole has its own [section 4](#4-verification-assets). X-D's
sample raised three parts of it to assets of their own.

#### 38. The landing-invariant suite

[`tests/terminus`](https://github.com/open-kitty/spec-kitty/tree/e7ad884e81fc68688d7131fc9a81c4669f154c2f/tests/terminus), 267 tests. X-D; T4 §5.

- **Purpose.** Check from outside that a landing keeps its promises.
- **Guarantees.** R1, R4, I-02, I-03, I-08.
- **Utility.** 173 of the 267 (65%) reach the command line with nothing patched, against 94 of 3,257 (3%) in `tests/consolidation` [Measured, X-D].
- **Fit.** Fits: it asserts outcomes on real git repositories.
- **Coupling.** To command names, and to builders that make Core's Missions. Its fault injector kills the process at a named git move, through a hook Core does not know about.
- **Cost.** Replace the builders' imports.
- **Extraction.** Not tried. X-D's draw missed the suite, so its quality rests on the scan and on reading its support files.
- **If retired.** The outside view of landing goes, and mostly tests of internals remain.

#### 39. Fixtures that know git and users, not Core

[`default_mission_journey.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/tests/_support/default_mission_journey.py), [`two_clone.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/tests/_support/two_clone.py), [`git_env.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/tests/_support/git_env.py), [`legacy_mission.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/tests/_support/legacy_mission.py), 13 recorded status logs, and the small definition under [`tests/fixtures/mission_definitions`](https://github.com/open-kitty/spec-kitty/tree/e7ad884e81fc68688d7131fc9a81c4669f154c2f/tests/fixtures/mission_definitions). X-D.

- **Purpose.** Set up two people and a remote, an old or damaged record, or a whole Mission, without the product's help.
- **Guarantees.** What a test built on them needs: E2, E4, E9, R1.
- **Utility.** Used by existing tests; the check on out-of-date review evidence rests on the two clones [Read].
- **Fit.** Fits.
- **Coupling.** None of the four modules imports the product [Read, checked here]. The journey uses one other test helper.
- **Cost.** At most the command name (X-D).
- **Extraction.** Can be copied; not tried.
- **If retired.** Any successor rebuilds them before it can test anything about two people.

#### 40. The transition table

[`fsm_parity_baseline.jsonl`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/tests/status/fsm_parity_baseline.jsonl), 2,057 rows: from, to, circumstance, allowed, reason. X-D.

- **Purpose.** State, case by case, what the incumbent allows and what it says when it refuses.
- **Guarantees.** None as a whole: nine states are not a guarantee. S19 for the reasons.
- **Utility.** In X-A's measurement run, where the pack's file supplied the rules, 151 of its rows diverged [Run].
- **Fit.** Fits as the oracle for *one* definition (asset 29).
- **Coupling.** To the incumbent's names. No code.
- **Cost.** None to keep.
- **Extraction.** Already data.
- **If retired.** Asset 29 loses its most exact statement.

### Documentation and operational experience

#### 32. Shipped skills and guides

36 skills in [`assets/skills`](https://github.com/open-kitty/spec-kitty/tree/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/assets/skills); the user documentation. T1 §6; [orchestration §1.5](./orchestration.md#15-agent-mediated-coordination-using-native-capabilities).

- **Purpose.** Tell an agent or a person how to run the work.
- **Guarantees.** R12, last clause.
- **Utility.** Installed in 16 harnesses [Run]. Whether an agent reads or follows them: none found in the traces. The review-loop skill keeps two guarantees that the Orchestrator's code breaks [Read].
- **Fit.** After change (this page) [Inferred]. 20 of 36 mention `implement`. The orientation text gives one method's sequence to every project. Two skills are stale [Run].
- **Coupling.** To command names.
- **Cost.** Text. Not sized; the user documentation was not read by any tracer.
- **Extraction.** They are plain files. Guidance is Open Packs' role in the intended allocation ([commission addendum](./commission.md#the-addendum)).
- **If retired.** The largest written body of operating experience in Core (`spec-kitty-implement-review`, 1,052 lines; `spec-kitty-mission-review`, 916).

#### 33. Records of incidents and removals

[`removed_tests.json`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/tests/architectural/data/removed_tests.json), [Saving Grace's Mission folder](https://github.com/open-kitty/spec-kitty/tree/e7ad884e81fc68688d7131fc9a81c4669f154c2f/kitty-specs/core-consumes-only-01MA3P9W), and issue numbers in comments. T4 §2.2 and §5.

- **Purpose.** Say what failed, what was removed, and why.
- **Guarantees.** E4 in spirit; none by name.
- **Utility.** T4 used the ledger as an index. Its size is 1,973 records over 1,463 files, not the 1,939 the pull request states. The pull request says each names "the guarantee, its consumers and the consequence of removal"; those words occur together in 51 [Measured, re-counted here]. X-D read 20: 12 had held a guarantee, and the record states it in usable words for three. It is "a good *index*" into the earlier revision, not a specification.
- **Fit.** Not applicable: history.
- **Coupling.** The ledger names files that no longer exist.
- **Cost.** Nothing to keep.
- **Extraction.** Not needed.
- **If retired.** The reasons behind deletions survive only in git.

#### 34. Coordination and remediation practice in Open Packs

Procedures, tactics and profiles at `d62f6a7`. [Remediation practices](./remediation-practices.md#12-the-artefacts-that-matter-for-the-nine-practice-areas); [orchestration §1.5](./orchestration.md#15-agent-mediated-coordination-using-native-capabilities).

- **Purpose.** Carry how to coordinate, land, review and assess work.
- **Guarantees.** None enforced; E7 is met this way today.
- **Utility.** Used during this research, with gaps recorded ([practice log](./remediation-practices.md#31-the-practice-log)).
- **Fit.** Fits: authored guidance outside the executor.
- **Coupling.** None to Core's code.
- **Cost.** Its owners', not this research's.
- **Extraction.** Already independent.
- **If retired.** Coordination between undertakings has no written form.

### Data

#### 35. The recorded history

1,062 Missions, 78,652 log lines and 4,439 Op records in the repositories' own commits. [Use](./evidence/recorded-use.md); T3 §2 and §10.2.

- **Purpose.** Say what was done, by whom, and how it ended.
- **Guarantees.** E9; E4.
- **Utility.** It produced the yardstick's counts, and it is a regression input: 863 logs folded identically under two versions of Events [Run].
- **Fit.** The content is data the domain wants kept. The form binds: no row names the definition or lifecycle it was written under (T3).
- **Coupling.** Readable through assets 11 to 13. 23% of the moves in Core's logs would be refused by Events' own published transition contract, though all fold [Run].
- **Cost.** A reader for as long as the history matters.
- **Extraction.** The mining scripts read it without Core ([probes](./probes/mining/)).
- **If retired.** Undertakings lose their history, and any change of store loses its test data. As evidence it is narrow: 97.3% software delivery, one ecosystem, and most Missions ended within hours.

### Outside Core's source: the Orchestrator

At [`55df93b`](https://github.com/open-kitty/spec-kitty-orchestrator/tree/55df93b12bb8afea93ad1729681b8646685915eb). [Orchestration §2](./orchestration.md#2-the-orchestrator-as-it-is-55df93b-013).

#### 36. Its end-to-end suite and fixtures

- **Purpose.** Check the machine interface by driving a real installation from outside.
- **Guarantees.** Those of asset 16 that it exercises: claim, review, rework and block.
- **Utility.** 9 of 10 passed against RC9, and the same 9, unedited, against the baseline; the tenth expects an old contract version [Run]. It qualified the baseline's work-package interface in about twelve minutes. It never tests acceptance, where the refusal lies, and its test of restart passes only because its stand-in host supplies a field that Core leaves empty.
- **Fit.** After change (this page) [Inferred]: right entry point, incumbent states in the fixtures.
- **Coupling.** Subprocess only; no import of Core [Read].
- **Cost.** Regenerate the fixtures from the current contract.
- **Extraction.** Already separate.
- **If retired.** The cheapest check of the interface from outside goes.

#### 37. Its loop, launch table and process supervision

- **Purpose.** Run agents unattended over the work packages of one Mission.
- **Guarantees.** None it keeps. It passes flags that Core's own guidance forbids. It records one identity for both roles, and that alone is why acceptance refuses its Missions; its direct move from review to `done` counts as an approval ([correction](./orchestration.md#correction-of-21-december-2026)) [Read] [Run]. Its recovery after a restart does not work, because Core returns no last actor [Run].
- **Utility.** Drove a one-package Mission to `done` with fake agents [Run]. "It is not a 4.x commitment yet" (the Operator, as relayed).
- **Fit.** The loop contradicts: it is the incumbent method in code. The launch table and supervision are generic.
- **Coupling.** Eight verbs, but deep in meaning: states, edges, the review shape.
- **Cost.** Separate identities would lift the refusal, but a different label does not make a review real. Every repair ties it closer to the incumbent states.
- **Extraction.** Not tried. About a third is generic machinery, by the delegate's split.
- **If retired.** Unattended runs outside an agent session, and the only external driver of the interface.

## 2. Candidate dispositions

**None of these is settled.** The candidate is the tracer's (or, for 34, 36 and 37, the
candidate in the record linked from the card). The lead's recommendation, made after two advocates argued, is in
[recommended dispositions](#recommended-dispositions). X-A's results are in the last column and in
[what the adaptation cost](#what-the-adaptation-cost-x-a).

The last column is this page's reading [Inferred]. The tracers were not asked it, so it rests
on their cards, their counter-arguments, X-A and X-B. Rows 4 to 7 were read again after X-A.

- **Same**: the same thing would be done with the asset under either option.
- **Same content, other form**: either option carries it, in place under A, and copied, imported
  or rewritten from its rules under B.
- **Depends**: the asset has a future under one option and little or none under the other, or
  the work differs in kind.
- **Another question**: something other than the choice of option decides it first.

| # | Asset | Candidate (the tracer's) | Strongest argument against | Under A and B |
|---|---|---|---|---|
| 1 | Definition intake | Adapt | The hard part (transitions, lifecycle) is absent, so a successor would write its own reader and take only the refusals and their tests | **Same content, other form.** A: adapt. B: extract about 1,400 lines, then adapt |
| 2 | Recorded definition | Retain the record; adapt the reading | Git already shows an edit; a digest check would also refuse a legitimate correction | **Same content, other form** |
| 3 | Governance seam | Retain | It covers three operations, and its answer is an index of what applies, not the text; its value to a performer is unproven | **Same content, other form** (539 lines by source) |
| 4 | Planner, engine, cursor | Adapt, or extract (T2). Adapt the cursor (T3) | If step position moves to the units (U-1), only the locking pattern is the asset. Once work packages are finalised, the board overrides the cursor; before that it drives the planning steps | **Depends.** A: keep the two files and extend them; X-A left them alone, so the extension is not sized. B: the locking rules, as knowledge; X-B wrote its own loop |
| 5 | `next` bridge | **Traces differ.** Adapt (T1). Replace the decision logic, keep it as the specification of software delivery (T2) | T1: the generic part is small beside what surrounds it. T2: the edge cases are real, a replacement will meet most of them again, and X-A may show the names are shallow | **Depends**, and still the most of all. X-A shows A can also go *round* it, at the price of two loops in one program. B does not take it. The rule that joins steps to units is missing from the contract under either |
| 6 | State machine | Adapt the decision to take a lifecycle as input; keep the 29 moves and meanings as an oracle | Toward keeping: the record is written in its vocabulary, and it has a history of being corrected. Toward replacing: an interpreter is a smaller, different thing than eleven classes | **The decision: nearer to the same than first thought.** For a supplied lifecycle, new code decided in X-A as in X-B; the eleven classes served as an oracle in both. Adapting the classes themselves was not tried. **What depends** is everything that reads the names: A inherits it, B does not |
| 7 | Move pipeline | Adapt; extract actor classification | Identity by asserted string is incidental, so the classification may be work on the wrong representation | **Depends**, with A's case stronger than before. A: the one door for moves, with its locks and store, took a foreign lifecycle [Run]; the guards round it did not follow. B: the rules, not the code |
| 8 | Review evidence, independence | Retain the guarantee, replace the mechanism (T2). Adapt, with a new input (T4) | Until identity can be verified, the string check is the only enforcement, and it stopped two real cases | **Same content, other form.** The guarantee binds both |
| 9 | Pre-review gate binding | Retain as interim, then replace by a declared binding | RC9 bound it from pack data; restoring that is cheap | **Same**: neither end state keeps the constant |
| 10 | Write discipline | Retain, or extract the primitives | It rewrites the whole file for each append, on one machine, and a planned write service would replace it | **Same content, other form.** A: retain. B: import or copy the kernel part |
| 11 | The fold (Events) | Adapt | It is entangled with claims, seeds and one named state; a simple fold with continuity is short | **Same**. X-A had to patch released Events to record an open state name. X-B did not try one through Events: it kept its own ledger, and a side probe there was refused for an unregistered event *type* |
| 12 | Core's typed store | None from a tracer. X-B: tests and knowledge only | For software delivery it works, and reads every log there is | **Depends.** A: every summary must learn the lifecycle, or it shows zeros (X-A). B: not taken, except to read history |
| 13a | Upgrade runner, ledger, in-flight stop | Retain | 28,000 lines with 13b; the number of projects it serves is unknown | **Depends.** A: retain. B: needs a way out of the old arrangement, once |
| 13b | Readers of old formats | Retain for the supported window, then extract | As 13a | **Same content, other form** (E9 binds both) |
| 14 | Op record | Retain | With routing and governance gone it is an append-only note with an id, cheap to rebuild | **Same** |
| 15 | Harness delivery | Retain or extract the mechanism; adapt the content | Harness conventions change often, so the knowledge is short-lived; Charter or Open Packs may be the better home | **Same content, other form** |
| 16 | Machine interfaces | Adapt, "low confidence" (T1, on the authoring part) | None given in the trace. From the orchestration record: one known client uses eight verbs, and it is no 4.x commitment | **Depends.** A inherits the lane-named interface. B need not |
| 17 | Landing | Adapt claim, verification and rollback; retire what exists only for a record kept in branches | The parts were debugged together; separating them discards the evidence that they work | **Depends.** A: adapt in place. B: the method (26) and cases, or Core kept for landing. The record's home comes first |
| 18 | Approval bound to content | Extract or adapt | The difficulty lives in the exemptions, and they are layout-specific | **Same content, other form** |
| 19 | Git safety | Extract or retain | Git only; a successor that never deletes checkouts might not need it | **Same content, other form**, with the least change of all |
| 20 | Places to work | Adapt; retire the topic guess and the size rule | Agent tools increasingly make isolated worktrees; Core may only need to accept a place and guard it | **Depends.** A: adapt. B: import a third of Core, or take knowledge and tests |
| 21 | Record routing | Replace if the record moves; otherwise retain | It is the working offline store, and a replacement's failures are unknown | **Another question**: where the record lives |
| 22 | Port; protocol; launcher and pins | Port: retain. Protocol: retire or hold. Launcher: extract to the product, or retire | The protocol holds a thorough refusal vocabulary, and component decisions plan its use. Attestation was hard to get right | **Same** for launcher and pins. **Another question** for port and protocol: who writes the record |
| 23 | Dependency graph | Retain the graph; adapt what satisfies a dependency | Dependencies across undertakings do not fit this model, and adapting may entrench it | **Same content, other form**: about 150 lines and one rule |
| 24 | Scope grouping | With 20: adapt | As 20 | **Same content, other form** |
| 25 | Union; fork check | Union: retain. Check: adapt | The code calls the check a "Backstop, retire-able"; it covers one route and depends on local git settings | **Same content, other form** |
| 26 | Safe-landing method | Part of 17: "Method extractable" | As 17 | **Same** as knowledge |
| 27 | Refusal vocabulary | No card. No candidate | — | Not judged |
| 28 | Step-guard meanings | Extract as named capabilities | Charter's contract has no place for a step-level guard, so extraction has nowhere to land | **Same content, other form**, and held up by the same gap. X-A changes neither |
| 29 | Software lifecycle as statement | Retain as the oracle for a control definition (part of T2 §9.4) | As 6 | **Same**. Completing the definition file, five guards short, is useful to both |
| 30 | Journeys and scenarios | Retain (T4 C7, for the scenarios) | They follow command names, which a successor may change | **Same** |
| 31 | Verification estate | Retain scenarios, git fixtures and the case list; judge the rest in X-D | "For a reconstruction most of it is a specification to re-derive, not a suite to run" | **Same** for the portable part (38 to 40, and 11 of 90 sampled). **Depends** for the rest: A runs it, B can recover the assertions of 37 of 90 and rewrite the tests |
| 32 | Skills and guides | Adapt the content (T1 §7.6) | Open Packs may be the better home | **Same** |
| 33 | Incident and removal records | No card. T4: "useful mainly as an index" | Most reasons are shared boilerplate | **Same** |
| 34 | Open Packs practice | Reuse, with amendments ([C1 to C17](./remediation-practices.md#41-candidates)) | One undertaking's use is not efficacy | **Same** |
| 35 | Recorded history | No card. T3 treats readability as binding | Keeping it readable keeps some old reader alive | **Same**: E9 binds both |
| 38 | Landing-invariant suite | No card. X-D ranks it above `tests/consolidation` for a successor. T4 C7 retains "the case list" | Its builders make Core's Missions, and it was not sampled | **Same content, other form** |
| 39 | Portable fixtures | Retain (T4 C7); "reusable as they are" (X-D) | Small, and quick to rewrite | **Same** |
| 40 | Transition table | No card. X-D: a ready table for a software-delivery definition | It fixes nine states that are not a guarantee | **Same**, as 29 |
| 41 | Confidentiality | No card, no candidate | The incident is older than the baseline; whether its senders remain was not checked | **Not judged**: whether it is a requirement comes first |
| 36 | Orchestrator's end-to-end suite | Extract into an interface check | Its fixtures pin the old contract and the incumbent states | **Same**, while there is a machine interface to check |
| 37 | Orchestrator's loop; launch table; supervision | Loop: retire, or replace by guidance. Launch table: extract, or retire in favour of the harness's own. Supervision: extract or keep as reference | Guidance is not repeatable, and unattended runs are what it offered | **Same** |

`move-task`'s second opinion from Events, the topic guess, the size rule and the `workflow`
commands also have candidates. They are in section 5.

**The assets on which the choice turns** are therefore 4, 5, 7, 12, 13a, 16, 17, 20, the
internals-bound part of 31, and of 6 the reach of its names, not its decision. They are the executor, its state vocabulary and what was built on
that vocabulary, including landing and its tests. Assets 21 and 22 turn first on where the
record lives and who writes it. Everything else is wanted, or not wanted, under both.

### Answers these assets have already chosen

The yardstick leaves eleven questions open. An asset that is kept carries its silent answer with it,
whichever option keeps it. From T1 §8, T2 §8 and T3 §9 [Read].

| Open question | The answer built in | Asset |
|---|---|---|
| U-1, whose is the step position | Both, in two unconnected stores; the board overrules the cursor | 4, 5 |
| U-2, what satisfies a dependency | Approved, landed, or cancelled by an operator, inside one Mission | 23 |
| U-3, when a step is finished | When the performer says `success` and its files exist | 1, 5, 28 |
| U-4, does a step restrict moves | No | 7 |
| U-5, shared outcomes | Two endings for every kind of work, `done` and `canceled` | 6 |
| U-6, attaching evidence; overrides | Evidence travels on a move; an override is a flag and free text | 6, 7 |
| U-7, guards | Executor code, attached to state classes and step names; "cannot run" has three different outcomes | 6, 9, 28 |
| U-8, a decision that changes a running definition | Not possible | 2 |
| U-9, who notices forgotten work | Nobody | 14, 20 |
| U-11, work, attempt and contribution | One state for all three | 6, 12, 35 |

U-10 (what research and documentation need) has no answer in an asset, but acceptance requires a step
named `review` from every undertaking without work packages [Run].

### What the adaptation cost (X-A)

X-A changed a copy of the baseline until a supplied lifecycle decided the moves of two undertakings
that are not software delivery. The lead repeated the research journey on both builds, with the same
result. Its author reports it **inconclusive, with the second "refutes" clause met**: the loop itself
encodes the software sequence. The criteria did not exclude each other, and clauses of all three
outcomes were met. That verdict is carried here as given.

| | |
|---|---|
| Edited | 18 hunks in 11 existing files, and one new module of 265 lines: the `@@` headers in the patch, with its usual context lines and the measurement mode included. X-A's record says 20, which matches a count without context lines and without the measurement mode. The first unit finished its lifecycle 17 minutes after the start; both journeys ran at 27 minutes [Run] |
| Not needed | Any change between the research and the retirement lifecycle [Run] |
| Forced | Events' two closed state lists, patched in memory. Core's own list, by a trick that cannot ship [Run] |
| Disabled | The ownership check. Checks keyed on a state name were silently absent [Run] |
| The state machine's file | Eleven state classes unchanged; one class and a branch added, and the measurement mode [Read] |
| Removed | None of the places that decide by name: 835 before, 837 after [Measured] |
| Still wrong or refusing | Board, summary, progress, validation, acceptance, review, landing, the machine interface's summaries [Run] |
| Not touched | Progression, completion, actions, units that are not work-package files [Read] |
| Tests, as built | One failure caused by the change, an import rule. No test records a lifecycle, so 9,473 passes say only that the old path is undisturbed [Run] |
| Tests, with the incumbent's own table read from the pack's file | 50 of about 2,880 did not pass: 46 are classed as guarantees, 2 as structure, 2 are totals over the rest. Of the 46, 23 are refusals the file omits; 23 are legitimate verdicts refused under a differently defined condition, partly through the experiment's own binding [Run] |

**Two counts, two rules.** T2 counted **1,838 sites in 242 files**: every place that names a state, a
step or a type, with ambiguous words included (1,100 in 158 files without them). X-A counted **835 in
125 files and 34 modules**: every reference to a member of the state list, and unambiguous names only where
they decide something. Neither is a count of work, and nobody measured how many of them a supplied
lifecycle reaches.

**What this says about assets 4 to 7 and 28** [Inferred]. The door for a move is narrow and reusable.
What stands behind it is wide and was bypassed. "Few edits" and "wide dependence" are both true, and
each alone misleads. Under A the open costs are the loop, the readers of names and the guards that did not
follow. Under B those are not inherited, but the refusals the file omits (23 of the failing tests) still have to be stated and met, and the condition on a
review verdict (the other 23) still has to be defined once.

### Recommended dispositions

The lead's recommendation follows the two advocates' tables, which are laid side by side on
[the comparison page](./comparison.md#3-the-two-arrangements-side-by-side). It is a recommendation
and settles nothing.

| Where the two advocates | Assets | Recommended |
|---|---|---|
| Give the same disposition | 12 of 41 | That disposition: Events adapts the fold (11); retain the upgrade runner, its in-flight stop and the readers of old formats (13); retain the harness delivery mechanism and adapt its content (15); retain the write port, hold the write-service protocol (22); write the safe-landing method down (26); complete software delivery as a statement (29); retain the journeys and scenarios (30); move the method content of skills to Open Packs (32); keep the incident records as an index (33); reuse Open Packs practice (34); keep the recorded history readable (35); keep the transition table as the oracle (40) |
| Differ only in form (kept in place, shared, copied or restated) | 13 of 41 | The disposition they share; the form follows the route, which is not chosen. Definition intake (1), the governance seam (3), the write discipline (10), the Op record (14), landing (17), approval bound to content (18), git safety (19), scope grouping (24), the refusal vocabulary (27), step-guard meanings (28), the Orchestrator's end-to-end suite (36), the landing-invariant suite (38) and the portable fixtures (39) |
| Differ in substance | 16 of 41 | **No recommendation yet.** Twelve follow from where a supplied lifecycle is interpreted: the planner and cursor (4), the `next` bridge (5), the state machine and its type (6), the move pipeline (7), review evidence (8), the pre-review gate (9), the typed store (12), the machine interfaces (16), places to work (20), readiness (23), the fork check (25) and the tests through internals (31). They wait for the Architect's decision on the route. Four differ for other reasons: whether the recorded definition's digest is compared (2), record routing (21), the Orchestrator's launch table and supervision (37; both retire its loop) and confidentiality (41) |

Three dispositions deserve less trust than the rest, in the opposed reviewer's judgement: landing, record routing, and
upgrade with the readers of old formats. Two of them are shared. On record routing both advocates answer "another question",
but they differ in substance on what to do meanwhile, so it is not among the shared ones. The reviewer suspects cost already spent
in landing above all. The lead keeps landing and upgrade as recommended, and marks all three here. For landing and record
routing, a question that is the Architect's comes first: where the operational record lives.

Counts are by asset, taking each asset's most different row
([the comparison's rule](./comparison.md#3-the-two-arrangements-side-by-side)).

## 3. Knowledge that exists only in the code

Each rule below was found only in a comment, a docstring, a refusal, a test or the order of the
code [Read]. T2 names its rows (the first nineteen) as "the only statement". T4 (the next twelve)
and T3 (the last eight) report where the code says it and did not claim that no other statement
exists. Nobody searched every document. Either option loses these rules unless they are written
down first: a rewrite does not carry comments, and an adaptation deletes the code they sit in.

The kinds are this page's classification [Inferred]. **Domain**: true of the work, whatever
the software. **Record**: true of any trustworthy record. **Incorporation**: true of any
landing in git. **Own failure**: a failure mode of this implementation, which another design
would not need and should not inherit unexamined.

| Rule | Where it is stated | Kind |
|---|---|---|
| A dependency is satisfied at approval, not only at landing, or chains inside one Mission deadlock. (X-B met the same deadlock independently) | Docstring, `dependency_readiness_for_wp` | Domain, where landing is one act for the whole |
| A cancelled dependency satisfies only if an operator cancelled it with a reason. Acceptable, terminal and provenanced are three questions | Comment, `status_lanes.py` | Domain |
| Submitting work is not claiming it: only its implementer of record may withdraw it | Message, `WorkPackageClaimConflict` | Domain |
| After a rejection the reviewer holds the place in the record, and the implementer still resumes without a new event | Comment, `start_implementation_status` (5377) | Own failure (one state for work and attempt) |
| A placeholder actor owns nothing; the first real identity becomes the owner | Comment, `GENERIC_IMPLEMENTATION_ACTORS` (3938) | Record |
| A migration or a system write never stands for a reviewer or an implementer | Docstrings, `ActorClass` (6257, 6722, 8006) | Record |
| Missing evidence of an independent review is not evidence of one | Docstring, `_independent_reviewer_confirmed` | Domain |
| "Not started" and "no events at all" are different and must not be merged | Docstrings, `Lane`, `UninitializedState` (2675) | Record |
| An unknown state blocks advancement; it is not skipped | Comment, `_should_advance_wp_step` | Domain |
| Work never claimed or never seeded must block the step that finishes the work | Comment, `_wp_blocks_step` (3884) | Domain |
| An override may set a rule aside, never an invariant of the record | Docstring, `WPState.check_transition` | Domain |
| An override is judged once, by the caller; a condition must never read it | Comment, `InProgressState.guard_for` (1775) | Domain |
| Look for a clash of reviewers when a review is taken on, not when work is submitted | Docstring, `_check_no_review_conflict` | Own failure in part (two representations of one actor) |
| Plan and commit under one lock; refuse a plan made before the lock | Docstrings, `engine.next_step`, `commit_advance` (5682, 5854) | Record |
| A check that aborts at the end must have written nothing | Docstring, `_commit_advance` (5884) | Record |
| Never move an undertaking into a step whose place to work cannot be found | Docstring, `_resolve_planned_wp_workspace` | Domain |
| A condition read after an early return does nothing | Docstring, `_evaluate_tasks_packages_guard` (3396) | Own failure |
| Entries the writer accepts and the record's reader refuses surface days later | Docstring, `_wire_contract_allows_force_free` (3307) | Record |
| Settled for upgrade safety is "not a delivery verdict" | `upgrade/checkout_guard.py`; Saving Grace's pull request | Domain (R14) |
| The run's own bookkeeping must not prove the run | Module text, `reconciliation.py` | Incorporation |
| Refuse before changing; verify before destroying | Stage order and texts, `consolidation/executor.py`, `reconciliation_verifier.py` | Incorporation |
| Verify both ways: everything approved is there, and nothing unapproved is | `reconciliation_verifier.py` and tests (5571, 5001, 5046) | Incorporation |
| A squash destroys commit identity, so compare content | Comments (5013) | Incorporation (git) |
| An empty claim is not a pass; an unreadable probe is a refusal | Comments, `reconciliation*.py` | Incorporation |
| A merge can produce text neither side wrote, and a resolution is new content to review | `merge_attribute_guard.py`; `RESOLUTION_MERGE_UNREVIEWED` | Incorporation (git) |
| Undo by compare-and-swap, not by revert: a revert leaves nothing to land | `rollback.py` (5318) | Incorporation (git) |
| Record the intent before moving a branch, so that a kill can be explained | `rollback.py` and neighbours (5931, 8030) | Incorporation |
| Newer records on the target are merged by meaning, and another undertaking's files are never changed | `drivers.py`, `cross_mission_scope.py` (2709, 7930) | Incorporation (I-08) |
| Only four kinds of conflict are safe to settle automatically | `conflict_classifier.py` | Incorporation (git, Python) |
| Teardown is where work is lost: keep late commits and say so | Exit code 75 | Incorporation |
| Some doubts no evidence can clear, so a named person attests, with a reason and a scope | The three `--attest-…` options | Domain (S20) |
| The git merge must stop if one side stops or undoes work and the other goes on; two forward moves may merge | `event_log_merge.py` (5967, 5759) | Record |
| Entries are folded by whether they continue the record, not by clock order alone | Events' fold (5967, 4941: clock skew) | Record |
| Undo cuts only the rows this operation wrote | `mission_write.py` (5804, 5819) | Record |
| A derived view is regenerated, never merged | `rematerialize.py` (5160, 4955) | Record |
| Drop a reconstructed duplicate only if the resulting state does not change | `migration/seed_conflict.py` | Record |
| Effects local to a clone and effects that travel with git need separate ledgers | `upgrade/ledger.py` | Domain of upgrade |
| Remove a generated file only if it is recorded as generated and unchanged | `4.0.0_remove_pack_rendered_commands` | Domain of upgrade |
| Past formats: state once kept in front matter, claims and ticks in files, verdicts in Markdown, rows with no Mission id, old snapshot shapes | `rebuild_state.py`, `backfill_runtime_state.py`, `verdict_provenance_backfill.py`, `mission_state.py`, `_SlugResolver`, `_target_schema_version` | Record (needed only while such records are) |

X-D adds a kind of statement the table lacks, because it was reading tests: 37 of its 90 tests carry
something it met nowhere else, and nine of those would not transfer. One rule recurs in three of them and
belongs with the Record rows: **an unknown is recorded as unknown and never filled in** (2861).
The guards X-A found missing from the definition file are the same capital in another place: refusals on five
moves, seen in 23 failing tests, that only Core's code and tests state.

T3 adds a limit that applies to the whole table: most of these failures come from keeping an
append-only log in git branches and worktrees, "so they show the mechanism's cost as well as its
worth". A rule filed under Record or Incorporation is worth carrying. The incident that taught it
may not recur elsewhere.

## 4. Verification assets

A test that exists is not a guarantee that is protected. Four cases from the traces:

- A test file qualifies the baseline with "an unfamiliar type". It never calls `next`, a move, or
  acceptance. Unfamiliar types run to their last step and then cannot be accepted (T2 §3) [Run].
- The same test type has a step named `design` that happens to declare `plan.md`, so it misses the
  deadlock that a different definition meets (T1 §5.2) [Run].
- The guard on `done` prints "Merge ancestry verified" when it has compared a branch with itself
  (T4 §2.3) [Run].
- The Orchestrator's 139 passing tests assert that the forbidden flags are present, and its test of
  recovery passes against a stand-in that supplies what Core does not
  ([orchestration](./orchestration.md#its-tests)).

### What the estate is

All from T4 §5 [Measured], by static count and textual signal over files, so shares overstate.

| | |
|---|---|
| Size | 3,647 Python files, 1,083,922 lines, 37,718 test functions: about 2.9 lines of test per line of source |
| Largest areas | Commands 4,836 tests; landing 3,332; status 2,061; the CI scripts themselves 1,920; lanes 1,310; coordination 1,127; documentation 1,048 |
| By kind | Architectural 2,368; integration folder 1,103; contract 628; unit folder 536; landing invariants (`terminus`) 267; scenarios 72; end to end 18 |
| Entry point (share of tests, overlapping) | In files that import internal modules 87%; use a mock or patch 57%; touch a private name 49%; use git 45%; use a command runner 20%; mention the machine interface 4.5% |
| Landing tests (3,257) | Private names 73%, mocks 61%, git 80%, command line 5% |
| Time | About 7,990 seconds summed over shards, a third of it landing. An upper bound: the timing file predates part of Saving Grace |

### What another implementation of the same contract could run

[Read] for all of it: nobody has run these against another implementation. Assets 30, 36 and 38 to 40 are the
parts X-D and the runs raised; T4 lists the rest.

| Asset | Runs elsewhere? | Guarantee it bears on |
|---|---|---|
| The 72 scenarios and their ledger (30) | Yes, if the commands or an adapter exist | Command-level behaviour across areas |
| Git fixtures: `two_clone.py`, `git_env.py`, `git_template`, `git_cli.py` (39) | Yes; they know git, not Core | E2, E4, I-08: real clones and unreachable remotes |
| `tests/terminus`, once its builders are replaced (38) | Yes, with an adapter for the commands | R1, R4, I-08 |
| `default_mission_journey.py`; the end-to-end tests | As the scenarios | The software-delivery journey |
| The definition that is not software delivery, and its writer | Yes, as a definition | R13, once something runs it to acceptance |
| Expected results of merging records (`merge_driver_goldens`) | If the row format is kept | E4 |
| The Orchestrator's end-to-end suite (36) | If the machine interface is kept. It ran unedited on RC9 and the baseline | Claim, review, rework, block |
| The Core logs, as input to a fold | Yes | E9, E4 |
| The list of cases: names and issue numbers in `tests/consolidation` and `tests/terminus` | As a specification, not as code | R4, I-02, I-03, I-08 |
| The four fork shapes in `coord_mission.py` | As cases, not as code (T4). "Not worth carrying" (X-D) | R1, E4 |

**What keeps guarantees true today and would not transfer** (T4): the architectural tests that
allow one owner for each dangerous act (creating a lane, deleting in git, moving a branch, writing
the status log). They protect the baseline's guarantees by fixing its structure. A successor needs
the rule and writes its own test. The architectural tests about tests and CI are upkeep.

X-B found 176 test files that mention the definition reader, 62 the dependency graph and 105 the
allocator [Measured]. A mention is not coverage of a guarantee.

### Sampled classification (X-D)

X-D drew 90 test functions by seed, ten from each of nine groups that hold 24,003, and one reader
classified them. It is indicative, not a measurement. Its outcome by the criterion fixed beforehand (a
third confirms, a tenth refutes) is **inconclusive: 11 of 90 (12%; 95% interval about 7 to 21%)** would
transfer with changed fixtures only.

| Of 90 sampled | | |
|---|---|---|
| Would transfer with changed fixtures only | 11 | Machine interface 4, commands 3, upgrade 3, landing 1 |
| Assertion worth keeping, test to be written again | 37 | It acts through an internal function |
| Does not transfer | 42 | All ten architectural tests are here |
| Bears on something the yardstick names | 29 | |
| Both that and transferable | 5 | |

Four groups gave none that transfer: status, lanes, `next`, events (0 of 40). A scan of all 24,003
agrees on the strict share: 14% reach the command line at all.

**So the sentences are worth more than the tests** (X-D's own first finding). 48 of 90 assert something
worth keeping, mostly at a place that a successor would not have.

**Is the guarantee protected?** X-D broke nine things on purpose, for eight sampled tests chosen because they
claimed a guarantee. They are not a random subset. "Neighbours" are a hand-picked set.

| Broken on purpose | Sampled test | Neighbours that failed | Reading |
|---|---|---|---|
| A return without a reason is allowed | Fails | 4 | Protected |
| A damaged entry is skipped | Fails | 18 | Well protected |
| **A run in flight re-plans from an altered definition** (E8) | Fails | **None of 129** | **One test holds it** |
| A failed upgrade keeps the new version | Fails | 4 | Protected |
| An implementer approves their own work | Fails | 16 | The best protected |
| **`next` opens a network connection** | **Passes** | None of 172 | **Vacuous**: `test_offline_no_network` asserts something else |
| Bare `next` calls the recorder | Fails | None of 185 | A mock's call is all that is watched |
| **Bare `next` really advances the run** | **Passes** | 2 of 186 | The contract test named for it **does not protect it**; two ordinary tests do |
| Out-of-date review evidence is accepted | Fails | 34 | Protected |

This adds two cases to the list that opens this section. It also qualifies E8: the guarantee has a mechanism
(asset 2) and one test.

**The removals ledger is an index, not a specification** (asset 33). Of 12 guarantees X-D found behind 20
sampled removals, eight are no longer asserted in Core, all because their subject left it. Three still are,
and one is met by a stricter rule. For two, X-D found no home at all: missing guidance is reported and never invented
(3095), and over-long context is shortened predictably, with a warning.

**Where the records differ.** T4 counts 37,718 tests and X-D 37,657, by different scans. T4's 57% with a mock
is by file; X-D's 23% is by the test's own body. T4's inference that the estate is tested "mostly *through this
code's internals*" is supported by the sample.

## 5. What is not capital

Mass that exists because of one arrangement and serves no yardstick need that a tracer could
name. "Not capital" is the tracers' reading, with the case against.

| Mass | Why it exists | Need served | The case against retiring it |
|---|---|---|---|
| The **size rule** for topology: at most two packages, or one code lane, get one shared checkout (T4 §1.1) | A default was wanted | None sourced. Two independent packages get no isolation; three do [Run] | T4 gave none. This page's: it spares small work the cost of lanes, and the topology can be stated explicitly |
| The **topic guess**: words such as `dashboard`, `tracker` or `saas` in a package merge lanes (T4 §1.3) | One product's vocabulary | None found | T4 gave none. This page's: it is a hedge against undeclared overlap, which did cause the conflict in the lane journey |
| **Record routing**: which branch and checkout a record file goes to; seeding, flattening, healing strands (T4 §1.4) | The record is stored as files in the branches that carry the work | The guarantees (one writer, no lost event) are real; the routing is not a need | T4: that storage is also what lets the record travel with a clone and work without a service (R12), "and nothing recorded says that is unwanted" |
| The **`workflow` commands** (356 lines behind them): manage files that nothing executes (T1 §7.8) | Left when RC9's planner stopped importing them | None | T1: somebody may hold authored workflow files; no evidence was found |
| The **write-service protocol** (786 lines) (T3 §10.6) | A planned writer that is not pinned or bound | None today | T3: it "encodes a thorough refusal vocabulary, and accepted component decisions plan its use". It is not wholly unused: the client in `services/` imports it [Read, checked here], and only the `service` command reaches that |
| The **service launcher** inside the CLI (part of 2,067 lines) (T4 §4) | CI and maintainers | None for a consumer | T4: any composed product will want attestation and pin checks |
| `move-task`'s **second opinion** from Events (T3 §10.5) | A remote consumer once refused such rows (3307) | None on any path of the baseline. It makes an ordinary rejection look like an override, against S9 | T3: a consumer outside the repositories may exist. In Events 13 the mark also protects a late rejection from losing a race [Run]. So it can go safely only with, or after, a decision on that rule |
| A payload builder with no caller, `build_status_event_payload` (T3 §3) | Earlier wiring | None | None given |

The first two rows are small. The third is the largest incidental mass T4 found, and its status
depends on a question that is not decided: where the operational record should live.

## 6. Where the cards needed correcting

### Contradictions between traces

| Subject | What the records say | Reading here |
|---|---|---|
| Coupling figures | Definition reader: 220 modules (T1), 176 (X-B). Status store: 205 (T3), 161 (X-B). Allocator: 330 (X-B), 336 to 403 for whole packages (T4) | Methods differ. T1 and T3 counted 44 Events modules as first-party: 176 + 44 = 220 and 161 + 44 = 205. T4 followed imports inside functions as well. None is wrong as a count. This page uses one method throughout |
| Git safety | T4: closures of "16 and 14 modules, `kernel` plus git siblings" | True of a **copy**. An **import** loads 63 and 61 modules, including parts of `mission_runtime` and `core`, because the package's start-up code runs. T4 therefore overstated the ease of reuse by import [Measured] |
| Definition reader | T1: "Not tried", and the size is "package layout, not logic [Inferred]" | Now tried (X-B) and measured: 5 modules by source. T1's inference holds |
| State machine | T2: it "would extract cleanly as the software lifecycle's reference implementation". X-B: decisions callable, facts not; favours knowledge and tests | X-B ran it. T2's sentence holds for the decision table only |
| Who decides legality | T3: `wp_state.py` is "the sole decider on every surviving path". T2: legality is decided in up to four places | Both hold with care. The class machine is the last word. Before it, two layers of command-level guards also refuse, and Events' table sets the override mark |
| The fold | T3: already works on other names. X-B: not reusable for another lifecycle | Different layers. Events' inner fold is open; its parser and Core's typed rows are closed. Hence assets 11 and 12 |
| The `next` bridge | T1: adapt. T2: replace the decision logic | A real difference of judgement, left for the advocates |
| Uses of `Lane` | 638 in 74 files (T2), 619 in 72 (T3), 615 in 71 (X-A) | Not reconciled; the difference does not change a finding |
| Adapting the state machine | T2: "Adapt the decision primitive to take a lifecycle as input" | X-A left the state classes alone and reached that result by a second path beside them, with a small branch in the same file. T2's route, one primitive that takes any lifecycle, is untried |
| The shipped lifecycle file | T2 presents a declared lifecycle that "reproduces the 29 edges and the guards' meanings" as a substitute that loses a user "nothing visible", and names the pack's file | X-A: the file declares 27 moves and leaves five guarded ones unguarded. As shipped it would drop tested refusals |
| Refusing what is not executed | T1: "Extra semantics are refused by name" | Core refuses *fields* it does not know. It accepts a few that it does not act on (asset 1), and extra *files* are copied and ignored (X-A) |
| A lost run | T3 §2: "refused, not silently restarted"; its short answers report a clone that said `not_started` | Both, by what is lost. The [lead's check](./probes/lead-checks/) shows refusal when the run's folder is lost, and a silent restart when the whole directory is |
| Why acceptance refuses the Orchestrator | An earlier reading blamed the move that skips `approved` | Corrected: one recorded identity is the only cause |
| Landings outside the tool | 399 forced moves (Use), 161 in 49 Missions (T4) | Different patterns over free text. Orders of magnitude |

### Claims in cards that their own evidence does not carry

- **T1 on the Op**: "749 requested Ops: the most-used surface outside delivery". 570 of the 749 are
  fixing or delivering a tracker issue ([yardstick, section 3](./needs-and-definition-semantics.md#3-is-a-definition-needed-at-all)),
  so most of that use *is* delivery. The card's counter-argument puts the value in "4,439 existing
  records"; at least 3,543 of those are automatic per-step records. S0 still carries the asset.
- **T4 on landing**: the card says "254 incidents cited". The trace's text says 254 distinct *issue
  numbers*, and the re-count here agrees. An issue number in a comment can be an incident, a feature
  or a follow-up. The same figure carries the card's strongest counter-argument.
- **T4 on places**: "80% of Missions with packages declare dependencies" is offered as utility of lane
  allocation. T4's own text says a dependency orders lanes and does not make them. The figure that
  bears on it is 945 Missions with a lane plan.
- **T2 on the state machine**: 38,050 recorded moves show use. They do not show that its refusals were
  right: 12.4% were forced past it, partly by the tool.
- **T1 on the authoring interface and the `workflow` commands**: both cards omit several of the eight
  fields, and T1 marks the first "low confidence". Neither supports a disposition yet.
- **No card** covers the user documentation, the retrospective, dossier and decision stores, the
  acceptance package on its own (6,362 lines), or the installer. They are not judged here.

### Bias check on the candidates

Each candidate was read against the
[five biases](../../handbook/evolutionary-assessment.md#biases), in the direction each would push.

| Bias | Where a candidate looks tilted |
|---|---|
| Sunk cost, toward keeping | 17: the counter-argument is the history of debugging. That is a claim about risk only as far as the tests are kept. 13: "28,000 lines" is cited against keeping and proves nothing either way; the unknown number of projects is the real gap |
| Status quo, toward keeping | 3 and 14 are "retain" in cards that also show an unmet part (three operations covered; `dispatch` not governed). On that evidence "retain" is nearer to "adapt". 23: adapting may fix a within-Mission model of dependencies in place, as T2 says itself |
| Novelty, toward replacing | 5: T2's "replace" follows from probes written to collide with reserved names. In T2's own words, the specific part sits in "about ten functions and two tables". 1: "would write its own reader" underrates a reader that is 1,386 lines by source |
| Confirmation | T2 and T3 were given earlier findings to check, and both looked for the contrary case and recorded it. This page's option column was drafted with X-B in view and before X-A. Read again after it, 6 moved towards "the same" and 7 towards A, and 4 and 5 kept their class. X-A's author expected structural failures and reports guarantees |
| Recency | Most run evidence is one run each, on 21 December, on a loaded machine. X-A's 17 minutes is the freshest figure here and the easiest to over-read, in either direction. 3 is new and has no use to show; that is no evidence against it |

One bias is in the measure itself. Large import figures flatter reconstruction, because they measure
package layout and not effort; T1 says the same. Small source figures flatter it too, because they
make a copy look cheap when nobody has run one.

## 7. What the inventory shows

Observations. No option is recommended here.

1. **Much of what is recoverable is knowledge, and it transfers without the code.** Tests show it too: X-D found
   an assertion worth keeping in 48 of 90 and a test worth moving in 11. Of the five parts X-B tried, one is reusable as it stands, two work behind an adapter (one only for part of a
   definition), one splits into neutral functions and a rule, and the guards and the typed store
   leave tests and knowledge.
2. **The parts that fit best are small and near the bottom.** The locked append, the governance seam,
   the git primitives, the Op record and the definition reader have few or no names of states, steps
   or types in them. By source they come to between 3 and 16 modules each. None needs the executor.
3. **Coupling and fit are different properties.** The approval bound fits the model and is heavily
   coupled. The definition reader looks heavy when imported and is light by source. The planner, a
   generic part, drags 130 modules through one enumeration. A figure for one does not stand in for the other.
4. **The choice between the options turns on about ten assets**: the loop, the readers of the state names, and what
   was built on those names, landing and its tests above all. The rule that decides a move is not among them: in
   both experiments, new code decided for a supplied lifecycle. The rest is wanted, or not, either way.
5. **Every arrangement needs these**, because the yardstick makes them binding: a recorded definition
   (E8), a no-loss record (E4), review independence (section 7), approval bound to content (R4), truthful
   governance results (section 7), a readable history (E9), and a record of work that has no definition (S0).
   Core has a realisation of each, and each is partial.
6. **Landing holds the most knowledge and the most mass, and they are not the same thing.** Its twelve
   rules fit on a page. Its 39,995 lines also serve lanes, state names and a record kept in branches.
7. **Two large questions sit under the inventory and belong to neither option**: where the operational
   record lives (21, much of 17, part of 20), and whose the step position is (U-1: assets 4 and 5). Until they
   are answered, several candidates are conditional.
8. **The record is an asset of its own.** It tested a change of Events in this research. It can test a
   change of anything that reads history. It tells little about work that is not software delivery.
9. **Some needs have no asset to dispose of.** No card uses "introduce", because the tracers were asked about
   what exists. Nothing found interprets a supplied lifecycle (S8), runs a declared guard (S16, S17a), moves
   running work to another definition by authority (S21), records a landing made elsewhere (S24), gives an Op a
   place (E1), links work across undertakings (R8, E7), or notices forgotten work (E5). Either option
   has to introduce the first two to meet D8. X-A and X-B each made a small one for the experiment; neither
   is a design.
10. **Two dependencies come before either option**: Events that accept open state names, and a definition of the
    software lifecycle that says all its guards.

### What could be lost without anybody deciding to

Each of these is held today by something that a change of arrangement would remove without a decision being
asked for.

- **Confidentiality** (41). Core keeps personal data out of the committed record, and gates which files may send
  data. **The yardstick names no such guarantee.** That is a gap in the yardstick, recorded here for the
  Architect to judge. It is not a new requirement, and this page does not propose one.
- **The run that keeps its definition** (2, E8). One test stands between this guarantee and silence.
- **Five guarded moves** (29) that the shipped lifecycle file does not declare, and with them the structured
  verdict that every move out of review needs.
- **Every check keyed on a state name** (7, 8), review independence included. For a lifecycle with other names
  they do not fail. They are absent.
- **Rules stated only in comments and docstrings** (section 3), which no test of behaviour would miss.
- **Two promises already without a home** since Saving Grace, on X-D's sample of 20 removals out of 1,973 (section 4).

## Limits

- The cards were written by delegates who share the lead's harness and model family, as does the author of
  this page. It is a synthesis, not a second assessment: apart from the coupling measures and the few points
  marked as checked here, no claim was re-run.
- Not run by any tracer: a real Charter service; the arrangements with a coordination branch; the full test
  suite; a kill during landing. X-A and X-D each ran parts of the suite. Cards that touch these rest on reading.
- X-A is one reader's change to one copy, on the arrangement with a single checkout, with no concurrency, recovery or
  upgrade tried, and the lifecycle came from files, not from Charter. X-D is one reader's classification, with no second rating;
  nobody moved a test to another implementation.
- "Source" counts follow static imports and miss dynamic ones and those inside functions. No copy of any
  part was made and run.
- Costs are site counts or a tracer's word ("low", "medium"). None is an estimate of time.
- Consumers outside the repositories read (somebody else's use of the machine interface or of the log
  format) cannot be seen from here.
- This page tried the capital-inventory idea of the [remediation record](./remediation-practices.md#41-candidates)
  (candidate C8). Asking the same eight questions of each asset exposed missing evidence well. It served
  knowledge and data poorly, where "coupling" and "extraction" have little meaning, and it needed an added
  question: does the answer change with the arrangement?

## Sources

- The four traces and experiments X-A, X-B and X-D, linked in [How to read this page](#how-to-read-this-page).
- [Commission §4 and §7](./commission.md#the-commission); [the yardstick](./needs-and-definition-semantics.md);
  [recorded use](./evidence/recorded-use.md); [orchestration](./orchestration.md) and
  [its evidence](./evidence/orchestration.md); [remediation practices](./remediation-practices.md);
  [the supplying side](./supplying-side.md).
- [Architectural approach and evolutionary assessment](../../handbook/evolutionary-assessment.md);
  [operational coordination](../../architecture/domain/operational-coordination.md#definition-driven-execution).
- Core at [`e7ad884e`](https://github.com/open-kitty/spec-kitty/tree/e7ad884e81fc68688d7131fc9a81c4669f154c2f) (evidence);
  [pull request 8393](https://github.com/open-kitty/spec-kitty/pull/8393), Saving Grace's own account.
