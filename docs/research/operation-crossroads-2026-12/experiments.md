---
okf_version: "0.2"
title: "Operation Crossroads: the experiments"
description: "Five small scratch experiments, each with a hypothesis and exit criteria written before it ran, and what each did and did not show. Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, crossroads, experiment, executor, events, verification]
related:
  - research/operation-crossroads-2026-12
  - research/operation-crossroads-2026-12/supplying-side
  - research/operation-crossroads-2026-12/needs-and-definition-semantics
  - research/operation-crossroads-2026-12/comparison
audience:
  - profile: architect
    guidance_text: What each experiment was allowed to show, what it showed against criteria fixed beforehand, and what it cannot support. None is a design or a prototype to continue.
  - profile: kitty-maintainer
    guidance_text: The experiments ran in scratch copies and changed no repository. Their code is kept as probe files so that a result can be re-run or challenged.
  - profile: software-engineer
    guidance_text: Read the "not shown" line of each experiment before using its numbers. A spike that works is not a measure of what a product costs.
---

# Operation Crossroads: the experiments

*Research evidence, 21 December 2026. Five experiments, run in scratch space by
delegates of the research session. Each has a hypothesis, a budget and exit
criteria that were written before it ran. Nothing was installed over the
released CLI, and no repository was changed. This is not architecture and not
a decision, and no experiment is a design.*

The commission allows "small, isolated technical experiments where they would
materially improve the quality of the decision", and sets two tests: "An
experimental successor need not reproduce the incumbent system's complete
feature set", and "an adaptation experiment should demonstrate meaningful
progress towards the intended architecture, rather than merely showing that
the existing system can be modified"
([commission](./commission.md#the-commission), section 6).

The designs follow Open Packs' procedure `spike-timebox-policy`
(pack `planning-analysis`, 3.14.0): a falsifiable hypothesis, a fixed budget,
exit criteria fixed in advance, and a recorded outcome whether the spike
succeeds or fails. The designs as first written, with the notes added after
runs, are kept unchanged as a probe file
([experiment-designs.txt](./probes/experiment-designs.txt)).

| | Experiment | Tests | State |
|---|---|---|---|
| [X-A](#x-a-adaptation) | Adaptation | Whether the surviving Core can take a lifecycle from a definition with a local change | Done. Inconclusive, with one refuting clause met: the loop itself encodes the software sequence |
| [X-B](#x-b-selective-reconstruction) | Selective reconstruction | How small a definition-driven executor is, and whether Core's valuable parts can actually be reused by it | Done. All three definitions ran. The reuse half is not confirmed as written (1 of 4) and not refuted; by the criterion's intent, 4 of 4 |
| [X-C](#x-c-the-events-seam) | The Events seam | Whether released Events can record facts for a lifecycle that is not the incumbent's | Done, both sides. Refuted for facts that carry a state; inconclusive for step-level facts |
| [X-D](#x-d-verification-assets) | Verification assets | How much of Core's test estate asserts a guarantee at a boundary a successor would also have | Done. Inconclusive: 11 of 90 sampled tests |
| [X-E](#x-e-how-many-name-keyed-places-a-journey-reaches) | Reach of the names | How many of the name-keyed places a complete journey executes | Done. "Tens" not met; "most" met by 23 places under the rule fixed before the run, by 8 under direct measurement, and not without the table bodies. Used as description only |

**The baseline.** Everything run against Core used its `main` at
[`e7ad884e`](https://github.com/open-kitty/spec-kitty/tree/e7ad884e81fc68688d7131fc9a81c4669f154c2f)
(called B1 in the records), in scratch copies.

**The criteria were the weak part of the method.** Fixing them in advance did its job:
nobody could reword them after seeing a result. But in four of the five experiments a
criterion turned out to be badly posed or badly handed over. That is a finding about this research's own
method, and the lead wrote the criteria.

| | What was wrong with the criterion |
|---|---|
| X-A, twice | "Touch points" does not say whether it counts the places a change edits or the places that go on deciding by name. "Failing tests are mostly structure-assuming" presumes that the change breaks tests. As a result the three outcomes do not exclude each other |
| X-B, twice | "Under ~1,500 lines" does not say what it counts. "An import closure that excludes `specify_cli.cli`" names a package, where the concern was the command surface |
| X-C, once | The lead's design and the delegate's own criteria name the middle case differently |
| X-E | The two conditions were clipped from longer ones; the base differs from the advocates'; the lower threshold could not be reached; and "its line executed" has two readings with the threshold between them |

Each outcome below is reported against the criterion *as written*. Where a second
reading exists, both are given and neither replaces the other. X-D's criterion could be
applied, but its result depends on what "fixture changes only" is taken to mean, and
those readings are given too.

**Two rules applied to the first four.**

- *Equal budgets.* X-A and X-B have the same budget, two hours of a delegate's
  work each, so that effort spent does not favour either path. Time is the
  delegate's wall-clock, which is not a person's hour; the two are compared
  only with each other. *Added after the runs:* the budgets were equal and the time
  spent was not; see [the closing section](#the-budgets-as-spent).
- *The same inputs.* X-A and X-B run the same three undertaking definitions
  ([supplying side](./supplying-side.md#2-the-experiment-inputs-three-undertaking-definitions)). Both read
  the lifecycle and guards from pack files, because no Charter read serves
  them. Both therefore test an executor, not the Charter seam. *Added after the runs:*
  they did not run the same share of each definition. X-B ran from the whole joined
  document. X-A ran the Mission Type as the contract allows it, plus the lifecycle and
  its guards; its step sequence stayed a list.

**After the Architect's disposition of 21 December.** "Do not redesign or
implement the successor FSM during this assessment"
([as relayed](./commission.md#the-architects-dispositions-of-21-december-as-relayed)).
X-B's first phase had already run. The research session disclosed that to the
dispatcher, held the experiment to its pre-registered second phase, and
reports its notation as evidence of what a definition must be able to say. It
is not proposed for continuation.

## X-C: the Events seam

The full record is on the [supplying side](./supplying-side.md#4-experiment-x-c-can-released-events-record-a-non-incumbent-lifecycle).

- **Hypothesis.** "Released Events can record progression facts for a lifecycle
  whose states and moves are not the incumbent's, with its record-level
  guarantees intact."
- **Budget.** One hour; about ten minutes used.
- **What happened.** [Run] Released Events 12.0.0 refuses state names outside
  its ten on every durable path that carries a state: the payload model, the
  conformance validator, the ledger append and both reducers (*refined by
  [the Core side](#x-c-the-core-side): true of raw rows, not of rows already parsed*). It accepts and
  folds step-level facts with free-text step names, with no continuity check,
  no work-unit identity and no outcome. Its envelope, ordering, deduplication
  and merge primitives are lifecycle-neutral, but its one durable append
  refuses any event type outside a closed registry. An unreleased 13.0.0
  checkout gave the same results.
- **Outcome.** The delegate wrote its exit criteria before the first run and
  called this case *partial*. The lead's design, written earlier, has no
  "partial": by its wording the result is *refuted* for facts that carry a
  state (every durable write path validates against the closed list) and
  *inconclusive* for step-level facts (a path exists and loses a record-level
  guarantee). The observations are the same under both. The difference is a
  flaw in how the criteria were handed over, and is recorded as such.
- **Not shown.** The JVM write and read services were read and not run. Whether
  Core's surviving write path goes through them is for the Core side of this
  experiment. *Answered there: it does not.*

### X-C: the Core side

Run after the merge, as part of the trace of Core's operational state. Record:
[state, Events and recovery](./evidence/trace-state-events-recovery.md), sections 3 to 5
and 8. Transcript:
[xc-transcript.txt](./probes/trace-state-events-recovery/xc/xc-transcript.txt).

- **Design.** 45 minutes, to see "where Core asks Events' validator anything, and what
  Core would stop calling". The time was not recorded apart from the rest of the trace.
  No separate criteria were written for this side.
- **Core refuses first.** [Run] A move to a state named `investigating` was tried through
  `move-task`, `status emit` (each with and without force) and `orchestrator-api
  transition`. Core refused all five attempts before calling Events, and the log was
  unchanged. The last one ended in a raw traceback instead of a structured error.
  Supplying a Mission Type that names a lifecycle is refused by name
  (`MISSION_DEFINITION_UNSUPPORTED_FIELD`).
- **One foreign row blocks the Mission.** [Run] With one such row appended by hand,
  nearly every command refuses or crashes, including commands about the *other* work
  package. The repair command refuses it too. A row with known names that is not a legal
  move behaves the other way: every reader accepts it, and only `status validate`
  reports it.
- **No Events service is on the path.** [Read] Core's own Python writes the log. The port
  for another writer has no binder in the source, and no write service is pinned.
- **What Core asks Events.** [Read] Two things that matter here. Events' *fold* decides
  every work-package state Core reads. Events' *legality* check decides one thing:
  whether `move-task` marks a backward move as forced. It never refuses a move.
- **How far the two already disagree.** [Run] Their edges are the same; the rules round
  them are not. Of 32,107 moves in Core's own 863 logs, Events' published transition
  contract would not accept 7,458 (23%). Most of these (6,743) are moves whose
  evidence only lacks one key. All 863 logs fold all the same.

**What this refines.** The Events side reported both forms of Events' fold as closed on
names. That is right for `diary.reduce`, which takes raw rows and is the only one of the
two that its script called. It is wrong for `reduce_parsed`, the inner fold, which takes
rows already parsed and checks no names (*which of Core's decisions rest on it is corrected
below*). [Run] Given Core's own row
objects with the states `investigating` and `accepted`, it folded them to `accepted`; the
raw form refused `investigating`. The lead's scribe repeated the probe for this page,
with the same result. What is closed is the parser in front and the summary behind, on
both sides. The probe is three rows, two of them with foreign names: it shows that the
logic is open, not that a second lifecycle works.

> [!IMPORTANT]
> **Correction, 21 December.** An earlier version of this section said that `reduce_parsed` "is
> the one Core calls for its decisions". That is too strong. It stands under
> [`specify_cli/status/reducer.py::reduce`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/status/reducer.py)
> and what calls that: moves and claims, the board, `next`, and parts of the lanes and
> consolidation code. `materialize_snapshot`, in the same file, goes through the name-checking
> `status.reduce`, and decisions read its result too: what was approved at landing
> ([`specify_cli/consolidation/reconciliation_claim.py::build_approved_wp_set`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/consolidation/reconciliation_claim.py)),
> review evidence
> ([`specify_cli/consolidation/wp_evidence.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/consolidation/wp_evidence.py)),
> attestations, the Orchestrator's consolidation and the upgrade guard. So the open fold does
> not stand under Core's decisions as a whole **[Read]**. The statement came from the
> [state trace](./evidence/trace-state-events-recovery.md), section 4.1, which overstated it;
> the evidence page keeps it as returned. A verifier found it. The outcome of X-C is unchanged.

- **Outcome, both sides together.** Unchanged against the design's wording. *Refuted* for
  facts that carry a state: every supported write path checks a closed list, and Core's
  list refuses before Events' does. *Inconclusive* for step-level facts. An inner function
  that folds foreign names is not a path that appends them or reads them back.
- **Not shown.** Removing Events' list would not by itself admit another lifecycle, since
  Core has its own. No Events package with a changed list was built, and the record's
  statements about what would then break are inferred. X-A met the same wall from inside
  Core and patched it in memory ([below](#what-was-forced-disabled-and-made-by-hand)).

## X-B: selective reconstruction

The full record, with every observation and forced choice, is an
[evidence page](./evidence/x-b-record.md). The code is under
[probes/x-b](./probes/x-b/).

- **Uncertainty.** How small an executor shaped as Keystone D8 describes is,
  what it needs that only the incumbent has, and whether the incumbent's
  valuable parts can actually be reused. Operation Clockwork's opposed reviewer
  held that "reusable" had been read from coupling and never tried.
- **Hypothesis.** "A generic loop that interprets a supplied definition (steps,
  progression, lifecycle, guards as declared conditions, completion) and
  records facts through Events can run all three definitions in under ~1,500
  lines of new code; and at least three of these incumbent capabilities can be
  used by it through import or a thin adapter, without importing the CLI
  package: definition freeze and digest, the dependency graph,
  worktree/workspace allocation, the status/event store."
- **Budget.** Two hours across two phases. Phase 1 used about 22 minutes, a
  follow-on (phase 1b) about 7 and phase 2 about 23, by the delegate's clock: about 52
  of 120.

### Phase 1: what ran

[Run] An executor that takes one definition document and runs it, a stand-in
ledger and a registry of capabilities: 1,006 lines together at the end of
phase 1 and 1,130 after phase 1b. With the definition-specific hosts it is
1,469 lines, and with scenarios and tests 2,791.

- All three definitions ran to their own outcomes: `merged`, `published` and
  `liability-absent`.
- No identifier from any definition appears in the executor: a check harvests
  175 identifiers from the three definitions and finds none in its source. A
  second test runs two definitions with invented, disjoint vocabularies. The
  executor does hard-code the experiment's notation (34 keys and 7 condition
  operators at the end of phase 1).
- Scenarios covered a loop in each non-control definition, a guard that refuses
  and then passes, an illegal move refused, an attributed override, a process
  killed mid-step and resumed from the record alone, a definition file changed
  after establishment (the run continues on the recorded definition and reports
  the difference), and a damaged record.
- Pack-supplied guard code runs only where the host grants it; otherwise the
  executor refuses with the reason. Whether such code is trusted is an open
  decision in Wayfinder.
- The lead re-ran the identifier check and the tests: both pass (39 tests after phase 1b; no
  transcript kept). A verifier later re-ran the identifier check: 0 hits against 175.

### Phase 1: what it could not do as written

These are the experiment's most useful output. Each is evidence about what a
definition must be able to say; the
[needs page](./needs-and-definition-semantics.md#8-unresolved-requirements-in-one-place)
carries them as unresolved requirements.

| Observation | What it bears on |
|---|---|
| The software-delivery control was refused as written: two of its keys are prose. It ran only after an operator's explicit acceptance of them was recorded | What a definition may leave to prose |
| The control could not run rework: its review step sends a unit back to work, and its progression has no way back to the step that does the work | Whether the step position belongs to the undertaking, to each unit, or to both (U-1) |
| No definition gave an executable statement of a dependency. Under "ready means done" a dependent unit can never start | How a definition declares a dependency and what satisfies it (U-2) |
| A loop that advanced at first satisfaction silently skipped an optional move | When a step is finished (U-3) |
| 18 of the control's 27 lifecycle moves are performed by no step, among them every block and cancel | Moves that belong to no step (U-4) |
| The control needs five built-in guard meanings that exist nowhere in the definition. In the spike they are the delegate's reading of five names, in the host | Where a built-in condition's meaning lives (U-7). The incumbent's concepts moved; they did not vanish |
| After an override straight into a terminal state, the control closed as `merged`, while the retirement definition refused, because it re-checks absence at completion | Completion over facts about the world, not only over states |

The delegate lists twenty such points in its record.

### Phase 1b: rework and dependencies

On the delegate's own copies of the control, never on the supplied files:

- **Rework, both readings.** With one step position for the undertaking and a
  declared way back (the same notation the research definition already uses),
  rework ran with no change to the executor; the whole undertaking shuttles
  between the two steps. With a position per unit, it needed one new key and 33
  lines; units keep their own pace.
- **Dependencies.** A two-key declaration (which field names a unit's
  dependencies, and in which states a dependency counts as satisfied) cost 74
  lines. The executor then computes what is available: the dependent waits and
  proceeds with no refusal recorded. A cycle cannot be refused when the
  undertaking is established, because units do not exist yet; it is refused
  when they would be recorded.

Neither reading of the step position is recommended here.

### Phase 1: outcome against the criteria

- "All three definitions run to their own terminal outcomes": met, with the
  qualifications above.
- "Under ~1,500 lines": the criterion did not say what it counts. That is a
  flaw in the criterion as the lead wrote it. The three counts are given above
  and it is called neither met nor failed.
- The refuting condition, "the loop needs incumbent-specific concepts to be
  useful": not observed in the executor; observed in the host, as the guard
  meanings.
- The reuse half was left to phase 2, so the hypothesis was open at this point.

### Not shown, even where it worked

The delegate's own table against the provisional capability list: 10 of 24
demonstrated (7 of them in part or with stand-ins), 5 trivially, 9 not
attempted. Missing entirely: concurrency and locking, real places to work,
agent-facing command surfaces, repair of a damaged record, upgrade and
migration, consultation of Charter, review independence, delegation. Its
performers are cooperative scripts written by the same delegate; nothing ran
concurrently. The delegate's estimate, which it labels unsourced, is that the
spike is "a few per cent of the work of a successor … not a tenth". Take the
shape of the loop and the list of forced choices from it, not a cost.

### Phase 2: what ran

Five parts of Core were put under the phase 1 executor, which was not changed. Four were
named in the design. The fifth, the meaning of the built-in guards, was added after phase 1
because the control cannot run without it, and it is reported apart. Core was installed as
a built package in a clean environment. Each part sits behind an adapter that patches the
executor from outside. The adapters and outputs are in
[probes/x-b/phase2](./probes/x-b/phase2/).

"Closure" is what loads when the part is imported on its own: modules and lines of Core's
own code, out of 372,964 lines. The lead re-measured all five closures and got the same figures (no
transcript kept). All [Run].

| Part | Adapter | Closure | What happened |
|---|---|---|---|
| 1. Definition freeze and digest | 65 lines | 176 modules, 61,921 lines | Works, for the Mission Type part only. Lifecycle, guards and extension keys are refused by name. Its digest covers the prompt files, which phase 1's stand-in missed |
| 2. Dependency graph | 48 lines | 162 modules, 58,358 lines | Cycle, ordering and dependants work with any ids. Readiness is written over Core's state names: in another lifecycle a dependent unit would wait for ever |
| 3. Worktree allocation | 76 lines | 330 modules, 122,387 lines | Works, also for retirement's units. It keeps a place that holds uncommitted work and refuses to reuse it. Unasked, it installs two git hooks and leaves branches in the caller's repository |
| 4a. Locked append (`kernel`) | 32 lines | 8 modules, 2,036 lines | Works as it is. Eight processes raced: the stand-in recorded 107 forks in 300 rounds, this none in 60. Its own header calls it interim |
| 4b. Status store and fold | 52 lines | 161 modules, 57,902 lines | Control: the same states as the executor's own. Research and retirement: every move refused (`'proposed' is not a valid Lane`) |
| 5. Built-in guard decisions (apart) | 59 lines | 161 modules, 57,902 lines | Callable, for the control only. The facts they decide on are gathered inside Core's pipeline and commands and were faked here. Running them showed three requirements the control does not state |

Every module under `status` or `core` brings the same floor of about 160 modules, because
importing one runs its package's start-up code.

### Phase 2: outcome against the criteria

The criterion: "≥3 of 4 reuses work with an adapter of < ~100 lines each and an import
closure that excludes `specify_cli.cli`". All four work behind an adapter of under 100
lines, the fourth for another lifecycle only in its layer 4a.

| Reading | Count | What it says |
|---|---|---|
| **As written:** the closure excludes `specify_cli.cli` | 1 of 4 (the locked append) | *Not confirmed.* *Not refuted* either: all four work and none takes most of the package (the largest takes a third). Nor is it the design's "2 of 4", inconclusive |
| **By its intent:** no command surface is loaded | 4 of 4 | What loads from `specify_cli.cli` is four helper modules, 456 lines, for a console and a step tracker. No command module and no command-line application loads |

The second reading was not fixed in advance. It stands beside the first and does not
replace it. The size half stays as phase 1 left it: neither met nor failed. "Works" means
works for the control wherever the table says so.

### Phase 2: import, copy, or knowledge

A closure is the cost of depending on Core as installed. It is not what a copy would carry.
The author of the [capital inventory](./capital-inventory.md) later measured that second
figure, "by source", for some parts. For the definition reader it is 5 modules and 1,386
lines, against 176 and 61,921 by import. For the dependency graph the inventory gives no
figure by source and repeats the record's estimate: about 150 lines of neutral algorithm.
It has none for the allocator or the locked append.

The record's own reading [interpretation; no copy was run]:

| Part | What the evidence favours |
|---|---|
| Definition record | Import or copy, and keep what it knows |
| Dependency graph | Copy the graph functions. Keep the readiness rule as knowledge: approved counts as satisfied, or chains inside one Mission deadlock |
| Worktree allocation | Import if Core may be a dependency; otherwise knowledge and tests |
| Locked append | Import, or copy the `kernel` package |
| Status store and fold; guard decisions | Knowledge and tests only |

**Not shown by phase 2.** That these parts are stable to depend on: they are internal
modules, two adapters call private names, and one part is due for deletion. That copying
works. Anything about Core's own transition path, which was not called. Every adapter was
written by the author of the executor it serves.

## X-A: adaptation

The full record is an [evidence page](./evidence/x-a-record.md). The change is one patch,
[x-a.patch](./probes/x-a/x-a.patch), with instructions for repeating every step
([README.txt](./probes/x-a/README.txt)). Nothing in it is proposed for merging.

- **Uncertainty.** Whether the surviving executor can be moved economically towards a loop
  that holds no preconfigured undertaking, or whether its assumptions reach too far. Operation
  Clockwork read the coupling and never attempted a change.
- **Hypothesis.** "In the merged post-Saving Grace Core, the work-package
  lifecycle's states, moves and guards can be supplied by a definition instead
  of by code, with a change confined to the lifecycle module and its direct
  callers (on the order of tens of touch points, not hundreds), such that the
  architectural-research definition's work units run through the existing
  `next`/move machinery without a step named `implement`."
- **Confirms:** the research definition's unit completes its own lifecycle
  through Core's machinery; touch points are local (about 40 sites in about 10
  modules at most); failing tests mostly assume structure.
- **Refutes:** state or step identifiers are load-bearing across many modules,
  so that the change does not converge within the budget; or the loop itself
  encodes the software-development sequence.
- **Inconclusive:** it converges for states and moves while guards and actions
  stay bound to code, or the count sits between the bounds.
- **Budget.** Two hours; about 79 minutes used, by the container clock. The adaptation
  itself ended at 27 minutes. The rest was comparison runs, tests and the record.

### X-A: the unmodified baseline

[Run] B1 accepts all three Mission Types and takes step names, order and blocking files from
them. A `work-unit/` folder with a lifecycle and guards is copied along without comment
and never read. With work units present, B1 leaves the definition:

- For a research Mission whose definition has no such step, `next` issues `action:
  implement` for the first unit, and goes on doing so at every call.
- Every supplied state is refused (`Invalid lane 'investigating'`).
- A step that is merely *named* `design` cannot be left until a file `plan.md` exists,
  whatever the definition declares. Core holds a table of such rules keyed on step names.

The lead repeated the research journey on both builds with the same shape of result:
[unmodified](./probes/x-a/lead-recheck/b1-journey.txt),
[changed](./probes/x-a/lead-recheck/xa-journey.txt).

**The count.** By syntax tree over 961 source files, 835 places in 125 files and 34 modules
decide or refer by an unambiguous state, step or Mission Type name; with ambiguous words
("review", "done"), 1,122 ([enumeration](./probes/x-a/enumeration.txt)). Only 14 name a
Mission Type. This counts references, not work: how many a Mission with a supplied lifecycle
can reach was not measured.

### X-A: the change, and what then ran

A new module of 265 lines reads a lifecycle and its guards from the Mission's recorded
definition and decides a move from them. It names no state, move, guard or Mission Type.
Existing code was changed only where a supplied state would otherwise be refused. The patch
touches 12 files, adds 507 lines and removes 6. It has 19 diff hunks, counted as lines
beginning `@@` in the kept file: 18 in the 11 existing files and one for the new module.
(The record says 20 for the adaptation and 2 more for a measurement mode. That is the count
in the existing files when the same change is printed without context lines.)

[Run] The first unit completed the research lifecycle 17 minutes after the start, about seven
after the first edit. In the full journey:

- One line of inquiry went `proposed → investigating → challenged → investigating →
  challenged → accepted`; the other ended `rejected`.
- Both guards decided, from the pack's own scripts: a move was refused for want of an
  evidence note, another for want of an opposed review.
- The retirement definition then ran its own lifecycle with **no further code change**.
- `next` walked the research definition's own steps to the end.
- The control's transcript was the same as before, but for commit ids.

### What was forced, disabled and made by hand

| | |
|---|---|
| **Forced** | The two closed state lists in the released Events package were patched in memory, and Core's own list opened the same way. A build without that patch can neither write these records nor read them. No adaptation could ship it |
| **Disabled** | The ownership gate, which refuses a move by anyone but the unit's holder. The research definition needs a second performer. Nothing replaced the gate |
| **Made by hand** | The `work-unit/` folder convention, since the contract has no field that ties a lifecycle to a Mission Type. Also everything that makes a unit a "work package" to Core: `WP01` ids, a `spec.md`, a `tasks.md`, requirement references, owned files |
| **Routed round** | The function in `next` that turns unit states into `implement` or `review`. It returns nothing when a lifecycle was supplied |

### X-A: where it stopped

[Run] Past the move, everything still decides by name, and for supplied states it is wrong
or refuses:

- The board shows two units in total and none in any column. The snapshot's summary is nine
  zeros, and so is the machine interface's.
- `status validate` fails the log, for "illegal transition genesis -> proposed".
- Acceptance, review and consolidation refuse.
- A Mission was reported complete while its units were still open: nothing ties the steps to
  the units.

None of the 835 places was removed. After the change there are 837.

### X-A: the tests

- **With the change as built.** 9,473 tests passed. One failed because of the change, on a
  rule about which module may import which: structure, not a guarantee. Two failures and 366
  errors occur on unmodified B1 as well. No existing test supplies a lifecycle, so these runs
  say only that the incumbent path was not disturbed. The new path has no tests.
- **A measurement mode, not in the design.** Core's own nine states were read from Open Packs'
  `work-package` lifecycle file instead of from code. Of 2,889 tests collected, 7 were skipped,
  2,882 ran, and 50 then failed or errored
  ([classification](./probes/x-a/testruns/table-mode-classification.txt), one reader's): 46 for a broken
  guarantee, 2 for assumed structure, 2 aggregates. In 23 the code refuses something the file does
  not declare: these are the gaps in the file. In the other 23 the file names a different condition
  from the one the code applies, and the experiment's own binding of guard names is partly
  responsible. The file is not yet a complete statement of the lifecycle it describes
  ([supplying side](./supplying-side.md#what-x-a-met-of-these-gaps)).

### X-A: outcome against the criteria

| Clause | Finding |
|---|---|
| Confirms: the unit completes its lifecycle through Core's machinery | Met for the moves, with one forced step and one gate disabled. Not met for what follows them |
| Confirms: touch points are local | **As edits**, met: 18 hunks in 11 existing files of 4 modules, and one new file. **As dependence**, not met: 835 places in 34 modules, none removed |
| Confirms: failing tests mostly assume structure | Met literally, by one failing test that never reaches the new path. In the measurement mode, 46 of 50 are guarantees |
| Refutes: load-bearing across many modules, so that it does not converge | The premise is met. The consequence is half met: the moves converged; display, acceptance, review and consolidation were only observed |
| Refutes: the loop itself encodes the software sequence | **Met**, on unmodified B1 |
| Inconclusive: states and moves converge, guards and actions stay in code | Met in part. Guards that a pack supplies as scripts are not bound to code; built-in guards are. Actions were not touched |

Clauses of all three outcomes are met at once. The delegate's verdict is **inconclusive, with
the second refuting clause met**. In its words, "confirms" would "count a parallel path,
with a patched dependency and a disabled gate, as an adaptation", and "refutes" would
"ignore that the lifecycle seam itself is narrow and was crossed in 17 minutes".

### X-A: the commission's test

The commission asks for "meaningful progress towards the intended architecture, rather than
merely showing that the existing system can be modified". The delegate's two lists,
shortened:

| Closer, in the scratch copy | Not closer, or further |
|---|---|
| A lifecycle recorded with the Mission decides its units' moves | Core infers meaning from names wherever it did before. A second path was added beside the first |
| The states are the definition's: five names, then five others, with no code change between them | Open state names in the record were reached only by defeating Events' check in memory |
| A guard is declared by the definition and carried out by a script it supplies. The executor has no name for it | A recorded move does not say which definition or lifecycle it belongs to |
| Core decides before anything is written, and the log records the outcome | `status validate` still judges past moves against the code's own table |
| | Steps, completion and actions were not touched |
| | Review independence is weaker for the supplied lifecycle than for the incumbent one |

The change also makes some things worse: a record written under it is unreadable to the
unpatched build, and a state declared by one Mission becomes admissible to every Mission in
the same process [the second is inferred].

**What a real adaptation would still have to do**, by the delegate's list:

1. Get an Events release whose durable paths accept open state names and a reference to the
   definition.
2. Replace the closed state type, or make every summary that iterates over it aware of the
   lifecycle.
3. Give the code that asks "what is this state?" a lifecycle to ask it of.
4. Tie steps to units: which step makes which move, when a step is finished, when the
   undertaking is complete. The contract does not carry these yet.
5. Take the identity and required files of a unit from the definition.
6. Derive the board, progress and machine interface from the supplied states.
7. Say what a terminal state means to acceptance, review and landing.
8. Migrate existing logs and recorded definitions.
9. Check the recorded definition whenever it is read.
10. Complete the control's lifecycle file, or lose 23 tested refusals and break the review
    verdicts.
11. Write tests for the supplied path.

**Not shown.** That the whole executor is definition-driven, or that Charter can supply the
definition. Coordination branches, separate worktrees, concurrency, recovery and upgrade were
not run with a supplied lifecycle.

## X-D: verification assets

The full record is an [evidence page](./evidence/x-d-record.md), with every sampled test and
its class; the same table is kept [as a file](./probes/x-d/table.txt).

- **Uncertainty.** How much of Core's test estate is recoverable capital, and how much
  preserves the incumbent's structure.
- **Hypothesis.** "In a stratified sample of the merged Core's tests, at least
  a third assert behaviour observable at a boundary a successor would also have
  (CLI contract, record contents, lifecycle guarantees), and would transfer
  with fixture changes only."
- **Confirms:** at least a third. **Refutes:** fewer than a tenth.
  **Inconclusive:** between. Reported per stratum.
- **Budget.** 90 minutes; about 58 used.

**What ran.** Nine areas of the estate hold 24,003 test functions. Ten from each were drawn with
a seed fixed before any was read. Each was read with its helpers and classified by one reader.
All of them pass unbroken. Then nine breaks were planted. 90 tests are indicative, not a
measurement, and ten in one area are a pointer, not a rate.

### X-D: outcome against the criterion

**Inconclusive as written: 11 of 90 (12%; 95% interval about 7 to 21%).** That is just above
the refuting line. The confirming third lies outside the interval.

| What happens to the test | Count of 90 |
|---|---|
| Transfers with fixture changes only | 11 |
| Asserts something a successor would also owe, but acts through Core's internals. The sentence survives and the test is rewritten | 37 |
| Does not transfer | 42 |

| Area | Functions | Transfers | Rewrite | Does not |
|---|---|---|---|---|
| Status and lifecycle | 2,426 | 0 | 6 | 4 |
| Lanes and worktrees | 2,152 | 0 | 4 | 6 |
| Consolidation and acceptance | 4,040 | 1 | 4 | 5 |
| `next` and definition intake | 1,976 | 0 | 3 | 7 |
| Upgrade and migration | 2,323 | 3 | 5 | 2 |
| CLI contract | 6,752 | 3 | 5 | 2 |
| Machine interface | 355 | 4 | 6 | 0 |
| Events and store | 1,653 | 0 | 4 | 6 |
| Architectural | 2,326 | 0 | 0 | 10 |

**How far this depends on a reading.** Counting six "thin" tests, which make one internal call
over an on-disk format, gives 17 of 90, still inconclusive. Counting every test whose
assertion survives gives 48 of 90, which would confirm; but that is not what was hypothesised.
In the other direction, "a successor" was taken to mean another implementation of the same
commands, records and machine interface. For one that changes those, 5 of 90 remain.

**A second method agrees.** A scan of all 24,003 functions finds 3,346 (14%) that reach a
command line at all.

Only 29 of the 90 bear on a requirement or guarantee that the
[yardstick](./needs-and-definition-semantics.md) names.

### X-D: the planted breaks

Eight sampled tests, nine breaks, each one edit and then reverted. The tests were picked because
they assert or claim a guarantee, two of them on suspicion, so this is not a sample of the
estate. Edits: [breaks.py](./probes/x-d/breaks.py); results:
`x-d/breaks.log` in [the archive of transcripts and logs](./probes/transcripts-and-logs.tar.gz).

| What was broken | Sampled test | Others run beside it |
|---|---|---|
| Work may be sent back with no reason | Fails | 4 fail |
| A damaged log entry is skipped | Fails | 18 fail |
| A run in flight is re-planned from the Mission's recorded definition, not from the copy taken at its start | Fails | **None of 129** |
| A failed upgrade keeps the new version stamp | Fails | 4 fail |
| The implementer approves their own work | Fails | 16 fail |
| `next` opens a network connection | **Passes** | None of 172 |
| A bare `next` calls the function that records an advance | Fails | None of 185 |
| A bare `next` really advances the run | **Passes** (the same test as above) | 2 fail |
| Out-of-date review evidence is accepted | Fails | 34 fail |

Six of the eight failed on the break of what they claim. One is vacuous:
[`test_offline_no_network`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/tests/next/test_runtime_bridge_unit.py)
asserts only that a decision comes back (`decision.kind in ("step", "terminal", "blocked")`),
which the lead checked at source. One watches a private call and not the guarantee it is named
for.

### X-D: what else it found

- **The best asset was outside the draw.** [`tests/scenarios`](https://github.com/open-kitty/spec-kitty/tree/e7ad884e81fc68688d7131fc9a81c4669f154c2f/tests/scenarios)
  holds 72 plain-language scenarios in 21 feature files, which drive the installed command.
  They are not Python tests, so the population left them out. They were counted and read in part, not
  run.
- **Fixtures reusable as they are.** They import nothing from the product and need at most a changed command name: a whole
  Mission driven through the command line (`tests/_support/default_mission_journey.py`); two
  people and a remote (`two_clone.py`, `git_env.py`); a probe that kills the process at a named
  git step (`tests/terminus/kill_point_support.py`, which needs a Mission builder that does import
  the product); old and damaged records
  (`legacy_mission.py`); a small valid definition; and a table of 2,057 cases of the incumbent
  lifecycle, `tests/status/fsm_parity_baseline.jsonl`, for a software-delivery definition.
- **The register of removed tests is an index, not a specification.** Saving Grace's pull request says
  that each entry names "the guarantee, its consumers and the consequence of removal".
  [`removed_tests.json`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/tests/architectural/data/removed_tests.json) has
  1,973 entries. 51 contain all three of those words, by a word search the lead repeated. In a
  sample of 20, 12 of the removed files had held a guarantee, one of them small; the entry said so usably for 3
  and in part for 3 more. For two of the 12 the delegate found no home at all.
- **The yardstick names no confidentiality guarantee, although Core tests one.** A sampled test
  asserts that personal data and session times never reach the log. The delegate's
  observation: this is supported today and "could be dropped without anybody deciding to".
- **The knowledge is worth more than the tests** [the delegate's reading]. 37 of the 90 carry
  something written nowhere else that it met, usually an incident and the circumstance behind
  it. Nine of those are in tests that do not transfer.

**Not shown.** That any test does transfer: no second implementation was at hand to run one
against. The line between "rewrite" and "does not" is the softest; moving the doubtful cases
leaves the 11 unchanged.

## X-E: how many name-keyed places a journey reaches

*Added late on 21 December, after both advocates reported. Its author is the author of
X-A. It measures; it changes nothing.*

**Why it was run.** X-A counted 835 strict places where Core decides or refers by a state, step or
Mission Type name, by reading the source. Nobody had measured how many a journey
executes. Each advocate, blind to the other, named that figure as evidence that would
change its mind, in opposite directions.

**The criteria, as written before the run**
([design](./probes/experiment-designs.txt), last section). The deciding figure is the
state-keyed places inside function bodies that the complete software-delivery journeys
reach on the unmodified merged Core. Fewer than 100 would meet Advocate B's condition
("tens, not hundreds"). More than half would meet Advocate A's ("most"). Anything between
meets neither.

**The criteria were flawed in four ways, recorded before the finished result was read.**

- The two conditions were quoted from the advocates' hand-back messages, not from their
  documents, and each is half a condition. Advocate A's adds "and not concentrated as my
  scan suggests". Advocate B's adds "together with an adapted copy in which `accept` and
  `consolidate` complete for a supplied lifecycle".
- Both advocates speak of a supplied-lifecycle Mission. The deciding figure is for the
  incumbent's own journeys.
- The lower threshold could not be reached. The opposed reviewer estimated about 200
  reached places (140 to 270) from the enumeration before any figure existed.
- The author was asked to try to misread the criteria before running, and wrote twelve
  possible misreadings ([file](./probes/x-a/x-e/misreadings-before-run.txt)). That came
  after the thresholds were fixed, too late to change them.

So the lead withdrew, before the finished result was read, any use of X-E to firm or to
drop a leaning. It is reported as a description of where the names are exercised.

**What ran** (line coverage of every CLI process; all [Run] by the delegate; the lead read
the result files and did not repeat the runs).

| Journey | Build | Complete? | State-keyed places reached, of 525 in function bodies |
|---|---|---|---|
| Software delivery, one branch | merged Core | Yes | 272 |
| Software delivery, lanes, no conflict | merged Core | Yes | 255 |
| **Union of the two complete journeys** | merged Core | | **286** by executed statement; **271** measured directly |
| Lanes with a conflict | merged Core | No, landing refused | 248 |
| Refusals and overrides | merged Core | No | 265 |
| Interruption | merged Core | No | 149 |
| Union of all five | merged Core | | 317 |
| Research with its own lifecycle, extended | X-A's changed copy | Stops at acceptance | 187 of 527 |

A further 278 strict places are tables and definitions at module or class level. They are
counted apart and are in neither figure.

**Outcome against the three cases, exactly as written.**

| Case | Result |
|---|---|
| "Tens, not hundreds" (fewer than 100) | **Not met.** No reading gives fewer than 223 |
| "Most" (more than 263 of 525) | **Met by a margin too small to lean on.** 286 (54.5%) by the rule fixed before the run, 23 above the threshold. 271 (51.6%), eight above it, when each name's evaluation was recorded directly, a measurement added during the run |
| Neither | **The case under one reading:** 29 of those places are table bodies that every process runs at import. Without them it is 242 (46.1%) |

The criterion needed a reading again. Coverage lists a statement by its first line, so
"its line executed" can mean that the place's own line is listed (223) or that its
statement ran (286). The threshold falls between the two.

**What it describes.**

- A complete delivery journey asks about a state name at roughly 270 places, about half of
  those that exist in function bodies. Two files hold 81 of them:
  [`status/wp_state.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/status/wp_state.py)
  (45) and the board,
  [`tasks_status_cmd.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/cli/commands/agent/tasks_status_cmd.py)
  (36).
- By area: the commands 154 of 210, the status package 82 of 129, `next` 19 of 26, lanes 7
  of 21, coordination 6 of 13. Two areas were not reached at all by these journeys:
  `agent_utils` (0 of 55) and the machine interface (0 of 14).
- The research Mission on the changed copy, whose states share no name with the built-in
  ones, still executed 187 state-keyed places and was answered "not this state" at each.
  Whether that answer is right at each place is what would size the work. X-E does not
  measure it.
- Of the 272 places the delivery journey reached, the research journey missed 96, grouped
  by the command that ran them: the implement action 26, the review action 21,
  consolidation 21, `next` 19, `move-task` 19, `accept` 9, the board 5.
- A seeded draw of twenty reached places: nine compare a name to route or gate, four
  format for display, two are defaults for a unit with no state, two are the edge table,
  and three do other things.

**Not shown.** The effort to make any reached place read a lifecycle. Reach under
concurrency, upgrade or the coordination arrangements. Anything about a supplied
lifecycle completing acceptance and landing, which was the other half of Advocate B's
condition. Budget: 21 of 45 minutes. Record:
[X-A's record, section "X-E"](./evidence/x-a-record.md); files under
[probes](./probes/x-a/x-e/).

## What the two paired experiments show together

X-A changed the incumbent and X-B built beside it. This section sets their observations side by
side. It recommends nothing.

### What each needed that the other also needed

| Need | In X-A | In X-B |
|---|---|---|
| An Events package that accepts open state names | Its two closed lists were patched in memory | A stand-in ledger was used. Core's own store then refused every research and retirement move |
| A contract field that binds a lifecycle to a Mission Type | A folder convention was invented | The binding was read from the experiment's extension of the contract |
| The control's definition completed | Read from its file, the incumbent lifecycle fails 46 tests of guarantees | Refused as written, for two keys of prose. Five guard meanings had to be supplied, and running Core's own guard decisions showed three more requirements it does not state |
| A definition that says how steps and units relate | Not touched: a Mission ended with its units open | Forced as choices: when a step is finished, who makes the moves no step claims, how a dependency is satisfied |

### What each got cheaply, and what each left undone

| | X-A | X-B |
|---|---|---|
| **Cheap** | The transition seam: the first unit through a supplied lifecycle in 17 minutes, and a second lifecycle with no further change | A generic executor: 1,130 lines for the executor, ledger and capability registry, running all three definitions |
| **Kept from Core** | The commands, locking, log and snapshot | In use: the locked append, the graph functions, the definition record and worktree allocation, each behind an adapter |
| **Left undone** | Everything past the move still decides by name: display, progress, acceptance, review, consolidation, validation | The operational half: concurrency was shown only on the borrowed append. Agent-facing commands, repair, upgrade and review independence are missing |
| **Where the incumbent's lifecycle ended up** | Still in the code, 837 places, beside the supplied one | Outside the code. For a lifecycle that is not Core's, every part of Core that carries one (status store, readiness rule, guard decisions) came across as tests and knowledge, not as code |

Neither carried a supplied definition through to work landed on a shared branch by real
performers. Both used scripted performers and the same three definitions, written by one
delegate.

### The budgets as spent

The design gave each two hours. Neither reached its stop, and the time spent was not equal.

| | X-A | X-B |
|---|---|---|
| Budget | 120 minutes, one session | 120 minutes: 60 for phase 1, the rest for phase 2 |
| Spent, by the same container clock | About 79 minutes | About 52: 22, then 7, then 23 |
| Of which building | 27 minutes to both journeys running | 17 minutes to phase 1's code and tests passing; 5 more in phase 1b |
| Of which the rest | Comparison runs, two long test runs (one repeated), the record | Records, test runs, five reuse probes |
| Unused | About 41 minutes | About 68 minutes |

Three other inequalities:

- X-B had a pause in which the lead answered questions and commissioned a follow-on. X-A had one
  sitting, with questions put to it on the way.
- X-A ran while the machine was heavily loaded. X-B's first two phases ran hours earlier; its
  third overlapped with X-A.
- X-B chose its own inputs in part: it ran amended copies of the control. X-A had to work with
  what Core's commands accept.

These are an agent's minutes, on spikes that stop where they stop. Neither figure is an
estimate of what either option would cost.

## Limits

- Every experiment was run by a delegate of the research session, briefed by
  its lead. The lead re-ran X-B's checks and its five closures (no transcript kept) and X-A's research
  journey, and checked three of X-D's statements at source. One X-C log was read
  against its record. None is independent corroboration.
- The three definitions and the X-B executor share an author's harness and a
  day. A definition written by someone else was not tried.
- Bias: novelty and confirmation both push a working spike's result upward.
  The delegate wrote the performers and made every forced choice. Status-quo
  bias pushes the other way on the control: that its rework did not run as
  written can be read as a fault of the notation or of the control, and it is
  not settled which.
- Bias in X-A, by its own account: that the journeys ran tempts one to read "it can be
  edited" as "it can be evolved", and 835 references tempt one to read "dependence is wide" as
  "it cannot be adapted". The experiment supports neither step.
