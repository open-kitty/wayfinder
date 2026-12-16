---
title: "WP1b: Acceptance, consolidation and recovery (#8009, #7300)"
description: Evidence on incidents 8009 and 7300 with two recovery defects - status at the Core baseline, mechanisms, violated guarantees, retained references and counterevidence.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Context
kind: Reference
tags: [research, independent-lives, research-evidence]
sidebar:
  order: 2
related:
  - research/independent-lives
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** Report WP1b of
> Operation Independent Lives. Read the
> [evidence limitations](./README.md#evidence-limitations) first.

> [!NOTE]
> **Corrections after independent review.** The report below is kept as
> written. Each statement in it that the [independent review](./adversarial-review.md)
> or the [evidence register, section 7](./evidence-register.md#7-differences-between-reports-noticed-while-compiling)
> found wrong, incomplete or overstated is listed here, and marked where it
> stands. Core was re-read at `831a3271` for each. The full record is in
> [corrections](./corrections.md#wp1b).
>
> - **Finding 4** says pull request #7932 was "merged as `44205daa`". That commit has one parent and is a
>   documentation commit of 2026-11-29; it is not a merge commit (`git show -s 44205daa`). Review, nit 1.
> - **Finding 9** gave the probes' location as a scratch directory on the research machine. The path is
>   shortened to `<scratchpad>/` here. The scripts and their outputs are now kept in
>   [`probes/wp1b/`](./probes/wp1b/probe_d1d2.py) ([counterfactual](./probes/wp1b/probe_counterfactual.py),
>   [outputs](./probes/wp1b/out/s4.txt)). Review, public suitability.
> - **Findings 17 and 21** say the commit was listed by `git fsck --unreachable --no-reflogs`, that the branch
>   reflog still showed it, and that it was "reachable only through the reflog". Neither kept script runs
>   `fsck` or reads a reflog, so the kept artefacts do not evidence that. They do evidence that no ref
>   contains the commit and that the object exists (`probes/wp1b/out/s4.txt`). Review, probes.
> - **Finding 18, finding 21 and the "D2" row of table G** treat the guide's sentence as a stated guarantee
>   that was violated. That is arguable. The guide protects a commit added "since then", after the recorded
>   tip; in the probe the other writer's commit sat beneath the recorded tip. Core documents a same-phase
>   foreign-commit residual (`consolidation/rollback.py:66-70`; ADR 2026-09-19-1, Accepted, lines 239-241).
>   Finding 18 calls it "neighbouring" and does not show how the probe's case differs. Review, minor 2.
> - **Finding 33** says "What was missing is a recorded fact (how this Mission lands)". Not confirmed. Core
>   computes a judgement on how the Mission lands (`acceptance/__init__.py:2323-2365`, used at 2412-2422) and
>   uses it for the wording of the instructions only; the cleanup runs unconditionally at 2425-2426. No report
>   had read those lines. Review, M5.
> - **Finding 34, first table row** says the cancelled-dependency hold is checked "for accept and
>   consolidate", and **finding 35** says it is "wired into two of the five callers". One removal caller
>   supplies it, accept's pull-request-mode cleanup (`acceptance/__init__.py:2297`). The second call site is a
>   refusal in consolidate's claim, not a removal (`consolidation/reconciliation_canceled.py:748`). The
>   predicate's docstring says the same (`consolidation/reconciliation_kernel.py:212-227`). Review, (f);
>   register row "Where the cancelled-dependency hold is wired".
> - **Finding 35** says every retirement check is a preservation check and the hold is "the only need check
>   found". Other checks concern current use or need: consolidate keeps every lane after a coordination
>   teardown refusal (`consolidation/lane_cleanup.py:342-360`); the prune keeps a Mission-owned lane unless
>   the Mission is released, and while a consolidation record is active
>   (`workspace/landed_worktrees.py:451-452, 485-510`); obligation O2 is a live-process check (ADR
>   2026-11-06-1, line 58). What holds: no check asks about dependent lanes or pending operations, except
>   that one predicate. Review, M1.
> - **Finding 35** says "WP1a reached the same view independently". This report had read WP1a (its own
>   sources table), so the two are not independent. Review, (a).
> - **Counterevidence** says "In every case here except "D2" the outcome of a defect was a refusal". #7300
>   itself was a loss at exit 0 (finding 1). Review, M4; register row "Which cases did not fail closed".

# WP1b: Acceptance, consolidation and recovery (#8009, #7300)

## Scope

This report covers incident #7300 with two recovery defects that the
commission calls "D1" and "D2", incident #8009 with its follow-ups #8010 and
#8011, and what the implementation retains and retires. All code observations
are at the Core baseline `open-kitty/spec-kitty@831a3271` (origin/main,
2026-12-05), read in a detached, clean checkout with shallow history and no
tags. Public issue and pull-request pages were read on the web on 2026-12-07
through a tool that returns a summary, not the page text. Anything taken from
them is marked "page (summarised)" and is never quoted. Two small probes were
run against the baseline code in throwaway repositories; finding 9 says how.
The sibling report [WP1a](./wp1a-incidents-7931-7881.md) covers #7931, #7881,
#7941 and the origin of #7956; this report does not repeat it.

Terms: a *Mission* is one coordinated piece of work. `accept` validates it.
`consolidate` lands it on the *target* branch. A *lane* is a branch and
worktree in which work packages are implemented. The *coordination branch*
holds a Mission's status records while it runs. The *coordination triple* is
that branch, its worktree and a marker in `meta.json`.

The names "D1" and "D2" come from a release-assurance report that is not
public and was not read. This report uses them only as labels for two
behaviours it verified itself. Whether they match that report's definitions
exactly is **not verified here**.

## Findings

### A. Incident #7300: a first consolidate could delete a coordination commit

1. **[OBSERVATION]** The report. Page (summarised): #7300 was opened on
   2026-11-06 and closed on 2026-11-29 by pull request #7932. A first
   `consolidate` run could delete a coordination branch that held a commit
   not on the target, and exit 0. The commit had to land on the coordination
   branch while the merge ran. The page says it was not established how often
   a real concurrent writer hits that window. A `--resume` judged the same
   commit and refused, because its window started earlier.

2. **[OBSERVATION]** The intended workflow and the stated guarantee. The
   terminus-safety ADR (status Accepted) says "every completion command must
   **gate-then-mutate-with-rollback**"
   ([`2026-09-19-1-terminus-safety-invariant.md:59-60`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/adr/3.x/2026-09-19-1-terminus-safety-invariant.md#L59)),
   and listed #7300 as a residual "named, not closed" (line 625). The
   guarantee the fix was built to is written in its test: "The guarantee: at
   exit 0 the change is on the target; otherwise teardown kept the branch
   with the commit"
   ([`test_7300_pre_landing_foreign_commit.py:132`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/tests/terminus/test_7300_pre_landing_foreign_commit.py#L132)).
   The pull-request page (summarised) states the same guarantee: a
   consolidate never loses a committed coordination-branch commit while
   reporting success.

3. **[OBSERVATION]** The mechanism and its assumption. Consolidate deletes the
   coordination branch after proving a "late window" of commits is on the
   target. Before the fix the window began at a tip read late in the run, so
   a commit another writer made earlier in the run was never judged. Such a
   commit is "carried only by the integration, which can resolve it away (a
   planning file whose committer-date tiebreak the target wins)"
   ([`phase_teardown.py:1016-1018`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/phase_teardown.py#L1016)).
   The assumption was that between the claim and the landing nobody but the
   run writes to the coordination branch. Other commands do write there by
   design: the fix's own test injects "A writer committing in the
   coordination worktree (where `agent status emit` and the operator commit)"
   (test file, lines 48-49).

4. **[OBSERVATION]** The fix on `main` at baseline (commits `a1b7dd51` and
   `c788f45c`, 2026-11-29; pull request #7932 merged as `44205daa`). Three
   parts, all read at `831a3271`:
   - the late window starts at the coordination tip the landing integrated
     ([`phase_gate.py:172-187`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/phase_gate.py#L172));
   - a first run lists the commits in its pre-landing window that none of its
     own recorded branch advances made, and stores the list in the
     consolidation record as `pre_landing_foreign_commits`
     ([`phase_gate.py:143-157`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/phase_gate.py#L143),
     [`pre_landing_window.py:82-89`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/pre_landing_window.py#L82));
   - teardown refuses, keeping the triple, while a Mission-directory change
     from one of those commits is not on the target ("the containment",
     [`phase_teardown.py:1013-1056`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/phase_teardown.py#L1013)).

   *Corrected: see the note at the top of this page.*

5. **[OBSERVATION]** Status at baseline. I ran
   `test_a_resume_after_the_containment_refusal_still_refuses_with_the_branch_kept`
   at `831a3271`: passed. My probe (finding 9) reproduced the containment
   refusal six times, each with exit 1 and the branch kept. So the original
   #7300 behaviour (commit deleted at exit 0) is **not reachable at baseline
   in the tested shape**. The fix is **unreleased**: its changelog fragment is
   under `docs/changelog/unreleased/`, and `pyproject.toml` reads
   `4.0.0rc9`. The coordinator reported the latest tag as `v4.0.0rc8`; the
   clone has no tags, so that is not verified here.

6. **[OBSERVATION]** Residuals that are open. Pages (summarised):
   - #7935, open, kept "as a record": the per-version late-window proof
     covers only the status event log; other paths are judged only at the
     window tip. The author states no case was found that breaks the
     guarantee.
   - #7944, open: a resume re-baselines its own window; there is no real-CLI
     coverage for a planning-only coordination Mission; and, added on
     2026-12-01, after a reconciliation pass the landed-coordination ref
     (finding 20) covers foreign pre-landing commits until teardown clears
     it, so a crash in between could let a later `archive reclaim` treat them
     as landed.
   - #7940, closed by pull request #7949: the same defect on the second
     entry point, `orchestrator-api consolidate-mission`. Not re-verified in
     code here beyond the presence of commit `acf03045`.

7. **[OBSERVATION]** The fix caused three nightly failures the next day
   (#7954, #7955, #7956; pull request #7959, merged 2026-12-01 as
   `538f41cf`). From the commit message of `538f41cf`: #7956 was a kept
   coordination branch that `archive reclaim` then refused, because the
   landed-coordination ref no longer reached the branch tip; #7954 was a
   count of git processes over a ceiling; #7955 was a test that stubbed out a
   commit every real run makes. [WP1a](./wp1a-incidents-7931-7881.md)
   finding 23 gives the bisect.

8. **[INTERPRETATION]** From 1 to 4: #7300 is **interaction-related**. One
   operation (consolidate) deletes a branch that other operations are allowed
   to write to while it runs. Each side was correct alone. The defect was an
   unstated assumption of exclusive access during a window. It is a
   time-of-check to time-of-use gap on shared mutable state. That class of
   defect does not need any lifetime model to explain it (see finding 29).

### B. "D1": the containment refusal and the recovery it names

9. **[OBSERVATION]** How I tested. I wrote a scratch test file that imports
   the helpers of the baseline's own #7300 test and builds the same fixture:
   a planning file changed on the target and, by "another writer", on the
   coordination branch during the run, with dates set so the target wins the
   tiebreak. The first run refuses by the containment. I then tried each
   recovery and re-ran. The scripts are
   `<scratchpad>/wp1b/probe_d1d2.py`
   and `.../wp1b/probe_counterfactual.py`; outputs are in `.../wp1b/out/`.
   They ran against `831a3271` source with bytecode writing off; the Core
   checkout stayed clean. The repositories were pytest temporary directories
   and were deleted. One fixture, one file kind (`tasks/WP01-work.md`). *Corrected: see the note at the top of this page.*

10. **[OBSERVATION]** What the refusal says. It tells the operator that
    "`spec-kitty consolidate --abort` does not clear it (the landing is
    already verified, so an abort keeps it and refuses)", then gives the
    remedy and ends "Then run `spec-kitty consolidate --resume` again"
    ([`phase_teardown.py:801-808`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/phase_teardown.py#L801)).
    The containment reuses the remedy of an older refusal kind. It names two
    recoveries: "land the change on {target!r} yourself, or revert it on
    {branch!r}", with the instruction "Merge your intended change into
    {target!r}'s copy BY HAND and commit it", and a warning that a whole-file
    checkout from the coordination branch "would overwrite the mission
    number, baseline stamp and marker" the target owns (lines 773-781).

11. **[OBSERVATION]** Neither named recovery cleared the refusal in the probe.
    - *Hand merge on the target* (the target's copy keeps its own amendment
      and gains the other writer's line; committed): `--resume` re-ran the
      landing and exited 1 with `COORD_LATE_PROJECTION_REFUSED`. The refusal
      now came from the late window, not the containment.
    - *Revert on the coordination branch* (`git revert` of the foreign
      commit in the coordination worktree): `--resume` exited 1 with the same
      code, again from the late window.
    - *Abort straight after the refusal*: exit 1, nothing changed, as the
      text says.

12. **[OBSERVATION]** A recovery the text does not name did clear it. Making
    the target's copy of the file byte-identical to the coordination branch's
    copy, and committing that on the target, let `--resume` exit 0 and remove
    the triple. For this file that means giving up the target's own
    amendment. It is the shape of the whole-file copy the text warns
    against.

13. **[OBSERVATION]** Why, from the code. The containment passes a path when
    its content at the coordination tip equals the target's copy or equals
    the content before the foreign commit
    ([`pre_landing_window.py:157-165`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/pre_landing_window.py#L157));
    its docstring says the refusal therefore "clears either way the remedy
    names" (lines 181-182). But the late window runs first in the same
    teardown ([`phase_teardown.py:1083-1086`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/phase_teardown.py#L1083))
    and applies a different test to a planning file. The baseline's own test
    says so: "the late window refuses a revert on the coordination branch for
    the same reason: a primary file is the target's own" (test file, lines
    190-191). Two checks in one teardown hold different ideas of when a
    change to a file both branches author counts as landed.

14. **[OBSERVATION]** The public record agrees that this path was not
    exercised. The #7932 pull-request page (summarised) lists, under what was
    not tested, clearing a containment refusal by hand, and says the remedy
    is landing the change on the target with the existing branch-move caveat.
    No test at baseline drives a containment refusal to a clean exit (the
    four tests in the #7300 file end at a refusal or at a kept branch).

15. **[INTERPRETATION]** From 10 to 14: at baseline the containment refusal
    states a recovery that does not work as worded, in the tested shape, and a
    working recovery exists that the text discourages. That matches the lead
    given for "D1". Status: **open on `main` at `831a3271`**, verified by
    running. The violated guarantee is the refusal's own promise ("To clear
    it: ..."), and the guide's statement that such a refusal "names its own
    repair"
    ([`recover-from-interrupted-merge.md:238-241`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/guides/how-to/recovery/recover-from-interrupted-merge.md#L238)).
    The recovery guides do not describe the containment refusal at all (no
    match for "another writer" or "pre-landing" under `docs/guides/`).
    Classification: **local**, with one qualification in finding 30.

### C. "D2": `consolidate --abort` leaves another writer's commit on no ref

16. **[OBSERVATION]** The stated guarantee. The recovery guide says of
    `--abort`: "Each branch goes back to the commit it had before the run, and
    only while it is still at the commit this run recorded. A commit that
    someone else added since then is never overwritten"
    ([`recover-from-interrupted-merge.md:285`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/guides/how-to/recovery/recover-from-interrupted-merge.md#L285)).

17. **[OBSERVATION]** What happened in the probe. After the containment
    refusal I followed the remedy's first step (commit the change on the
    target by hand), then ran `consolidate --abort`. The target has now moved
    off the verified landing, so the abort no longer refuses. Output: the
    target was "NOT restored" (moved by another actor); the coordination
    branch was "restored" to its pre-consolidation commit; exit 1; and the
    closing line "Kept the consolidation record so nothing is lost". After
    it, `git for-each-ref --contains <foreign commit>` returned nothing. The
    commit object still existed and was listed by
    `git fsck --unreachable --no-reflogs`; the branch reflog still showed it.
    So the other writer's commit was reachable only through the reflog. *Corrected: see the note at the top of this page.*

18. **[OBSERVATION]** The mechanism. The rollback restores a branch "only when
    its live tip is this run's *effective post tip*"
    ([`rollback.py:13-19`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/rollback.py#L13),
    applied at lines 1040-1055). That is a test of tip equality. It does not
    ask whether every commit between the snapshot and that tip is the run's
    own. Here the run's recorded tip sat on top of the foreign commit, so the
    compare-and-swap passed and the restore went below it. The module names a
    neighbouring case as a known residual: a foreign commit inside a phase
    "is indistinguishable from this run's own move at the phase exit and IS
    recorded, so a later rollback restores over it" (lines 66-70; the ADR
    repeats it at line 239). The consolidation record already held the
    foreign commit's id in `pre_landing_foreign_commits`; `rollback.py` does
    not read that field (no occurrence in the file). *Corrected: see the note at the top of this page.*

19. **[OBSERVATION]** The path into it runs through the refusal's own text.
    The caveat attached to the remedy says committing on the target "moves it
    off the verified landing", that the operator should "run what each message
    names until the record clears", and that "`--abort` removes that branch's
    worktree and keeps the branch"
    ([`phase_teardown.py:684-691`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/phase_teardown.py#L684)).
    In the probe the branch name was kept but its tip was moved back, and the
    worktree was still present (the abort stopped at exit 1 before that
    step).

20. **[OBSERVATION]** The #7956 fix removed what had kept the commit
    reachable. The landed-coordination ref,
    `refs/spec-kitty/landed-coordination/<branch>`, records "the
    coordination-branch tip whose records a reconciliation PASS ... showed
    are on the target"; `archive reclaim` reads it to decide whether a kept
    branch may be deleted
    ([`landed_coordination.py:1-21`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/landed_coordination.py#L1)).
    Commit `538f41cf` made a containment refusal delete that ref, "so
    without this a later ``archive reclaim`` of the kept branch would delete
    the very change the refusal protects"
    ([`phase_teardown.py:1173-1184`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/phase_teardown.py#L1173)).
    I re-ran the sequence of finding 17 with only that deletion disabled in
    the first run. After the abort the foreign commit was still contained in
    the landed-coordination ref. The abort's branch reset is the same either
    way; what changed is that no other ref holds the commit.

21. **[INTERPRETATION]** From 16 to 20: at baseline `consolidate --abort` can
    leave another writer's coordination commit reachable only from the
    reflog, and the #7956 fix removed a ref that had, as a side effect, kept
    it reachable. That matches the lead given for "D2". Status: **open on
    `main` at `831a3271`**, verified by running, in one sequence that starts
    from the containment refusal. Whether the same loss occurs through the
    automatic rollback of a failed first run was not probed. The stranding
    itself was **not introduced** by #7932 or #7956: the restore rule
    predates both (ADR amendment 2026-09-29). #7932 created the refusal that
    leads an operator to this sequence; #7956 removed the incidental safety
    net. Classification: **interaction-related** (finding 31). *Corrected: see the note at the top of this page.*

### D. Incident #8009: acceptance removes lanes that consolidation needs

22. **[OBSERVATION]** The report. Page (summarised): #8009 was opened on
    2026-12-06, after the baseline, and is open. `accept --mode pr` removes
    every code lane whose tip the pushed pull-request head carries, including
    approved lanes, which are the lanes `consolidate` still has to land. A
    later `consolidate` then refuses at claim time because the lane's branch
    is gone. It was found while landing the fix for #7931.

23. **[OBSERVATION]** The mechanism at baseline, by reading.
    `pr_mode_lane_cleanup` plans one item per code lane, sets aside only the
    fully cancelled lanes that a live lane depends on, and sends every other
    lane to the guarded remover with the pull-request head as the landing
    proof
    ([`acceptance/__init__.py:2296-2306`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/acceptance/__init__.py#L2296)).
    Nothing in it asks whether the Mission will still be consolidated.
    Consolidate's claim refuses a missing approved lane: "created branch
    '{branch}' does not exist in git; the lane's work cannot be attributed"
    ([`reconciliation_claim.py:465-471`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/reconciliation_claim.py#L465)).
    I did not run the sequence. The draft pull request #8017 (page,
    summarised) reports its end-to-end test failing on `origin/main` before
    the change. Status: **open on `main` at `831a3271`**, verified by reading
    only.

24. **[OBSERVATION]** Two sources at baseline describe two different intended
    workflows.
    - *Accept, then consolidate.* `accept` picks pr mode by default whenever
      the repository has a remote
      ([`acceptance/__init__.py:1749-1758`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/acceptance/__init__.py#L1749)),
      and its pr-mode output says "Run the mission consolidation when ready:
      `spec-kitty consolidate --mission {summary.feature}`" (line 2198).
    - *Accept in pr mode instead of consolidating.* An accepted ADR
      amendment states as its premise: "`accept --mode pr` never runs
      `consolidate`, and the lane branches are normally pruned once the
      landing is on the target"
      ([ADR 2026-10-04-5, Amendment 2026-10-31, line 238](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/adr/4.x/2026-10-04-5-approval-stamp-bounds-the-approved-claim.md#L238)).
      The Mission spec that added the cleanup wanted lanes gone "so that
      nothing waits for the asynchronous merge" (FR-036; see
      [WP1a](./wp1a-incidents-7931-7881.md) finding 13). Other code shares
      the premise: a Mission accepted in pr mode "never passes through
      ``spec-kitty consolidate``"
      ([`migrate_cmd.py:658-659`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/cli/commands/migrate_cmd.py#L658)).

25. **[DECISION]** ADR 2026-10-04-5 with its Amendment 2026-10-31 is Accepted
    (frontmatter `status: Accepted`). It decides how a pruned lane is judged
    after a pull-request landing. It states the premise in finding 24 as its
    problem statement; it does not itself forbid a later consolidation. The
    conflict, in the sources' terms, is between that premise and the
    documented default sequence, not between two decisions.

26. **[OBSERVATION]** Rulings and work after the baseline. Pages
    (summarised), all dated 2026-12-07:
    - An analysis on #8009 concludes that pr-mode accept followed by
      consolidate is the documented default sequence, that the two landing
      models were never reconciled, and recommends an "option B": pr-mode
      accept defers lane cleanup to consolidate on Missions that land
      through it.
    - The coordinator's lead said a ruling was awaited. The page now carries
      an operator ruling: acceptance precedes consolidation for Missions
      whose landing mechanism is consolidation; acceptance and landing are
      distinct; proceed with option B; keep current behaviour for Missions
      that land by pull-request merge; do not reconstruct lanes from recorded
      lane-tip references; reconcile the ADR and the requirements. I could
      not confirm from the page that an "option A" was rejected for 4.0.
    - Draft pull request #8017 implements it and adds an "Amendment
      2026-12-07" to ADR 2026-10-04-5 and to ADR 2026-11-06-1. It is **not
      merged**. It notes that the stored topology cannot tell a
      pull-request-landing Mission from a consolidate-landing one.

27. **[OBSERVATION]** Follow-ups, both open; pages (summarised).
    - #8010: `doctor workspaces --prune` treats the lanes of a pr-accepted
      Mission as candidates and can remove a kept cancelled-dependency lane
      before consolidate runs. The author calls it speculative, with no
      reproduction. At baseline the rule is in code: a Mission counts as
      released when it is "Consolidated (``merged_at``) or accepted in pr
      mode"
      ([`landed_worktrees.py:485-489`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/workspace/landed_worktrees.py#L485)).
      Linked pull request #8014; its state was not shown.
    - #8011: a fully cancelled lane loses its lane-tip ref when its work
      packages are cancelled, so a refusal that tells the operator to restore
      the branch from that ref usually cannot be followed. At baseline the
      hook exists to "clear the lane-tip ref once EVERY WP sharing this lane
      is terminal"
      ([`claim_base.py:133-134`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/lanes/claim_base.py#L133)),
      and the refusal names that ref "when a lane-tip ref was recorded, or
      from `git reflog`"
      ([`reconciliation_canceled.py:780`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/reconciliation_canceled.py#L780)).
      Linked pull request #8013; its state was not shown.

28. **[INTERPRETATION]** From 22 to 27: #8009 is **interaction-related**, and
    behind it is an **unreconciled contract**. The cleanup was correct for
    the workflow it was specified for. The guard it uses proves that a
    lane's commits are safe; no obligation in the guard's list asks whether
    another operation still has to read the lane
    ([ADR 2026-11-06-1, lines 55-66](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/adr/4.x/2026-11-06-1-a-destructive-git-operation-discharges-named-proof-obligations.md#L55)).
    The violated guarantee, that an accepted Mission can still be
    consolidated, was **implied, not stated** at baseline; the operator
    ruling of 2026-12-07 is its first statement.

### E. Classification and the adviser's hypothesis

29. **[INTERPRETATION]** #7300 against the hypothesis. Mostly counterevidence.
    The defect is a race on a shared branch (finding 8). One element fits:
    the coordination branch is both the place other operations record status
    while work continues and a thing consolidate deletes when it finishes.
    The record's working life and the landing operation's end were tied to
    one branch.

30. **[INTERPRETATION]** "D1" against the hypothesis. Counterevidence. It is
    wrong help text over an untested path (finding 14). The one structural
    element is that two checks disagree about a file that both the target
    and the coordination branch author (finding 13). That is a question of
    who owns a document, not of lifetimes.

31. **[INTERPRETATION]** "D2" against the hypothesis. Mixed.
    - Counterevidence: the stranding is a property of the restore rule. Tip
      equality does not prove that the commits underneath are the run's own.
      That is a Git plumbing gap. The same codebase already keeps otherwise
      unreachable commits when it deletes a branch through the destructive
      guard (`refs/spec-kitty/discarded/...`,
      [`destructive_guard.py:84-103`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/git/destructive_guard.py#L84));
      the rollback's restore primitive does not.
    - Support: the worsening came through one ref doing two jobs. The
      landed-coordination ref is evidence ("this landing covered these
      commits") read by `archive reclaim`. In Git it also keeps those commits
      reachable. The #7956 fix withdrew the evidence, correctly for reclaim,
      and with it the reachability. Evidence and retention had one lifetime
      because they were one ref.

32. **[INTERPRETATION]** Did a fix introduce a later defect, and how?
    - #7932 → #7956: through **shared state between operations**. The fix
      changed which tip the landed-coordination ref names; `archive reclaim`,
      a different command, read it with the old meaning.
    - #7932 → #7955 and #7954: **ordinary**. A test stub and a process-count
      ceiling.
    - #7932 → "D1": **ordinary**. New refusal, reused text, no test of the
      recovery.
    - #7956 → "D2" made worse: through **shared state** (finding 31).
    - #7931 fix → #8009, #8010, #8011 found: these were discovered during
      that work, not caused by it (pages, summarised).

33. **[INTERPRETATION]** #8009 against the hypothesis. The strongest support
    in this report. Acceptance, a decision about the work, triggered the
    retirement of the lanes, which the later landing still needed. The
    operator ruling separates the two in words close to the hypothesis.
    Counterevidence: the cleanup did not confuse acceptance with completion in
    general. It acted on a recorded premise that the pull request was the
    landing. What was missing is a recorded fact (how this Mission lands),
    and the draft fix reuses the existing guard, report and hold pattern
    rather than replacing them (finding 26). *Corrected: see the note at the top of this page.*

### F. Retained references and artefact retirement

34. **[OBSERVATION]** What is retained, what retires it, and what the
    retirement checks, at `831a3271`. "Gap" means a place where retirement
    can remove something another live thing still needs.

| Retained thing | Retired by | Checks first | Gap seen |
|---|---|---|---|
| Lane branch and worktree | `accept --mode pr`; consolidate's lane cleanup; `doctor workspaces --prune`; `mission close --discard`; `orchestrator-api consolidate-mission` ([`lane_cleanup.py:1-7`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/lane_cleanup.py#L1)) | The eight obligations of ADR 2026-11-06-1 (clean tree, no live process, commits landed, reflog-only commits kept, compare-and-swap delete, no force, recreate hint); the Mission's retention policy; for accept and consolidate, the cancelled-dependency hold | Approved lane removed before consolidate (#8009, finding 23). Prune releases on pr-mode acceptance (#8010, finding 27). *Corrected: see the note at the top of this page.* |
| Lane-tip ref `refs/spec-kitty/lane-tip/<branch>` | The work-package terminal hook; lane cleanup after a confirmed branch delete ([`lane_cleanup.py:558`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/lane_cleanup.py#L558)) | Every work package of the lane is terminal; or the branch delete succeeded | Cleared at cancel while a refusal still names it as the recovery source (#8011) |
| Coordination triple | Consolidate teardown; `archive reclaim`; `mission close --discard`; `--abort` (worktree only, and the branch is reset by the rollback) | Teardown: unlanded primary changes, late window, status fold, pre-landing containment, compare-and-swap delete ([`phase_teardown.py:1083-1093`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/phase_teardown.py#L1083)). Reclaim: archived, and the live tip is at or behind the landed-coordination ref ([`archive_reclaim.py:8-20`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/missions/archive_reclaim.py#L8)) | Original #7300, fixed. Rollback reset below a foreign commit ("D2") |
| Landed-coordination ref | Teardown after the branch delete; a containment refusal; the rollback when it restores the target; reclaim | "It exists only while its landing stands" (module docstring) | Its removal also removes reachability ("D2", finding 20) |
| Consolidation record `state.json` (snapshot, recorded tips, pass anchor, foreign-commit list) | Successful finish; `--abort` after a full restore | Every snapshotted branch restored, or a verified landing kept | The foreign-commit list is dropped with the pass anchor ([`state.py:489-491`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/state.py#L489)) and is not read by the rollback |
| Status event log on the coordination branch | Not deleted; folded onto the target before the marker is flattened | Event-id containment on the target | None seen. #7935 records the limit of the proof for other paths |
| Acceptance record in `meta.json` (`accepted_at`, `acceptance_mode`) | Not retired | n/a | Read by prune as permission to release lanes (finding 27) |
| `refs/spec-kitty/discarded/...` | Not established here | n/a | Not examined |

35. **[INTERPRETATION]** Three patterns in the table.
    - Every retirement check that exists is a **preservation** check: are
      these commits or files safe elsewhere? None is a **need** check: does
      a live operation still have to read this? The only need check found is
      the cancelled-dependency hold, added for #7931 and wired into two of
      the five callers. WP1a reached the same view independently. *Corrected: see the note at the top of this page.*
    - **Recovery references are retired on their own schedule.** The
      lane-tip ref goes at cancel; the landed-coordination ref goes at a
      refusal; reflogs go with the branch. Three refusal texts at baseline
      point at a source that an earlier step may already have removed or
      that does not work as described (findings 11, 19, 27).
    - **A record of a decision is read as permission to retire.** Prune
      reads the acceptance record; reclaim reads the landed ref.

36. **[OBSERVATION]** Which of these are Git-specific.
    - Git-specific: a ref both names something and keeps commits alive, so
      deleting evidence deletes retention ("D2"); a branch's reflog is
      deleted with the branch; a ref restore is a compare-and-swap on a tip
      and says nothing about ancestry; a branch cannot be deleted while a
      worktree has it checked out, which fixes the order of teardown; a
      remote-tracking ref stands as proof of landing.
    - Not Git-specific: an operation retiring something a later operation
      needs (#8009); help text naming a recovery that was never exercised
      ("D1"); an operation deleting a shared record that others may write to
      while it runs (#7300); reading a decision record as permission to
      retire.

### G. Incident-to-guarantee table

| Incident | Guarantee violated | Where stated, or "implied, not stated" | Mechanism | Status at baseline `831a3271` |
|---|---|---|---|---|
| #7300 | Consolidate never loses a committed coordination-branch commit while reporting success | Stated by the fix: `test_7300_pre_landing_foreign_commit.py:132`; before it, a named residual of the terminus-safety ADR (line 625) | Late window began after commits another writer could make during the run | Fixed on `main` (`a1b7dd51`, `c788f45c`); unreleased; residuals #7935, #7944 open |
| "D1" | A refusal names a repair that clears it | Stated: `phase_teardown.py:806`; `recover-from-interrupted-merge.md:238-241` | Containment reuses an older remedy; the late window refuses what the containment accepts | Open; reproduced by probe in one fixture |
| "D2" | `--abort` never overwrites a commit someone else added | Stated: `recover-from-interrupted-merge.md:285` | Restore tests tip equality only; the #7956 fix deletes the ref that had kept the commit reachable | Open; reproduced by probe in one sequence. *Corrected: see the note at the top of this page.* |
| #7956 | `archive reclaim` works on a Mission consolidated with its coordination branch kept | Implied by an existing test fixture (WP1a finding 23) | #7300 fix changed the tip the landed ref names | Fixed on `main` (`538f41cf`); unreleased |
| #8009 | An accepted Mission can still be consolidated | Implied, not stated, at baseline; stated by an operator ruling on 2026-12-07 (page, summarised) | pr-mode cleanup removes approved lanes; the guard checks preservation, not need | Open; fix in draft pull request #8017, not merged |
| #8010 | A lane held for consolidate stays until consolidate has run | Implied, not stated | Prune treats pr-mode acceptance as release | Open; rule present in code; removal not reproduced |
| #8011 | A refusal's named recovery source exists | Stated in the refusal text: `reconciliation_canceled.py:780` | Lane-tip ref cleared when all the lane's work packages are terminal | Open; clearing hook present in code; not run |

## Counterevidence and limits

- **[INTERPRETATION]** Most of what this report found is explained without the
  lifetime hypothesis: a race (#7300), wrong text over an untested path
  ("D1"), a restore rule that does not check ancestry ("D2"), a test stub and
  a performance ceiling (#7955, #7954). The hypothesis explains #8009 well
  and explains why "D2" got worse. It does not explain why "D2" exists.
- **[INTERPRETATION]** The existing implementation already contains most of
  the parts a fix needs: a guard with named obligations, a hold for lanes
  another lane depends on, a retention policy per Mission, refs that keep
  discarded commits, and a record that knows which commits were foreign. The
  defects found are places where one caller or one primitive does not use
  them. That supports the Architect's expectation that existing capabilities
  may be closer to the intent than they appear.
- **[OBSERVATION]** The fixes work in the shape they target. Every probe run
  produced the containment refusal with the branch kept. The original data
  loss at exit 0 was not reproduced at baseline.
- **[OBSERVATION]** Refusal is the system's consistent failure direction. In
  every case here except "D2" the outcome of a defect was a refusal with
  everything kept, not a loss. *Corrected: see the note at the top of this page.*
- Limits:
  - "D1" and "D2" were each shown in one fixture, with one file kind and
    one sequence. I did not test a `meta.json` change, a status event, or a
    hand merge that makes both copies equal on the coordination side.
  - The "D2" comparison with the #7956 change disabled was made by patching
    one function in the first run at baseline. I did not run the commit
    before `538f41cf`.
  - The unpublished release-assurance report was not read. Its definitions
    of D1 and D2, and any further findings, are **reported by an unpublished
    source, not verified here**.
  - #8009, #8010 and #8011 were verified by reading code, not by running
    the sequence. Pull requests #8013, #8014 and #8017 were not read as
    diffs.
  - Issue and pull-request pages were summarised by the fetch tool. I could
    not check the summaries against the page text, and I do not quote them.
  - Records named "Operation Legacy", "L0–L2" and "repair treadmill" were
    **not found in the sources available**. Section F is built from the code
    alone, not from those records.
  - The release tag could not be checked in a clone without tags.

## Open questions

1. **[RECOMMENDATION]** Compare findings 11, 12 and 17 with the unpublished
   report's D1 and D2, so the synthesis can say whether they are the same
   defects.
2. **[RECOMMENDATION]** Establish whether the automatic rollback of a failed
   first run can also reset the coordination branch below a foreign commit,
   and whether any path reads `pre_landing_foreign_commits` before a restore.
3. **[RECOMMENDATION]** Look at whether "is it safe to remove" and "does
   anything still need it" are one question or two in the intended
   architecture. Finding 35 suggests the implementation asks only the first.
4. **[RECOMMENDATION]** Look at how a Mission's landing mechanism is, or is
   not, recorded. Finding 26 reports that the stored topology cannot
   distinguish the two.
5. **[RECOMMENDATION]** Examine whether recovery references need their own
   stated lifetime. Three refusals at baseline point at a source that may be
   gone.
6. **[HYPOTHESIS]** The cases where a fix caused a later defect through
   shared state (#7956, "D2") both involve one hidden ref read by more than
   one command. Whether that is a general pattern or two coincidences is not
   established by this sample.

## Sources read

| Source | Revision | Read for |
|---|---|---|
| `src/specify_cli/consolidation/phase_teardown.py`, `pre_landing_window.py`, `phase_gate.py`, `state.py` | Core `831a3271` | #7300 fix, containment, refusal and remedy text |
| `src/specify_cli/consolidation/rollback.py`, `src/specify_cli/cli/commands/consolidate.py`, `src/specify_cli/git/ref_advance.py` | Core `831a3271` | `--abort`, restore rule, documented residuals |
| `src/specify_cli/consolidation/landed_coordination.py`, `src/specify_cli/missions/archive_reclaim.py` | Core `831a3271` | Landed-coordination ref and reclaim |
| `src/specify_cli/acceptance/__init__.py`, `consolidation/reconciliation_claim.py`, `consolidation/reconciliation_canceled.py` | Core `831a3271` | pr-mode cleanup, claim refusal, recovery text |
| `src/specify_cli/consolidation/lane_cleanup.py`, `lanes/lane_tip.py`, `lanes/claim_base.py`, `workspace/landed_worktrees.py`, `git/destructive_guard.py`, `coordination/teardown.py` | Core `831a3271` | Retention and retirement inventory |
| `tests/terminus/test_7300_pre_landing_foreign_commit.py` | Core `831a3271` | Stated guarantee, fixture; one test run |
| `docs/adr/3.x/2026-09-19-1-terminus-safety-invariant.md` | Core `831a3271` | Invariant, rollback amendment, residuals |
| `docs/adr/4.x/2026-10-04-5-approval-stamp-bounds-the-approved-claim.md` (Amendment 2026-10-31) | Core `831a3271` | Premise in conflict with the default sequence |
| `docs/adr/4.x/2026-11-06-1-a-destructive-git-operation-discharges-named-proof-obligations.md` | Core `831a3271` | The eight obligations and their scope |
| `docs/guides/how-to/recovery/recover-from-interrupted-merge.md` | Core `831a3271` | Stated recovery guarantees |
| `docs/changelog/unreleased/7300-...fixed.md`, `7956-...fixed.md`; `pyproject.toml` | Core `831a3271` | Release status |
| Commits `a1b7dd51`, `c788f45c`, `538f41cf` (messages, and the `phase_teardown.py` diff of the last) | Core, within shallow history | What each fix changed |
| Scratch probes `probe_d1d2.py`, `probe_counterfactual.py` | Run against Core `831a3271` on 2026-12-07 | Findings 9 to 21 |
| Issue pages #7300, #7935, #7944, #7940, #7956, #8009, #8010, #8011; pull-request pages #7932, #7959, #8017 | Web, 2026-12-07, summarised by the fetch tool | Reports, status, rulings, residuals |
| [WP1a](./wp1a-incidents-7931-7881.md) | Wayfinder working tree | Avoiding repetition; FR-036; #7956 origin |
