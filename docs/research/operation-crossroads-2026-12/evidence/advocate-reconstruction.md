---
okf_version: "0.2"
title: "Operation Crossroads, evidence: the case for selective reconstruction"
description: "An advocate's strongest arrangement with a smaller executor beside the incumbent, with its concessions, premortem and stop condition. Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, crossroads, advocate, reconstruction, dispositions, dialectic]
related:
  - research/operation-crossroads-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the Operation
> Crossroads research session, on the case for selective reconstruction, argued blind to the other advocate and to the lead's leaning (profile `architect-alphonso`; the same model as the lead), 21 December 2026. Its text is unchanged; only the front matter and this note are
> added. The delegate was started by the session's lead with a written brief. It shares
> the lead's harness and brief, not its context or conclusions. It is not independent
> corroboration, and nothing in it is decided.
>
> Paths that begin `/tmp/claude-0/s/766853066813/scratchpad/crossroads/` are the
> research session's scratch space, which no longer exists. What was kept from it is in
> this record: `prep/` and `u1/` records are the pages of this folder, and `definitions/`,
> `x-b/`, `x-c/`, `journeys/` and `u1/mining/` are under [probes](../probes/); transcripts,
> logs and files from directories named `out` are in an archive there, and the traces'
> scratch files in a second. Paths that
> begin `/home/user/` are the session's read-only checkouts of the repositories, at the
> revisions each record names.

# Advocate B: selective reconstruction, argued as an arrangement

*Operation Crossroads, 21 December 2026. Delegate of the research session, cast as Advocate B.
Profile applied: `architect-alphonso` (loaded with `spec-kitty agent profile show architect-alphonso`
in Wayfinder; built-in, no project charter established). I share the lead's harness, model family and
brief. I did not read anything named `advocate-a*`, nor a comparison or README of the draft folder.
This is advocacy for one path, written to be checked. It decides nothing, designs no state machine
and authorises nothing. Recommendations are mine and are labelled.*

**Labels.** **[ran]** I executed it in my scratch directory. **[read]** I read it at the source named.
**[record]** taken from an experiment or trace record and not re-run by me. **[inferred]** my conclusion.
**[estimate]** a guess with its basis beside it. Core paths are under `src/` of open-kitty/spec-kitty at
`e7ad884e` (B1) unless marked. `S` is `/tmp/claude-0/s/766853066813/scratchpad/crossroads`.

**A correction received while writing, applied throughout.** The Operator's answer "Key guards on step
ids" exists: Core `e7ad884e`, `kitty-specs/core-consumes-only-01MA3P9W/tasks/WP07-closed-world-definitions-and-declared-capabilities.md`,
lines 132 to 135 **[read]**: step guards "apply when the recorded definition declares the step they belong
to"; "the Mission Type id table goes"; "Declared blocking outputs are always checked"; and the coordinator's
"Stated consequence of keying guards on step id: any definition declaring a step named `validate`,
`publish`, `audit` or `design` gets those steps' guards." So the table at
`runtime/next/runtime_bridge_cores.py::STEP_GUARDS` is a recorded decision, not an oversight. I do not use
it as evidence that the incumbent departs from D8. How it relates to D8's sentence on hard-coded step
identifiers is for the Architect; section 4 says what my arrangement assumes either way. What I do use is
what was run: a fixed-file guard that the definition does not declare cannot be satisfied
(`S/post-merge/lead-check-publish/transcript.txt`, `Required artifact missing: release.md` **[read, by search]**).

---

## 0. The arrangement in five lines

1. **Keep the incumbent executor where it is, for the work it does.** Software delivery, all 1,062
   recorded Missions and every current user stay on it, on its own tests, frozen in scope. 4.0.0 is its release.
2. **Introduce a small definition-driven executor beside it, in the same product**, first for the
   undertakings the incumbent refuses today (a definition that names its own lifecycle), never for a
   Mission the incumbent already holds.
3. **Recover, do not rewrite, what fits**: the definition record, the governance seam, the locked
   append, the Op record, the git safety primitives, the graph functions, the journeys, scenarios and
   portable fixtures are shared in place or copied; the state machine, the `next` bridge, the move
   pipeline and the typed store are recovered as a stated definition, a conformance table and tests.
4. **Do not rebuild landing.** It stays the incumbent's, and is composed behind its command boundary
   if software delivery ever moves; that move is the last step and a separate decision.
5. **Two things come first and belong to neither path**: a released Events surface that records open
   state names with continuity, and a complete statement of the software-delivery lifecycle checked
   against the incumbent.

This borrows heavily from the evolution path, and section 9 says where. It is still Option B in the
commission's sense: the executor that ends up running definitions is new and "substantially smaller";
the incumbent's execution machinery is not adapted toward it.

**The single most decisive fact for this case** (the dialectic tactic asks each side to name one):
X-A's adaptation made a supplied lifecycle decide moves and *removed none* of the incumbent's
name-keyed sites (835 before, 837 after), adding six branches of the form "if this Mission recorded a
lifecycle, else the incumbent"; everything after the move still decides by state name and was "silently
wrong or refuses" (`S/x-a/RECORD.md` §0, §4.3, §5.1, §5.2 **[record]**). In-place adaptation produced
a second machine inside the first. **The most decisive fact against it:** the same experiment crossed
the transition seam on Core's own lock, store and snapshot with 20 edits, the first unit completing its
lifecycle 17 minutes in (last edits at about 23 minutes, both journeys at 27; `S/x-a/TIMELOG` **[read]**),
while X-B's author puts its own spike at "a few per cent" of a successor (`S/x-b/RECORD.md` §5.4
**[record]**) and X-D finds 11 of 90 sampled tests transferable as they stand (`S/x-d/RECORD.md`,
Outcome **[record]**).

---

## 1. The arrangement

### 1.1 Where the surviving executor sits

The incumbent executor (assets 4, 5, 6, 7 and 12) **stays in place and in service**. It is the
realisation of one definition, software delivery with work packages, and of the step-list path for
supplied types without units. It is not adapted toward the D8 model and receives no new step-name,
state-name or Mission Type special case, which is the Operator's instruction in any event ("Do not
introduce further Mission Type or step-name special cases", commission page, last section). It is
maintained for defects and for integrity or data-loss risks. It is retired, if ever, by a later
decision, only after the software-delivery definition passes the same boundary checks on the
successor. Until then it is what users run.

The successor is introduced **beside** it. The seam I assume for sequencing, not as a design: the
incumbent already refuses by name a definition that declares a lifecycle
(`runtime/next/mission_definition.py`, `MISSION_DEFINITION_UNSUPPORTED_FIELD`; `S/post-merge/trace-lane3.md`
§4.1 **[record]**). What the incumbent refuses is what the successor would accept. An undertaking is
under exactly one of the two for its whole life, decided by its recorded definition; no record is
written by both. That constraint is not optional: one row with a state the incumbent does not know
makes a whole Mission unreadable to nearly every incumbent command (`trace-lane3.md` §4.2 **[record]**).

### 1.2 Dispositions

Asset numbers are those of `S/draft/operation-crossroads-2026-12/capital-inventory.md` (1 to 37, and
38 to 41 as added after X-D). I split 4, 10, 22, 25, 31 and 37, as marked, and add two "introduce"
rows, B-1 and B-2, because the inventory has none (its §7 point 9). "Form" says how the asset is kept
for the successor: **shared** (used in place by both executors), **copy** (source lifted), **stated**
(rewritten from its rules, tests and knowledge), **boundary** (kept behind a command line, not imported),
**stays** (kept for the incumbent only).

| # | Asset | Disposition | Form for the successor | Basis |
|---|---|---|---|---|
| 1 | Definition intake | Retain; adapt when the contract can bind a lifecycle | Shared, or copy of 5 modules, 1,386 lines by source | Reproduced **[ran]**: `advocate-b-scratch/out-closure-union-narrow.txt`. X-B 2.2(1): works behind 65 lines, "for the mission-type part only" **[record]** |
| 2 | Recorded definition, late recording | Retain the record; adapt the reading (compare the digest) | Shared format; the comparison is required of the successor from its first day | E8 is Decided. Not compared today: X-A §4.1, lead's check **[record]** |
| 3 | Governance seam | Retain | Shared; 3 modules, 539 lines by source **[ran]** | Fits ADR-0007 §3; inventory card 3 |
| 4a | Planner and run engine (722 lines) | **Extract and try first**; replace only if it cannot carry a back-edge or a unit's own pace | Copy, after cutting one imported enumeration | "It holds no step, state or type names"; "can already evaluate a graph" (inventory card 4; T2 §9.1 **[record]**). Nobody tried it outside Core. I list it as recover-first because "recover before proposing" applies to me too |
| 4b | The cursor's store and the locking rules | Cursor store: stays, not taken (it fails E2). Rules: stated | Stated: plan and commit under one lock; a stale plan is refused; an aborting check writes nothing | Inventory §3 rows citing 5682, 5854, 5884 |
| 5 | `next` bridge (about 9,300 lines) | Retain for the incumbent, frozen; not taken | Stays. Its edge cases become scenarios for the software-delivery definition | `runtime_bridge_decision_mapping.py::_finalized_task_board_override_step` returns `implement` for any claimable unit; X-A §4.1 **[record]**, function present **[read]** |
| 6 | Work-package state machine | Retain for the incumbent; **replace** for the successor by interpretation of a supplied lifecycle (B-1) | Stated: asset 29 and 40 as the definition and its table; the tests at `validate_transition` as conformance | X-A §4.4(b): 46 of 50 failures were guarantees, "They are capital" **[record]** |
| 7 | Move pipeline and command-level guards | Retain for the incumbent; not taken as code | Stated: claim ownership, resumption after rework, actor classification, as capability statements and tests | X-B 2.3: "the decisions are callable …; the facts they decide on are not" **[record]** |
| 8 | Review evidence and independence | Retain the guarantee under both; the string comparison stays the mechanism until identity can be verified | Stated as a declared performer constraint plus the same asserted identity. I have no better mechanism to offer | Guarantee of yardstick §7. X-D P5: the best-protected guarantee tried **[record]** |
| 9 | Pre-review gate binding | Retain as interim for the incumbent; successor binds a declared check | Stated | Inventory card 9: "the nearest thing in the baseline to a declared guard" |
| 10a | Locked append (`kernel/event_log_append.py`) | Retain; **import as is** | Shared: 8 modules, 2,036 lines, no third party (X-B 2.2(4A) **[record]**); `kernel` imports nothing from `specify_cli` **[ran, grep]** | Its own header: "Interim … retires at the #6193 handover" **[read]**. See section 7 |
| 10b | Status-store write discipline (whole-file rewrite, read-back, rollback of own rows) | Retain for the incumbent | Stated as rules | `trace-lane3.md` §2 **[record]** |
| 11 | The fold (Events) | Adapt, in Events, by its owners: continuity over open names | Shared with the incumbent's use | B-2; section 7 |
| 12 | Core's typed event model and store | Retain as the incumbent's store and as the reader of history; not taken | Stays | X-B 2.2(4B): "not reusable for a non-incumbent lifecycle without changing it" **[record]** |
| 13a | Upgrade runner, ledger, in-flight stop | Retain | Stays. It is how a project leaves an older arrangement, and nothing replaces it | Salvage carried to a landing once, on a copy (`surviving-implementation.md` §2, J8 **[record]**) |
| 13b | Readers of old formats | Retain for the supported window, then extract | Stays | E9 binds both paths |
| 14 | Op record | Retain | Shared; 13 modules, 3,380 lines by source **[ran]** | S0 is Decided; 749 requested Ops |
| 15 | Harness delivery | Retain the mechanism; adapt the content | Shared | Same under both paths |
| 16 | Machine interface (contract 2.0.0) and authoring interface | Retain for incumbent Missions; **not inherited** by the successor. Introduce a reading interface when a consumer asks | Boundary | One known client, eight verbs, "not a 4.x commitment yet" (inventory cards 16, 37) |
| 17 | Landing (`consolidation/`, 39,995 lines) | **Retain in place. Compose, do not rebuild.** Replace or adapt only after the record's home (21) is decided | Boundary: the incumbent's `consolidate`, called as a command | Import is 294 modules, 119,003 lines; "T4 judges the whole not plausible" to extract (inventory card 17) |
| 18 | Approval bound to content | Retain in place; extract the rule later | Stated first (content identity and reachability); 142 modules by source is not a copy | R4. Inventory card 18 |
| 19 | Git safety primitives | Retain | Shared, or copy: 16 modules, 5,653 lines and 14 modules, 4,115 lines **[ran]** | "no type, state or step names" (card 19) |
| 20 | Places to work | Retain for the incumbent. Successor accepts a place and guards it with 19; the allocator is composed only for software delivery | Boundary or adapter (76 lines in X-B, bringing a third of the package and leaving hooks and branches, X-B 2.2(3) **[record]**) | E1: "isolation available, not imposed" |
| 21 | Record routing | **Another question**: where the operational record lives | Not taken unless the Architect decides the record stays routed across branches | Section 4, assumption A-3 |
| 22a | Write port | Retain, unbound | — | `trace-lane3.md` §3.1 |
| 22b | Write-service protocol | Hold | — | Same under both |
| 22c | Service launcher and pins | Product composition; same under both | — | Inventory card 22 |
| 23 | Dependency graph | **Copy three functions; state the rule** | Copy of `detect_cycles`, `topological_sort`, `get_dependents` (about 150 lines). The *module* is not a copy: 128 modules, 50,128 lines by source **[ran]**, through `from specify_cli.status import Lane …` (`core/dependency_graph.py` lines 15 to 19 **[read]**) | X-B 2.2(2) **[record]** |
| 24 | Scope grouping | Restate the rule | Stated | With 20 |
| 25a | Union of two logs | Lift the function | Copy of `merge_event_payloads`; the module is 52 modules, 18,622 lines by source **[ran]** | Neutral on names (`trace-lane3.md` §5) |
| 25b | Fork check | Replace: the definition says which moves stop or undo work | Stated; the four fork shapes as cases | It ranks by the order of Events' enum and missed the same fork in other words (`trace-lane3.md` §5 **[record]**) |
| 26 | Safe-landing method | Retain as knowledge; write it down now | Stated | Same under both |
| 27 | Refusal vocabulary | Retain; generate the list | Stated; the successor's refusals name the condition that refused (S19) | — |
| 28 | Step-guard meanings | Extract as named capabilities a definition binds | Stated. Held up by the contract having no place for a step-level guard | The three real rules: coverage, dependencies exist, analysis current (card 28) |
| 29 | Software-delivery lifecycle as a statement | **Adapt: complete it.** This is my first step | The control definition | The pack's file declares a guard on 10 edges, the code guards 15 (X-A §4.4(b) **[record]**) |
| 30 | Journeys and scenarios | Retain; make them the primary assurance of the successor | Shared as they are | "the only means of comparing two implementations on behaviour" (card 30) |
| 31a | Boundary tests (machine interface, CLI and upgrade strata, and the few in consolidation) | Retain; port by changing fixtures | Shared | X-D: all 11 transferable tests come from four strata: machine interface 4, CLI 3, upgrade 3, consolidation 1 |
| 31b | Tests through internals | Retain with the incumbent; read as specification | Stays. "Keep the sentence, rewrite the act": 37 of 90 | X-D Outcome |
| 31c | Architectural tests | Stay with the incumbent; carry the purpose, not the scan | Stated | X-D stratum A: 0 of 10 |
| 32 | Skills and guides | Adapt the content; Open Packs is the home | Shared | Same under both |
| 33 | Incident and removal records | Retain as an index | — | X-D: "a good *index*" |
| 34 | Open Packs practice | Reuse | — | Same |
| 35 | Recorded history | Retain where it is, in its form; never rewritten | Read through 11, 12, 13b | Section 8 |
| 36 | Orchestrator end-to-end suite | Retain as the check of 16 on the incumbent | Boundary | Subprocess only (card 36) |
| 37a | Orchestrator loop | Retire, or replace by guidance | — | As the candidate |
| 37b | Launch table and supervision | Keep as reference | — | As the candidate |
| 38 | Landing-invariant suite (`tests/terminus`) | Retain; the outside check of 17 under either executor | Shared once its builders' imports are replaced | 173 of 267 reach the CLI unpatched (X-D **[record]**) |
| 39 | Portable fixtures | Retain | Copy | "None of the four modules imports the product" (card 39) |
| 40 | Transition table (2,057 rows) | Retain as the oracle of 29 | Shared, as data | 151 rows diverged from the pack's file (X-A **[record]**) |
| 41 | Confidentiality of the record | Not judged; the successor must not be allowed to drop it silently | Copy of the sanitising function if the Architect confirms the requirement | "a gap for the Architect" (card 41) |
| B-1 | A definition-driven executor: step progression, lifecycle interpretation, guard evaluation with four outcomes, declared completion | **Introduce** | New. Not designed here. X-B is a measurement of its smallest size, held, not a starting point | Inventory §7 point 9: "Either option has to introduce the first two to meet D8" |
| B-2 | A lifecycle-neutral transition fact and a continuity fold over open names, in a released Events | **Introduce**, by Events' owners | Not mine to build (extension §9: no "Events integration rewrite") | X-C's "smallest surface" table (`S/prep/04-supplying-side.md` §3.5 **[record]**) |

**What retires**, and only with the incumbent's software path, by the later decision: the size rule,
the topic guess, the `workflow` commands, the payload builder with no caller (inventory §5). `move-task`'s
second opinion from Events goes only with a decision on the rule it protects.

**Size of what is shared or copied.** The static source closure of the eight modules I propose to
share (10a, `kernel.locks`, 1, 3 with its client, both of 19, 14) is **34 modules, 10,984 lines**, 2.9%
of B1's 372,964 **[ran]** (`advocate-b-scratch/tools/closure_union.py`; module-level imports only, a floor).
Adding `core.dependency_graph` and `status.event_log_merge` as whole modules takes it to 137 modules,
53,445 lines, which is why 23 and 25a are "lift the functions". No copy was run by anybody; "copy" is
untested in every row.

### 1.3 The sequence

Each step is bounded and additive. None touches an incumbent Mission or its record.

| Step | What is done | What it would show | How it is reversed |
|---|---|---|---|
| **1. State the control** (first step; section 6) | Complete the software-delivery lifecycle as a definition with named conditions, and check it against the incumbent's own `tests/status` and asset 40 | Whether the incumbent's 29 moves and guard meanings are a definition plus a countable set of capabilities, and what each capability needs to be told | Discard the file. Nothing merges unless Open Packs' owners want the completed lifecycle |
| **2. Ask Events for B-2** (in parallel; its owners decide) | One registered fact type with states as strings and a definition reference; the existing continuity rule exposed over strings | Whether a non-incumbent lifecycle can be recorded durably with continuity through a *released* package | Additive in Events; unused if nobody consumes it |
| **3. Make the shared assets reachable** | Let 1, 2, 3, 10a, 14, 19 and the three graph functions be imported without the package's front door | A measured closure that excludes `specify_cli/__init__` (X-B's probe, `S/x-b/phase2/probes/closure.py`); the incumbent's tests unchanged | An ordinary refactor, reverted by its commit. Evolution wants it too |
| **4. One undertaking the incumbent refuses** | Introduce B-1 for one definition that names its own lifecycle, opt-in and labelled unqualified, recording through step 2's surface | R13 on real work: a research undertaking of the kind that has always run as an Op, run from a definition with a back-edge and unit states, to its declared completion | Remove the package. Its undertakings remain plain files: a recorded definition and a JSON-lines record |
| **5. A second, materially different definition, and the hard journeys** | Retirement, or documentation; interruption and resume, definition continuity, a damaged record, an override, a guard that cannot run, two clones | That one mechanism carries different lifecycles with no code change between them (X-A and X-B each showed this for moves, on stand-ins); that E2, E4 and E8 hold on a real record | As 4 |
| **6. The control in shadow** | Run assets 30, 31a, 38 against the successor for software delivery up to approval; landing through the incumbent's `consolidate` | Boundary parity on the journeys users rely on, counted per scenario | Nothing was switched |
| **7. A decision for the Architect** | Whether new software-delivery Missions go to the successor; the incumbent closes to new Missions, finishes or ends its open ones, then retires 5, 6, 7 as code | — | Until that decision the arrangement is fully reversible: delete B-1 |

**[estimate]** Steps 1 and 3 are each the size of the experiments already run: X-A reached 2,832 of
2,882 status tests from the pack's file inside a 79-minute spike; the closure probes exist. Step 4 is
larger than X-B by X-B's own account: "I would expect the executor to roughly double before the
control's ordinary journey J1 runs honestly", plus the subsystems of its class 2 that a research
undertaking needs (a real record, real attribution, harness delivery), which here are shared assets
and not new work. Steps 5 to 7 I cannot size; X-B's "a few per cent" is the only figure and its author
calls it unsourced. I give no calendar time: agent minutes in a spike are not comparable with delivery.

---

## 2. The case, against commission §6

Claims are rated as the dialectic tactic asks: **strong**, **partial** or **weak** support.

**1. Architectural coherence and domain autonomy. Partial to strong.**
D8 (Decided): Core "must not infer undertaking semantics from hard-coded Mission Type, step or state
identifiers"; "ensure that current Core does not accidentally take over the successor design"
(`wayfinder` `docs/architecture/domain/operational-coordination.md`, "Definition-driven execution"
**[read]**). A new executor can be held to that by a check: X-B's source check found 0 of 175 harvested
identifiers in its executor, and a second definition with invented vocabulary produced records of the
same shape (X-B §4.1 **[record]**). In the incumbent the names are concepts, not labels: 835 strict
sites in 125 files and 34 modules (X-A §4.2), with Core's lane list itself built from Events' enum
(`specify_cli/status_lanes.py`, docstring: "The `spec_kitty_events` package is the lane authority" **[read]**).
*Against my side:* X-B's executor is preconfigured with a notation of 34 keys and 7 operators, and "the
incumbent concepts did not vanish; they moved from the executor to whoever supplies the `builtin:`
implementations" (X-B §4.1, §6). A clean executor is not a coherent system. And whether step-id-keyed
guards offend D8 at all is not mine to assume (the correction above).

**2. Implementation effort and remaining uncertainty. Weak for my side on effort; even on uncertainty.**
What evolution still owes after X-A is listed by X-A itself (§7): the closed `Lane` type through 58
importing files, 63 constructor sites and 615 references, or every summary made lifecycle-aware; a
lifecycle in scope at 31 call sites; the loop; units that are not work packages; presentation;
acceptance (about 2,400 lines keyed on `approved`/`done`), review, consolidation; the machine interface;
migration; tests for the supplied path, of which "There are none". What reconstruction owes is X-B's
§5.4: of 24 capabilities, 10 demonstrated (7 in part or on stand-ins), 9 not attempted, and "known
problem classes … each a subsystem". Both owe Events (B-2) and the contract gaps (G1, G4 to G6, G8, G9,
G11). So the shared costs do not discriminate. What discriminates **[inferred]**: evolution pays per
*existing surface*, each to be made definition-aware or shown unreachable; reconstruction pays per
*needed capability*, each to be composed or built. For software delivery that favours evolution, since
everything exists. For undertakings without lanes, branches or a merge it favours reconstruction, since
most incumbent surfaces are not needed. Nobody measured how many of the 835 sites a supplied lifecycle
reaches (X-A §9); that count would move this consideration more than any argument here.

**3. Migration and data continuity. Strong.** No migration at all: section 8.

**4. Behavioural assurance. Weak for my side on existing behaviour; even on new behaviour.**
The estate is 37,657 test functions and it runs against the incumbent. Strictly transferable: 11 of 90
(12%; interval about 7 to 21%), all from four strata; 0 of 40 in status, lanes, `next` and Events
(X-D Outcome). My arrangement answers this by not moving software delivery off the code those tests
cover until step 7. *For new behaviour the estate helps neither path:* X-A's 9,473 passing tests "say
nothing about the supplied path, which has no tests at all" (§4.4), and the one test that qualifies an
unfamiliar type cannot tell a declared requirement from an inherited one (X-A §4.1). What does carry:
the 72 scenarios, `tests/terminus` (173 of 267 at the CLI unpatched), the portable fixtures, the
2,057-row table. *Against my side:* the scenarios were not run by anybody here (they need a Java 25
toolchain), and no test was ever run against a second implementation: "no transfer was demonstrated"
(X-D, Residual uncertainty).

**5. Maintenance and operational cost. Weak for my side in transition.** Two executors, two record
kinds and one CLI are dearer than one of each, for as long as the transition lasts, and section 5 names
"it never ends" as my most likely failure. What limits it: the incumbent is frozen in scope, and the
packages that carry software delivery are already nearly static (between RC9 and B1, `status` changed
in 4 of 52 files, `coordination` in 0 of 24, `consolidation` in 2 of 68: `trace-lane3.md` §1 item 8,
`surviving-implementation.md` §1 **[record]**). *For the other side:* in-place adaptation also runs two
machines for a while, by X-A's six branches, and runs them in the same functions.

**6. Time to usable capability. Partial.** For software delivery the time is zero under my arrangement
because nothing changes, which is not an advantage over evolution. For a lifecycle that is not the
incumbent's, both paths wait on Events before anything can be recorded by an unpatched build (X-A §5.4,
§10 item 1). After that, X-A reached moves and refusals quickly and X-B reached declared completion,
resumption from the record and definition continuity quickly; neither reached acceptance or landing.
I claim only that the first *usable* non-incumbent undertaking arrives no later by this path.

**7. Compatibility and adoption needs. Partial.** A consumer coming from RC9 already has six changes
to make to reach B1 (`surviving-implementation.md` §2, the table of changes). My arrangement adds none
for incumbent users: same commands, same record, same machine interface. The successor is opt-in by
supplying a definition the incumbent refuses. The cost is two sets of guidance for agents, which make
most moves (yardstick §2), and a machine interface that does not reach the successor's undertakings.

**8. Risk of reproducing historical implementation assumptions. Partial.** An adapted Core carries its
silent answers to ten of the eleven open questions (inventory §2, "Answers these assets have already
chosen"). A new executor has to choose each one visibly: X-B lists twenty such choices (F-1 to F-20).
*Against my side:* visible is not right, and what I compose brings its assumptions with it: the
allocator assumes a branch per lane and writes hooks into the caller's repository; landing assumes
lanes, state names and a record kept in branches. And T3's limit applies to me: most of the incident
rules come "from keeping an append-only log in git branches and worktrees"; a successor that keeps its
record the same way will meet them again.

**9. Opportunity cost of maintaining transitional arrangements. Weak for my side.** The whole
arrangement is transitional until step 7, and step 7 may never be taken. I accept that and argue it is
the cheaper kind of transition: the two executors meet only at a routing decision and at shared
name-free assets, and deleting either leaves the other whole.

**10. Reversibility and incremental delivery. Strong.** Every step is additive and deletable, and no
incumbent record changes. X-A names what in-place change puts at risk: "A record written under the
patch cannot be read by the unpatched build"; the definition's digest changes; a state becomes
admissible process-wide (§5.4). Those are properties of X-A's spike, not of every possible adaptation;
but the real version it describes (replace the closed type) is not a change that reverts once records
with open names exist.

---

## 3. How the arrangement meets the yardstick

Two columns, because two executors run. **Incumbent**: unchanged from B1, as the traces found it; my
arrangement neither improves nor worsens it. **Successor**: "after step N" means it becomes checkable
then, not that it is known to pass. X-B references are demonstrations on stand-ins. Rows are those of
`wayfinder` `docs/research/operation-crossroads-2026-12/needs-and-definition-semantics.md` **[read]**.

### Requirements that direction holds

| # | Incumbent path | Successor path |
|---|---|---|
| R1 integrity | Met inside one repository for work packages (eight processes, one winner: `trace-lane3.md` §2). Not met for a Mission without units: position in a git-ignored directory | After step 5. Requires 10a (race: 0 anomalies in 60 rounds against 107 forks on X-B's own store, X-B 2.2(4A)) |
| R2 work, attempt, product apart | Not met: one state for all three | Not met at step 4 either; the experiment definitions also merge them. Waits on U-11 |
| R3 nothing inferred | Not met in two run cases: `done` with nothing landed on one checkout; a landing elsewhere unrecordable (`trace-lane4.md` §0 items 4, 5) | After step 5 for completion (X-B: a completion that re-checks the world refused where one that counts states closed). Incorporation: not met, see S24 |
| R4 approval bound to content | Met by 17 and 18, the strongest realisation found | **Not met until step 6**, and then by composing the incumbent's. Acceptable only because software delivery stays on the incumbent; unacceptable for any earlier move |
| R5 three questions apart | Not met: names closed on both sides; `force` answers none | After step 2 for admissibility; legality is the executor's from step 4 |
| R6 silence and takeover | Unexercised | Not met; not attempted by X-B (C12). Acceptable for step 4 only if the first undertakings have no irreversible step |
| R7 taking on | Met by `claimed`, as a state | After step 5, as a declared constraint. Not attempted |
| R8 dependencies | Inside one Mission; rule in code; issue 8382 open | After step 5, inside one undertaking (X-B 1b, own copies). Across undertakings: not met under either path |
| R9 waiting and resuming | Met (`blocked`) | After step 5, if the definition declares it |
| R10 explicit refusal | Met for fields. Extra *files* are carried in silence (X-A §4.1) | After step 4, using asset 1. X-B refused its own extension keys strictly and only listed contract-layer ones (§5.2) |
| R11 human authority not a step | Met | Met by construction if the definition does not demand it |
| R12 independent utility; no service; native guidance | Met | After step 4, through shared 3, 14, 15; standard library plus `kernel` |
| R13 different lifecycles, one mechanism | **Not met.** Unfamiliar types run their steps and are refused at acceptance; a lifecycle is refused at supply | **The purpose of steps 4 and 5** |
| R14 eight distinctions | Partly; the record often has only the administrative state | Partly after step 5: legality against continuity, and completion against fulfilment, are separable from the start; the rest follow the definition |

### What a definition must be able to say

| # | Incumbent path | Successor path |
|---|---|---|
| S0 | Met (asset 14) | Met by the same asset, shared |
| S1 | Met | After step 4 |
| S2 | In part: a step's `role` has no consumer | In part after step 4; only scripted performers were ever asked (X-B C6) |
| S3 | Not met: list order only; a failed step blocks for good (X-A §4.1) | After step 4 (back-edges ran in X-B §5.1(b)) |
| S4 | In code, for `implement` and `review` only | After step 5; both readings ran on own copies (X-B 1b). Waits on U-1 |
| S5 | Work-package files only | In part; X-B F-17 chose the file stem and left a defect |
| S6 | Front matter; what satisfies is in code | After step 5, declared (X-B 1b: two keys). Waits on U-2 |
| S7 | `success` and files exist | Open. X-B F-5. Waits on U-3 |
| S8 | **Refused at supply** | **After step 4**, once step 2 lets it be recorded |
| S9, S10 | In code, for one lifecycle | After step 4, as lifecycle moves |
| S11 | In code: no move looks at the step | Open. X-B F-11 chose badly for the control (18 of 27 moves reachable only by override). Waits on U-4 |
| S12 | Two endings | In part (X-B F-12, F-13). Waits on U-5 |
| S13 | Not met: evidence rides on a move | Not met. Waits on U-6 |
| S14, S15 | Not met | Not attempted; specialised, for the definitions that need them |
| S16 | Not met: guards are Core's code | After step 4 (X-A and X-B both bound an asset-backed guard with no name in the executor) |
| S17 | Not met | After step 4; the input is an invention of the host until G9 is answered |
| S17a | Not met: "cannot run" has several answers (`surviving-implementation.md` §4, U-7 row) | After step 4: four verdicts, pack code off unless granted (X-B §4.2) |
| S18 | In code only | **After step 1** for the software-delivery definition; otherwise open |
| S19 | In part | After step 4 (refusals recorded as facts with their code, X-B §5.1(d)) |
| S20 | Not met: a Boolean and free text, set by the tool too | After step 4 (a decision fact with actor, authority, scope, reason; X-B §4.3); no evidence field |
| S21 | Not met: "a recorded definition is never replaced" | Not met. Mechanisms are deferred by ruling; I add none |
| S22 | Met in part (1,591 decision points) | Not attempted (X-B C15) |
| S23 | Files, and a step named `review` | After step 4 |
| S24 | **Not met** | **Not met.** Nothing found under either path |
| S25 | Met | Met (X-B: the outcome says "declared conditions met") |

### What must come from whatever carries the work

| # | Incumbent path | Successor path |
|---|---|---|
| E1 places | For work packages; none for an Op | After step 5: accept a place and guard it (19). Isolation by composing 20 only where wanted |
| E2 custody and continuity | Log: yes. `next` cursor: no (`trace-lane3.md` §1 item 2) | After step 5; resumption from the record alone ran in X-B §5.1(f), with idempotent scripted performers only |
| E3 attribution | Asserted strings; unrecorded on 14.6% of moves | The same, required on every fact. No improvement claimed |
| E4 append-only, damage detected | Met; no repair command | After step 2 and 5, with 10a. X-B detects damage and then blocks everything: no repair either |
| E5 forgotten work | Nobody | Nobody. Not met under either |
| E6 lasting evidence references | Not met | Not met |
| E7 across undertakings | Outside any one executor | The same |
| E8 recorded definition | Recorded; digest never compared | After step 4, with the comparison (X-B's adapter added it; §5.1(g)) |
| E9 records stay readable | Met by 11, 12, 13b | Met by keeping them. See section 8 |

### Guarantees (yardstick §7)

| Guarantee | Under my arrangement |
|---|---|
| Not landed as reviewed without an independent review of record | Unchanged on the incumbent. On the successor it must be *declared* by the definition; X-A's supplied lifecycle lost it silently (§5.4), and X-B's control "declares no such constraint" (F-14). Until step 1 states it, no review-bearing work goes to the successor |
| Recorded-definition continuity | Unchanged on the incumbent, including the uncompared digest. Stronger on the successor from step 4 |
| Upgrade without silent loss; work in flight not stranded; records readable | Unchanged: 13a and 13b are retained whole |
| Ungoverned runs; governed consumes Charter; truthful resolution | Unchanged; asset 3 is shared, and the 4.0.0 transitional behaviour stays the Architect's disposition |
| Existing supported guarantees not silently weakened | Held by the routing rule: no incumbent undertaking changes executor. The one place I can weaken something silently is asset 41, which the yardstick does not name |

### The unresolved requirements

| # | What my arrangement must assume | If the Architect answers the other way |
|---|---|---|
| U-1 step position | Nothing before step 5. Both readings ran in X-B 1b: one needed no executor change, the other 33 lines | Little cost either way. The incumbent's answer (both, in two stores) stays on the incumbent |
| U-2 what satisfies a dependency | That a definition can say it | If it must cross undertakings, neither path has it; it lies outside one executor |
| U-3 when a step is finished | That a declared signal or decision exists | If "at first satisfaction", definitions must be written for it; X-B's first loop silently skipped an optional move |
| U-4 does a step restrict moves | That it does not, unless declared | If it does, the control's definition changes, not the executor |
| U-5 shared outcomes | None in the executor | A shared vocabulary lands in definitions; the executor holds no names |
| U-6 attaching evidence; overrides | An override is an attributed decision (Decided as to content). Evidence without a move: no assumption, not built | A decided representation changes B-2's fact types while few records exist |
| U-7 guards | That a guard is a declared name bound to a capability with four outcomes (S17a is Decided). **I assume nothing about step-id-keyed guards**: the Operator's answer of 20 December stands for the incumbent | If a closed built-in list is part of the contract, the successor holds a table of guard names, as X-A's measurement mode did; that is a name table for guards, not for states. If step-id keying is confirmed as intended, part of my coherence argument (consideration 1) weakens and I say so there |
| U-8 a decision that changes a running definition | That running work is not moved | A mechanism, if ever decided, is new work under both |
| U-9 who notices forgotten work | Nothing | Unmet under both |
| U-10 what research and documentation need | **That they need at least unit states and a back-edge**, which D8's own example shows and the recorded practice does not (every recorded research ran as an Op) | **If they need no executable definition, steps 4 and 5 lose their first users** and my arrangement reduces to "keep the incumbent". See section 5 |
| U-11 work, attempt, contribution | One state per unit at first, as the experiment definitions have | If separated, definitions change. The incumbent would have to unpick it from store, record and history |

---

## 4. Three assumptions the arrangement stands on

- **A-1. The successor ships in the same product as the incumbent**, on the `kernel` package and the
  shared assets, behind one CLI. If Option B must mean a separate product, users would have two tools
  and my continuity answer weakens. Placement is a later decision; I state the assumption so it can be refused.
- **A-2. Events' owners will open the names.** Section 7.
- **A-3. The successor's record lives in one committed place per undertaking**, as the incumbent's
  default arrangement already does, and not routed across branches. If the Architect decides the
  record stays routed (asset 21), the successor needs `coordination/` (15,802 lines, imported by 118
  files) or must re-earn its rules, and reconstruction loses most of its size advantage.

---

## 5. The three strongest objections, and my answers

**Objection 1. "The seam is narrow and you are walking away from it."** X-A put two foreign
lifecycles through the incumbent's own `move-task`, lock, store and snapshot with 20 edits in 11
files, in under half an hour, and the retirement lifecycle needed no further change.
`transition_pipeline.prepare_transition` is a real single door. Evolution gets, for nothing, the
concurrency, the store and the command line that X-B faked. The inventory, re-read after X-A, moved
asset 6 to "nearer to the same than first thought" and asset 7 "with A's case stronger than before".

*Answer.* **Conceded, on the move.** For "may this unit move, and record it once" the incumbent is
nearer than a new executor, and I would not rebuild its lock or append: I import them (10a). What I do
not concede is what lies after the door. The same record says the board, the summary, progress,
validation, acceptance, review, consolidation and the machine interface are "silently wrong or
refuses"; that the mission "completes" with units open; that review independence is *weaker* for the
supplied lifecycle; that the trick admitting the names "is not shippable"; and that a real adaptation
replaces the state type through 58 importing files. That list is a reconstruction of everything that
reads a state, performed inside the product that 1,062 Missions depend on. My claim is that the same
work is safer done beside it. The claim is **partial**: nobody counted the reachable sites.

**Objection 2. "Your small executor is small because it leaves out everything hard, and what it
leaves out is Core."** X-B: 10 of 24 capabilities, 7 of them in part; "a few per cent"; five guard
meanings moved into the host; three undeclared requirements surfaced in ten minutes. You then keep
landing, lanes, the upgrade runner, the typed store and the machine interface. So you have added an
executor and removed nothing: that is the evolution path with a second engine and a new name.

*Answer.* **Conceded for software delivery, and for as long as step 7 is not taken.** Nothing is
removed before then, and landing may never be. "Substantially smaller" is true of the executor and
not of the product. What I keep: the specialised mass is real specialised behaviour and belongs in a
definition and in capabilities, which is the yardstick's own class ("it belongs in that kind's
definition or in a capability an executor offers, not in the generic mechanism"). The arrangement
separates the two at a boundary that can be tested. If step 1 shows the capabilities cannot be
separated from the incumbent's pipeline, the objection wins outright and I say so in section 6.

**Objection 3. "You abandon the assurance and you fork the product."** One test in eight transfers.
The architectural tests that keep one owner for each dangerous act do not transfer at all. Two
executors mean two records, two sets of agent guidance and a transition with nothing to force its end:
the Rewrite Death Spiral, with the generating conditions untouched.

*Answer.* **Conceded on existing behaviour**: evolution is stronger there, and my arrangement's
answer is to leave that behaviour on the code the tests cover. **Conceded that the end is not forced.**
On the spiral, the handbook's counterexample is "replacement that removes the generating constraint"
(`wayfinder` `docs/handbook/evolutionary-assessment.md`, "The Rewrite Death Spiral" **[read]**), and I
can name which constraints this arrangement removes and which it does not. *Removed:* the state
vocabulary as a closed type shared with the record's keeper; assurance bound to internals (87% of
tests sit in files that import internal modules, inventory §4), replaced by assurance at the boundary
from the first step. *Not removed:* the record kept in git; open contract questions that push an
executor to invent notation; work delivered at agent speed and patched by incident (2,202 test
functions sit in files named for an issue number, X-D). A reconstruction that leaves those in place
should expect the same accretion, and I list it first in the premortem.

---

## 6. The first step and its stop condition

**Step 1: state the control, and check it against the incumbent.** One bounded piece of work, no
executor code, on a scratch copy.

- *What is done.* Take Open Packs' `packs/foundation/lifecycles/work-package.lifecycle.yaml` (the file
  X-A copied) and amend the **definition** until the incumbent, serving its own table and guards from
  that file as X-A's measurement mode did, passes `tests/status` and `tests/specify_cli/status` (147
  files; 2,832 of 2,882 passed in X-A §4.4(b)) and agrees with `tests/status/fsm_parity_baseline.jsonl`
  (151 rows diverged). For each named condition, write down what it must be *told*: a fact in the
  record, a fact about the repository, or an assertion by the caller.
- *Why first.* It is the oracle for software delivery under either path; X-A recommends it "whichever
  executor runs it" (§10 item 2). It commits to neither path. It answers S18 for one definition and
  gives the contract's owners a concrete list for U-7 and G9. It is also the test my own case can fail.
- *Budget.* **[estimate]** The scale of X-A's measurement run, repeated a few times: one bounded Op.
  Basis: X-A wrote the mode and ran it inside a 79-minute spike; X-B found three undeclared
  requirements "in ten minutes of running".
- *What is counted, fixed now.* (a) The number of the 46 guarantee-class failures and 151 divergent
  rows closed by amending the definition alone. (b) The number of distinct named conditions needed.
  (c) For each condition, whether its inputs can be established without the incumbent's move pipeline
  and command modules (`status/transition_pipeline.py`, `cli/commands/agent/tasks_move_task_gates.py`,
  1,754 lines; X-B 2.3).
- *What it would show.* Whether the incumbent's lifecycle is a definition plus a short list of
  capabilities, or a table that only its own code can hold.
- *Stop and recommend evolution if:* at the end of the budget, **either** refusals remain that can
  only be reproduced by executor code that names a state or an edge (X-A already saw the shape: "A
  table that got this right would have to be keyed on the edge as well as on the guard name: a table
  of state names in code"), **or** most of the conditions need facts that only the incumbent's pipeline
  and landing code can establish. In either case the software-delivery "capability set" is assets 7,
  8, 17, 18 and 20 taken whole, the successor would be a new front on the same mass, and adapting in
  place is the honest name for the work. I would then recommend evolution for software delivery and
  ask whether a successor for other undertakings is worth having on its own (U-10).
- *A caution on my own criterion.* Two of the experiments' criteria were badly posed. "Most" above
  is a judgement, not a measure; the lead should fix a figure before the step runs, and report (a), (b)
  and (c) whatever the verdict.

---

## 7. Events (recommendations to the Operator; no gate is declared)

**What binds.** Released Events 12.0.0 refuses a state name outside its list on every durable,
state-carrying path, and refuses an unregistered event type at `persistence.append_event`
(`S/prep/04-supplying-side.md` §3.5, probes A1 to A5, B3, B4 **[record]**). Core refuses first, from
its own enum and from a list built from Events' (`trace-lane3.md` §4.1). X-A crossed the wall only by
patching the released package's two enums in memory (§4.3 row 4: "**forced**; this is X-C's wall").
X-B did not cross it: its ledger is a stand-in and "The spike imports nothing from Events" (§4.4).
**A new executor is bound exactly as the old one is.** Reconstruction buys nothing here.

**What my arrangement does about it.**

1. It treats B-2 as a precondition of step 4 and asks for it early (step 2). The gap is narrow by
   X-C's reading: "one lifecycle-neutral transition fact type in the registry, and the existing
   continuity fold exposed over string states". The logic exists: `diary._arbitrate_event` is
   "Record-level continuity, independent of the lane vocabulary", and `reduce_parsed` already folded
   two foreign states in a probe of two rows (`trace-lane3.md` §4.1). That is Events' owners' work
   and decision; the extension authorises no rewrite and I propose none.
2. Until it is released, the successor can be qualified only on a stand-in. Nothing it writes is
   durable history, and it writes nothing into an incumbent log.
3. It does **not** write a second ledger of its own to get round the wall. That would create the
   competing semantic authority the extension's journey "State and awareness" warns against. If
   Events' owners decline B-2, step 4 stops, and so, by X-A's own follow-up, does any adaptation.
4. It asks that a row say which definition and lifecycle it was written under. No row does today
   (X-B F-20; `trace-lane3.md` §8.3 item 2), under either path.

**What this implies for releasing 4.0.0 as the code stands** (recommendations, mine; kept apart from
the agreed 4.0.0 conditions):

- **The entanglement does not stop a release.** "None of this is needed for what 4.0.0 offers"
  (`trace-lane3.md` §8.3); all 863 of Core's logs fold, identically under 12.0.0 and the unreleased 13.
  My arrangement needs no change to the incumbent before 4.0.0, and is better served by releasing it
  as it stands than by repairing its execution machinery first: every such repair is spent on code I
  propose to leave alone. That is my path's interest speaking, and the Operator has already said the
  findings "must not prematurely commit us to repairing the surviving implementation".
- **What a release fixes is the form of the record and what is promised about it.** More logs will
  exist with no reference to their lifecycle. That is recoverable by convention, because 4.x has one
  lifecycle: "for logs written by 4.0.0 the answer would be 'the incumbent's'" (`trace-lane3.md` §8.3).
  I recommend the release describe the nine states, the row format and machine-interface contract
  2.0.0 as *the built-in work-package lifecycle of 4.x*, and not as a surface for extension; and that
  it claim supplied step lists, not definition-driven lifecycles. That is what was run.
- **Disclose, do not special-case.** An unfamiliar type runs its steps and is refused at acceptance
  unless a step is named `review`; step ids such as `design` and `publish` carry guards by the
  Operator's recorded answer. Whether either is changed for RC10 is a scope decision; under my
  arrangement neither needs to be, and a fix by another name-keyed rule is what the instruction excludes.
- **Do not bind the write port, during 4.x, to a writer that decides legality from its own copy.**
  The Java `LaneMachine` is "ported from core's WPState.check_transition" and decides nothing today;
  bound, it "would become a second decider" (`trace-lane3.md` §3.1 **[record]**, inferred there).
- **Keep `kernel/event_log_append.py` until the write-service question is decided.** Its header
  schedules its retirement **[read]**; it is the one part X-B found reusable as written, and both
  paths lean on it.
- **Events 13 is not a 4.0.0 matter**: Core pins `spec-kitty-events>=12.0.0,<13` (`pyproject.toml`
  line 81 **[read]**) and 13 is unreleased.

---

## 8. Continuity

Wayfinder's direction (Decided, rulings of 21 December, section 2; on the reference at
`operational-coordination.md`, "Work in flight keeps its recorded definition" **[read]**; relayed in the
Root Dispatcher's note, item 5, on the commission page): "An underway undertaking ordinarily continues
under the executable definition and referenced lifecycle revisions recorded when established." An
authorised move is possible "if operational integrity, legitimate existing outcomes, relevant
obligations and revision provenance can be preserved". "Historical facts and decisions are not
rewritten". Mechanisms are deferred; "No generic migration framework, salvage automation or additional
release prerequisite follows".

**Work in flight.** It stays where it is. Every open Mission finishes, or is ended, on the incumbent,
under the definition recorded with it (late-recorded, and marked late, for Missions begun on RC9:
`trace-lane3.md` §6.2). I propose no move of running work to the successor and need none. One point
cuts in my favour and I state it as inference: the incumbent's recorded definition "contains no
lifecycle, so nothing records which lifecycle the Mission ran under; continuity of the lifecycle is by
Core version only" (`trace-lane3.md` §6.2). An arrangement that leaves `status/wp_state.py` unchanged
(it is identical to RC9's) keeps that implicit lifecycle constant for running work. An arrangement
that changes the state type in place has to show that it does.

**The 59 open Missions, read with care.** They hold 304 work packages, and "Their last events span
2026-01 to 2026-11, so most are silently left, not ended" (`S/u1/02-recorded-use.md`, line 123
**[read]**). So "work in flight" is mostly work nobody ended, which is E5 and U-9, unmet under both
paths. That makes my continuity task lighter than the number suggests, and it is not a reason to be
careless: the truly active ones are not identified in any record I read.

**The recorded history.** 1,062 Missions and 78,652 log lines stay in place, in their form, read by
the fold (11), the typed store (12) and the old-format readers (13b), all retained. Nothing is
converted. The successor writes a different record for different undertakings, carrying a definition
reference. A reader that meets a row with no reference reads it as the 4.x built-in lifecycle. The
cost I accept: someone who wants one view over both kinds of history needs a reader of both, and that
reader does not exist.

**The machine interface.** `orchestrator-api` at contract 2.0.0 continues to serve incumbent Missions
unchanged; the Orchestrator and its suite (36) are unaffected. The successor does not inherit a
lane-named interface, so the Orchestrator cannot drive a successor undertaking until someone decides
it should. On the evidence that is acceptable: one consumer, eight verbs, "not a 4.x commitment yet".

**Current users.** They change nothing. What they run in the meantime: 4.0.x on the incumbent for
software delivery; for research, documentation and retirement, what they run today, which is an Op
(S0) or a supplied step list without units; from step 4, by choice, the successor.

---

## 9. What I take from the other path, and what it could not take from mine

**Taken from evolution, and my case is stronger for it:**

1. **The incumbent in service, in place, on its own tests.** My answer to "what do users run" is the
   evolution path's product.
2. **Share before extracting.** Assets 1, 2, 3, 10a, 14, 15 and 19 are used in place by both
   executors. Step 3 is an in-place change to Core's package layout that evolution would also make.
3. **The single door.** If the Architect chose evolution, X-A's finding about `prepare_transition` is
   where it should start, and my step 1 gives it the definition to put through that door.
4. **Landing left alone.** I take the tracer's counter-argument at its word: "The parts were debugged
   together; separating them discards the evidence that they work" (inventory row 17).
5. **Try the planner before writing a loop** (4a). X-B wrote its own without reading Core.

**What evolution could not take from mine:**

1. **An executor in which "no identifier decides" is true of all of it and can be checked.** From 835
   sites, evolution reaches that only by doing the replacement; every state before that has both
   machines in the same functions.
2. **Open questions answered once, visibly.** An adapted Core carries its silent answers to U-1 to
   U-11 unless each is unpicked from code, record and tests.
3. **A deletable step.** My steps 4 and 5 can be removed without touching a Mission. X-A's supplied
   records could not be read by the unpatched build.
4. **Assurance that starts at the boundary.** Evolution inherits an estate in which tests written
   that never reach the command line outnumber those that do about six to one (X-D's static scan:
   3,346 of 24,003 functions reach a CLI runner or subprocess at all),
   and architectural tests that hold the present structure in place.

---

## 10. Premortem

*It is December 2027 and this arrangement failed.* Method: Open Packs
`premortem-risk-identification`. I listed fourteen ways, rated each high, medium or low for impact and
likelihood (ordinal judgements, mine, unsupported by measurement), and give the three most likely of
the high-impact ones, then two unlikely and severe ones, as the tactic asks.

Failure list (impact / likelihood): the transition never ends (H/H); the same people are needed for
incumbent defects, RC10 and the successor (H/H); the contract gaps stay open and the executor invents
its notation (H/M-H); nobody uses the successor because research still runs as Ops (H/M); composed
capabilities bring the incumbent's assumptions back (M/H); Events does not open its names (H/M); the
boundary oracle is too thin and a guarantee regresses unseen (H/M); agents follow the wrong guidance
for the executor they are on (M/M); record-in-git incidents are met again (M/M); the Architect's
answers invalidate early definitions (M/M); the locked append is deleted at the write-service handover
(M/L-M); code-only rules are lost when the incumbent's path retires (H/L); a successor row reaches an
incumbent log (H/L); a pack-supplied guard script does harm (H/L).

| | Why it failed | Earliest observable sign | "When X, I will Y" |
|---|---|---|---|
| **1** | **The transition never ended.** The successor ran research and documentation; software delivery stayed; two executors were maintained by the people who could afford one | Step 6 is not scheduled within one release of step 5 finishing; or incumbent packages other than defect fixes change after the freeze | When either happens, put step 7 to the Architect as "close it or stop", and do not start another definition on the successor meanwhile |
| **2** | **The executor grew its own workflow language.** G1, G4 to G6, G8, G9 and G11 stayed open, so each definition needed keys only this executor reads (X-B had 34, and added two operators for one dependency rule). The incumbent's fault, names in code, returned as notation in code | The second definition (step 5) needs an executor change that the first did not; or a key appears that Charter's contract does not carry | When it does, stop at step 5 and take the list to the contract's owners before any further definition |
| **3** | **Nobody needed it.** Research went on running as Ops under authored procedures, as every recorded instance has; U-10 was answered "no executable definition needed" or never answered | The first real undertaking offered at step 4 is run as an Op instead, by choice | When that happens once, ask the Architect U-10 directly; if the answer is "none needed", stop and recommend keeping the incumbent as it is |
| *Severe, unlikely* | A successor-written row lands in an incumbent Mission's log, and the Mission is unreadable to nearly every command | Any shared write path between the two records in review | Refuse the change; routing is per undertaking, never per row |
| *Severe, unlikely* | A pack-supplied guard script, run with the performer's rights, damages a repository | Pack code enabled by default anywhere | Off unless granted, as X-B had it; trust is open in Wayfinder (S17a) and not mine to settle |

---

## 11. What evidence would change my mind

I would recommend evolution on any of these observations.

1. **Reachability.** A measured count showing that a supplied-lifecycle Mission, on the journey
   create, move, present, accept, land, reaches *tens* of the 835 sites and not hundreds; together
   with an adapted copy in which `accept` and `consolidate` complete for a supplied lifecycle without
   replacing the `Lane` type across its 58 importing files. X-A did not attempt either. This is the
   decisive test for both advocates and it is cheap beside either path.
2. **Step 1 fails as section 6 describes**: the software-delivery lifecycle cannot be stated without
   the incumbent's pipeline holding its meaning.
3. **U-10 is answered "no executable definition is needed"** for research and documentation. Then
   R13 has no real user this side of software delivery, and a second executor is novelty.
4. **The record stays routed in git branches by decision** (A-3 false), and landing stays as it is.
   Then, for software delivery, the incumbent is the only realisation in sight and a successor would
   depend on most of it.
5. **A transfer trial fails.** If the 72 scenarios, `tests/terminus` and the machine-interface tests,
   pointed at a second implementation, turn out to need the incumbent's builders and internals after
   all, reconstruction has no oracle and I would not start it.
6. **A-1 is refused**: if reconstruction must mean a separate product with its own command line, the
   continuity case in section 8 does not hold in the form I gave.

And one observation that changes the question for both: **Events' owners decline B-2.** Then neither
path can record a non-incumbent lifecycle through a released package, and the honest recommendation is
to keep the incumbent as it is and wait.

---

## 12. Bias check, in the direction each would push my side

| Bias | Where it could be working on me | What I did about it |
|---|---|---|
| Novelty (toward replace) | X-B looks clean because it met none of its class 2 or 3 problems. "0 of 175 identifiers" proves absence of names, "not absence of assumptions" (X-B §4.1) | I do not claim the successor is cheaper or nearer for software delivery, and I keep landing, upgrade and the store where they are |
| Confirmation | I measured source closures expecting small numbers | Two came out large and I report them: `core.dependency_graph` 128 modules, `status.event_log_merge` 52. Rows 23 and 25a changed from "copy the module" to "lift the functions" |
| Recency | Every experiment is one run, on one day, on a loaded machine, by delegates of one harness. X-A's 17 minutes and X-B's 22 are the freshest figures and the easiest to over-read, in either direction | I use neither as a cost. The 835 count is a count of references, not of work, as X-A says |
| Status quo (toward retain) | My own arrangement keeps the incumbent for software delivery indefinitely. That may be prudence, or status-quo bias wearing the other path's clothes | Named as the most likely failure (premortem 1), with a trigger |
| Sunk cost (toward retain) | Landing's 254 issue numbers invite respect | I keep landing because nobody extracted it and its boundary tests exist, not because of what it cost; the retention is conditional on A-3 |
| The yardstick itself | Only the incumbent has a record that can show a failing (yardstick §4). My "successor" column is promises | Marked "after step N", never "met" |

---

## 13. What I ran, read, and did not

**Ran** (read-only, in `S/post-merge/advocate-b-scratch/`, `HOME` set inside it):
`tools/closure_union.py` over `/home/user/open-kitty/core-b1/src` (outputs `out-closure-union.txt`,
`out-closure-union-narrow.txt`); a search of `src/kernel` for imports of `specify_cli`, `runtime` or
`mission_runtime` (none). My closure figures for assets 1, 3, 14 and 19 equal the inventory's.

**Read at source:** the commission page whole; the yardstick whole (Wayfinder copy); the capital
inventory (its first version whole, then the X-A and X-D entries and assets 38 to 41 after the update);
X-A, X-B and X-D records whole; the lead's re-run of X-A's journey (`S/x-a/lead-recheck/*.txt`);
`trace-lane3.md` sections 1 to 9; `prep/04-supplying-side.md` Part 3; `surviving-implementation.md`
"In short", sections 1, 2, 4 to 7; the handbook page on evolutionary assessment; the reference's
"Definition-driven execution" and "Work in flight" sections; Keystone D8 in the consolidated handover;
in Core: the WP07 lines named above, `runtime_bridge_cores.py` lines 780 to 796, the headers of
`kernel/event_log_append.py` and `status_lanes.py`, the imports of `core/dependency_graph.py` and
`status/event_log_merge.py`, `pyproject.toml` line 81.

**Read only by headline or search:** `trace-lane2.md` §1, `trace-lane4.md` §0, the two newest lead
checks, `S/u1/02-recorded-use.md` (the lines on open Missions).

**Not read:** `trace-lane1.md`; the rest of lanes 2 and 4; `prep/01`, `02`, `03`, `05`; `u1/01`, `03`
to `05`; the drafted `orchestration.md`, `supplying-side.md` (draft), `remediation-practices.md`,
`operational-viability.md`, `experiments.md`; `experiments/designs.md` (I took the criteria from the
records, which quote them); Wayfinder's ADR-0007 and ADR-0008 and the rulings of 21 December at their
own pages; Charter's ADRs; the Orchestrator and Events repositories. I ran no journey and no test.
Every claim about the incumbent's behaviour is from a record, and says so.

**Not independent.** Same harness, model family and brief as the lead and the tracers.

---

## 14. The two Open Packs tactics, as applied (`open-packs@d62f6a7`)

**`foundation/tactics/analysis/dialectic-research`.** Useful in three places. "Frame the claim as a
single falsifiable statement … name the decisive test" produced section 11 item 1, the reachability
count, which I would not otherwise have put first. "Each side rates its own findings … and names its
single most decisive fact" is why section 0 names one fact for and one against, and why section 2
carries a rating per consideration. "Steelman" disciplined section 5. Where it fell short:
(a) it assumes *one* proposition with one decisive test; an arrangement of forty dispositions has no
single claim, and I had to choose which claims to rate. (b) It has no place for evidence that binds
both sides equally (Events, the contract gaps): such evidence feels like support to whichever
investigator reads it, and the tactic does not ask for it to be set aside as non-discriminating.
(c) Reconciliation is the lead's step, so the tactic gives an advocate nowhere to say what it would
take from the other side; the brief had to add that. (d) Its warning against "Averaging" needs a
companion: two advocates told they may borrow can converge on the same hybrid, and agreement reached
that way is not corroboration. I suspect that has happened here and the lead should test it.

**`foundation/tactics/analysis/premortem-risk-identification`.** Useful for the "destructive mindset"
step, which produced "nobody needed it", a failure my own advocacy had not let me see; and for
"When X happens, I will Y", which turns a risk into a stop condition and is the form of section 10's
last column. Where it fell short: (a) high, medium and low are asked for with no basis required, which
sits badly beside the evidence rules here; I kept them ordinal and labelled. (b) "Top 5: 3 most
likely, 2 least likely" and the brief's "three most likely" differ; I gave both. (c) It asks for
"review checkpoints with assigned owners", which a delegate cannot assign. (d) It points to a "risk
identification assessment template"; I found a graph node of that name
(`packs/planning-analysis/drg/fragment.yaml`) and no template file by name search under `packs/`. Not
found is not the same as absent. (e) It is written for one plan. It does not ask for the premortem of
the *alternative*, so an advocate's premortem makes its own path look riskier than the one nobody
tried to sabotage. A symmetric step would fix that.

---

## 15. Questions for the lead

1. Is "the successor ships in the same product, beside the incumbent" (A-1) inside what the commission
   means by Option B? My continuity answer depends on it.
2. Could the reachability count (section 11 item 1) be commissioned before the comparison is written?
   It is the one measurement both cases turn on, and neither experiment made it.
3. The two advocates may have converged on a mixed arrangement by borrowing. If so, is the real choice
   left for the Architect the *end state of software delivery*, and should the comparison say that
   instead of "A or B"?
