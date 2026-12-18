---
okf_version: "0.2"
title: A reconciliation event for diverging status records, December 2026
description: "Is an explicit reconciliation event the right way to resolve two clones' conflicting status decisions? Evidence and advice, with what it means for Events #331. Not a decision."
doc_status: draft
updated: 2026-12-18T00:00:00Z
type: Context
kind: Reference
tags: [research, events, core, status, continuity, override, reconciliation, concurrency]
related:
  - research
  - research/operation-event-horizon
  - adr/0006-component-contracts-and-semantic-authority
  - adr/0007-core-executes-work-and-consumes-established-governance
  - adr/0008-operational-coordination-decides-transitions-and-events-records-them
  - architecture/domain/decisions-and-operational-history
  - architecture/domain/work-packages-and-execution
  - architecture/domain/guarantees
---

# A reconciliation event for diverging status records, December 2026

*Research evidence, 18 December 2026. Evidence and advice, not
architecture and not a decision. The view is the record of progression
between operational coordination and Events, the allocation proposed in
[ADR-0008](../../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md).*

**The question.** The operator asked on 18 December 2026: "Can we dispatch a
research squad to investigate the option of a reconciliation event?" The
Custodian Lab dispatcher commissioned this Op to answer it. A
*reconciliation event* here means an appended record that resolves a
divergence between clones. It states the reconciled state, the authority
behind it and the conflicting rows it supersedes. The Op compared it with
five alternatives:

- (a) force;
- (b) Core's merge driver plus a person;
- (c) a seed or state assertion;
- (d) coordination refusing the second move;
- (e) a deterministic rule in the fold.

During the Op the operator decided that Events #331 waits for this report.
Section 1 therefore gives the reading for #331 first.

**How it was done, and how independent it is.**

- **The Op.** One session ran it as a governed Op in Wayfinder
  (`researcher-robbie`, invocation `01MA441WB88GE2HBJ0BM1Q7H1Q`), with the
  released `spec-kitty` 4.0.0rc9.
- **The squad.** Five profile-loaded subagents worked through distinct
  lenses (`procedure:adversarial-squad-deployment`):
  - in favour (`architect-alphonso`);
  - opposed (`reviewer-renata`);
  - Core coordination (`python-pedro`);
  - Events record integrity (`java-jenny`);
  - outside practice (`researcher-robbie`).
- **Independence.** They share this session's model and brief, so they
  are not independent of it or of each other. What is marked
  [Verified] this session checked itself.
- **Read-only.** Nothing was changed in Events, Core or Charter.

**Revisions.** Evidence, cited at these revisions; none of it is intended
architecture.

- **Events:** `open-kitty/spec-kitty-events`, PR #331 head `4d446ab6`
  (base `7193f17b`).
- **Core:** `open-kitty/spec-kitty` at `56cfbeab`.
- **Wayfinder:** `main` at `5037b3b`.

| Label | Means |
|---|---|
| **O** | Observation. [Verified] when this session checked it first-hand; [Delegate] when a squad member did and this session did not re-run it |
| **I** | Interpretation |
| **H** | Hypothesis, not tested |
| **P** | Proposal. Nothing here is decided |

## 1. What this means for Events #331

**P. Merge with changes. Do not hold #331 for a different design.** The
changes are to the documentation. The choice is the operator's.

**Why not hold.**

- **O [Verified]. The divergence does not occur in the real history.**
  Core's 872 readable status logs (31,960 transition rows) were replayed
  with #331's fold ([probe](./probes/replay_forks.py)). They hold no fork
  in which two unforced rows leave the same `in_review` for different
  lanes.
  - #331's fold drops 20 real, unforced rows. The re-review also measured
    20.
  - All 20 are stale or duplicate restatements, for example
    `genesis → planned` when the WP is already `planned`, or
    `approved → done` when it is already `done`. None is an approval
    against a rejection.
  - The opposed lens found the same with a different detector
    [Delegate]: 32 near-forks, all of one same-actor pattern
    (`in_progress → for_review`, then `in_progress → planned`), none from
    `in_review`.
  - H: a fork resolved by hand at merge time leaves no trace in the
    logs, and the clones were shallow, so merge history was not
    inspected.
- **O [Verified]. The scenario can be repaired without force and
  without a new record.** This is the re-review's scenario
  ([probe](./probes/fork_resolutions.py)): base to `in_review`, then an
  approval in one clone and an unforced rejection in the other.
  - The union folds to `approved`.
  - Appending an ordinary unforced `approved → planned` with a
    `review_ref` gives `planned`. #331's Option A makes that edge valid
    without force.
  - A later rework claim then applies (`claimed`).
  - So the recovery "re-issue the rejection from the reconciled state"
    exists on #331 as it stands.
  - I [Core lens]: the repair depends on the Events version. Core pins
    `spec-kitty-events>=11.5.0,<12` (`pyproject.toml:80`, [Verified]).
    On 11.5 the same union already folds to `planned` [Delegate], so
    the re-issued row would be a self-transition, which Core's emit
    path does not produce. An ordinary transition works as a repair
    only once every clone reads with 13. COMPATIBILITY 13.0.0 says recovery
    needs `force`. Either it does not, or the probe misses a guard that
    Core's write path adds (not checked).
- **I. The representation question is additive and independent of
  #331.**
  - Up to 12.0.0 the fold also settled this fork by a rule. It was a
    lifecycle rule (#69), the kind ADR-0008 (proposed) moves out of
    Events.
  - #331 replaces it with an order rule: "of two exits from one lane,
    the first folded holds".
  - Neither rule is a recorded decision. Holding #331 would not bring
    one closer.

**Changes proposed for #331.** Documentation only; they add no mechanism.

1. In COMPATIBILITY 13.0.0, "Outcome to note", state the recovery that
   needs no force: append the rejection again from `approved`, with its
   `review_ref`. Or say why Core cannot use it.
2. State that the Java folds drop the same row **without any log**.
   - O [Verified]: neither `StatusReducer` nor `TransitionFold` has a
     logger; both drop in `shouldApply`/`arbitrate`
     (`service/event-log/.../reducer/StatusReducer.java` around L354,
     `service/command-cli/.../authority/TransitionFold.java`, both at
     `4d446ab6`).
   - So the read service and the write fold drop a recorded decision
     silently. COMPATIBILITY names only the Python WARNING.

3. Where COMPATIBILITY names Core's merge driver as the safeguard, name
   its limits as well:
   - it runs only on the merge-driver path;
   - only in clones where it is configured;
   - its refusal leaves only one side in the working file (below).

**Preconditions for Core adopting 13.0.0.** These are for Core, not for
#331. **P.** Merging #331 in Events is safe on its own, because Core
pins `<12`. The risk arrives when Core moves its pin, so that move is
what these preconditions should gate.

- **O [Verified]. Not every merge path runs the fork check.** At
  `56cfbeab` only the merge driver
  (`src/specify_cli/consolidation/drivers.py:246`) calls
  `detect_concurrent_fork`.
  - Auto-rebase resolves a `status.events.jsonl` conflict by a plain
    union (`src/specify_cli/lanes/auto_rebase.py:365-395`,
    `merge_event_log_texts`).
  - `consolidation/bookkeeping_projection.py` unions too.
  - H: whether a lane rebase ever carries rows for the same WP on both
    sides is not established. If it does, the re-review's case reaches
    the log without the safeguard that COMPATIBILITY names.
- **O [Verified]. The safeguard is clone-local.** Core's
  `.gitattributes` maps `kitty-specs/**/status.events.jsonl` to
  `merge=spec-kitty-event-log`. The driver itself lives in `.git/config`.
  The docstring of `_restore_clone_merge_drivers`
  (`src/specify_cli/cli/commands/init.py:614-621`) says it plainly: "a
  teammate's fresh clone has the mapping and no drivers".
  - H [pro lens; not checked]: GitHub's server-side merges do not run
    custom merge drivers either.
- **O [Verified]. When the driver does run and refuses, the obvious
  commit loses the rejection.** See
  [the merge driver](#the-merge-driver-surfaces-the-fork-but-records-no-resolution).
- **I.** COMPATIBILITY names the merge driver as the safeguard, and the
  driver's own docstring calls itself a "retire-able" backstop because
  "the reducer orders a merged fork correctly"
  (`event_log_merge.py:123-131`). On 13.0.0 the second premise no longer
  holds for unforced rejections, so the driver becomes the only guard.
- **P.** Route every status-log union through `detect_concurrent_fork`
  before Core adopts 13.0.0, and make the refusal leave both sides
  visible.
- **P.** Decide, in Core, whether rejections stay forced. Section 3
  argues they should not.

**The operator's question on #331 finding 1.** Restated as a constraint
question in [section 6](#6-constraint-questions-for-the-operator-and-the-architect),
question 1.

## 2. The guarantee, before the mechanism

**I. Wayfinder has already decided the guarantee. Only the mechanism is
open.**

- **The decided rules:**
  - "A divergence is surfaced, not settled silently." Restoring,
    accepting that later work supersedes, or reopening "is a decision
    for whoever may decide its disposition"
    ([operational history](../../architecture/domain/decisions-and-operational-history.md#what-an-actor-does-differently)).
  - "A supported operation includes any reconciliation it asked for,
    and reports what it replaced to whoever holds that work's
    disposition" ([guarantees, protection against silent overwrite](../../architecture/domain/guarantees.md#protection-against-silent-overwrite),
    decided 12 December 2026).
  - A taken-over attempt's "late effects are refused or arrive as
    conflict, never as progress", and "Whether a second taker can be
    refused is declared by the arrangement"
    ([silence, takeover and exclusivity](../../architecture/domain/work-packages-and-execution.md#silence-takeover-and-exclusivity),
    rules 2 and 4, decided).
  - "An override represents an authorised decision … A Boolean force
    flag is not, in itself, evidence of authority" (ADR-0008 §6,
    proposed).
- **The guarantees in play:**
  - **G1:** no recorded decision silently lost.
  - **G2:** the history stays the sole authority.
  - **G3:** independent clones converge.
  - **G4:** a person or coordinator is accountable for the resolution.
  - **G5:** consumers can explain the state.
- **What each decided rule asks for:**
  - **Surfacing** (G1, G5): the divergence is visible to whoever reads
    the record, not only to whoever merges.
  - **A resolution that is a decision** (G4): attributed, made by
    whoever holds the disposition, and appended (G2).
  - **A report of what it replaced** (G1, G5).
- **Convergence** (G3) is a property of the fold.

## 3. Findings

### Force is already routine

- **O [Verified].** Of 31,944 transition rows in Core's logs, 4,284 are
  forced: 4,081 real rows and 203 seeds, in 562 logs.
- **O [Verified]. The most common reasons:**

  | Rows | Reason |
  |---|---|
  | 691 | "canonical bootstrap" |
  | 447 | review rewinds (`in_review → planned`) |
  | 263 + 99 | "Started review via action/workflow command" |
  | 201 | frontmatter history import |
  | 185 | "Force move to planned" |
  | 203 | backfill |

- **I.** Force today stands for five different things:
  - bootstrap;
  - reconstruction;
  - ordinary forward moves that the validator would refuse;
  - review rejections;
  - genuine human overrides.

  The concern that keeping rejections forced would make force routine
  is about a line already crossed. Keeping rejections forced protects
  only the lane outcome, not G4 or G5. It makes force carry still less
  meaning, against ADR-0008 §6.

### Reconciliation is already practised, as free text

- **O [Verified]. Free-text reconciliation already exists.** 309
  transition rows in 118 logs give a `reason` containing "reconcil":
  - 77 forced, 232 unforced;
  - actors include `user`, `claude`, profiled agents and `merge`.
- **I [pro lens; concession].** Most repair desyncs between lane and
  primary branch, not forks between clones. The practice exists. Nothing
  can read it: no fold, gate or consumer can tell these rows from others.

### The merge driver surfaces the fork but records no resolution

- **O [Verified].** `detect_concurrent_fork` refuses the merge when both
  sides leave the same lane for different lanes and one destination is
  a cancellation or a backward move. The text says "Pull, reconcile the
  divergence by hand (keep the cancel/rejection, redo the other), then
  re-run" (`src/specify_cli/status/event_log_merge.py:94-163`).
- **I. Three consequences:**
  - "By hand" on an append-only log invites deleting a row, which loses
    G1 and G2, or keeping both, which is exactly the re-review's case.
  - Which side to keep is a lifecycle ranking in Core's tooling. Under
    ADR-0008 that is the right place, but no recorded authority makes
    the choice (G4).
  - The resolution lives in a git merge commit, not in the domain
    record (G5).
- **O [Verified]. When the driver refuses, the merged file keeps only
  our rows.** `run_event_log_driver` raises before it writes
  (`src/specify_cli/consolidation/drivers.py:236-256`), so git keeps the
  driver's input, our side, as the result.
  - O [Delegate, Core lens; repro under released rc9, whose files are
    byte-identical to `56cfbeab`]: the result is a `UU` conflict with
    no conflict markers. The other clone's rejection is reachable only
    as `git show :3:<path>`.
- **I. The obvious next step loses the rejection.** `git add` and
  `git commit` record our side only, and the other clone then
  fast-forwards to a log without its own rejection: G1 lost, silently.
  The guard on dropped committed events compares the working tree with
  `HEAD` only, so it cannot see this [Delegate].
- **P.** On refusal, write the union (or both sides inside markers) and
  name the event ids in the message.
- **O [Verified]. Core has no repair command.** `spec-kitty agent
  status reconcile` exists as a removed stub that exits
  (`src/specify_cli/cli/commands/agent/status.py:1148` onward), so the
  name is taken.
  - O [Delegate]: `doctor` checks neither continuity nor forks.
- **O [Verified]. The forward-rank ordering is lifecycle knowledge, and
  it sits in Core.** The driver derives the order from
  `CANONICAL_LANES`, which follows the declaration order of the Events
  package's `Lane` enum (`event_log_merge.py:20-37`). Under ADR-0008
  this belongs to coordination.

### Prevention can reduce divergence, not remove it

- **O [Delegate, opposed lens].** Core's status lock is keyed on the git
  common directory, so it holds only on one machine
  (`src/specify_cli/status/locking.py:142`). A review claim is a row in
  the log, so another clone sees it only after a pull.
- **I.** Git clones have no single place where every append lands.
  Outside practice agrees [Delegate, outside lens]:
  - EventStoreDB's expected-version check and Axon's conflict resolver
    need one authoritative stream;
  - Fossil refuses a commit that "would fork", yet a sync can still
    create a fork, and Fossil only warns.
- **I.** Wayfinder's rule 2 already lets an arrangement declare whether
  a second taker can be refused. With git clones that can only be
  best-effort. A shared coordinator would make prevention real (see
  section 5).

### The fold settles the fork by order, and only Python says so

- **O [Verified]. The re-review's case reproduces.** Unforced:
  `approved`. Forced rejection: `planned`. Rework built on the dropped
  rejection drops too.
  - The Events lens checked all 720 permutations [Delegate].
  - The approval and the rejection share the same `from_lane`, so the
    first in `(at, event_id)` order holds. The other is dropped
    (`src/spec_kitty_events/diary.py:1506-1562`).
- **I.** That is option (e) already in force: a deterministic rule set by
  the clock. It converges (G3) and uses no lane vocabulary. It loses G1
  and G4.
- **O [Verified]. Only the Python fold says it dropped a row.** Python
  logs a WARNING; both Java folds drop silently (section 1).
- **O [Verified]. Duplicate ids can make the fold depend on file order.**
  When two real rows share an `event_id`, `_dedup_transitions` keeps the
  first in file order (`diary.py:1907-1924`). Only seed duplicates take
  the canonical minimum.
  - Core's merge refuses conflicting payloads under one id
    (`merge_event_payloads`, `event_log_merge.py:166-185`), so through
    Core this needs a corrupt record.
  - I: any record that cites ids needs the canonical rule for real
    rows too.

### What the existing record shapes can carry

- **O [Delegate, Events lens; spot-checked].** No field a fold reads can
  carry supersession:
  - `reason` and `review_ref` are opaque strings;
  - `policy_metadata` is read only on `planned → claimed`;
  - the `migration:` actor prefix has the opposite polarity, since a
    seed never takes the lane from a recorded event;
  - the annotation `ReviewOverride{at, actor, wp_id, reason}`
    (`diary.py:639`) is an existing override record, but it never moves
    the lane and names no rows.
- **O [Delegate, Events lens]. Each carrier fails differently in old
  readers:**
  - **An extra field on a lane row** is silently ignored by 13.x
    readers. Mixed-version clones would then fold to different states,
    which breaks G3 across versions.
  - **A new row kind** makes 13.x Python raise `DiaryError`
    (`diary.py:2077-2086`), so the whole Mission becomes unreadable. The
    Java read service skips it as an unusable row
    (`RowClassifier.java:64-67`), a silent loss.
  - **The versioning contract** treats any change to a fold outcome as
    major (`contracts/versioning-and-compatibility.md:27-41`).
- **O [Delegate].** Events' own ADRs (0001–0008) define no exceptional
  records. COMPATIBILITY says force and seed exemptions "wait on the
  semantics of exceptional records".

### A reconciliation record converges only under conditions

The Events lens prototyped a record that names the rows it supersedes
[Delegate; prototype, not a specification]. Superseded rows form a set
that only grows, and they are removed before the fold.

- **One reconciliation, with or without rework:** deterministic.
- **The lane outcome:** the same as a forced repair in every case. The
  gain is G1 and G5, the ability to tell "superseded by R" from
  "dropped". The state is no different.
- **Two concurrent reconciliations** that disagree converge by
  `(at, event_id)`. The later one wins silently, so the fork moves one
  level up.
- **A late row the reconciliation does not name** is judged by
  continuity. It can be applied and then silently overridden.
- **H. Convergence in meaning needs:**
  - a superseded set that is never revoked;
  - canonical dedup;
  - concurrent reconciliations made detectable, for example by each
    naming the heads it saw, so two on the same basis are reported as a
    fork rather than ordered.
- **I [outside lens].** Mature systems pair three things:
  - a deterministic provisional state;
  - losers that are kept and visible;
  - a resolution written as an ordinary new write that names what it
    supersedes.

  Examples: CouchDB's `_conflicts` and resolving revision, Automerge's
  conflicts, Riak siblings under a causal context, Pijul's "a conflict
  resolution is always a change", and GitHub's review dismissal with
  required write access and reason. Gerrit moved its "veto blocks"
  label function out of vote aggregation into submit requirements.
  - O [Delegate]: some vendor pages could not be fetched; those claims
    rest on search snippets.

## 4. The options against the guarantees

I, from the findings above. ✓ protects, ◐ in part, ✗ does not. "Today"
means #331 at `4d446ab6` with Core at `56cfbeab`.

| Option | G1 no decision lost | G2 history sole authority | G3 clones converge | G4 accountable | G5 explainable | Cost and note |
|---|---|---|---|---|---|---|
| Today: continuity, first folded holds (an (e) rule by clock) | ✗ Java silent; Python WARNING | ✓ | ✓ | ✗ | ◐ Python only | None. Settled by wall clock |
| (a) force (Core keeps forcing rejections) | ◐ lane only | ✓ | ✓ | ✗ a flag, not authority (ADR-0008 §6) | ✗ | None. Force already covers 13% of rows; this widens it |
| (b) merge driver + person | ◐ only where the driver runs; a refusal leaves only our side, so the obvious commit loses theirs | ◐ invites hand edits | ✓ once the merge is shared | ◐ the merger; not recorded | ✗ the resolution is in git, not the record | Exists. Gaps: auto-rebase path, fresh clones, server-side merges, the refusal's leftover file |
| (c) seed or state assertion | ✗ | ✗ a seed yields to history | ✓ | ✗ | ✗ | Wrong polarity: a seed never takes the lane from a recorded event |
| (d) coordination refuses the second move | ✓ where it applies | ✓ | ✓ | ✓ | ✓ | Machine-local only today. Real across clones only with a shared coordinator |
| (e′) a semantic fold rule (rejection beats approval, as #69 did) | ◐ the approval loses silently | ✓ | ✓ | ✗ | ◐ | Puts lifecycle legality back in Events, against ADR-0008 and the freeze |
| Re-issue the decision from the reconciled state (Option A edge; available on #331) | ◐ the original row is still dropped | ✓ | ✓ | ✓ the re-issuer | ◐ nothing links the row to the fork | None in Events. Needs Core tooling and conflict text |
| Reconciliation record naming what it supersedes | ✓ for named rows | ✓ | ◐ conditions in section 3 | ✓ | ✓ | Major in Events, three folds, a capability-gated kind; Core command and gate |
| Fold surfaces contested and dropped rows (no winner judgement) | ✓ | ✓ | ✓ | n/a | ✓ | `State` shape changes; major in Events; all three folds |

**I. What the table shows.**

- No single option protects all five guarantees.
- The decided guarantee in section 2 needs three parts:
  1. **Surfacing in the fold.** This is record integrity, Events' part.
     It protects G1 and G5 even when nobody resolves.
  2. **A resolution that is an attributed, appended decision naming what
     it supersedes.** This protects G4, G5 and G2.
  3. **Detection on every merge path, plus prevention where an
     arrangement allows it.** This is coordination, Core's part.
- The opposed lens's strongest point holds against a record on its own:
  writers will skip it, so a default is still needed. Part 1 is that
  default, and it needs no lifecycle knowledge.

## 5. Advice on the reconciliation event

**P1. Do not create a separate "reconciliation event" kind.** Treat
reconciliation as one use of the override representation that ADR-0008
defers ("override representations, and continuity and projection
contracts", Not decided here).

- I. The in-favour and opposed lenses converge on this from opposite
  sides:
  - the in-favour lens maps the record one-to-one onto ADR-0008 §6:
    attribution, authority, scope, rationale and evidence;
  - the opposed lens observes that its only new part is the list of
    rows it supersedes.
- I [Core lens]: Core's lens reaches the same shape independently: a
  state assertion with authority, exempt from continuity but distinct
  from `migration:` provenance. It should not be a lane transition,
  because a transition's `from_lane` depends on which fold the writer
  ran.
- I. A forced repair, a reconciliation and a deliberate restatement all
  share that shape: an authorised decision that asserts a state and
  names what it sets aside. One representation keeps one semantic
  authority (ADR-0008 §7, "eliminate competing semantic authorities").
- **P. What the representation would carry**, to be designed in the
  deferred undertaking and not here:
  - the actor and the authority they act under;
  - the asserted state;
  - `supersedes`, the event ids set aside, with a rule for rows that
    descend from them;
  - `basis`, the heads the actor saw, so a reconciliation made on a
    stale view is itself detectable;
  - rationale and an evidence reference.

**P2. Events owns supersession and surfacing, not the choice.**

- I. Honouring "this record supersedes those ids" and reporting
  "these rows are contested or dropped" need no lane vocabulary and no
  legality. They are record integrity, which the #331 retirement
  inventory leaves with Events.
- I. Deciding *which* side to keep, and *when* a reconciliation is
  required, is legality, and it is coordination's (ADR-0008). That
  includes the merge driver's "keep the rejection".

**P3. Core's coordination emits it, on the instruction of whoever holds
the disposition.**

- The merge driver and the fold only detect.
- Candidate triggers are:
  - a refused merge;
  - a contested work package at read time;
  - an accept gate that refuses while a work package is contested.
- Core stops writing force for things that are not overrides: bootstrap,
  starting a review, and rejections once 13.0.0 makes them valid.

**P4. Ask whether the divergence should exist at all.**

- I. Two clones deciding one review without a pull between them is
  "a second taker". Under rule 2 whether it can be refused is declared
  by the arrangement, and under rule 4 a late effect must arrive as
  conflict, never as progress.
- I. With git clones the arrangement can only detect (b), not refuse.
  With a shared coordinator, such as a hosted write service whose
  `staleFromLane` check already exists, it could refuse (d). The record
  shape would then be a rare repair tool.
- I. That choice belongs to the arrangement and to the operator. It is
  not Events'.

**Cost, if pursued.** I, from the Events and Core lenses.

- **Events:**
  - a major release;
  - a new kind gated by capability, never an extra field that old
    readers ignore;
  - Python `reduce`, `StatusReducer` and `TransitionFold`;
  - the read service's row codec, goldens and conformance fixtures;
  - canonical dedup for real rows.
- **Core:**
  - a reconcile command, run under the status lock after the union (the
    merge driver cannot hold an actor or authority, and it re-runs once
    per commit during a rebase);
  - conflict text that points to it;
  - the fork check on every union path;
  - an accept gate that reads contested state;
  - stopping routine force.
- **Not affected:** Charter. The transition parity corpus is unaffected
  if no legality is added.

## 6. Constraint questions for the operator and the Architect

1. **#331 finding 1, an approval and a rejection forked from one review,
   kept as two lines (operator).**
   - **Guarantee:** a recorded rejection is not overridden silently by an
     approval.
   - **Owner:** under ADR-0008 (proposed), Core's coordination.
   - **Scenario and consequence:** on 13.0.0 the work package reads
     `approved`, and the accept gate passes, wherever the merge path did
     not run the fork check.
   - **Question:** is that acceptable until the override representation
     exists, given that the real history shows no such fork? If so,
     Core closes the gaps in its merge paths; Events only documents.
     If not, the interim choice is between forced rejections, which
     cost G4 and G5, and a surfacing fold, which costs a major release.
2. **One representation or two (Architect).**
   - **Question:** is reconciliation a use of the deferred override
     representation of ADR-0008 §6, or a record kind of its own?
   - **Consequence:** two kinds means two semantic authorities over
     "an authorised decision that sets rows aside".
3. **Surfacing as part of Events' record integrity (Architect, with
   Events).**
   - **Question:** should every fold report the rows it drops or finds
     contested, in its reduced output and not only in a log?
   - **Consequence:** a major release, and the Java folds stop being
     silent. That is what makes G1 hold when nobody reconciles.
4. **What force is for (operator, for Core).**
   - **Question:** should Core stop forcing moves that are not
     overrides?
   - **Why it matters:** until it does, no record can tell an authorised
     decision from a bootstrap, and §6 has nothing to attach to.
5. **Whether the arrangement refuses a second taker (operator).**
   - **Question:** is a shared coordinator, which could refuse the
     second move, in view?
   - **Consequence:** if so, reconciliation becomes a rare repair, and
     its design can stay small.

## 7. Run and not run

**Run by this session** [Verified]:

- **The replay of Core's logs** with #331's fold
  ([`probes/replay_forks.py`](./probes/replay_forks.py)). It refused 4
  logs, could not parse 2, and dropped 20 rows.
- **The fork and its resolutions**
  ([`probes/fork_resolutions.py`](./probes/fork_resolutions.py)): the
  merge driver's detector, union, forced rejection, hand deletion,
  forced repair, re-issued unforced rejection, rework.
- **Counts of forced rows and of "reconcil" reasons.**
- **Readings** of:
  - the merge driver and auto-rebase union;
  - the clone-local driver install;
  - the Python arbitration and dedup;
  - the absence of logging in both Java folds;
  - the #331 PR text, both reviews, the retirement inventory and the
    author's reply.

**Run by delegates, not re-run here:**

- the merge-driver repro in a scratch git repository, and the fold
  runs on Events 11.5 and on #331;
- the 720-permutation check;
- the reconciliation prototype;
- the schema and reader-compatibility reading;
- the Java equivalence by reading;
- the outside sources.

**Not run:**

- Gradle and the Java folds;
- Core's suites;
- Core with its pin moved to 13.0.0;
- whether auto-rebase ever sees the same work package on both sides;
- whether GitHub's server-side merges bypass the driver;
- the merge history of Core's clones;
- the read service and community UIs.

The probes do not reproduce Core's write path. Whether `move-task` would
accept the unforced re-issued rejection on 13.0.0 is not checked.

## 8. How the squad's findings were dispositioned

Each lens's decisive findings, and what this page did with them.

| Lens | Finding | Disposition |
|---|---|---|
| In favour | The record maps onto ADR-0008 §6, and a "contested" marker with a gate is the real hinge | Accepted in changed form: one override representation (P1) plus surfacing in the fold (P2, question 3) |
| In favour | 309 "reconcil" rows show the practice already exists | Accepted, verified; its own concession kept (mostly desync repairs) |
| In favour | GitHub's server-side merges bypass the driver | Kept as H, not checked |
| Opposed | The case never occurs in real history | Accepted, verified by a separate detector. It shapes the verdict on #331 |
| Opposed | Writers will skip the record, so a default rule is still needed | Accepted. Answered by surfacing, not by a winner rule |
| Opposed | The record is force with a new name; fold it into the override work | Accepted (P1) |
| Opposed | The auto-rebase union skips the fork check | Accepted, verified; reachability kept as H |
| Opposed | Keep forcing rejections only as an interim measure | Changed: force is already routine (13%), so this page advises against it (question 4) |
| Core | A refusal leaves only our side in the file, so the obvious commit drops theirs | Accepted, verified in code; the repro is the delegate's |
| Core | A repair written as a lane transition depends on the fold version | Accepted; it qualifies the re-issue option in section 1 |
| Core | The home is a governed command, not the merge driver | Accepted (P3) |
| Events | The Java folds drop rows silently | Accepted, verified; proposed for COMPATIBILITY |
| Events | Real-row dedup depends on file order | Accepted, verified; minor, because Core's merge refuses conflicting payloads |
| Events | A reconciliation converges only under conditions; the lane outcome equals force | Accepted as H and I; it bounds the claims for the record |
| Events | A new kind needs a capability gate; an extra field breaks G3 across versions | Accepted (cost in section 5) |
| Outside | Mature systems pair a provisional winner, visible losers and a resolving write | Accepted as I |
| Outside | The merge driver's text means a person edits rows out of the log | Changed: the text is ambiguous ("redo the other"); this page says it *invites* hand edits |
| Outside | A semantic rule in the fold (Gerrit's veto) | Not adopted: it puts legality back in Events. Gerrit's own move to submit requirements is cited instead |
