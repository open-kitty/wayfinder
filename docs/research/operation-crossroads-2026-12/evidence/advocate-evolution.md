---
okf_version: "0.2"
title: "Operation Crossroads, evidence: the case for evolution"
description: "An advocate's strongest arrangement in which the surviving Core is adapted in place, with its concessions, premortem and stop condition. Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, crossroads, advocate, evolution, dispositions, dialectic]
related:
  - research/operation-crossroads-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the Operation
> Crossroads research session, on the case for evolution in place, argued blind to the other advocate and to the lead's leaning (profile `architect-alphonso`; the same model as the lead), 21 December 2026. Its text is unchanged; only the front matter and this note are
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

# Advocate A (evolution): the arrangement, the case and what would defeat it

*Operation Crossroads, 21 December 2026. One delegate of the research session, cast as the
advocate for Option A. Profile applied: `architect-alphonso` (built-in; loaded with
`spec-kitty agent profile show architect-alphonso` in Wayfinder, where no project charter is
established). I share the lead's harness, model family and brief, so I am not independent of
the lead. I did not read anything named `advocate-b*`, the comparison or the draft README.
This is advocacy from evidence. It decides nothing, designs no state machine and authorises
no implementation. Every recommendation is mine and is labelled.*

Labels: **[Run]** I executed it. **[Read]** I read it at source. **[Record]** I take it from a
research record and did not re-run it. **[Inferred]** my conclusion. **[Estimate]** a labelled
estimate with its basis. Core paths are under `src/` of open-kitty/spec-kitty at `e7ad884e`
(B1) unless they begin `kitty-specs/` or `tests/`. `S` is
`/tmp/claude-0/s/766853066813/scratchpad/crossroads`.

## 0. In five lines

1. Core is evolving into a **carrier around a narrow interpreter**: the record, places, landing,
   governance seam, harness delivery and upgrade stay; the one method now compiled between
   them and the loop leaves the code.
2. That method's content goes three ways: what a definition says becomes authored material;
   what a guard or action *means* stays in Core as a named capability that a definition binds;
   what is incidental is retired.
3. The sequence is **control first**: the incumbent lifecycle runs from its own definition
   through the same door as any other, and its code table is then deleted. Progress is counted
   in name-keyed sites removed, never in foreign journeys made to pass by an added branch.
4. The `next` bridge's decision logic is **replaced**, not adapted, and the closed state type
   is replaced. Both are borrowed from the other path. Landing, the write discipline and the
   upgrade path are kept in place, which is where this path's advantage lies.
5. The first step is one bounded spike at the move door. If the incumbent's state classes
   cannot be deleted there without a second machine beside them, I would recommend Option B.

## 1. What the evolved Core is evolving into, and why in place

The Operator's instruction is that the findings "must not prematurely commit us to repairing
the surviving implementation" and that "the objective remains to establish what is worth
keeping" (`S/draft/operation-crossroads-2026-12/commission.md`, last section). So this
arrangement is not a list of the defects found with a fix beside each. It starts from the
target.

**The target** is the reference's, Decided: "Core should be a non-preconfigured FSM loop
defined by the supplied configuration from Charter", which "must not infer undertaking
semantics from hard-coded Mission Type, step or state identifiers", with "declared conditions
and actions … kept apart from the capabilities that implement them"
(Wayfinder `docs/architecture/domain/operational-coordination.md`, "Definition-driven
execution", at `d01c443`) [Read].

**What B1 is, against that target** [Inferred from the traces]. Three things are layered
together:

| Layer | What it is | Fit | Evidence |
|---|---|---|---|
| A carrier | The abilities the yardstick asks of "whatever carries the work" (E1 to E9): locked whole writes, places to work, git safety, the landing protocol, the governance seam, harness delivery, upgrade and old-format readers, the Op record | Fits, or fits after change. Most of it ran | Capital inventory assets 3, 10, 13, 14, 15, 17 to 20; `surviving-implementation.md` "What works and is strong" [Record] |
| A generic inner loop | The planner and engine (722 lines), the closed-world definition reader, the recorded definition, one door for moves | Fits after change. Names no step, state or type | `trace-lane2.md` §2.2: zero unambiguous name sites in `runtime/next/_internal_runtime` [Record]. `specify_cli/status/transition_pipeline.py::prepare_transition` has five call sites in three files [Run, `grep` on B1] |
| One method, compiled into the space between | (i) The closed state vocabulary: eleven state classes, the `Lane` type, twelve command-level guards, and presentation and acceptance keyed on the same names. (ii) The `next` bridge's control flow keyed on `implement` and `review`. (iii) Step guards keyed on step ids, `STEP_GUARDS` | (i) contradicts a Decided sentence: "State vocabulary belongs to the authored lifecycle definition". (ii) is X-A's "refutes (b)". (iii) is a recorded Operator decision; see below | `specify_cli/status/wp_state.py::wp_state_for`; `runtime/next/runtime_bridge_decision_mapping.py::_finalized_task_board_override_step`; `runtime/next/runtime_bridge_cores.py::STEP_GUARDS` [Read, located]. X-A §4.1 and §6 [Record] |

**On the step-id guards, a correction the lead sent to both advocates, checked at source.**
Keying guards on step ids is not an oversight. It is the Operator's answer of 20 December 2026
in Saving Grace's coordinating session: the guards "apply when the recorded definition
declares the step they belong to … the Mission Type id table goes", with declared blocking
outputs "always checked, in addition to any step guard". A coordinator note beside it states
the consequence: "any definition declaring a step named `validate`, `publish`, `audit` or
`design` gets those steps' guards"
(`kitty-specs/core-consumes-only-01MA3P9W/tasks/WP07-closed-world-definitions-and-declared-capabilities.md`,
"Planning refresh", at `e7ad884e`) [Read]. The record does not say whether the decision was
meant as transitional. It does not mention what the lead's run shows, that a fixed-file guard
cannot be satisfied when the definition does not declare the file
(`S/post-merge/lead-check-publish/`) [Record]. How that decision relates to D8's sentence on
hard-coded step identifiers is a question for the Architect. I do not assume the answer.
Where the arrangement depends on it, it says so (row 28, step 6, and the last row of the
table of assumptions in section 10).

**What the evolved Core is.** The third layer's content is relocated, not thrown away:

- *What a definition must say* (states, moves, endings, which step performs which move, when
  a step or the undertaking is complete) leaves Core and becomes authored material. For
  software delivery that material is asset 29, the lifecycle "as a statement", which Open
  Packs already ships in part as `packs/foundation/lifecycles/work-package.lifecycle.yaml`.
- *What a condition or an action means* (a dependency is ready; there is implementation
  evidence; a review is independent; an approval is bound to content; work is landed) stays in
  Core as a **capability with a name that a definition binds**. The yardstick classes these
  as Specialised or as Guarantees (review independence; "the merge-to-branch form is
  Specialised", S24). A specialised capability is legitimate under either reading of the
  step-id question. What differs between the readings is how a definition comes to have it:
  by declaring a step of a given name, or by naming the capability.
- *What is incidental* is retired: the board overriding the cursor, the forward order held in
  code, `force` as the tool's own marker, the topic guess, the size rule.

So the evolved Core is smaller than B1 because a layer is deleted as its content moves out,
not because something smaller was written beside it.

**Why adapting in place is the better way to get there.** Four claims. Each can be broken by
an observation, and section 8 says which.

1. *The seam is narrow where the interpreter has to go.* X-A calls `prepare_transition` "a
   real single door" (X-A §8) [Record], and my count of its callers agrees. In X-A the first
   unit completed its own lifecycle 17 minutes in, the last edits came at about 23 minutes and
   both journeys ran at 27; that timed a parallel path, not a conversion. The planner already
   evaluates a graph; strict sequence "is chosen at the projection, not forced by the planner"
   (`trace-lane2.md` §2.2) [Record]. One function holds every read of the recorded definition
   (inventory asset 2) [Record].
2. *The carrier is where a rebuild has shown least.* X-B's author lists what its spike left
   out, "each a subsystem in any operational tool": concurrency, places and their custody,
   harness surfaces, recovery, upgrade, governance consultation, review independence, status
   contracts; and puts phase 1 at "a few per cent" of a successor, as an unsourced hypothesis
   (X-B §5.4) [Record]. Its own store "forked 107 times in 300 rounds" (inventory asset 10)
   [Record]. Landing was not extracted by anyone, and its tracer judges extraction of the
   whole "not plausible" (asset 17) [Record].
3. *The assurance does not travel, and does keep working where it is.* X-D: 11 of 90 sampled
   tests transfer with fixture changes; status, lanes, `next` and Events gave 0 of 40 (X-D
   "Outcome") [Record]. In place, the same tests did useful work: when X-A served the
   incumbent's table from its definition file, 46 of 50 failures were guarantees and 2 were
   structure (X-A §4.4(b)) [Record]. The estate found the gaps in the *definition*.
4. *The installed base and work in flight continue without a second executor.* An in-flight
   RC9 project "was stopped, named, salvaged and continued" on B1 (asset 13) [Record]. Under a
   reconstruction the inventory's own reading is "B: needs a way out of the old arrangement,
   once" (row 13a).

None of these says the third layer is cheap to remove. Section 5 gives the case against, in
the other advocate's voice, and I concede a good part of it.

## 2. The arrangement: dispositions

Asset numbers are those of `capital-inventory.md` (41 assets as it now stands; 1 to 37
unchanged). Where I split an asset the parts carry a letter; additions are I-1 to I-3.
"Borrowed" marks a disposition taken from the other path. Verbs are Wayfinder's seven.

| # | Asset | Disposition under this arrangement | Why, in one line | Evidence |
|---|---|---|---|---|
| 1 | Definition intake | **Adapt** | The closed-world refusal is the property to keep (R10). The reader grows only when the Charter contract publishes a field | Asset 1 card; `supplying-side.md` G1 to G15 |
| 2 | Recorded definition | **Retain** the record; **adapt** the reading | The referenced lifecycle is recorded with it (E8 covers "referenced lifecycle revisions"). Integrity on read is a guarantee to settle, not a mechanism I propose | X-A §4.3 row 1; reference, "Work in flight keeps its recorded definition" |
| 3 | Governance seam | **Retain** | Fits ADR-0007 §3; five results kept apart | Asset 3 card |
| 4a | Planner and engine | **Retain**, adapt the projection | Names nothing; can take a graph. X-A left both files alone, so the extension is not sized | `trace-lane2.md` §2.2 |
| 4b | The cursor's home | **Another question** (U-1, E2) | The position sits in a git-ignored directory; whose it is has no answer | `trace-lane3.md` §1 item 2 |
| 5a | `next` bridge: prompt rendering, place resolution, decision envelope, the governance consultation | **Retain** | R12, and R1 in part | Asset 5 card |
| 5b | `next` bridge: the decision logic that lets work-package counts pre-empt the cursor, keyed on `implement` and `review` | **Replace**; keep the code as the specification of software delivery until replaced. *Borrowed* | X-A met "refutes (b)" and went round it. T2's disposition, not T1's | X-A §6; `trace-lane2.md` §2.3 |
| 6a | State machine: the shape of the decision (state, target, context, a reason; an override never breaks the record) | **Adapt** into the interpreter of a supplied lifecycle | The shape fits; one door. The inventory notes this route is untried | Asset 6 card; inventory §6 |
| 6b | State machine: eleven classes and 29 moves as content | **Extract** to the authored definition (asset 29), then **retire** the classes | "Fits as one definition among several. It contradicts as the only one" | Asset 29 card |
| 6c | The closed `Lane` type | **Replace** by an identifier scoped to the recorded lifecycle. *Borrowed* | "The pseudo-member trick is not shippable" | X-A §7; 615 references in 71 files [Run, my scan and X-A's agree] |
| 7 | Move pipeline | **Adapt** the door; **extract** the twelve command-level guards as named capabilities; retain actor classification | The meanings are capital, the attachment to state names is not | Asset 7 card; X-B §2.3 |
| 8 | Review evidence and independence | **Retain** the guarantee; **adapt** the mechanism into a bound capability | A named guarantee. Under X-A's supplied lifecycle the rule "did not apply at all", which this arrangement must not ship | Yardstick §7; X-A §5.4 |
| 9 | Pre-review gate binding | **Retain** as interim, then replace by a declared binding | Same under both paths | Asset 9 card |
| 10 | Write discipline | **Retain** | Eight processes, one winner | Asset 10 card |
| 11 | The fold (Events) | **Compose**, after Events adapts it | Core has no second fold; the inner fold is already open on names | `trace-lane3.md` §4.1 |
| 12 | Core's typed store | **Adapt** with 6c | One unknown row must not make a Mission unreadable; every summary must learn the lifecycle or it shows zeros | `trace-lane3.md` §4.2; X-A §4.3 |
| 13a | Upgrade runner, ledger, in-flight stop | **Retain** | The way an installed project reaches each later step | Asset 13 card |
| 13b | Readers of old formats | **Retain** for the supported window, then **extract** as a converter | E9 binds both paths | Row 13b |
| 14 | Op record | **Retain** | S0, Decided | Asset 14 card |
| 15 | Harness delivery | **Retain** the mechanism; **adapt** the content toward Open Packs | The mechanism fits; the content is one method's | Asset 15 card |
| 16 | Machine interfaces | **Another question**; adapt only its summary to the lifecycle | One known client, "not a 4.x commitment yet" | Asset 16 card; X-A §4.3 |
| 17 | Landing | **Compose** as a specialised capability a definition binds; do not generalise it | S24 classes the merge form as Specialised. It ran: refusal, rollback, repair | Asset 17 card; yardstick S24 |
| 18 | Approval bound to content | **Retain** | R4, directly | Asset 18 card |
| 19 | Git safety | **Retain** | No type, state or step names | Asset 19 card |
| 20 | Places to work | **Adapt**; **retire** the topic guess and the size rule | The rule fits, the realisation assumes a branch per lane | Asset 20 card; inventory §5 |
| 21 | Record routing | **Another question** (where the record lives); retain meanwhile | Largest incidental mass, undecided question | Inventory §5, §7 item 7 |
| 22 | Port; protocol; launcher and pins | Port **retain**; protocol hold; launcher **extract** or retire | No consumer today | Asset 22 card |
| 23 | Dependency graph | **Retain** the graph; **adapt** readiness to a declared rule | 150 neutral lines and one rule | Asset 23 card |
| 24 | Scope grouping | **Retain** the rule | E1 | Asset 24 card |
| 25 | Union; fork check | Union **retain**; check **adapt** | The check needs to know which moves stop or undo work | `trace-lane3.md` §8.3 item 4 |
| 26 | Safe-landing method | **Extract** as written knowledge, early | Twelve rules fit on a page and exist only in code | Inventory §3 |
| 27 | Refusal vocabulary | **Retain**; even it out as layers are converted | S19, R10 | Asset 27 card |
| 28a | Step-guard meanings | **Extract** as named capabilities | Legitimate specialised behaviour | Asset 28 card |
| 28b | How a definition comes to have a step guard: by declaring a step of that name (`STEP_GUARDS`) | **Another question**, the Architect's. Retain as decided meanwhile; add no key | A recorded Operator decision with a stated consequence, beside D8's sentence | WP07 "Planning refresh" [Read]; `lead-check-publish` [Record] |
| 29 | Software lifecycle as a statement | **Retain** and complete it. This is the first work | The file declares 10 guarded moves against the code's 15, and other conditions on every exit from `in_review` | X-A §4.4(b) |
| 30 | Journeys and scenarios | **Retain** | The only means of comparing two builds on behaviour | Asset 30 card |
| 31a | Verification, portable part (now also cards 38, 39, 40) | **Retain**. Same under both paths | "Reusable as they are" | X-D "Reusable as they are" |
| 31b | Verification: internals-bound tests on the generic path | **Adapt**: an oracle while a layer is converted, then re-pointed at the boundary or retired with the code | 46 guarantee failures of 50 in X-A's measurement mode | X-A §4.4(b); X-D |
| 31c | Verification: architectural tests | **Retain** the single-owner rules; judge the upkeep ones one by one | They hold guarantees by fixing structure | Inventory §4 |
| 32 | Skills and guides | **Adapt**; move method content to Open Packs | 20 of 36 mention `implement` | Asset 32 card |
| 33 | Incident and removal records | **Retain** as an index | 51 of 1,973 records name a guarantee | X-D "The removed-tests record" |
| 34 | Open Packs practice | **Compose** (reuse with amendments) | Outside Core | Asset 34 card |
| 35 | Recorded history | **Retain**; readable by rule (no lifecycle reference means the incumbent's) | E9 | `trace-lane3.md` §8.3 |
| 36 | Orchestrator's end-to-end suite | **Extract** into an interface check, if the interface stays | Subprocess only | Asset 36 card |
| 37 | Orchestrator's loop; launch table; supervision | Loop **retire**; the rest extract or retire | The incumbent method in code, outside Core | Asset 37 card |
| 38 | Landing-invariant suite (`tests/terminus`) | **Retain**, and prefer it to `tests/consolidation` as landing's statement | 173 of 267 reach the command line with nothing patched | Asset 38 card |
| 39 | Fixtures that know git and users | **Retain** | No import of the product | Asset 39 card |
| 40 | The transition table (`tests/status/fsm_parity_baseline.jsonl`) | **Retain** as the oracle for asset 29 and for the first step | 151 of its 2,057 rows diverged when the pack's file supplied the rules | Asset 40 card |
| 41 | Confidentiality of the record | **Retain**; whether it is a requirement is the Architect's | No yardstick row; an irreversible loss if dropped | Asset 41 card |
| I-1 | An interpreter of a supplied lifecycle at the move door (S8) | **Introduce**, inside 6a and 7 | Inventory §7 item 9: no asset exists | X-A's 265-line module "names no state, no move, no guard and no Mission Type" |
| I-2 | Running a declared guard with four outcomes (S16, S17a) | **Introduce** | Decided on 21 December; nothing does it | Yardstick S17a |
| I-3 | A reference from the record to the lifecycle it was written under | **Introduce**, additive | "No row names the definition or lifecycle it was written under" | Asset 35 card; X-A §7 |

Where I differ from the inventory's "Under A and B" column: it reads asset 5 as "A must change
it in place". I split it and replace 5b. It reads 17 as "A: adapt in place". I do not adapt
landing toward generality; I bind it. It reads 6 as adapt; I adapt the shape, extract the
content and replace the type.

**A measurement of my own, and it does not flatter the case.** `advocate-a-scratch/concept_scan.py`
over B1's `src/` [Run]. The 615 `Lane.<MEMBER>` references sit as follows: move commands 206
(18 files, 129 inside comparisons), status record and pipeline 97, presentation 104 (5 files),
the vocabulary files 73, `next` and runtime 37, lanes 28, review 17, the machine interface 14,
history readers 14, consolidation 8, other 17. So about 480 are in roughly 40 files in four
areas: the surface is concentrated. But the indirection that would make conversion mechanical
is hardly used: `is_terminal` is read at 1 site, `progress_bucket` at 11, `TERMINAL_LANES` at
9, `REVIEWED_LANES` at 7, `is_acceptable_ending` at 16, against hundreds of direct name
comparisons. The code mostly compares names; it does not ask the state object what it is.
*Limits:* buckets are a path rule; string literals and derived sets are not in this count
(lane 2 counts 92 unambiguous lane strings and 174 set references besides).

## 3. A first sequence of bounded steps

Dispositions and an order, not a design. Nothing here is authorised; each step needs its own
decision. Three rules hold for every step, and they are what separates this from "fix what
was found":

- **Control first.** A step is done when software delivery runs through the converted layer
  from its own definition and the code that held the same content is deleted in that layer.
- **No fork as an end state.** X-A added six branches of the form "if this Mission recorded a
  lifecycle, else the incumbent" (X-A §5.1). A step that ends with such a branch has not
  finished.
- **The renamed control.** The measure for the sequence is one test: the software definition
  with every *state* renamed behaves identically. X-A §5.3 shows why: what passed often
  passed "because names matched". The idea is taken from X-B's check of its own
  non-preconfigured property (X-B §4.1). For *step* names the test applies only if the
  Architect reads D8 as covering step-keyed guards; under the recorded decision, renaming a
  step legitimately changes which guards it gets.

| Step | What is done | What it would show | How it is reversed | Waits on |
|---|---|---|---|---|
| 1 | **The control from its own definition, at the move door** (section 8) | Whether the incumbent lifecycle can be served from a completed definition plus guard capabilities keyed by guard name, with the state classes deleted and the status tests green | A scratch copy; nothing to reverse. Its by-product, the completed statement of the lifecycle, is authored material either path uses | Nothing |
| 2 | **Write down what exists only in code**: the safe-landing method (26), the guard meanings (28a, 7), the readiness rule (23) | That the knowledge survives either path | Documents | Nothing |
| 3 | **Events opens its names** on the parser and the summary, and admits a lifecycle reference. Not Core's work: a recommendation to Events' owners through the Operator | 863 of 863 Core logs fold as before; rows with other names fold | A package version | Events' owners |
| 4 | **Readers before writers.** Core reads a row by the lifecycle recorded with the Mission; no reference means the incumbent's. No build writes an open name until a released reader copes with one | E9 and E8 hold across the change; X-A §5.4's first hazard does not occur | Additive: the reference can be ignored | Step 3 |
| 5 | **Presentation and summaries ask the lifecycle**: the board, progress, the snapshot summary | The board is right for the control and for a foreign lifecycle with the same code. Five files hold 104 of the references [Run] | Derived views are regenerated, never merged | Step 4 |
| 6 | **The loop**: which step performs which move and when a step is finished come from the definition; 5b is replaced | The control with its states renamed runs through `next`, and a foreign definition's steps stay in charge once units exist | The recorded definition pins running work to what it was started with | U-1, U-3; contract gaps G4, G5, G8; for step guards, the Architect's answer on row 28b |
| 7 | **Acceptance and landing bound by declaration**, with what a terminal state means supplied | A foreign definition can be accepted; landing is invoked only where declared | As 6 | U-5; G6 |
| 8 | **Retire the incidental mass**; move method content of skills to Open Packs | Size falls; no behaviour a yardstick row names is lost | Git | Steps 6 and 7 |

Steps 1 and 2 are useful under either path. Steps 6 and 7 cannot honestly start before the
Architect and the contract's owners answer what they wait on: X-A stopped at acceptance for
that reason, "an adaptation there would have to invent the meaning" (X-A §4.3) [Record].

## 4. The case, against the ten considerations of commission §6

**1. Architectural coherence and domain autonomy.** The end state is the same under both
paths: a loop that reads a definition, capabilities kept apart from declarations, Events
recording continuity. This path reaches it with the software method demoted from code to one
definition plus bound capabilities, which is what the reference describes ("the handover's
software and research examples illustrate configurations"). *Against me:* during steps 3 to 7
Core is incoherent in a new way, part converted and part not. A reconstruction is coherent
from its first day and incomplete instead. Autonomy: this path needs Events and the Charter
contract to move (section 7); it must not fill their gaps itself, which D8 warns against
("ensure that current Core does not accidentally take over the successor design").

**2. Implementation effort and remaining uncertainty.** I give no time figure: the only
timings are agent wall-clock on a loaded machine, and both experiment authors warn against
reading them as cost. What the evidence supports is extent. [Estimate] The generic path holds
roughly 480 of 615 state-name references in about 40 files, plus 92 unambiguous lane strings
and 174 set references (my scan; lane 2 §5.1), plus the tests that name them: 3,986 `Lane.X`
uses in `tests/` (`trace-lane2.md` §5.1) [Record]. The uncertainty X-A left open is the
important one: "how many of the 835 sites a supplied-lifecycle Mission can reach. Not
measured" (X-A §9). Against that, the other path's uncertainty is of a different kind:
unknown subsystems, "a spike of this length has not been used by anyone, on anything" (X-B
§5.4). I judge mine the more countable and not the smaller.

**3. Migration and data continuity.** This is the clearest ground for A. 1,062 Missions and
78,652 log lines are read by assets 11 to 13 today, and an in-flight RC9 project was carried
across on B1 [Record]. Under A no project ever changes executor; each step is an upgrade of
the kind that already works. The hazard is A's own: "a record written under the patch cannot
be read by the unpatched build" (X-A §5.4). Step 4's order exists for that.

**4. Behavioural assurance.** Section 1, claim 3. The honest reading has two halves. In place,
the estate is an oracle at the move door: it caught a no-reason send-back (P1), a skipped
damaged row (P2) and self-approval (P5) in X-D's planted breaks [Record]. And it is an anchor:
47% of X-D's sample does not transfer at all, the one test X-A's change broke was an
import-boundary rule, and there are "no tests at all" for a supplied path (X-A §4.4) [Record].
The portable part (cards 30, 38, 39, 40) serves both paths equally.

**5. Maintenance and operational cost.** A keeps 372,964 lines of source and 1,083,922 of
tests while it converts. That is the larger standing cost, and I do not argue otherwise. The
arrangement lowers it only at step 8 and by the retirements in rows 20, 21, 22 and 37.

**6. Time to usable capability.** For software delivery the capability is usable now, and
stays so at every step. For an unfamiliar lifecycle it is usable after step 7, which waits on
decisions nobody has made. A reconstruction would have unfamiliar lifecycles moving sooner
(X-B ran three) and software delivery later: X-B's author expects "the executor to roughly
double before the control's ordinary journey J1 runs honestly", before any subsystem. Which
of the two matters more is the Operator's call. Recorded use is 97.3% software delivery, and
every recorded research undertaking ran as an Op (yardstick §2, S0) [Record].

**7. Compatibility and adoption needs.** Command names, the machine interface, the scenario
suite and the installed skills keep working under A. Even between RC9 and B1, "every script
that creates a Mission needed one added step" (asset 30). The interface's verb set is not a
guarantee on the yardstick's evidence, so I count this as convenience, not obligation.

**8. Risk of reproducing historical implementation assumptions.** A's weakest ground, and
section 5 concedes it. B1 "behaves as if each [unresolved question] were answered"
(`surviving-implementation.md` §4). Saving Grace left the state vocabulary as it was: 638
uses of the state type in 74 files against RC9's 635 in 74 (`trace-lane2.md` §5.1) [Record].
What A offers against this is the control-first rule and the renamed control. Those are
practices. A reconstruction has a property instead: no names to consult. One caution applies
to it too: in X-B "the incumbent concepts did not vanish; they moved from the executor to
whoever supplies the `builtin:` implementations" (X-B §6).

**9. Opportunity cost of transitional arrangements.** Under A the transitional arrangement is
inside one codebase: layers converted and not. Under B it is two executors and the question
of which owns landing, places and the record meanwhile; the inventory's row 17 says "or Core
kept for landing". I judge two executors over one record the costlier transition
[Inferred], and it is the kind the extension's boundaries name: "compatibility machinery".
Against me: A's transition has no natural end, and the handbook's warning about
accommodation applies to it.

**10. Reversibility and incremental delivery.** Each of steps 1 to 5 is reversible as the
table says, and each leaves a working product. Step 4 is the one-way door for the record's
form, which is why readers go first. A reconstruction is reversible in a simpler way until it
takes over real work: it can be abandoned. After that it is less so.

## 5. The three strongest objections, as the other advocate would put them

**Objection 1. "X-A is your own experiment and it went against you."** *It removed none of
835 name-keyed sites. What ran was a parallel path with a released dependency patched in
memory and the ownership gate switched off. The second "refutes" clause is met outright: the
loop encodes the software sequence. The Mission "completed" with units open, and the board,
acceptance, review and consolidation were wrong or refused. You are proposing hundreds of
sites of conversion to arrive at what a thousand-line interpreter already is.*

My answer. I concede the facts, all of them, and X-A's own verdict: inconclusive with one
refuting clause met, not a confirmation. I concede the consequence for asset 5b: its decision
logic is replaced. What I keep is narrower than "X-A shows Core can be evolved". It is that
the one place where an interpreter must sit is a single door, and that the comparison is not
835 sites against 1,000 lines. It is 835 sites against 1,000 lines plus the subsystems X-B
left out. Neither side has measured its own number: reachability for mine, the subsystems for
theirs. The updated inventory notes that adapting the state classes themselves "was not
tried" by either experiment; that untried route is my first step.

**Objection 2. "Your assurance argument proves ours."** *Twelve per cent of tests transfer;
status, lanes, `next` and Events gave none of forty. That estate asserts this code's
internals. In place it will resist every deletion you plan: 2,326 architectural tests, nearly
4,000 uses of the state type in tests. And the parts worth having, the scenarios, `terminus`,
the transition table, the git fixtures, are portable, so we get them for nothing.*

My answer. Conceded in the main. The portable assets are equal for both paths. The
internals-bound tests are an oracle only while the internals stand, and each converted layer
has to re-point or retire its tests; that cost is real and I have not sized it. What survives
of my claim is specific: for the lifecycle's legality, the internal tests found every
difference between the definition file and the code within one run, and no successor can run
them. A successor gets the transition table as data, which is a good part of the same value.

**Objection 3. "In place, you keep the thing that generated the problem."** *Saving Grace was
an in-place remediation in this same ecosystem. It took out the Mission Type id table and put
a step id table in its place, by a recorded decision, and it left the state vocabulary
untouched. X-A added six forks in under half an hour. The Rewrite Death Spiral's
counterexample is "replacement that removes the generating constraint". A build against
contracts removes it by construction; your arrangement asks people to be disciplined.*

My answer. This is the strongest. Two things I may not claim. The step-id table was decided
with its consequence stated, so it is not evidence of careless drift; equally, nothing says
it was meant to be temporary, so it is not evidence that the constraint was on its way out.
What I concede: the most recent in-place remediation did not reduce the reach of state names
at all, and the only in-place experiment produced a second machine. My reply is partial and
labelled [Inferred]. I read the generating constraint as the absence of anything a definition
could say instead: no lifecycle field is read, and step-to-move binding, completion and
serving a lifecycle from Charter are "decided, not built" in the contract (G1, G4, G5, G15).
The same record that holds the step-id decision says, of a neighbouring point, "if the
contract cannot express it, request the field from Open Packs … and list it rather than
invent one". A reconstruction built before those fields exist meets the same absence, and X-B
met it: two prose keys accepted "as uninterpreted", five guard meanings held in its host. So
I hold that the constraint is upstream of both paths. I do not hold that discipline is as
good as construction. It is not, and the stop condition in section 8 is written with that in
mind.

## 6. Premortem: it is December 2027 and this arrangement failed

Failure list, generated before ranking: the fork became permanent; Events never opened its
names; the contract fields never arrived and Core invented them; a converted build wrote logs
an older CLI could not read; a gate stopped firing for supplied states and a self-approved
unit landed; the replacement of the state type stalled half done; test re-pointing consumed
the effort; U-11 was answered in a way that changed the record's shape; the 4.0.0 follow-ups
crowded the work out; landing's binding needed outcome meanings nobody decided; the renamed
control was never written; the Orchestrator's interface froze the lane names; the step-id
question stayed unanswered and step 6 was built on a guess.

The three most likely, with the earliest sign of each:

| | Failure | Why likely | Earliest observable sign |
|---|---|---|---|
| 1 | **The fork became permanent.** Supplied lifecycles run beside the nine-lane machine; software delivery never moved onto the interpreter; there are two machines | It is what X-A produced, and it makes foreign journeys pass soonest | A merged change adds a branch on "a lifecycle is recorded" and deletes no name-keyed site. Or: the strict site count on the converted layer is flat across two steps. Or: no renamed-control test exists after step 1 |
| 2 | **Core filled other components' gaps.** Events or the contract did not move, and Core invented a folder convention, a field or a meaning to keep going | X-A had to: the `work-unit/` folder, hand-made unit files, a guard-name table (X-A §5.1, §5.3) | A Core change reads a key the published Charter contract does not define, or patches or vendors Events' types |
| 3 | **A guarantee eroded during conversion.** A check keyed on a state name silently stopped applying, or a new build wrote a record an old one cannot read | X-A §5.4 lists both, run | A Mission's log that the previous release refuses; a board showing zero units for a Mission that has some; an approval by the implementing identity on a supplied lifecycle |

Two less likely and worse: U-11 is answered as three separately recorded standings, so the
store and fold this path keeps are the wrong shape (sign: any ruling that an attempt has its
own record). And a data-loss incident at step 4 in a shared repository (sign: two CLI
versions writing one Mission's log).

## 7. Events, and what this implies for 4.0.0 as the code stands

*Recommendations to the Operator, mine. They are kept apart from the agreed 4.0.0 conditions.
I declare no gate and propose no release prerequisite.*

**What is fixed today** [Record, with symbols located by me]. Core builds its list of states
from the Events package's enum (`specify_cli/status_lanes.py`, whose docstring calls the
package "the lane authority") [Read]. Core also has its own closed `Lane` type. Core's fold
is Events' fold (`specify_cli/status/reducer.py`). Events' parser refuses unknown names on raw
rows; its inner fold, `reduce_parsed`, does not (`trace-lane3.md` §4.1). Events' legality
function decides one thing in Core, the `force` mark on backward moves, through
`specify_cli/cli/commands/agent/tasks_transition_core.py::_wire_contract_allows_force_free`;
it never refuses. X-A could record an open state only by patching the released package's two
enums in one process, and says of that: "How I got round the wall: I did not. I disabled the
check inside one process."

**What the arrangement does about it.**

1. *Events first, by Events' owners.* Open the parser and the summary to names the reader
   does not hold; scope the rules that name approvals and rejections to the lifecycle that
   declares them; admit a reference to the lifecycle a row was written under
   (`trace-lane3.md` §8.3, items 1 to 4). This matches direction that is already Decided:
   "Events validates record continuity, not transition legality", and "State vocabulary
   belongs to the authored lifecycle definition". It is needed by either path (X-A §10,
   item 1), so I do not count it for A.
2. *Core stops taking its vocabulary from Events.* The dependency in `status_lanes.py` is
   inverted: the vocabulary comes from the recorded lifecycle. Row 6c.
3. *The second opinion goes*, with or after a decision on the rule it also protects: in
   Events 13 the mark keeps a late rejection from losing a race (inventory §5).
4. *Readers before writers.* Step 4.

Honest asymmetry: A is bound to Events more tightly than B. Core's fold is Events' fold; a
reconstruction may write its own, as X-B did. If Events does not move, A is blocked at step 3
and B is not.

**For 4.0.0, as the code stands.**

- *The entanglement does not stop 4.0.0 doing what it offers.* "None of this is needed for
  what 4.0.0 offers" (`trace-lane3.md` §8.3). A user can run software delivery, supply a
  Mission Type with its own steps and no work packages, read every existing log and work
  offline. I see nothing in the entanglement that argues against releasing the code as it
  stands for that use.
- *What a release fixes is the form of the record*: more logs with no reference to their
  lifecycle. Under this arrangement that cost is bounded, because a 4.0.0 log can only have
  been written under the one lifecycle. I recommend the rule "no reference means the
  incumbent's lifecycle" be written down now, as a statement, at no cost in code.
- *What 4.0.0 should not be said to do.* It does not execute a supplied lifecycle, guard or
  completion condition, and an unfamiliar Mission Type runs its steps and is refused at
  acceptance unless a step is named `review` (`trace-lane2.md` §1, item 4a) [Record]. The
  qualifying test cannot tell a declared requirement from one that comes with a step name
  (X-A §4.1). I recommend the release describe itself as definition-driven for steps and
  their blocking outputs, with one fixed work-package lifecycle, and that it state which step
  names carry guards, since that is decided behaviour with a consequence an author meets.
- *One thing for the Operator to weigh, not a condition.* A 4.0.0 CLI treats a whole Mission
  as unreadable on one row with an unknown state, and two interfaces end in a traceback
  (`trace-lane3.md` §4.2). Under this arrangement a later 4.x will write such rows, so every
  4.0.0 install sharing that repository meets it. Two ways to carry that: the installed 4.0.0
  refuses by name and remedy, or open names are only ever written behind a format marker that
  4.0.0 already refuses cleanly. The snapshot model carries a `schema_version`
  (`specify_cli/status/models.py`) [Read]; whether a marker exists that would stop a 4.0.0
  reader cleanly at the log was **not checked** by me. It decides how expensive step 4 is.
- *Events 13* is unreleased, Core pins below it, and all 863 logs fold identically under both
  (`trace-lane3.md` §1, item 7). Nothing here needs it for 4.0.0.

## 8. The first step and its stop condition

**The step: the control from its own definition, at the move door, with deletion.** A second
timeboxed spike on a scratch copy of B1, in the form of X-A (spike-timebox-policy), not
proposed for merging. It takes X-A's measurement mode, which was an afterthought of two hunks,
to its end:

- complete the statement of the incumbent lifecycle until it says what the code does: the 5
  moves guarded in code only, and the conditions on every exit from `in_review` (X-A
  §4.4(b));
- serve legality for the nine lanes from that statement through `prepare_transition`, with
  guard capabilities keyed by guard name and by nothing else;
- delete the eleven state classes in the copy, and bring a lifecycle into scope at the callers
  of `wp_state_for` (22 sites in 11 files by my scan; X-A counts 31 in 12);
- then run the research lifecycle through the same code with no further change.

**Budget** [Estimate]: twice X-A's, four hours of one delegate's work, hard stop. Basis: X-A
used 79 of its 120 minutes including two long test runs, and this step starts from X-A's
patch and its classified failures.

**What it would show within the budget.** (a) Whether the 2,878 status tests of X-A's
measurement run pass with the classes gone, or which guarantees still differ, checked also
against the 2,057 rows of the transition table (asset 40). (b) Whether the strict name-site
count in `specify_cli/status` falls, from 188 (X-A §4.2), and by how much. (c) Whether a
guard's meaning can be keyed by its name alone; X-A found that a table which got the
`in_review` exits right "would have to be keyed on the edge as well as on the guard name: a
table of state names in code". (d) Whether a foreign lifecycle then runs through identical
code. (e) As a by-product either path keeps: a completed, test-checked statement of the
software lifecycle and its guard meanings.

**The observation at which I would stop and recommend the other path.** Any one of these, at
the end of the budget:

1. The status tests can be kept green only by keeping the state classes alongside the
   interpreter. That is the fork, at the narrowest seam there is. If the incumbent cannot be
   moved onto the interpreter here, it will not be moved at the wider seams.
2. Guard capabilities still need state or edge names as keys in code after the definition has
   been completed. Then the software method cannot be stated as a definition plus bound
   capabilities, and the third layer cannot be deleted, only hidden.
3. Bringing a lifecycle into scope at the move door cannot be confined to the status package
   and its direct callers: the closed type has to be replaced through presentation,
   acceptance and consolidation before legality alone goes green. Then the seam is not
   narrow, and claim 1 of section 1 is false.

In each case the capital to carry to a reconstruction is already in hand: the completed
statement, the transition table and the list of what the contract cannot yet say.

## 9. What I take from the other path, and what it could not take from this one

**Taken from selective reconstruction, and where:**

- Replace, not adapt, the `next` bridge's decision logic (row 5b) and the closed state type
  (row 6c).
- The interpreter is introduced as a small new part that names nothing (I-1), which is a
  reconstruction-sized piece living inside Core. The evolution happens around it.
- X-B's check of the non-preconfigured property becomes the measure of the sequence (the
  renamed control).
- X-B's list of what its definitions left ambiguous (X-B §5.2) as the agenda for the contract
  before steps 6 and 7; and its separation of a guard that is not granted from one that
  failed (S17a) for I-2.
- Extraction as written knowledge of the small parts that fit (rows 26, 28a, the readiness
  rule in 23), done early and regardless of path.

**What the other path could not take from this one** [Inferred, each from a cited record]:

- *The running oracle.* The internal tests of legality, the record and landing run only
  against this code. A successor reads them (X-D: 41% "the sentence survives; the test must
  be written again").
- *Landing as a whole.* Not extracted by anyone; its tracer judges the whole "not plausible"
  and the parts "were debugged together" (row 17). A successor takes the method, the case
  list and `tests/terminus` after its builders are replaced, or keeps Core for landing.
- *The status log's write path.* X-B could reuse the kernel append, but "the status log itself
  does not go through it" (asset 10); the typed store is "tests and knowledge only".
- *Continuity without a second executor.* The in-flight stop and the upgrade ledger serve a
  project that stays on one tool (row 13a).
- *A working product between steps.* Software delivery, which is 97.3% of recorded use, keeps
  running at every step of this sequence.

What a reconstruction has that this path cannot take: freedom from the fold in Events, a
first day with no names to consult, and the ability to be abandoned cheaply.

## 10. How the arrangement meets the yardstick

"Today" is B1 as the traces found it. "After n" names the step of section 3. "Not by this"
means the arrangement does not provide it and says why that is acceptable.

### Requirements that direction holds

| # | Status | Note |
|---|---|---|
| R1 operational integrity | Today within one repository; kept through every step | Asset 10. Not met across machines, under either path |
| R2 work, attempt, contribution apart | Not by this | Waits on U-11. One state for all three today |
| R3 no fact inferred from another | After 7, in part | Landing bound by declaration separates acceptance from incorporation; S24 remains |
| R4 approval states its content | Today | Assets 18, 17 |
| R5 three questions kept apart | After 3 and 4 | Events answers admissibility only once the second opinion goes |
| R6 silence and takeover | Not by this | Unexercised in any record; outside the sequence |
| R7 taking on is visible | Today for software delivery; after 1 as a declared property | A separate `claimed` state is incidental and lives only in the control's definition |
| R8 dependencies | Today inside one Mission; after 6 the rule is declared | Across undertakings: not by this (E7) |
| R9 waiting and resuming | Today | `blocked` |
| R10 explicit refusal | Today | Asset 1, the property to keep |
| R11 human authority not a mandatory step | Today | No step is reserved for a person |
| R12 independent utility, native guidance | Today; must be protected in steps 3 and 6 | Premortem failure 2 is the risk to it |
| R13 different lifecycles through one mechanism | After 1 at the move door; after 7 to acceptance | The stated purpose of the sequence |
| R14 eight distinctions | In part after 4 and 7 | Legality versus continuity after 4; completion versus integration after 7 |

### What a definition must be able to say

| # | Status | Note |
|---|---|---|
| S0 work under no definition | Today | Asset 14 |
| S1 steps | Today | |
| S2 what a step entails | After 6, if the contract carries it | G10 decided in part, not built |
| S3 progression beyond a line | After 6 | The planner can take a graph; G2 not built |
| S4 units at their own pace | Today for software delivery; U-1 open | |
| S5 how units come to exist | Not by this | G11, no decision. X-A made units by hand |
| S6 what satisfies a dependency | After 6 | U-2 |
| S7 when a step is finished | After 6 | U-3 |
| S8 states, moves, endings in the definition's words | After 1 for moves; after 4 for the record; after 5 for views | I-1 |
| S9, S10 rework and return from acceptance | After 1 as declared moves, without `force` | The control's definition says them |
| S11 moves outside every step | Today | U-4: B1's answer is "no restriction" |
| S12 what each ending means | After 7 | G6, U-5 |
| S13 evidence attached without moving | Not by this | U-6 |
| S14, S15 standing of a finding; caveats | Not by this | Specialised, not expressible in the contract |
| S16 which condition on which move | After 1 for lifecycle moves | I-1, I-2. For steps: row 28b |
| S17 a condition on a fact about the world | After 1 for asset-backed guards | X-A ran two; the input (G9) is prose only |
| S17a five distinct stages, four outcomes | After I-2 | Nothing does it today |
| S18 what a built-in condition means | After 1 and 2 | The first step's main product |
| S19 which condition refused | Today in part; after 1 by guard name | |
| S20 an authorised override | Not by this | Representation deferred by ruling 5 |
| S21 a decision changes a running definition | Not by this | U-8; the single read function gives it one place |
| S22 an unanswered question is not approval | Today | Asset 16, decisions |
| S23 completion | After 6 and 7 | G5, G8 |
| S24 landed or published elsewhere | Not by this | No decision found. A gap in both paths |
| S25 nothing about fulfilment | Today | |

### What the carrier must provide, and the guarantees

| # | Status | Note |
|---|---|---|
| E1 a place to work | Today for work packages; not for an Op | Row 20 |
| E2 custody and continuity | Today with work packages; not without | Row 4b, U-1 |
| E3 attribution | Today, as asserted strings | Mechanism incidental; identity is outside this sequence |
| E4 append-only, damage detected | Today | Assets 10, 12 |
| E5 forgotten work visible | Not by this | U-9 |
| E6 durable evidence references | Not by this | |
| E7 undertakings giving rise to others | Not by this | Outside any one executor |
| E8 recorded-definition continuity | Today for steps; after 1 and 4 for the lifecycle | Integrity on read left as a guarantee to settle, as instructed |
| E9 records stay readable | Today; protected by step 4 | The reason for "readers before writers" |
| Review independence of record | Today for the nine lanes; must be bound before any supplied lifecycle that declares review is accepted | X-A §5.4 |
| Upgrade without silent loss | Today | Row 13a |
| Ungoverned runs; truthful resolution | Today | Asset 3; the 4.0.0 behaviour is transitional by decision |
| Guarantees not silently weakened | The rule for every step | Premortem failure 3 |

### The unresolved requirements: what this arrangement assumes

| # | It assumes | If the Architect answers the other way |
|---|---|---|
| U-1 step position | Two levels remain: the undertaking's cursor and each unit's state, connected by declaration | "Units only": asset 4a shrinks to its locking rules and row 4b closes. "Undertaking only": the board override is deleted with nothing in its place. Either is simpler than what B1 does; step 6 changes shape, not feasibility |
| U-2 dependencies | Declared per definition; inside one Mission the incumbent's rule is the control's | Across undertakings: the graph stays, readiness moves outside the executor (E7). No loss to this path |
| U-3 when a step is finished | The performer's report plus a declared condition | A judgement by an accountable party: a decision point, which Core already records (S22) |
| U-4 do steps restrict moves | No, as B1 behaves | Yes: one check at the single door. This favours A slightly |
| U-5 shared outcomes | A small set of meanings exists that landing, acceptance and readiness can ask for | No shared set: each specialised capability is bound to one named lifecycle. Landing still works for software delivery; reuse across lifecycles is lost |
| U-6 evidence and overrides | Evidence rides on a move for the control, as now | Evidence as its own fact: the row format changes. This costs A more than B, because assets 12 and 18 and the history are built on the present form |
| U-7 guards | Guards are capabilities the host provides and a definition binds; the built-in list is the host's | A closed list in the contract: I-2 is smaller. Consequences of "cannot run" declared in the definition: I-2 reads them |
| U-8 a decision binding a running definition | Not possible until authorised, as B1 behaves | A mechanism is asked for: one function holds every read, so it has one place to go |
| U-9 who notices forgotten work | Nothing | Whoever is named gets a read of the record; no asset changes |
| U-10 what research and documentation need | That a lifecycle of their own is a qualification vehicle, not yet a shown need | If they need none (every recorded instance ran as an Op): R13 needs another real lifecycle, the pressure to generalise falls, and the case for keeping the working software path strengthens. If they need much more than the contract can say: steps 6 and 7 wait longer |
| U-11 work, attempt, contribution | One state stays in the control's definition, because that definition states the incumbent | Three recorded standings: the store, the fold and the history have the wrong shape. This is the answer that most weakens A, and I would ask for the comparison to be re-run on assets 6, 7 and 12 |
| Not on the yardstick's list; raised by the lead's correction: how the Operator's step-id decision of 20 December relates to D8 | Nothing. Row 28b is retained as decided and gains no key until answered | "The decision stands as the intended way": `STEP_GUARDS` stays, step 6 leaves it alone, the renamed control covers states only, and what remains is the observation that a fixed-file guard cannot be met by a definition that does not declare the file. "D8 governs": the meanings (28a) are bound by name in the definition and the table is retired at step 6, which then also waits on a place in the contract for a step-level guard. The arrangement works under either; step 6 is smaller under the first |

## 11. What evidence would change my mind

Beyond the three stop observations of section 8:

- **Reachability.** If a measurement of the sites a supplied-lifecycle Mission can reach
  (X-A §9, not measured) shows most of the 835 on its path, and not concentrated as my scan
  suggests, conversion is not a bounded surface.
- **Events does not move.** If its owners decline to open the names, or put it behind a write
  service that decides legality from its own copy, A is blocked and B is not.
- **U-11 answered as three standings**, as above.
- **A port succeeds cheaply.** X-D suggests it: "port U9, O8 and a scenario feature" onto
  X-B's executor and time it. If `tests/terminus` and the 72 scenarios run against a small
  executor with modest adapters, my claims 2 and 3 lose most of their force.
- **The reconstruction's subsystems turn out small.** If places, locked writes and landing
  for a neutral executor come to a few thousand lines by composing rows 10, 19, 23 and 26,
  the carrier is not where the risk is.
- **A second in-place step leaves the reach of state names where it was**, as Saving Grace
  did.

## 12. Bias check on my own case

- *Sunk cost.* Row 17 is the place to look. My argument for keeping landing is that it ran
  (refusal, rollback, repair) and that `tests/terminus` is 65% clean boundary tests (X-D). It
  is not its 39,995 lines or its 254 cited issue numbers. Row 13a rests on a run and on an
  unknown: nobody has counted the projects it serves.
- *Status quo.* "Retain" on rows 3 and 14 covers known unmet parts (three operations
  governed; `dispatch` consults nobody). The inventory says so, and they are nearer "adapt".
  My reading of U-4 and U-8 as "as B1 behaves" is the status quo standing in for a decision.
- *Confirmation.* I was cast as the advocate and read X-A for what supports A. The one
  analysis I ran came out against the easy version of my case, and I report it. My first
  draft read the step-id table as a plain contradiction of D8 and Saving Grace's choice of it
  as forced by the contract; the lead's correction removed both readings, and I had assumed
  each in my own favour.
- *Recency.* Every run in the pack is from one day on a loaded machine, and X-A is one run by
  one delegate. Saving Grace dominates my reading of what in-place change does.
- *Novelty* pushes the other way. I have tried not to dismiss X-B for being a spike: its
  author's own limits are the ones I cite.

## 13. Method: how useful the two tactics were

- **`dialectic-research`** (Open Packs `packs/foundation/tactics/analysis/`, at `d62f6a7`).
  *Useful:* "frame the claim as a single falsifiable statement" with "the decisive test" is
  what produced the renamed control and the stop condition; "rates its own findings and names
  its single most decisive fact" forced the ratings below; "do not average" is the right
  warning for the lead. *Fell short:* it assumes one proposition that is true or false. Here
  the two positions agree on most of 41 assets, and the tactic has nothing for a dispute that
  is really about ten rows of a table and an order of work. It tells investigators to be
  blind to each other and then gives the blind advocate no way to state the other side's best
  objection except by imagining it, which is what section 5 is. It has no step for "what
  would change your mind"; the brief added that, and it was the most useful part. It says
  nothing about evidence that both sides share and each would read its own way, which is how
  I came to over-read the step-id table.
  *My ratings:* claim 1 (narrow seam) partial; claim 2 (carrier risk) partial, resting on an
  absence of evidence from the other side; claim 3 (assurance) weakened; claim 4 (continuity)
  strong. *Most decisive fact for A:* `prepare_transition` is a single door and the internal
  tests found every gap in the definition in one run. *Most decisive fact against:* X-A
  removed no site, and Saving Grace left the reach of state names unchanged.
- **`premortem-risk-identification`** (same place). *Useful:* writing the failure list before
  ranking surfaced "Core fills other components' gaps", which I had not ranked and now think
  second most likely; "when X happens, I will Y" maps directly onto earliest signs and stop
  conditions. *Fell short:* its High, Medium and Low ratings for impact and likelihood are
  weights without a basis, which the brief forbids, so I ranked by cited evidence instead. It
  asks for owners and scheduled checkpoints that a research delegate cannot assign. It points
  to a template I did not load. It is one-sided by construction: nothing asks for the same
  premortem of the alternative, which a comparison needs.
- Also used: the handbook's seven alternatives and five biases
  (`docs/handbook/evolutionary-assessment.md`). The seven verbs fitted every row once assets
  were split; "another question" had to be added for five rows, as the inventory found.

## 14. What I did and did not read or run

- **Run:** `advocate-a-scratch/concept_scan.py` over B1's `src/` (output beside it); `grep`
  for the symbols cited with "located" and for callers of `prepare_transition`.
- **Read whole:** the common brief, the baseline note, the advocate briefs (not "The opposed
  lens"), the commission page, the yardstick (Wayfinder copy at `d01c443`), the capital
  inventory as it stood with 37 assets, X-A's record and the lead's re-run transcripts, both
  tactics, and the "Planning refresh" entries of Saving Grace's WP07 file that hold the
  step-id decision.
- **Read in part:** the updated inventory (cards 38 to 41, their table rows, and the lines
  entered from X-A); `surviving-implementation.md` (summary, sections 4 and 5);
  `trace-lane2.md` (§1, §2, §5); `trace-lane3.md` (§1, §3, §4, §8); X-D (outcome, method,
  estate, planted breaks, removed tests, reusable assets); X-B (§1 to §3, §5.4, §6, §7,
  §2.0, §2.1, §2.4 to §2.6); the reference's "Definition-driven execution"; the handbook's
  alternatives, biases and the Rewrite Death Spiral paragraph; the gap table G1 to G15;
  `lead-check-xa-claims/transcript.txt` (the `create` output and the path-convention
  refusals only).
- **Not read:** `trace-lane1.md`, `trace-lane4.md`, the preparation records `prep/01` to
  `05`, `u1/*`, `orchestration.md`, `remediation-practices.md`, the other lead-check
  transcripts including `lead-check-publish`, X-B's phase 1b, the pull request body. Claims
  about landing, places and the Orchestrator rest on the inventory's cards, not on the
  traces behind them.
- **Not run:** any journey on either build; any test; any change to Core.

## 15. Questions for the lead

1. Is there a format marker at which a 4.0.0 reader stops cleanly on a Mission log written
   under a later form? Section 7 turns on it and I did not establish it.
2. Is the first step (section 8) within this assessment as a further bounded experiment, or
   does it wait for the decision? It builds no successor machine, but it deletes the
   incumbent's in a scratch copy.
3. My splits (4a/4b, 5a/5b, 6a/6b/6c, 28a/28b, 31a/31b/31c) and additions (I-1 to I-3): say
   if the other advocate's table uses different seams, so the two can be laid side by side.
4. The step-id question (row 28b) is put to the Architect by neither advocate's authority. I
   have written the arrangement to work under both answers; say if you want it argued under
   one.
