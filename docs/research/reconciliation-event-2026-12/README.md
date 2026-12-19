---
okf_version: "0.2"
title: A reconciliation event for diverging status records, December 2026
description: "Should a reconciliation record resolve conflicting status decisions? Detection, resolution, recording and reconstruction kept apart; evidence and design alternatives."
doc_status: draft
updated: 2026-12-18T00:00:00Z
type: Context
kind: Reference
tags: [research, events, core, status, continuity, override, reconciliation, concurrency]
audience:
  - profile: architect
    guidance_text: Evidence and design alternatives for the override and continuity work ADR-0008 defers. Start with section 4, then sections 6 and 7. Nothing here is decided.
  - profile: kitty-maintainer
    guidance_text: Observations about Events #331 and Core's merge paths at pinned commits are in sections 1 and 3, offered for you to weigh; none is a condition on landing.
related:
  - research
  - context/architect-direction-2026-12-18-reconciliation-research
  - research/operation-event-horizon
  - adr/0006-component-contracts-and-semantic-authority
  - adr/0007-core-executes-work-and-consumes-established-governance
  - adr/0008-operational-coordination-decides-transitions-and-events-records-them
  - architecture/domain/decisions-and-operational-history
  - architecture/domain/work-packages-and-execution
  - architecture/domain/guarantees
---

# A reconciliation event for diverging status records, December 2026

*Research evidence, 18 December 2026. Evidence and design alternatives,
not architecture and not a decision. Written for the Architect, who
decides, and for the maintainers of Events and Core, who
weigh the observations. The view is the record of progression
between operational coordination and Events, the allocation proposed in
[ADR-0008](../../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md).*

**The question.** The Architect asked on 18 December 2026: "Can we dispatch a
research squad to investigate the option of a reconsiliation n event?"
(as given; [source record](../../context/architect-direction-2026-12-18-reconciliation-research.md)). The
dispatcher of the lab of [the Architect's delegate] commissioned this Op
to answer it. A *reconciliation event* here means an appended record that resolves a
divergence between clones. It states the reconciled state, the authority
behind it and the conflicting rows it supersedes. The Op compared it with
five alternatives:

- (a) force;
- (b) Core's merge driver plus a person;
- (c) a seed or state assertion;
- (d) coordination refusing the second move;
- (e) a deterministic rule in the fold.

During the first Op the Architect decided that Events #331 waits for
this report. On reading it, the Architect directed that #331 proceeds
to landing, subject to its existing qualification and review, and that
the research continues (section 1).

**Extended the same day.** A second Op (`researcher-robbie`, invocation
`01MA44RH2X2Y2FYZY81FAGY9SM`) extended the page on that direction:
- it separates detection, resolution, recording and deterministic
  reconstruction (section 4);
- it adds evidence on reconciliation beyond work-package transitions
  (section 5);
- it replaces the first version's advice with a plain list of design
  alternatives (section 6).

The first version's advice is kept in git history (`3a172ec`), not here.

**How it was done, and how independent it is.**

- **The Op.** One session ran it as a governed Op in Wayfinder
  (`researcher-robbie`, invocation `01MA441WB88GE2HBJ0BM1Q7H1Q`), with the
  released `spec-kitty` 4.0.0rc9.
- **The squad.** In the first round, five profile-loaded subagents
  worked through distinct lenses (`procedure:adversarial-squad-deployment`):
  - in favour (`architect-alphonso`);
  - opposed (`reviewer-renata`);
  - Core coordination (`python-pedro`);
  - Events record integrity (`java-jenny`);
  - outside practice (`researcher-robbie`).

  In the second round, three more lenses worked:
  - evidence in Core beyond lanes (`python-pedro`);
  - Wayfinder's intended domain (`analyst-annie`);
  - an adversarial review of the page and of the four distinctions
    (`reviewer-renata`).
- **Independence.** They share this session's model and brief, so they
  are not independent of it or of each other. What is marked
  [Verified] this session checked itself.
- **Read-only.** Nothing was changed in Events, Core or Charter.

**Revisions.** Evidence, cited at these revisions; none of it is intended
architecture.

- **Events:** `open-kitty/spec-kitty-events`, PR #331 head `4d446ab6`
  (base `7193f17b`).
  - *Since merged, 19 December 2026:* #331 merged on 18 December 2026
    as `298158e4`
    ([observed implementation](../../architecture/observed-implementation.md#transition-authority-incumbent-and-interim)).
    Whether `4d446ab6` is the content that merged was not checked.
- **Core:** `open-kitty/spec-kitty` at `56cfbeab`.
- **Wayfinder:** `main` at `5037b3b`.

| Label | Means |
|---|---|
| **O** | Observation. [Verified] when this session checked it first-hand; [Delegate] when a squad member did and this session did not re-run it |
| **I** | Interpretation |
| **H** | Hypothesis, not tested |
| **P** | Proposal. Nothing here is decided |

## 1. Events #331 and the interim direction

**The Architect's direction on #331.** Given on 18 December 2026, about
08:40 UTC, and relayed by the dispatching session. The
[source record](../../context/architect-direction-2026-12-18-reconciliation-research.md)
holds the full text, and the Architect has confirmed it. It includes:

- "Proceed with landing #331, subject to its existing qualification and
  review."
- "Retain Core's current forcing behaviour for now. This is an interim
  implementation arrangement, not a ratification of the long-term
  semantics of force."
- "Let the reconciliation-event research proceed independently."
- "Do not block Saving Grace or the current release sequence on this
  research."

The first version of this page advised merging #331 with documentation
changes. That advice is withdrawn; the direction settles the path. What
the evidence shows about #331 stays below as observation, for #331's
author and for Core to weigh. None of it is a condition on landing.

*Since merged, 19 December 2026.* #331 merged on 18 December 2026 as
`298158e4`. Events' COMPATIBILITY notes on `main`, read at `aa456cae`,
now record the interim forcing arrangement (line 146); see
[observed implementation](../../architecture/observed-implementation.md#transition-authority-incumbent-and-interim).

**Under the interim arrangement the re-review's case does not arise.**

- O [Verified]: with the rejection forced, the union of an approval and
  a rejection from one `in_review` folds to `planned`
  ([probe](./probes/fork_resolutions.py)).
- I: what remains is that the approval is set aside without trace. That
  is the fail-safe direction, but it is still a decision lost silently
  (opposed lens, round 2).

**The interim risk is accepted.** It is accepted by the Architect's
selection, at about 11:05 UTC, of an option the dispatching session
drafted and marked "(Recommended)"; the Architect confirmed on 19
December 2026 that the selection stands
([source record](../../context/architect-direction-2026-12-18-reconciliation-research.md)).
- **What is accepted:** the risk that a concurrent approval is set aside
  without trace under forced rejections, for the interim.
- **The reasons given,** in the drafted option the Architect selected:
  - no real Core log contains the case;
  - Core's merge driver flags it where it runs.
- **What stays open:** the design question, for when Core moves to
  Events 13. No new work is commissioned.
- **I.** The second reason holds on the driver's path only. Section 1
  lists the paths where the driver does not run.

**What the replay shows.**

- **O [Verified]. The divergence does not occur in the real history.**
  Core's 872 readable status logs (31,960 transition rows) were replayed
  with #331's fold ([probe](./probes/replay_forks.py)).
  - None has two unforced rows leaving the same `in_review` for
    different lanes.
  - The fold drops 20 real, unforced rows, all stale or duplicate
    restatements: for example `genesis → planned` when already
    `planned`, or `approved → done` when already `done`.
  - *Note, 19 December 2026:* the probe's `dropped_real_unforced`
    counter counts every dropped row; "real, unforced" rests on manual
    inspection of the printed rows beyond the counter. The 872 logs
    include test fixtures (`fixture_logs` counts them within the 872). Main's
    figure, from other replays, is 874
    ([observed implementation](../../architecture/observed-implementation.md#transition-authority-incumbent-and-interim)).
  - The opposed lens found the same with a different detector
    [Delegate].
  - H: a fork resolved by hand at merge time leaves no trace in the
    logs, and the clones were shallow.
- **O [Verified]. Core pins `spec-kitty-events>=11.5.0,<12`**
  (`pyproject.toml:80` at `56cfbeab`). On 11.5 a unioned approve/reject
  fork folds to `planned` whatever the timestamps or force [Delegate,
  Core lens].

**Observations offered to #331's documentation.** Not requested
changes.

- **No logging in the Java folds.** Both Java folds drop a
  discontinuous row without any log.
  - O [Verified]: neither `StatusReducer` nor `TransitionFold` has a
    logger at `4d446ab6`.
  - COMPATIBILITY names only the Python WARNING (as read at `4d446ab6`,
    before the merge).
  - *Since merged, 19 December 2026:* COMPATIBILITY at `aa456cae`
    records the Java folds' silent drop (lines 218-219)
    ([observed implementation](../../architecture/observed-implementation.md#transition-authority-incumbent-and-interim)).
- **A repair that needs no force.** An unforced `approved → planned`
  with a `review_ref` (Option A) re-applies a dropped rejection
  ([probe](./probes/fork_resolutions.py), [Verified]).
  - This works only once every clone reads with 13. On 11.5 the same
    row would be a self-transition [Delegate, Core lens].
  - Core's write path was not checked.
  - *Since merged, 19 December 2026:* COMPATIBILITY at `aa456cae`
    records recovery without force (line 94)
    ([observed implementation](../../architecture/observed-implementation.md#transition-authority-incumbent-and-interim)).
- **The merge driver's limits.** COMPATIBILITY names the merge driver as
  the safeguard. Its limits are in
  [section 3](#the-merge-driver-surfaces-the-fork-but-records-no-resolution):
  - only one merge path runs it;
  - it is configured per clone;
  - a refusal leaves only one side in the working file.
  - *Since merged, 19 December 2026:* COMPATIBILITY at `aa456cae`
    records the merge driver's limits (lines 103-107)
    ([observed implementation](../../architecture/observed-implementation.md#transition-authority-incumbent-and-interim)).

**Observations on Core's merge paths.** For Core to weigh. They are
independent of any reconciliation design.

- **O [Verified]. Only the merge driver runs the fork check.** At
  `56cfbeab`, `detect_concurrent_fork` is called only by the merge
  driver (`src/specify_cli/consolidation/drivers.py:246`).
  - Auto-rebase resolves a `status.events.jsonl` conflict by a plain
    union (`src/specify_cli/lanes/auto_rebase.py:365-395`).
  - `consolidation/bookkeeping_projection.py` unions too.
  - H: whether a lane rebase ever carries rows for the same work package
    on both sides is not established.
- **O [Verified]. The driver is clone-local.** `.gitattributes` carries
  the mapping, but the driver itself lives in `.git/config`: "a
  teammate's fresh clone has the mapping and no drivers"
  (`src/specify_cli/cli/commands/init.py:614-621`).
  - H [not checked]: GitHub's server-side merges do not run custom
    merge drivers.
- **I. The interim arrangement changes nothing on these paths.** They
  matter when Core stops forcing rejections or moves its pin to 13.
  The driver's docstring calls it a "retire-able" backstop because "the
  reducer orders a merged fork correctly" (`event_log_merge.py:123-131`).
  On 13 that premise fails for unforced rejections.
- **The trigger for reopening.** Opposed lens, round 2, accepted here:
  the scenario of #331's finding 1 becomes live only when one of those
  two things happens.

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
- **Decided and candidate text bearing on the four distinctions.**
  Found in round 2 [Verified]:
  - **A hand resolution belongs to the operation.** "A resolution made
    by hand because the operation's refusal named that remedy is inside
    the operation"
    ([arrangement statements](../../architecture/arrangement-statements.md),
    Candidate detail under the decided duty to report what was
    replaced). Core's fork refusal names exactly that remedy.
  - **Recording has two authors.** "Replacement report, and the
    divergence it opens": its author is "the reconciler"; it is
    "decided by the disposition holder of the replaced content"; "the
    reconciler states it; only that holder closes it". A disposition is
    "Never edited; followed by a later decision"
    ([information ownership](../../architecture/domain/information-ownership.md#who-is-the-authority-for-what)).
  - **Only detection is deterministic.** For competing binding
    expectations: "Surface unresolved conflicts for appropriate
    judgement" (Decided). "*What is deterministic.* Finding that two
    established binding items cannot both be met … Nothing else"
    ([K-4](../../architecture/domain/guidance-collaborations.md#k-4-competing-expectations)).
  - **Reconstruction is an arrangement's guarantee.** "Sufficiency to
    reconstruct is a guarantee only of an arrangement that declares it"
    ([open decisions](../../plans/open-decisions.md)).
- **I. G3 is not like the others.** G3 is a property of an arrangement,
  not of the domain. G1, G2, G4 and G5 follow from decided domain text.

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
  is about a line already crossed. Keeping rejections forced is the
  Architect's interim arrangement (section 1), not a ratification of what
  force means. I: it protects the lane outcome, not G4 or G5, and it
  leaves ADR-0008 §6's distinction between a flag and an authorised
  decision for the deferred override work.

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
  best-effort. A shared coordinator would make prevention real
  (alternative D4 in section 6).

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

## 4. The four distinctions

Following the Architect's direction, this section separates four things:

1. **Detection** of divergent recorded progression.
2. **Resolution** of the underlying operational disagreement.
3. **Recording** of an authorised reconciliation.
4. **Deterministic reconstruction** of the reconciled state.

The first version of this page put options that answer different
questions into one table. It then drew a design from that table in
which resolution and recording were merged. That critique is accepted
(opposed lens, round 2).

### Who does what, option by option

I, from section 3. "Silently discards a consequential decision" applies
the direction's test: "Ensure that convergence does not come at the
expense of silently discarding a consequential decision."

| Option | Detects | Resolves | Records | Reconstructs deterministically | Silently discards a consequential decision? |
|---|---|---|---|---|---|
| #331's fold as is (first folded holds) | The fold, as a Python WARNING. Java: nobody | Nobody. The clock decides | Nothing | Yes, by `(at, event_id)` order | Yes: the later decision, whichever it is |
| (a) force: the interim arrangement for rejections | Nobody | The writer, in advance, by flag | A flag; free-text `reason` | Yes: a forced row is never dropped | Yes: the decision it overrides, without a trace in the row |
| (b) merge driver plus a person | Core's merge driver, on its path in configured clones | A person, by hand ("keep the cancel/rejection") | A git merge commit; nothing in the record | Yes, from whatever was committed | Yes, if the person commits the leftover file (only our side) |
| (c) seed or state assertion | Nobody | The writer | A seed row | Yes, but a seed yields to any recorded event | Not applicable: it cannot override |
| (d) coordination refuses the second move | Coordination, at write time, if one place sees every write | Not needed: the second move does not happen | The refusal, where recorded | Yes | No, where it applies. Today one machine only |
| (e′) a semantic rule in the fold (rejection beats approval, #69) | The fold | The fold, by lane meaning | Nothing | Yes | Yes: the approval |
| A surfacing fold: reports contested and dropped rows, names no winner | The fold, structurally: same predecessor, different successors | Not the fold. Whoever holds the disposition | The fold's output, not the log | The state plus its contested set. Deterministic, but has no single lane while contested | No |
| An attributed resolution record naming what it sets aside | Not by itself | Whoever holds the disposition, outside the ledger | An appended record | Yes, under the conditions in section 3 | No for the rows it names. Yes for rows it does not name, and between concurrent resolutions |

### Where reconstruction becomes selection

*Since recorded on `main`:* the general division between the record's
keeper and the responsible domain is in
[legality and the consistency of the record](../../architecture/domain/decisions-and-operational-history.md#legality-and-the-consistency-of-the-record),
on the [Event Horizon reconciliation direction](../../context/architect-direction-2026-12-18-event-horizon-reconciliation.md),
and in [established patterns](../operation-event-horizon/established-patterns.md#eventual-consistency-without-resolution-policy-in-the-record);
this section defers to them and keeps to the case in hand.

The direction's principle is: "The event ledger must not acquire
responsibility for selecting the operationally correct outcome merely
because it detects the conflict."

- **I. Determinism is not neutrality.**
  - "First folded holds" is a selection made by the clock.
  - (e′) is a selection made by meaning.
  - Ordering two concurrent resolutions by `(at, event_id)` is a
    selection one level up.
- **P. A test in two halves.** Opposed lens, round 2, adopted here as a
  candidate test, not a decision:
  - **Origination.** For every pair of concurrent, incompatible
    recorded decisions, can the reconstructed state be attributed to a
    recorded row whose author chose it? If only the fold's code chose
    it, by clock, id, rank or lane, the fold selected.
  - **Permutation.** Swap the ordering attributes of the contested rows:
    `at`, `event_id`, and position in the file. If the derived state
    changes and no recorded resolution names them, the fold selected.
- **I. Which options pass.**
  - **Pass:** a surfacing fold; an attributed resolution record whose
    authority coordination checked when it was written.
  - **Fail:** #331's fold as is, (a), (e′), and supersession honoured
    without a check of authority.
  - **Not applicable:** the merge driver's "keep the rejection" fails
    the test, but it is coordination's rule, not the ledger's (ADR-0008).
- **I. Supersession without a check of authority is force with targets.**
  "A Boolean force flag is not, in itself, evidence of authority"
  (ADR-0008 §6).
  - If the fold checks authority, it adjudicates.
  - The ledger stays neutral only if coordination validates authority
    when the record is written, and the fold applies attributed claims
    without judging them.
- **I. "Incompatible" can be found without legality:** the same
  predecessor with different successors.
  - Whether a decision is *consequential* cannot be decided by the
    ledger without legality.
  - A structural proxy is "the row would change the derived state and is
    not an exact restatement of it". It is acceptable only if it errs
    towards surfacing too much; coordination then judges.

### Where the distinctions sit in the intended architecture

I, from the domain lens, round 2. Quotes [Verified].

| Distinction | Who holds it | Where Wayfinder is silent |
|---|---|---|
| Detect | Events, by record integrity and continuity (ADR-0008 §3). Coordination at write and merge time. Whoever relies on a record, at the moment of relying ([history integrity](../../architecture/domain/guarantees.md#history-integrity)). K-4: only detection is deterministic | Who detects across clones where no arrangement names a witness |
| Resolve | The disposition holder, never Events: "Do not allocate operational decision authority to Events merely because it records decisions" ([operational history](../../architecture/domain/decisions-and-operational-history.md)). Coordination establishes the operational outcome | Whether a provisional state chosen by the fold may stand while a resolution is pending |
| Record | Two records with two authors: the reconciler's replacement report, which opens the divergence, and the holder's decision, which closes it ([information ownership](../../architecture/domain/information-ownership.md#who-is-the-authority-for-what)). The representation is deferred (ADR-0008, Not decided here) | Whether the report and the decision may be one record |
| Reconstruct | Projections "interpret, not adjudicate" (ADR-0008 §5). Deterministic reconstruction is guaranteed only where an arrangement declares it | Which arrangement declares it for the record of progression across clones |

**I. The two-author split bears on the first version of this page.** The
first version proposed one record carrying actor, authority, asserted
state and `supersedes`. That merges the reconciler's report with the
holder's decision, a split Wayfinder already draws.
- Concession: the replacement-report row is Candidate wording on top
  of a decided duty.
- The general distinction between an assertion and an attributed
  reconciliation decision is drawn in
  [established patterns](../operation-event-horizon/established-patterns.md#three-kinds-of-statement-about-state).

## 5. Reconciliation beyond work-package transitions

Evidence and candidates only. "Do not generalise the implementation
prematurely."

*Since recorded on `main`:* the general taxonomy beyond Work Package
transitions is in
[established patterns](../operation-event-horizon/established-patterns.md#beyond-work-package-transitions)
and [legality and the consistency of the record](../../architecture/domain/decisions-and-operational-history.md#legality-and-the-consistency-of-the-record);
this section defers to them and keeps its evidence from Core and Events.

### In Core and Events

The same question already arises, and is answered differently, in each
artefact.

| Context | What can conflict | How it is handled today | Consequential decision discarded silently? |
|---|---|---|---|
| Status log (`status.events.jsonl`) | Lane decisions | Refused on the driver path (a fork with a backward move or cancel); unioned on other paths | See section 3 |
| Decision rows in event logs | Decision-point outcomes | Same event-log driver. `detect_concurrent_fork` skips rows with no lane edge (`status/event_log_merge.py:124-130`, [Verified]), so they are unioned unchecked. Core's decision fold then refuses any pair other than deferred→resolved with `FoldError` (`src/specify_cli/decisions/index_fold.py:221-276`, [Verified]) | No: refused at fold time, though not at merge time. Measured: 958 decisions, 0 conflicting resolutions [Delegate] |
| Events decision-point fold | Two terminal resolutions of one decision point | "The first stands, the rest are surplus"; each surplus is reported as `unfoldable_terminal_combination` (`spec-kitty-events:src/spec_kitty_events/decisionpoint.py:160-208@4d446ab6`, [Verified]) | No: surfaced, though the fold still names a first. Core's fold refuses the same input that Events' fold accepts with an anomaly: two rules for one case |
| Events `DecisionPointOverridden` | A later decision over a decision point | An existing record with rationale, alternatives, evidence and asserted authority (a human Mission owner); it names a decision point, not event ids [Delegate]. Core's `src/` never emits it ([Verified]) | Not applicable |
| `decisions/index.json` | A decision's status | "A terminal status always beats an open one"; one legal reopen pair; otherwise refuse, under "never silently drop a side, never silently pick one" (`drivers.py:1336-1390`, [Verified]) | No, by its stated discipline |
| Acceptance and issue matrices | Verdict fields and other fields | Verdict fields (`pass_fail`, `result`, `verdict`) refuse a genuine disagreement (#4880). Other fields keep our side (`drivers.py:843-895`, [Verified]). An earlier embed path left verdicts as literal conflict markers, still committed in `kitty-specs/doctrine-slug-canonicalization-01M31SP9/issue-matrix.json` ([Verified]); the Core lens reads them as a progression (in-mission, then fixed), not a disagreement | Not for verdicts. Yes for other fields, by design. The fail-closed rule cannot tell a progression from a disagreement |
| `meta.json` | Mission metadata, including acceptance stamps, `merged_*`, `topology_decision`, `contracts_rationale`, `discarded_at` [Delegate] | "Genuine conflict: today's precedence (target-authoritative -> ours, else theirs)" (`drivers.py:403`, [Verified]). Only `acceptance_history` is kept as a union [Delegate] | Yes, by reading: the losing value is discarded unrecorded, and which side wins depends on who merges. Not reproduced in a scratch repository |
| Review-cycle files | Review records | Both sides embedded behind markers; the merge exits 0 with a notice [Delegate]. None of 2,640 files holds markers [Delegate] | No |
| Claims on a work package | Two concurrent `planned → claimed` | Same destination, so the fork check never reports it [Delegate]. Measured: 2 of 4,318 claims made by another actor while already claimed | Rare; not surfaced |
| Events `merge.state_machine_merge` | Concurrent state events | Priority-based selection; `requires_manual_review` "Always False for MVP" (`spec-kitty-events:src/spec_kitty_events/merge.py:1-32@4d446ab6`, [Verified]). Exported publicly; Core's `src/` does not use it | Yes, by design: the ledger selects |

- **O [Verified]. Core already distinguishes consequential fields.** Its
  matrix drivers refuse on a verdict and converge on everything else.
  The tooling that writes the field decides which fields count. The
  ledger does not.
- **O [Verified]. The name is taken in Core.** Core already uses
  "reconciliation" for its tree-authoritative merge-outcome gate
  (`src/specify_cli/consolidation/reconciliation.py`), and `agent status
  reconcile` is a removed stub. A "reconciliation event" would collide
  with both.
- **I. Decision points already show the pattern outside lanes.** Events'
  fold surfaces the losers and offers `DecisionPointOverridden` as an
  authorised resolution; Core refuses the same input and never emits the
  override. The concept exists twice, with two rules.
- **I. Events already has one generalisation of conflict resolution,
  and it selects.** That is precedent against generalising a mechanism
  now.

### In Wayfinder's intended domain

Domain lens, round 2. Quotes [Verified] where marked.

| Context | What Wayfinder already says | Would a reconciliation record add anything? |
|---|---|---|
| Dispositions of contributions | "Never edited; followed by a later decision"; replacement report by the reconciler, closed by the holder ([information ownership](../../architecture/domain/information-ownership.md#who-is-the-authority-for-what), [Verified]) | The concept is already stated. The representation is open |
| Takeover and attempt standing | Ending is "Established once. A later report is evidence, not a second ending"; late effects "arrive as conflict" (rules 3–4, decided) | The takeover is a superseding decision made in advance. What remains is surfacing late effects |
| Competing guidance (K-4) | Surface for judgement; only detection is deterministic ([Verified]) | No. The resolution is an authorised exception by whoever made the item binding |
| Active Charter activation | Authoritative in one place; a local copy serves "discrepancy detection" and "does not constitute a competing source of authority" [Delegate] | No. One authority means no divergence to reconcile; a reconciliation record would compete with it |
| Mission Type definitions | "Duplicate identifiers must produce an intelligible refusal rather than implicit precedence" (ADR-0007 §2) [Delegate] | No. The Architect chose refusal |
| Approvals in Wayfinder | "The merge carries the act; the merge alone is not the act"; a superseded ADR names its successor (ADR-0001) [Delegate] | No. It is the same split as merge versus resolution, for whole documents |
| Coordination refs in Events | "a lost compare-and-swap is a refusal, never a retry" (`spec-kitty-events:docs/adr/0007…`) [Delegate] | No. Where one ref exists, prevention is practised |

- **I. A common concept, not a common mechanism.** In every context, a
  later authorised decision by whoever holds the earlier one's
  disposition sets that earlier decision aside, and the earlier one
  stays true as history.
  - Wayfinder already states it: "Never edited; followed by a later
    decision".
  - The contexts differ in four ways:
    - who holds the resolution;
    - what is set aside;
    - whether detection is deterministic;
    - whether divergence can arise at all.
  - Only the record of progression combines appends local to each clone
    with convergence by fold.
- **I. The guarantee is shared.** Core's own wording, "never silently
  drop a side, never silently pick one", is shared at the level of the
  guarantee, and perhaps as a shared vocabulary for detection and
  surfacing.
- **I. A shared record kind or mechanism is not warranted by this
  evidence.** That is consistent with
  [ADR-0009](../../adr/0009-discover-the-operational-capability-before-its-software-realisation.md),
  which is accepted: discover the capability first.

## 6. Design alternatives for the Architect

A plain list for consideration before any implementation is
commissioned. It is not ranked, and it recommends none. They are not
exclusive: one alternative can be chosen per distinction. Each says
what it would mean and what it leaves open.

**Detection**

- **D1. Merge time only.** Core's merge driver, as today.
  - Leaves open: the other union paths, clones without the driver, and
    server-side merges.
- **D2. Every union path in Core.** All three union paths run the fork
  check.
  - Leaves open: rows that arrive without a merge.
- **D3. In the fold, structurally.** Each fold reports rows that are
  incompatible (same predecessor, different successors) or dropped, in
  its output and not only in a log.
  - Events' record integrity; no lane vocabulary.
  - Changes the output shape (a major) in Python and both Java folds.
- **D4. At write time.** Coordination refuses the second move.
  - Real only where one place sees every write.

**Resolution** (never the ledger's, under ADR-0008)

- **R1. A person, prompted by the merge driver's text,** as today.
- **R2. A person or coordinator,** prompted wherever the conflict was
  detected (merge, read or accept gate).
- **R3. A rule declared by coordination,** for example "keep the
  rejection", applied by Core and recorded as Core's decision.
- **R4. None needed,** where D4 prevents the divergence.

**Recording**

- **C1. Nothing beyond the git merge commit,** as today.
- **C2. An ordinary transition re-issued from the reconciled state.**
  - Available on 13 without force.
  - Names nothing; depends on the fold version.
- **C3. Force with a free-text reason,** as today for repairs and, in
  the interim, for rejections.
- **C4. A use of ADR-0008's deferred override representation** that
  names what it sets aside.
- **C5. Two records, following information ownership:** the
  reconciler's replacement report opens the divergence, and the
  holder's decision closes it.
  - Compare the attributed reconciliation decision in
    [established patterns](../operation-event-horizon/established-patterns.md#three-kinds-of-statement-about-state).
- **C6. A record kind of its own,** for reconciliation only.

**Reconstruction**

- **K1. Deterministic order** (first folded holds), as #331 does.
- **K2. A semantic rule in the fold** (rejection beats approval), as up
  to 12.0.0.
- **K3. Deterministic state plus a surfaced contested set.** No single
  winner while contested.
- **K4. Applying attributed resolutions** whose authority coordination
  validated, with a set of superseded rows that only grows.

**Scope**

- **S1. The record of progression only.**
- **S2. A shared vocabulary for detection and surfacing** across Core's
  artefacts and Events' folds; mechanisms stay local.
- **S3. A shared reconciliation mechanism or record kind** across
  contexts.

**What the alternatives would cost.** I, from the Events and Core
lenses. This is an observation of where change would fall, not a plan.

- **D3 and K3** change the output shape of all three folds, which is a
  major in Events.
- **C4, C5 or C6 in the record** each need a new row kind gated by
  capability. An extra field would break convergence across versions:
  13.x readers ignore unknown fields, Python refuses an unknown kind, and
  the Java read service skips one.
  - They also need Python `reduce`, `StatusReducer`, `TransitionFold`,
    the row codec, goldens and conformance fixtures.
  - They need canonical dedup for real rows.
- **D2, R2 and R3** are changes in Core alone.
- **Nothing here affects Charter.** The transition parity corpus is
  untouched if no legality is added.

## 7. Constraint questions for the Architect

1. **Which consequential decisions may be set aside without trace
   (Architect).**
   - **Scenario:** the interim arrangement means a forced rejection
     sets aside a concurrent approval without trace.
   - **Guarantee:** the direction says convergence must not silently
     discard a consequential decision.
   - **Question:** is an approval consequential in that sense, and is
     the fail-safe direction acceptable for the interim?
   - **Answered for the interim** (about 11:05 UTC, relayed): the risk is
     accepted, by the Architect's selection of a drafted option
     ([source record](../../context/architect-direction-2026-12-18-reconciliation-research.md));
     see section 1. Whether an approval is consequential stays
     open for the move to Events 13.
2. **Whether a provisional, fold-chosen state may stand (Architect).**
   - **Question:** while a divergence is unresolved, may consumers act
     on a state the fold chose? Wayfinder is silent; "pending is not
     approved" suggests not.
   - **Consequence:** the answer decides between K1 or K2 and K3.
3. **One record or two (Architect).**
   - **Question:** may the reconciler's report and the holder's decision
     be one record, or does information ownership's two-author split
     hold for the record of progression?
4. **Who validates authority (Architect).**
   - **Question:** if a record sets rows aside, does coordination
     validate its authority when it is written, so that the fold
     applies it without judging?
   - **Consequence:** otherwise the record is force with targets, or
     the fold adjudicates.
5. **Which arrangement declares convergence (Architect).**
   - **Question:** G3 across clones is an arrangement's guarantee. Which
     arrangement declares it for the record of progression, and does
     it declare a witness that detects across clones?
6. **When to reopen (Architect).**
   - **Question:** is "Core stops forcing rejections, or moves its pin
     to 13" the trigger for taking this up again?
7. **Scope (Architect).**
   - **Question:** S1, S2 or S3, with S3 held back by "Do not generalise
     the implementation prematurely" and ADR-0009?

## 8. Run and not run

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

**Run in round 2 by this session** [Verified]:

- reading the Core drivers for `meta.json`, the matrices and
  `decisions/index.json`;
- the decision fold's refusal;
- the committed marker verdicts;
- the absence of `DecisionPointOverridden` in Core;
- Events' `state_machine_merge`;
- the Wayfinder passages quoted in sections 2, 4 and 5.

**Run by delegates, not re-run here:**

- round 2: the measures of decisions, claims, review-cycle files and
  `meta.json` histories, and the domain reading of Charter activation,
  Mission Types and ADR-0001;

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

## 9. How the squad's findings were dispositioned

Each lens's decisive findings, and what this page did with them.

| Lens | Finding | Disposition |
|---|---|---|
| In favour | The record maps onto ADR-0008 §6, and a "contested" marker with a gate is the real hinge | Recast in round 2 as alternatives C4 and K3/D3 (section 6), no longer advice |
| In favour | 309 "reconcil" rows show the practice already exists | Accepted, verified; its own concession kept (mostly desync repairs) |
| In favour | GitHub's server-side merges bypass the driver | Kept as H, not checked |
| Opposed | The case never occurs in real history | Accepted, verified by a separate detector. It shapes the verdict on #331 |
| Opposed | Writers will skip the record, so a default rule is still needed | Accepted. Answered by surfacing, not by a winner rule |
| Opposed | The record is force with a new name; fold it into the override work | Recast as alternative C4; round 2 adds that supersession without validated authority is force with targets |
| Opposed | The auto-rebase union skips the fork check | Accepted, verified; reachability kept as H |
| Opposed | Keep forcing rejections only as an interim measure | Overtaken by the Architect's interim direction (section 1); the observation that force is already routine stays |
| Core | A refusal leaves only our side in the file, so the obvious commit drops theirs | Accepted, verified in code; the repro is the delegate's |
| Core | A repair written as a lane transition depends on the fold version | Accepted; it qualifies the re-issue option in section 1 |
| Core | The home is a governed command, not the merge driver | Recast as resolution alternatives R2 and R3; no command is proposed |
| Events | The Java folds drop rows silently | Accepted, verified; proposed for COMPATIBILITY. *Since merged, 19 December 2026:* recorded there at `aa456cae` ([observed implementation](../../architecture/observed-implementation.md#transition-authority-incumbent-and-interim)) |
| Events | Real-row dedup depends on file order | Accepted, verified; minor, because Core's merge refuses conflicting payloads |
| Events | A reconciliation converges only under conditions; the lane outcome equals force | Accepted as H and I; it bounds the claims for the record |
| Events | A new kind needs a capability gate; an extra field breaks G3 across versions | Accepted; the cost is in section 6 |
| Outside | Mature systems pair a provisional winner, visible losers and a resolving write | Accepted as I |
| Outside | The merge driver's text means a person edits rows out of the log | Changed: the text is ambiguous ("redo the other"); this page says it *invites* hand edits |
| Outside | A semantic rule in the fold (Gerrit's veto) | Not adopted: it puts legality back in Events. Gerrit's own move to submit requirements is cited instead |
| Round 2, opposed | The first version merged the distinctions and presumed an implementation | Accepted: sections 4 and 6 rewritten |
| Round 2, opposed | Determinism is not neutrality; an origination and permutation test | Adopted as a candidate test (section 4) |
| Round 2, opposed | Supersession honoured without checked authority is force with targets | Accepted (section 4; question 4) |
| Round 2, opposed | Events' `state_machine_merge` is a generic selector, unused by Core | Accepted, verified (section 5) |
| Round 2, opposed | The case becomes live only when Core stops forcing or moves its pin | Accepted as the reopening trigger (question 6) |
| Round 2, domain | A hand resolution is inside the operation; recording has two authors | Accepted, verified (sections 2 and 4; question 3) |
| Round 2, domain | K-4: only detection is deterministic | Accepted, verified |
| Round 2, domain | G3 is an arrangement's guarantee | Accepted, verified (section 2; question 5) |
| Round 2, domain | A common concept, not a common mechanism | Accepted as I (section 5) |
| Round 2, Core | `meta.json` discards a losing decision unrecorded | Accepted by reading, verified at the line; not reproduced |
| Round 2, Core | Decision rows are unioned unchecked; Core's fold refuses what Events' fold surfaces | Accepted, verified (section 5) |
| Round 2, Core | Committed conflict markers in verdicts | Accepted, verified; read as a progression, not a disagreement |
| Round 2, Core | The index cannot be rebuilt from the log (185 orphans); repair can drop decisions | Not carried: it concerns projection repair rather than concurrent decisions. Kept here for the record [Delegate] |
| Round 2, Core | Op completions are paired heuristically | Not carried: low consequence, by reading only |
| Round 2, Core | Charter activation has no merge driver | Not carried: Charter's single authority means no divergence to reconcile (domain lens); the merge path is H |
| Round 2, Core | "Reconciliation" is already a name in Core | Accepted, verified (section 5) |
