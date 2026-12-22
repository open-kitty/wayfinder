---
okf_version: "0.2"
title: "Operation Crossroads, evidence: opposed review of the lead's comparison"
description: "An opposed reviewer's findings on the lead's first statement of the comparison, with its verdict and the dissent it keeps. Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, crossroads, review, opposed, comparison]
related:
  - research/operation-crossroads-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the Operation
> Crossroads research session, on the opposed review of the lead's position, before the comparison was written up (profile `reviewer-renata`; a top-tier model
> of the lead's own model family), 21 December 2026. Its text is unchanged; only the front matter and this note are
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

# Opposed review of the lead's position (Operation Crossroads)

*21 December 2026. A delegate cast as the opposed lens. Profiles read with `spec-kitty agent
profile show`: `reviewer-renata` (applied) and `architect-alphonso` (read). Same harness, model
family and brief as the lead and both advocates, so this is an adversarial reading and not an
independent one. Nothing here is a decision. Output form: Open Packs
`foundation/procedures/adversarial-squad-deployment` (`open-packs@d62f6a7`).*

`S` = `/tmp/claude-0/s/766853066813/scratchpad/crossroads`. `W` = `/home/user/wayfinder/docs` at
`d01c443`. Core paths are B1 (`e7ad884e`). "Notes" = `S/post-merge/lead-comparison-notes.md`.
**[ran]** I executed it; **[read]** I read it at source; **[inferred]** my conclusion.
Each finding carries a direction: **toward A**, **toward B**, **toward neither**, **method**.

## Verdict first

**The position stands with changes. Two parts do not stand as written: the leaning (3.4) and
the pre-commitment on X-E (3.5).** The dispositions (3.1) and "authorise no build now" survive.
The leaning may survive too, but not on the reasons given: of the evidence listed against A, one
item is void, one is contradicted by Advocate B, and one quotation is not in the record cited.
The notes also omit decided Wayfinder text that bears directly on the fork.

## Findings

### Blocking

**F1. [blocking] Notes 3.2, 3.4, 6(1), 6(7): the comparison omits decided direction on the very
question it calls open. (toward A)** Neither the notes nor either advocate cites these for the
fork; I searched all four files. All **[read]**:

- `W/plans/roadmap.md` section 8, **Decided** (Event Horizon, disposition 7): "Record a separate
  future undertaking for definition-driven state-transition execution **and retirement of the
  incumbent hard-coded machinery** … Its qualification must demonstrate materially different
  lifecycles, not merely reproduce the existing nine-lane software-development state machine."
- `W/adr/0007-…md` section 4, **accepted**: "There is one evolving product line, developed on
  ordinary topic branches, with coherent capability replacement and **no long-lived successor
  branch**."
- `W/architecture/domain/operational-coordination.md`, the D8 sequence (**Candidate**), steps 4
  and 5: "Reconcile Open Packs and Charter's contract, **then** retire hard-coded progression in
  favour of definition interpretation"; qualify different definitions "through the same generic
  mechanism; remove obsolete special cases".

Consequences. Decision 6(1) offers the Architect "or left on its built-in lifecycle". A decided
text already says the hard-coded machinery is retired; what is open is when and by which route.
B's "moves last, or never" loses its second half. ADR-0007's words concern a branch, not a
component beside another, so they do not forbid B. They do make an open-ended second executor
something the lead must reconcile, not a neutral option.
*Recommendation:* cite all three. Recast 6(1) as "in what order and by when", and 6(7) against
ADR-0007 section 4. If the lead wants the Architect to reconsider, say it is a reconsideration.

**F2. [blocking] Notes section 2, "Against A's order": "Saving Grace removed 28% of the source
and left the reach of state names unchanged … did not touch this layer." (toward A)** The count
is right. The inference is void. The layer was out of scope by specification:
`kitty-specs/core-consumes-only-01MA3P9W/spec.md` lists under "Out of scope" "the work-package
lifecycle transfer (R-1)", and constraint C-005 is headed "Lifecycle untouched" **[read]**. An
undertaking told not to touch a layer is no evidence about whether in-place work can reduce it.
Advocate A conceded this point wrongly (its sections 5 and 11), so an advocate's concession is
standing in for evidence.
*Recommendation:* delete it, and say Advocate A's concession rested on the same mistake.

**F3. [blocking] Notes section 2, "For B's order": "It delivers something users lack today. Every
recorded research undertaking ran as an Op; non-delivery Missions cannot be accepted and
closed." (toward neither)** Both facts are wrong as stated, and the conclusion does not follow.

- Core's `kitty-specs/` holds **12 Missions typed `research`** (`S/u1/02-recorded-use.md` section 1;
  recounted from `meta.json` **[ran]**). Six early ones have 4 to 10 work packages; one,
  `005-refactor-mission-system`, has an acceptance date. The yardstick's S0 row named four
  undertakings (Clockwork, Keystone, Forward Bearings, this one). That list became "every" on the
  way to the notes.
- `documentation` Mission `context-docs-refresh-01M7AN3N` was accepted and merged on 16 November
  2026, and `docs-ia-onboarding-overhaul-01KY02JB` was accepted **[ran, `meta.json`]**. On B1 a
  non-delivery type without work packages is refused *unless a step is named `review`*, as notes
  section 5 itself says.
- "They ran as Ops" shows an available route that worked. It is not demand. Notes 3.6 says the
  first delivery may have "no users"; section 2 counts the same fact as a benefit.

*Recommendation:* correct both sentences. State the first undertaking's user as **unshown**.

**F4. [blocking] Notes 3.5: the trigger toward A could never fire, and the trigger toward B fires or
not on a counting choice. (method)**

*Before any figure.* X-A's own scanner gives **525** strict state-keyed sites inside functions and 199
at import **[ran]**. From the enumeration and the journey script I wrote down an estimate for the union
of complete journeys: **about 200, range 140 to 270**; "fewer than 100" not attainable for a complete
delivery that shows its board; "more than half" (263) just attainable, unlikely
(`S/post-merge/opposed-scratch/xe-estimate.md`, 22:43Z).

*After.* While I was writing, X-E's interim file for one journey appeared (`S/x-a/x-e/results-j1.json`,
22:46Z; not its author's finished result). It says **272 of 525, 51.8%**. My central figure was too low
and my range missed by two. The rest held: 100 was never in reach, and the figure sits on the other
threshold. Using X-E's coverage data **[ran]**:

- 29 of the 272 also execute for `init`, which has no work packages. They are the eight
  `allowed_targets` bodies, run whenever the table is built. Without them it is **243 of 496, 49%**.
- 45 more run only when the board is drawn. Without those too: 198.

So "most" is met or missed by whether table-building counts as reach. X-E's author wrote beforehand
that a result within 20 of a threshold is "not robust to the journey set". Adding journeys can only
raise the figure, so the union may clear half either way. That would still be an artefact of
direction: one trigger could not fire, and the other can only come nearer as more is run.

The measure is also off target. It counts reach on the *incumbent's* path, which B never converts, and
gives board drawing the same weight as legality.
*Recommendation:* report X-E as description, with the 29 and the 45 stated. Withdraw 3.5; **do not write
that X-E "firmed" the leaning.** If a test is wanted, count distinct decisions on the path (functions
whose outcome depends on a state's name; one journey reaches sites in 121 functions), leave
presentation apart, and size one conversion of each kind.

**F5. [blocking] Notes 3.2: "not decided now" has an outcome, no end and no owner. (method)** While
it lasts, the incumbent's lifecycle code is frozen (notes 4.5), which is B's first line, and Q1 is
adopted in B's form. Notes 3.6 admits this and changes nothing.
*Recommendation:* keep the deferral only with what ends it (Q1's return plus the contract answer), a
stated default if nobody decides, and the words "until then Core behaves as B's step 0".

### Major

**F6. [major] Notes section 2: "A is blocked by Events more tightly than B." (toward A)** Advocate B's
section 7 says the reverse of its own path: "A new executor is bound exactly as the old one is.
Reconstruction buys nothing here"; it "does **not** write a second ledger of its own"; and if
Events declines, "step 4 stops, and so … does any adaptation" **[read]**. The lead took Advocate A's
concession, which assumes a B that writes its own fold. The B on the table refuses to. *Remove it, or
say it holds only for a B nobody proposed.*

**F7. [major] Notes section 2 and the prior: "its author calls the result 'a parallel path, not an
evolved one'". (method, toward A)** That phrase is not in `S/x-a/RECORD.md` or its README, nor in any
text file under `S` except the lead's own two **[ran, search]**. The record says: 'Calling this
"confirms" would count a parallel path, with a patched dependency and a disabled gate, as an
adaptation. Calling it "refutes" would ignore that the lifecycle seam itself is narrow and was
crossed in 17 minutes.' The substance of the first half holds ("What ran is a fork"). But this is the
sentence both the prior and 3.4 lean on hardest, it is in quotation marks, and its counterweight is
missing. If it came from a hand-back message, cite that. *Quote the record, both halves.*

**F8. [major] Same place: "The cheapest evolution is structurally B inside A's process." (toward A)**
X-A was told to make "the smallest change" in a time-box, and its adaptation stopped at 27 minutes. A
smallest-change spike adds a branch by design. The route Advocate A actually proposes (convert the
state classes and delete them) was tried by neither experiment, as the inventory says. X-A shows
that a fork is quickest, not that conversion yields one. *Say so.*

**F9. [major] Notes 3.3: right about one clause, wrong about the conditions as a whole. (toward
neither)** Advocate A's condition 2 and the first half of Advocate B's are indeed one observation read
two ways. But A has two more (the classes cannot be deleted without a fork; the closed type must be
replaced beyond the status package first), and B has a second (most conditions need facts only the
incumbent's pipeline can establish). **Those three do discriminate**, and the notes drop them.
The shared clause is also easy to defeat by naming: give each awkward edge its own guard name and no
state name is left in code. Draft criteria are in section B below.

**F10. [major] Notes 4.1 and Q1: the common step tests the easier half. (toward neither)** I read
`specify_cli/status/wp_state.py`. Its guards reduce to about eleven predicates over a context object:
actor present, dependency ready, workspace present, subtasks complete, implementation evidence,
reviewer approval, reason given, review result, approval inside review, result consistency, review
reference. None consults a state to reach its verdict; states only select which predicate applies.
So Q1 will very probably succeed at that boundary, and both advocates' shared stop clause will not
fire **[inferred]**. The harder part is elsewhere: twelve `_guard_*` functions in
`cli/commands/agent/tasks_transition_core.py`, several keyed on state names, and the facts gathered in the
command modules (X-B 2.3: "Most of the meaning is in the fact-gathering"). Their tests sit mainly in
`tests/specify_cli/cli/commands/agent/`; only 4 of Q1's 147 oracle files mention them **[ran]**.
*Extend Q1 to those twelve guards, or say it leaves the hard question open.*

**F11. [major] Notes section 2: "What it shares is small and low: 34 modules, 10,984 lines."
(toward A)** The figure reproduces **[ran]**. It is a floor its own tool describes: module-level
imports only, package `__init__` files not followed. With the packages' front doors followed, as
Python does today, the same eight modules pull in **182 modules, 64,323 lines, 17%** **[ran]**. X-B
measured 176 modules and 61,921 lines for the definition reader alone. The figure also leaves out
harness delivery, landing and places, all of which B uses. *Print both figures. "Small and low" is
the state after B's step 3, which changes the incumbent.*

**F12. [major] The options were not held to one bar. (toward A)** See section C. In short: A is
measured on a real system with 2,882 real tests, and B by "after step N". Nine of X-B's 24 capabilities
were not attempted, its facts and performers were scripted, and its author put it at "a few per
cent". That becomes one line in the notes ("The subsystems it skipped are each real"), while A gets
five itemised charges.

**F13. [major] Notes omit the strongest objection to A. (toward B)** D8, from the Operator directly:
"ensure that current Core does not accidentally take over the successor design. Assess
salvageability after Saving Grace"
(`W/context/architect-handover-2026-12-21-keystone-consolidated.md`, D8 **[read]**). That distinguishes
"current Core" from "the successor", which A's plan blurs. Beside it, disposition 7 says
reproducing the nine-lane machine is not qualification, so A's control-first milestone cannot by
itself count as success. And A's steps 6 and 7 wait on contract fields that do not exist, so A may
stop half converted. *All three belong in the comparison.*

**F14. [major] A third arrangement is not considered: contract first, one replacement. (toward
neither)** The notes compare two places for an interpreter whose input nobody can supply. Section A.2.

**F15. [major] Notes section 1: the convergence is not "the main finding". (method)** Both advocates
had one evidence pack, were told arrangements may mix, were told they "may borrow", and were given the
Operator's sentence against repairing the incumbent. Both then replaced adaptation where that
sentence points. The notes say this "is not corroboration" and in the next sentence draw from it that
neither option "survives as the commission words them". That conclusion needs evidence about the
options. *Demote it to an observation about the method.*

**F16. [major] Notes 7, Q2 and Q4: they cross "Do not redesign or implement the successor FSM during
this assessment". (method)** Q2 deletes the state classes and runs a renamed lifecycle through an
interpreter in Core: that is the successor mechanism in a scratch copy. Q4 needs "a second
implementation of one journey", so X-B's executor must grow. Q1 does not cross if it reuses X-A's
existing measurement mode. Q3, a scratch build of Events, should be left to Events' owners (the
extension excludes "an Events integration rewrite"). *Mark Q2 and Q4 "only after the Architect's
decision", not merely "none authorised".*

**F17. [major] Four of the commission's ten considerations have no comparison. (method)** Migration
and data continuity; maintenance and operational cost; time to usable capability; the opportunity
cost of transitional arrangements. Compatibility appears only as "no user is asked which executor
runs their work". Section G.

### Minor

**F18. [minor] "46 of 50 failing tests were guarantees". (toward neither)** Arithmetically right. X-A
says of half of them: "The second class is partly my binding's doing". The clean figure for gaps in
the file is 23. The class was assigned by name and assertion line for most of the 50.

**F19. [minor] "Reversible … no incumbent Mission or record was touched." (toward A)** True of records.
B's step 3 refactors incumbent packages, and undertakings already run on the successor would have to
be read by something after it is deleted.

**F20. [minor] "The benefit to those users is nil." (toward A)** Only if the declared end state, one
mechanism and hard-coded copies retired, is worth nothing in maintenance. The notes cannot say that
without comparing maintenance (F17).

**F21. [minor] `S/experiments/designs.md`, X-E: the advocates' conditions are clipped. (method)**
Advocate B's was a conjunction: tens of sites **"together with an adapted copy in which `accept` and
`consolidate` complete"** without replacing `Lane`. Advocate A's was "most … **and not concentrated**
as my scan suggests". The design prints shorter sentences in quotation marks that are in neither
document. Even below 100, B's condition would not have been met.

**F22. [minor] Notes 1(6): "replaced, not adapted". (toward A)** For the whole of the `next` decision
logic this rests on one function observed misbehaving. `surviving-implementation.md` says "the specific
part is about ten functions and two tables". Ten functions may be adaptable; nobody tried.

**F23. [minor] Notes omit what Advocate A conceded on cost. (toward B)** A carries 372,964 lines of
source and 1,083,922 of tests while it converts and gets smaller only at step 8. B carries the same
mass, frozen. The reader should see both.

**F24. [minor] "The tests work as an oracle where they are." (toward B)** For the incumbent's
behaviour only. For a supplied lifecycle there are "no tests at all" (X-A 4.4), so A has no
assurance advantage where the new value lies.

**F25. [minor] Section 5 declares no gate and does not smuggle one, with two cautions. (method)** "Do
not bind the write port, during 4.x" and "Keep `kernel/event_log_append.py`" are architectural
constraints on the 4.x line, not readiness findings, and the second serves B's step 4. And "the
merged Core refuses five of six Mission Types of Open Packs v0.3.0" is the one item that bears on
whether the composition is usable, yet it comes last. The extension asks for "proposed release
blockers" to be told apart from improvements. *Put that item first; move the other two to section 6.*

## A. The case for the path the lead leans against

### A.1 In place, control first

1. *It is the decided destination.* The hard-coded machinery is retired; one mechanism remains
   (F1). An order that ends elsewhere, or may never end, needs the stronger argument.
2. *The evidence against it is thinner than printed.* Saving Grace is void (F2). Events binds both
   (F6). X-A shows a fork is quickest, not that conversion fails (F8).
3. *The seam is better than Advocate A claimed.* One door; about eleven predicates that never consult
   a state's name (F10); every difference from the definition found by existing tests in one run.
4. *B's first delivery has no shown user* (F3). A's has every user, though what they gain is
   maintenance and not a feature.
5. *A second executor needs the first one's carrier*, 17% of the package today (F11). It is not a
   smaller product, only one more part of the same one.
6. *An order with no forcing end tends not to end.* Advocate B rates that failure high on impact and
   on likelihood.

**Where it fails.** (a) Control first cannot qualify the mechanism by itself (F13). (b) The twelve
command-level guards and their facts are unmeasured, and X-A had to disable one. (c) Steps 6 and 7 wait
on Charter fields, so a conversion begun now would stall halfway, the worst state of all. (d) Records
with open names do not revert. (e) "Must not prematurely commit us to repairing the surviving
implementation" cuts closest to this order. I would not recommend *starting* it today either.

### A.2 Neither: contract first, then one replacement

The interpreter's place is the wrong first question, because its input does not exist. Charter
cannot bind a lifecycle to a Mission Type (G1), say which step performs which move (G4), or when a
step is complete (G5), and no read serves a lifecycle (G15). All four are "decided, not built"
(`supplying-side.md`, gap table). What an ending means (G6), completion (G8), the facts a guard
receives (G9) and how units arise (G11) are not settled either. Both spikes had to invent notation:
X-A a `work-unit/` folder, X-B 34 keys. Any executor built now, in either place, hardens such
inventions, which is the premortem failure each advocate lists second.

So: 4.x is a software-delivery tool plus Ops plus supplied step lists, and says so. The next work is
authored material (the control, one materially different lifecycle), the four contract fields already
decided, and Events' open names. Only then is one interpreter introduced at the move door and the
incumbent's table deleted in the same undertaking. This is D8's candidate order read literally.

**Where it fails.** A contract designed with no running consumer is guesswork; the spikes found gaps
that reading had not. It delays any D8 benefit and depends wholly on two other components' owners. A
time-boxed consumer with an end date is therefore a fair companion to it.

**Two further alternatives, stated and not recommended.** *Retire the generic ambition:* 97.3% of
Missions are software delivery and 749 requested Ops ran without a definition. It contradicts D8 and
R13, so only the Architect could choose it, but U-10 may force the question and the report should name
the option. *A clean separate product:* it removes the shared-package problem and conflicts with
ADR-0007 section 4 on its face. Not credible without reopening that record.

## B. The deferral, and criteria I would accept

Deferring *building* is right. Deferring *without an end* chooses B (F5). The "common first step" is
common in its product, the completed statement. It is not common in its form: B's stops before any
deletion, A's is defined by the deletion. By making Q1 "both" and Q2 "A's order", the notes adopt B's.

Criteria for Q1 extended to the command-level guards. **The figures are my judgement, to be fixed or
changed by someone who is not an advocate before the run.** Population: 11 state-level predicates and 12
command-level guards, 23 conditions.

| | Measure | One way | The other way |
|---|---|---|---|
| **C1 closure** | X-A's 46 failures and the 151 divergent table rows closed by amending the definition | At least 44 of 46, and every remaining row explained: the control can be stated | Fewer than 35 of 46: it cannot yet. **Neither path**; the list goes to the contract's owners |
| **C2 rename** | Rename every state in the definition and data; count capabilities that then decide differently, take a state's name, or are bound to exactly one edge because they encode it | At most 2 of 23: meaning is in names a definition binds | 6 or more: the vocabulary is short. **Neither path** |
| **C3 facts** | Conditions whose facts cannot be had from the record and repository without the incumbent's pipeline or command modules | At most 5 of 23: a component beside is viable for delivery too | 12 or more: a second executor would be a shell round the first. **In place, for delivery** |
| **C4 deletion** (after a decision only) | Files changed outside `specify_cli/status` and direct callers of `wp_state_for` before the classes can go | At most 10: in place is practicable | The closed type must first be replaced in presentation, acceptance and landing: **beside, or wait** |
| **C5 demand** | A named undertaking, with a named person, that would run from a definition with a back-edge in place of an Op | One exists: a pilot has a user | None by the time Q1 returns: **no second executor** |

Reading: C1 or C2 failing means neither path. C3 and C4 separate the paths. C5 can veto B's first
delivery alone. Results between the bounds are reported as undecided, with no lean.

## C. Was either held to a bar the other was not?

**B was let off.** Its yardstick column says "after step N", which Advocate B labels honestly as
promises. The notes then compare those promises with A's measured failures. Unpriced for B:
concurrency on a real record, custody, harness delivery, attribution, recovery, upgrade of its own
records, a second board and machine interface, two sets of agent guidance.

**A is charged with some of the incumbent's defects.** Guards that cannot be satisfied, the acceptance
rule keyed on `review` and the two bases for declared paths are not costs of evolving. Under B they
stay as well, because B keeps the incumbent in service. The bridge's `implement` override is a fair
charge to A, since A must replace it; B must answer the same need elsewhere.

**Where the complaint fails.** The commission says "An experimental successor need not reproduce the
incumbent system's complete feature set" and that adaptation must show "meaningful progress … rather
than merely showing that the existing system can be modified". The *experiments* were allowed to differ.
The *comparison* was not: "Assess both paths against equivalent capabilities". The yardstick itself is
fair to both, and Wayfinder's rule that incumbent code is not the norm is respected.

## D. The experiments

- **X-A** showed one thing about evolution: legality has a single narrow door, and a supplied
  lifecycle can decide there on Core's own lock and store. Beyond that it showed Core can be edited. It
  says so itself. It did not test conversion.
- **X-B** did not hide what it left out; its section 5.4 is a model of disclosure. The notes shrank it.
- **X-E** can describe and cannot move anyone, by its own list: an upper bound on dependence, a lower
  bound on parity, silent on effort (F4, F21).
- **The pre-commitment** was not a fair use: one branch was unreachable and the other turns on a
  counting choice (F4). I found no sign of intent; it could have been seen from data on disk.

## E. Dispositions: the three shared ones I trust least

The advocates had one inventory whose text already leaned to each verdict, so agreement here is weak
evidence. Least trusted:

1. **Landing, 39,995 lines, "retain, compose".** The nearest thing to a sunk-cost retain. "It ran"
   is true. So is the record: 393 of 1,062 Missions were accepted and merged with it, about 400
   forced moves reconcile landings made *outside* it, and such a landing still cannot be recorded
   truthfully (S24). Nobody asked how much of the mass serves the twelve rules and how much serves
   lanes and coordination branches. *Say "retain for now; the guarantee is what is retained" and give
   its size its own question.*
2. **Record routing, 15,802 lines, "another question, retain meanwhile".** Both advocates pass it on.
   Core's own Missions show use shrinking: 29 of 120 created in September name a coordination branch,
   10 of 116 in November **[ran, `meta.json`; Core only; the package also holds the one commit entry
   every Mission uses, which is not in doubt]**. "Another question" hides a candidate for partial
   retirement.
3. **Upgrade runner and old-format readers, 28,411 lines across three packages, "retain".** How many
   projects need them: "none found", meaning no count exists. The guarantee is real; the *window* is
   unstated, and both advocates write "supported window" without giving one.

Also doubtful: the machine interface (one known client). *Possible novelty replace:* F22. *Sound:* the
write discipline, Op record, git safety, transition table and portable fixtures, each resting on a
run or on independence from the product.

## F. The Operator's instruction and the Architect's rulings

| Sentence | Finding |
|---|---|
| "must not prematurely commit us to repairing the surviving implementation" | Respected |
| "Do not introduce further Mission Type or step-name special cases" | Respected (notes 4.5). Advocate B's forecast that the incumbent will need none is untested |
| "Do not redesign or implement the successor FSM during this assessment" | The position respects it. Q2 and Q4 cross it (F16) |
| No release gate | None smuggled. Two items are constraints on 4.x (F25) |
| "Neither option is presumed preferable" | The prior is disclosed, which is to the lead's credit. But notes 3.4 equals the prior, and the prior's own condition for moving ("if Advocate A shows the incumbent's record, board and interface can carry a supplied lifecycle with a bounded change") is never revisited, though Advocate A offered step 5 and its five presentation files in answer |
| "Freeze proposed work that would extend Events' operational lifecycle semantics" (17 December, disposition 5) | Notes 4.3 asks Events for a change. Opening names removes semantics, so I think it complies; the request should say so |

## G. What a sceptical Architect would ask

1. *You cite D8. Why not the decided text that says the hard-coded machinery is retired?* (F1)
2. *Who is the first user of the new executor, by name?* (F3)
3. *How long are there two, who maintains both, and what ends it?* Nothing in the notes.
4. *Migration:* B needs none and leaves two histories with no common reader; A needs readers before
   writers. The notes compare neither.
5. *Maintenance:* A carries about 373,000 source lines while converting; B carries the same, frozen,
   plus a second part. Unstated.
6. *Time to usable capability:* for delivery, zero under both. For another lifecycle, both wait on
   Events and on Charter. The notes never say the wait is **common**, which weakens the case for
   settling place before contract.
7. *Compatibility:* two sets of agent guidance, and a machine interface blind to B's undertakings.
   Agents make most moves, so this is not a detail.
8. *Transition cost:* A's is one tree part converted; B's is two executors without a date. Each is
   named by its opponent and weighed by nobody.

## Claims checked first-hand

| # | Claim in the notes | Result | How |
|---|---|---|---|
| 1 | State names "638 uses against RC9's 635" | **Confirmed in substance; inference void (F2).** By syntax tree I get 615 in 71 files in both; 638 and 635 are lane 2's script | [ran] own count on both checkouts; [read] `trace-lane2.md` |
| 2 | `prepare_transition`, "five call sites" | **Wrong by one. Four calls, not five**: two in `coordination/status_transition.py`, two in `status/emit.py`. A text search gives a fifth hit in a docstring in `emit.py`, and the definition in a third file. The single door holds, slightly narrower than stated | [ran] search for the name; every other hit is an import, a docstring or the definition |
| 3 | "34 modules, 10,984 lines" | **Confirmed as a floor**; 182 and 64,323 with front doors | [ran] Advocate B's tool, then a variant |
| 4 | "46 of 50 … were guarantees" | **Confirmed**; 23 are partly the binding's doing | [read] X-A 4.4, classification list |
| 5 | "guards on 10 moves and the code guards 15" | **Confirmed as recorded**; the lifecycle file and state classes are consistent with it | [read] both; not recounted by script |
| 6 | "Every recorded research undertaking ran as an Op" | **Wrong** | [ran] `meta.json`; [read] `u1/02` |
| 7 | "non-delivery Missions cannot be accepted and closed" | **Wrong as stated**; on B1 true only without a step named `review`; one was accepted and merged in November | [ran], [read] |
| 8 | The two stop conditions as quoted | **Confirmed verbatim**, but partial: three other conditions omitted | [read] both |
| 9 | "a parallel path, not an evolved one" | **Not found** as a quotation | [ran] search under `S` |
| 10 | "A is blocked by Events more tightly than B" | **Contradicted** by Advocate B section 7 | [read] |
| 11 | `is_terminal` at 1 site; 129 comparisons | **Confirmed** | [ran] first; [read] A's output for both |
| 12 | "X-A crossed it in 17 minutes" | **Confirmed**: 21:01:43 to 21:19:08, with Events patched. The ownership gate was still in force then | [read] `TIMELOG` |
| 13 | "97.3% of recorded Missions" | **Confirmed** (1,033 of 1,062); it excludes 749 requested Ops | [read] |
| 14 | "all 863 logs fold under Events 12 and … 13" | **Confirmed as recorded**, not re-run. The same trace: Events' transition contract refuses 23% of those moves | [read] `trace-lane3.md` |

Two of these (6 and 7) are the kind the lead has already met today: a careful source sentence that lost
its qualifier in relay. The yardstick's own page is accurate on 6; the notes are not.

## Findings by direction

| Direction | Findings | Count |
|---|---|---|
| Toward A | F1, F2, F6, F8, F11, F12, F19, F20, F22 | 9 |
| Toward B | F13, F23, F24 | 3 |
| Toward neither | F3, F9, F10, F14, F18 | 5 |
| Method | F4, F5, F7, F15, F16, F17, F21, F25 | 8 |

F7 and F4 also help A. I was cast to argue for the path the lead leans against, and it shows: nine to
three. Read the balance with that in mind. The three toward B are not weak; F13 is the best argument
against the case I was asked to make.

## Where my own case is weakest

- F1 rests partly on reading "no long-lived successor branch" beyond its literal subject.
- F10's "very probably succeed" is from reading 900 lines, not from running anything.
- The figures in section B are judgement.
- Contract first (A.2) is argued from what is missing. Nobody has shown it would work.
- I read the traces and `capital-inventory.md` in part, X-B's record in part and X-D's by search. I ran
  no journey and no test. I did not open the drafted `experiments.md` beyond a search, or
  `orchestration.md`.

## Verdict

**Stands with changes.** Keep 3.1 as candidate dispositions (with section E's three marked weakest) and
"nothing is authorised now". **3.4's reasons and 3.5 do not stand as written.**

Changes I require:

1. Cite roadmap section 8 (disposition 7), ADR-0007 section 4 and D8's candidate sequence, and recast
   decisions 6(1) and 6(7) against them (F1). Print D8's "current Core … successor design" beside them
   (F13).
2. Remove the Saving Grace inference (F2) and "blocked more tightly" (F6). Quote X-A as written, both
   halves (F7).
3. Correct the two claims about research and non-delivery Missions; call the first user unshown (F3).
4. Withdraw 3.5, and do not present X-E as firming the leaning (F4).
5. Give the deferral an end, an owner and a default (F5), with criteria fixed by a non-advocate that keep
   C3, C4 and C5 and cover the twelve command-level guards (F9, F10).
6. Add contract first as an arrangement, and compare the four missing considerations for all three (F14,
   F17).
7. Mark Q2 and Q4 as available only after a decision (F16).

If after 1 to 4 the lead still leans to B's order, the honest ground is reversibility of records and the
risk of stopping half converted. Those two are sound, and I would accept a leaning resting on them, held
with **low** firmness.

## The dissent I would keep even if nothing changes

> **Dissent of the opposed lens (Reviewer Renata, a delegate of this session; not independent of it).**
> I do not support a leaning toward a second executor beside the present one. Direction already Decided
> says the hard-coded lifecycle machinery is to be retired, and the accepted product direction is one
> evolving line. A second executor that may take over software delivery "last, or never" is a way of not
> doing the first and of straining the second. The case for it leans on users nobody has named, on an
> earlier undertaking that was forbidden to touch the layer it is blamed for leaving alone, and on a
> comparison between measured faults and promises.
>
> Nor do I support starting conversion in place today. Neither path has an input: Charter cannot yet bind
> a lifecycle to a Mission Type, and Events cannot yet record its states. An executor built before that,
> in either place, would invent the contract and then defend its invention. The place of the interpreter
> is the second question. The first is the authored statement of two different lifecycles and the
> contract that carries them.
>
> I would have the report recommend that order; one interpreter, introduced once, with the incumbent's
> table deleted in the same undertaking; and, if a pilot beside the incumbent is wanted to test the
> contract, one named undertaking, one named user and an end date fixed before it starts. "Not decided
> now" without those three is a decision for two executors, taken by nobody.
