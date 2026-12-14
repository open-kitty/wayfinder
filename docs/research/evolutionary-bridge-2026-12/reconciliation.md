---
okf_version: "0.2"
title: "Evolutionary Bridge: reconciliation with the reference"
description: "What the delegate lab's findings change in Wayfinder's reference, what they leave alone, traces for rejection and stale transitions, a referral and a handover note."
doc_status: draft
updated: 2026-12-13T00:00:00Z
type: Context
kind: Reference
tags: [research, reconciliation, lifecycle, placement, migration, modularity, custodian-lab, candidate]
related:
  - research/evolutionary-bridge-2026-12
  - research/evolutionary-bridge-2026-12/synthesis
  - research/evolutionary-bridge-2026-12/debrief
  - architecture/domain/work-packages-and-execution
  - architecture/domain/placement-and-lifetimes
  - architecture/logical-architecture
  - architecture/candidate-realisations
  - plans/open-decisions
---

# Evolutionary Bridge: reconciliation with the reference

> [!NOTE]
> **Research record.** Prepared on 13 December 2026 for Operation Clear
> Bearings. It reconciles Wayfinder's reference with the
> research of the lab of the Architect's delegate in this folder and with what the commission relayed of the
> lab's later work. It is evidence and proposal. Nothing here is decided
> by it, every refinement it proposes is **Candidate**, and nothing was
> executed.

## What this record rests on, and what it lacks

| Source | Standing here | Pin |
|---|---|---|
| The lab's [synthesis](./synthesis.md) and [debrief](./debrief.md) | *Reported.* Read in full | Wayfinder branch `claude/jolly-noether-nsp4d6` at `863efd2` |
| Events source | *Observed* by this session, read only | `spec-kitty-events` at `86df42496c94` |
| Core source | *Observed* by this session, read only | `spec-kitty` at `2305803666942` |
| Charter contract | *Observed*, read only | `spec-kitty-charter` at `914d0e6` |
| Fifteen Core issues and pull requests (#8177, #8178, #8176, #8162, #8169, #8149, #8171, #8172, #8152, #8180, #8096, #8167, #5411, #8179, #5630) | *Reported.* Read by a helper session from the public pages on 13 December; quotations from them are short and were not re-read by this session | As the pages stood that day |
| The commission, a condensation by the dispatching session of a message from the Architect's delegate | *Relayed.* Where a statement below has no other source it is marked **relayed** | Not a document in any repository |
| The lab's working records in the Core repository: `custodian-lab/unfinished-business/`, chiefly `phase-2/stream-B.md` | *Reported.* Read by this session for section A | `spec-kitty` branch `claude/jolly-noether-nsp4d6` at `0ae19544` |
| A handover between the Architect's delegates, and supporting records, supplied by the operator on 13 December 2026 | *Relayed.* Supplied to the dispatching session as reference, not to be copied here; this session received a condensation and did not read them. The handover says of itself: "I have not independently reproduced the latest runtime findings or inspected live PR heads." | Not in any repository |

**What rests on the operator-supplied records.** This session did not
read them; the passages below are as the dispatching session quoted them.
They are cited as *operator-supplied, 13 December*:

- the **ratification** of Option A on #8177. The handover: "[The Architect]
  ratified … Ordinary review rejection is a legitimate unforced lifecycle
  transition. Events should accept the three legitimate edges without
  requiring force, preserving reason, review-reference and applicable
  actor-authorisation requirements; Core should remove the automatic
  promotion in move-task." The lab's own record predates it and says
  "not yet approved"; the issue's page records no decision;
- the **direction on asset precedence** for #8178: "Explicit operator
  selection > project configuration > user-global defaults > distribution
  defaults, subject to binding restrictions." Endorsed as a direction;
  how explicit selection differs from default discovery is still open in
  the lab's list;
- the lab's table of what it **disproved or abandoned** (section B).

## A. Rejection, authority and stale information

### What is observed

- **Events names a family of four.** "The **review-rejection transition
  family**": `in_progress`, `for_review`, `in_review` and `approved`, each
  to `planned`. "For every event in the family, the emitting agent MUST
  set: `force = True`" and a reason; "Unforced backward transitions are
  contract-invalid" (`src/spec_kitty_events/status.py`, module
  docstring and `_REVIEW_REJECTION_FAMILY`, at the Events pin).
- **Events' edge table calls itself a mirror.** "Mirrors core's lane
  machine … at pin 512567ee…"; "Core's write service is the write
  authority; this table is a read-side mirror" (same file, the comment
  above `_ALLOWED_TRANSITIONS`).
- **Core's machine has three edges back to `planned`, unforced, each on
  evidence.** `InProgressState`, `InReviewState` and `ApprovedState` list
  `Lane.PLANNED` among their allowed targets; `in_progress → planned`
  "requires reason", `in_review → planned` requires a structured review
  result, and `approved → planned` requires a `review_ref`
  (`src/specify_cli/status/wp_state.py`, at the Core pin). There is no
  `for_review → planned` edge in Core. These are the three edges.
- **Core promotes them to forced when it emits.** `move-task` asks the
  Events validator whether the edge is legal without force and, since it
  is not, emits `force=True` with a synthesised reason: "stay force-free
  ONLY when the internal FSM *and* the shared wire contract … both accept
  the edge force-free" (`tasks_transition_core.py`, `build_transition_plan`
  and `_wire_contract_allows_force_free`). The Events docstring asks for
  exactly this: "either fail locally with a guidance message, or
  auto-promote `force=True`".
- **Core names itself the authority.** "the WPState objects in
  `wp_state.py` are the SOLE authority for the transition edge graph"
  (`status/transitions.py`).

*Reported* by the lab (`phase-2/stream-B.md`), and decisive for the
reading:

- **The disagreement is inside Events.** Its write-service parity corpus,
  whose oracle is Core, "acknowledges unforced
  `in_progress|in_review|approved -> planned`", and "The Java write
  service has no force rule for these edges". Only the wire validator
  requires force. The lab records that this "disproves stream C's
  hypothesis" that the write service would refuse such rows.
- **History.** Events chose "force-required" in May 2026; Core then made
  `move-task` conform by promoting to forced, leaving its machine
  unchanged; "Events ruling D4 (2026-11-09 …) aligned the validator with
  Core's edge graph and kept the guard." Only `move-task` asks Events;
  other Core writers pass the caller's flag through.
- **The lab's conclusion:** "the intended semantics were not
  established."

*Interpretation.* An ordinary outcome of review, non-acceptance, is
written as an exceptional act. The exception flag then carries two
meanings: "this departs from the rules" and "this is a rejection". A
reader of the record cannot tell them apart, and a rule that admits
forced events admits both.

### Option A, and what it does not close

*Reported* (the lab's record): under Option A the Events validator
"requires force only for `for_review -> planned`, which is not a Core
edge. The three edge members are valid unforced on their evidence". Core
"needs no code change", only rewording and re-pinned tests; `move-task`
"stops promoting force for the three edges" by itself once the validator
changes. Forced rejections already recorded stay valid; "No event is
rewritten." The draft could not be pushed and exists as a patch.
*Relayed* as ratified by [the Architect] (*operator-supplied, 13 December*, quoted
above). Version and compatibility are the implementers'.

One precise point the ratification leaves: it speaks of "the three
legitimate edges". Events' family has a fourth, `for_review → planned`,
which is not an edge of Core's machine and stays force-required under
Option A. Whether returning work that is waiting for review, and not yet
under review, is a rejection, a withdrawal or not a legitimate move at
all is not said anywhere this session read.

*Reported* (same record, run on Events 11.5.0), a rejection that arrives
after `approved → done`:

| Stale change | Unforced | Forced |
|---|---|---|
| `approved → planned` | dropped; the work stays `done` | applied; the work reopens |
| `in_progress → planned` | dropped | applied |
| `in_review → planned` | **applied; the work reopens** | applied |

"Option A closes the first two rows. It does **not** close the third: the
fold exempts rejection rollbacks out of `in_review` from continuity,
forced or not."

*Interpretation.* The lab's diagnosis, as relayed, is that the exception
flag stands for legality, authorisation and admissibility at once. The
table shows it: forcing a change is what makes a stale one apply, and
for one edge staleness is not checked at all.

### Three concerns, kept apart

**Candidate.** Whether a recorded change of standing should be taken has
three separate answers. They are semantic concerns and imply no topology:
one party may answer all three.

| Concern | The question | Who can answer |
|---|---|---|
| Legality | Is this change one the domain allows at all? | Whoever owns the meaning of the standings |
| Authorisation | May this actor make it? | Whoever locates decision authority |
| Admissibility | Does it fit what is recorded now? A change states what it changes *from*; if the record has moved on, it does not apply | Whoever keeps the record |

**Candidate principle:** *exceptional authority does not make stale
information current.* Authority can answer the second question, and may be
allowed to override the first. It cannot answer the third: an instruction
written against an earlier state is about that state, whoever signed it.

How this sits with the reference: it applies
[historical evidence and current applicability](../../architecture/domain/decisions-and-operational-history.md#historical-evidence-and-current-applicability)
to a change in transit, and it matches the Candidate that "an acceptance
names the identity of the content it accepted". With the coordination and authority pages it raises no
conflict: legality and authorisation were already separate there.
Admissibility was not named. Events' own ADR-0002 says "Consumers, core
included, adapt" of the events domain's contracts
(`docs/adr/0002-events-domain-owns-its-services.md`, at the Events pin);
the lab's review notes that it speaks of the events domain and not of
lane legality, so it does not settle who holds the rule. Events' ruling
D4 aligned the validator's edges with Core's and kept the force guard:
it settled the edge set and left the meaning of force as it was. Option
A changes what D4 kept.

**Open, and not settled by any of the above:** whether an exceptional
override may deliberately continue from a state the record has left, and
under what conditions.

### Five traces

Lanes are the software's; the meanings are the domain's. "Admitted" and
"refused" say what the three concerns give, not what any release does.

| # | Trace | Legality | Authorisation | Admissibility | Outcome | Standing |
|---|---|---|---|---|---|---|
| 1 | **Legitimate rejection.** A reviewer with authority returns work from `in_review` to `planned`, with the review's result and reason; the record shows `in_review` | Allowed, as an ordinary edge | Held | Fits | Admitted, **not forced** | *Relayed* as ratified (Option A, operator-supplied). Observed today: `move-task` emits it forced |
| 2 | **Unauthorised rejection.** The same change from an actor who may not reject | Allowed | Not held | Fits | Refused, on authority. Force does not help | **Candidate.** The relayed ruling keeps "actor authorisation"; how it is established is [open](../../plans/open-decisions.md#what-an-assurance-claim-establishes) |
| 3 | **Delayed rejection after done.** A rejection written against `approved` or `in_review` arrives after the record reached `done` | Allowed as an edge | Held | **Does not fit:** the record has left the state the change names | Not applied, forced or not | **Candidate.** *Reported* today: applied when forced, and from `in_review` applied even unforced. Option A does not change the second |
| 4 | **Authorised reopen from the current state.** Someone entitled reopens finished work, stating `done` as where it stands | Not an ordinary edge; needs the exceptional path | Held, and for the exception | Fits | Admitted as an exception, with actor and reason | **Open.** Whether and how finished work is reopened is the exceptional-continuity question |
| 5 | **Historical replay.** Old records are read again, including rejections recorded as forced | Judged by the rules then in force | As recorded | Each fits its predecessor | Accepted as history; not re-judged by today's rule | **Candidate.** Version and compatibility are the implementers', as relayed |

Trace 3 is the one that separates the concerns: every rule that asks only
"is the edge legal, and was it forced by someone entitled?" admits it.
The rule relayed as ratified answers trace 1. Traces 3 and 4 are what remains.

## B. Hypotheses corrected

The lab set out to show how far Core is from the intended architecture
and found several of its own expectations wrong. Those results are kept.

| Hypothesis | What the evidence gave | Standing |
|---|---|---|
| Forgotten predecessors remain as compatibility shims | Deleted on 3 July 2026 | Operator-supplied (the lab's overview and the handover) |
| Tests enforce parallel tracks that were abandoned | One implementation, with gated doors or deliberate error contracts | Operator-supplied |
| The activation ledger and a legacy reader duplicate one another | One resolver, with a recorded exit | Operator-supplied |
| Several readers of `meta.json` | One parser and one decoder | Operator-supplied |
| The default flow of #8149 ends in a traceback | Refuted by the reviewer's run: the default flow lands the verdict correctly; the kept-branch flow diverges silently (synthesis, 1.1) | Reported |
| The Events write service would refuse unforced rejections | Disproved: its parity corpus accepts the three (the lab's stream B record) | Reported |
| The lower layers cannot be tested on their own | With the top package blocked, `kernel`, `charter` and `glossary` import; `mission_runtime` does not (debrief, A3) | Reported; weakened, not reversed |
| Imports run upward in mass | 93 and 131 upward imports from the two runtime packages; 90 of the 93 sit inside functions and 3 at module level (the review). The commission says one module-level upward import remains | Reported and relayed; the counts are not reconciled here |
| Integration would remove about 40% of about 107 thousand lines | The lab's own review: from module docstrings, it "should not carry weight in a decision" | **Withdrawn as a weight.** The reference never cited the figure |
| Moving the two path hubs down wholesale | Not recommended by the lab | Operator-supplied |
| One cycle of 59 units; 94 eagerly loaded modules | Not recounted by the review or here | Kept, with that qualification |

**What the lab reports as the real concerns:** allowlists that grow under
unchanged row counts (#5630); caps and drain dates that have gone stale;
documents describing wheels that do not exist (#8179); eager set-up; path
hubs that mix responsibilities; dependency inversion left incomplete.

**Candidate reading for the reference.** Packaging, encapsulation,
coherence of responsibility, dependency direction, operational
independence and distribution independence are six separate properties
of a part. A part may have any of them without the others, and they are
not rungs of a ladder. The lab's table of modules shows each combination.
*Recover the abstraction before relocating the implementation:* a part
moved before its responsibility is coherent carries its entanglement with
it. No target for deletion, imports or extraction follows from this
record.

## C. Directions reported, reflected and not implemented

| Matter | What is reported or relayed | For the reference |
|---|---|---|
| #8178, asset precedence | *Reported:* two walks give opposite orders for project and user-global. **Endorsed direction** (operator-supplied): "Explicit operator selection > project configuration > user-global defaults > distribution defaults, subject to binding restrictions." Open: how explicit selection differs from default discovery | **Selection precedence is not authority.** Which copy of an asset is picked says nothing of whether it binds or applies. This is the distinction the Open Book package carries for Charter (Charter pull request 762, section 7, W40-2 and its frame). No schema follows |
| Events status types | *Relayed:* consolidate only where the semantics are identical | *Shared representation does not establish shared meaning* (Candidate principle) |
| #8167 | *Reported:* one resolver now delegates to the kernel's; merged. *Relayed:* evidence is from Linux only | Evidence, with its limit |
| #5411 | *Reported:* a submodule's working tree is taken for a linked worktree. A lab comment: "the two questions may legitimately differ" | The root of a Git repository, of a project and of a working copy are three things. Already the reference's position on [placement roles](../../architecture/domain/placement-and-lifetimes.md#placement-roles) |
| #8179 | *Reported:* an accepted Core record says wheels cut over together; two were cancelled; the kernel's manifest declares no dependencies and imports three | *Independent utility does not imply independent distribution* (Candidate principle) |
| #5630 | *Reported:* ledgers count subpackages, so imports doubled under unchanged counts. Direction: "not to re-key automatically". *Relayed:* an exception ends on a condition, not necessarily a date | A recorded exception says what ends it. *Inversion should reduce exceptions, not make their administration more sophisticated* (Candidate principle) |

**Responsibilities and intended guarantees** (**Candidate**), which do
not wait on the implementation questions those issues leave open:

- **Selecting among copies of an asset** is a consumer's responsibility.
  Intended: one stated order per consumer, the same wherever that
  consumer resolves; an explicit selection by the operator is told apart
  from default discovery; what was selected, and from where, can be
  seen. Selection confers no force and no applicability.
- **Naming the context of work** is the responsibility of whoever places
  work. Intended: the repository, the project and the working copy are
  each identified by what they are and never derived from one another's
  location; where two consumers legitimately need different answers,
  each says which question it asked.
- **Stating what a part can do alone** is its owner's responsibility.
  Intended: a part is described by the properties it has (section B),
  and a record that promises a separate distribution is kept true or
  withdrawn.
- **Holding an exception** is the responsibility of whoever granted it.
  Intended: each allowance names the condition that ends it; an
  allowance whose count hides growth is not a ledger of what it allows.

## D. Placement

- *Reported* (issue #8176, an operator ruling of 13 December recorded
  there): "Missing Mission metadata must never silently select a
  destination."
- *Relayed* ([the Architect]'s ruling): internal work-package specifications,
  planning and operational updates never go directly to the protected
  main line; branch protection is no substitute for correct placement.
- *Reported* (#8149 and its pull request #8162): after landing, a late
  verdict went to a retired coordination branch and reported success;
  rulings there include "Refuse on main".
- *Reported* (#8169): "Lane-written `kitty-specs/` content belongs on the
  coordination branch when the Mission has one".
- *Relayed*, as now implemented under those two changes: the phase of
  work is read from the record of consolidation and the landed content,
  never from whether a ref exists; before close, writes go to the
  coordination place; after close, to the invoking topic branch when it
  carries the landing; writes to the protected main line are refused
  with a next step that works.

**Against the reference.** The reference already separates a logical
destination, its physical place and the storage mechanism, supports both
co-located and separated arrangements, and gives lifetimes separately.
It makes no claim of a compulsory shared working copy or of a single
coordination arrangement; none was found to correct. One thing was
missing and is added as a Candidate: *a destination that cannot be
determined is refused, not defaulted.* And one caution is recorded: that
a ref exists, or no longer exists, establishes nothing about where work
stands. The #8149 defect was a lifecycle read from a ref's existence.

## E. Migration

- *Reported:* the floor is 3.2.7 (debrief, part C; `runner.py:159`).
- *Reported* (#8171, #8172, #8152, #8180, #8096), with rulings quoted on
  their pages: below the floor "UNSAFE commands are blocked"; a migration
  recorded as done without running was retired ("Do not keep the harmful
  transformation just to keep its tests"); "upgrade repairs, reported";
  a status write that drops committed events is "a confirmed integrity
  concern".

**Candidate statements for the reference**, each from the evidence above:

- **Protect by the integrity condition, not by the name of the command.**
  The floor guarded one command while others changed the same projects.
- **A requirement may be retrospectively satisfied; an action cannot be
  retrospectively performed.** Recording that a project meets a condition
  is true or false today. Recording that a transformation ran, when it
  did not, is false whatever the project's state. *Adopting a ledger is
  not historical execution.*
- **A preview and the run it previews share one account of eligibility.**
  #8152 item 2 was a preview that refused and a run that proceeded.

These sharpen
[existing supported guarantees](../../architecture/domain/guarantees.md#existing-supported-guarantees)
and
[historical evidence and current applicability](../../architecture/domain/decisions-and-operational-history.md#historical-evidence-and-current-applicability);
they are not added to those pages by this change. *Relayed* as a
candidate illustration only: a `BuiltInPackMissing` failure on import.
*Relayed* operational lessons: preserve evidence before archiving; judge
delivered work, not labels.

## F. Across domains

| Finding | Standing | For the reference |
|---|---|---|
| Lane legality is held in three places: Core's state objects, an Events mirror pinned at an old Core commit, and an Events write service | *Observed* for the first two; *reported* for the third. The lab's review calls "disagree" an interpretation; one difference is observed (section A) | **An open allocation**, added to the worklist. Do not merge the tables before it is settled |
| Charter's contract lists guard names taken from Core's lanes | *Reported;* the review adds that a client implements them | A guard's name confers no Charter authority over the workflow |
| "The charter serves it and does not render" | *Observed* (`contracts/charter/schemas/EffectiveStepPrompt.yaml`) | **Corrected** on [candidate realisations](../../architecture/candidate-realisations.md): rendering is a consumer's |
| The fold of status is taken from Events by Core | *Reported* (debrief, B1) | A responsibility that did move. Kept as a counterexample to "nothing has been transferred" |
| Events' technical contract is extensive; its semantic contract is not described | *Reported;* consistent with ADR-0005 | **Clarified** on the [logical architecture](../../architecture/logical-architecture.md) |
| Charter's deployment independence (ADR-0086) | Not checked here | Named as a gap |
| Drain dates and version pins | *Reported* stale in places; not verified here | Named as a gap |

**Counterexamples to our own model, kept:** a responsibility has moved
between components without a transition being authorised by Wayfinder
(the status fold); a consumer's contract already settles a shared meaning
in practice (the Events validator for backward edges), which
[ADR-0006](../../adr/0006-component-contracts-and-semantic-authority.md)
does not describe; and Core, which the reference treats as the adapter,
is named by Events as the source its table mirrors.

**A real contradiction, stated as competing contracts.** For a move back
to `planned`:

| | Core's machine | Events' contract |
|---|---|---|
| Is it ordinary? | Yes: three edges, each on evidence | No: a family of four, each requiring force |
| Who is the authority? | "SOLE authority", by its own text | "a read-side mirror" of Core, by its own text, yet the one whose answer Core defers to |

Alternatives: Events conforms to Core's rule (relayed as ratified for the three edges); Core
conforms to Events'; or a domain responsibility owns the meaning and both
express it. The third is what ADR-0006 asks for and nobody yet holds it.

## What this change does to the reference

| Page | Change | Kind |
|---|---|---|
| [Work Packages and execution](../../architecture/domain/work-packages-and-execution.md#endings-and-what-follows) | Non-acceptance is an ordinary outcome, not an exception; the three concerns; the principle | Candidate, added |
| [Placement, custody and recovery](../../architecture/domain/placement-and-lifetimes.md#co-located-and-separated-arrangements) | An undeterminable destination is refused; a ref's existence establishes nothing | Candidate, added |
| [Logical architecture](../../architecture/logical-architecture.md) | Which Events contract is missing | Clarified |
| [Candidate realisations](../../architecture/candidate-realisations.md) | Prompt rendering is not in the Charter service | Corrected |
| [Open decisions](../../plans/open-decisions.md#who-holds-the-legality-of-a-change-of-standing) | One open allocation | Added |

Nothing was promoted. No guarantee, exchange or diagram needed changing:
none of them stated a lane, a force flag or a module count.

## Referral to the Architect

Consequential and open; the rest is Candidate wording that can wait.

1. **Who holds the legality of a change of standing?** Core's machine,
   Events' contract, or a domain responsibility that both express. The
   ratification relayed on #8177, if confirmed, settles one rule and not the holder. A precise
   case for whoever holds it: Events names a fourth move,
   `for_review → planned`, that the ratification's "three legitimate
   edges" leaves out. *Recommendation:* name the holder before the tables
   are unified.
2. **Is admissibility against recorded state a domain guarantee?** If so,
   "a change that states a standing the record has left is not applied"
   belongs with the guarantees, and trace 3 becomes a scenario. The
   ratified rule does not provide it: a rejection out of review still
   reopens finished work. *Recommendation:* yes, as a Candidate guarantee
   first.
3. **May exceptional authority continue from a superseded state, and when?**
   Trace 4. *Recommendation:* none; it needs its own cases.
4. **Is selection precedence to be stated in the reference as distinct
   from normative authority?** It is implied and not said.
   *Recommendation:* yes, with the Open Book decisions.

Not referred: the four implementation questions under section C, the
ownership of #8176 and the remaining relayed items. None needs
architectural authority.

## Handover note for the Architect's delegate

For [the Architect] to relay.

- The reference now says that non-acceptance is an ordinary outcome and
  that legality, authorisation and admissibility are three concerns. It
  names no component for any of them.
- Your three edges are confirmed in Core at `2305803`: `in_progress`,
  `in_review` and `approved` to `planned`. Events names four; `for_review
  → planned` is in its family and not in Core's machine. That fourth edge
  is yours to account for.
- Your delayed-rejection table is cited from `phase-2/stream-B.md`. Its
  third row, a rejection out of `in_review` reopening finished work
  unforced, is the case Option A leaves; it is referred to the Architect
  as a question of guarantee, not as a defect report.
- Your record still says Option A is "not yet approved". The ratification
  is cited here from the operator-supplied handover; a line in the lab's
  record would let others cite it from a repository.
- **A discrepancy for your environment to settle:** #8176 (planning falls
  back to the checked-out branch when metadata is missing). You name
  Legacy as its owner; Legacy's own handover is reported not to confirm
  one. It blocks nothing here.
- Lessons from this exercise, for whoever commissions the next: clones
  were shallow; repositories needed explicit attachment before they could
  be read; an archived session can strand unpushed work, and a session
  marked failed may hold usable work; two writers on one branch
  overwrote each other twice in two days.
- Your negative results are kept as results. The 40% figure carries no
  weight here and was never cited by the reference.
- "Who holds lane legality" is on the Architect's worklist as one open
  allocation. Until it is answered, the reference asks that the tables
  not be merged.
- Not checked here, and worth a line from you: Charter's ADR-0086 against
  current contracts; which drain dates and pins are stale.

## Limits

- One agent session, reading source and research. Nothing was run.
- The operator-supplied handover was not read by this session; the
  ratification, the precedence direction and the lab's list of disproved
  hypotheses are cited from it as the dispatching session quoted them.
- The lab's record in Core was read for section A only. The Events Java
  write service and its parity corpus were not opened here; what is said
  of them is the lab's.
- The issue pages were read by a helper session and are quoted briefly;
  this session did not re-read them.
- Core was read at one commit later than the lab's pin (`07efe7d464f1`);
  the passages cited were not compared between the two.
- The search for claims to correct was by text and by reading the pages
  named above. A claim worded differently would have been missed.
