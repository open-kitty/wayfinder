---
title: "WP1a: Cancelled lanes, dependants and cleanup (#7931, #7881)"
description: Evidence on incidents 7931 and 7881 with the related 7941 and 7956 - status at the Core baseline, mechanisms, violated guarantees and counterevidence.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Context
kind: Reference
tags: [research, independent-lives, research-evidence]
sidebar:
  order: 1
related:
  - research/independent-lives
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** Report WP1a of
> Operation Independent Lives. Read the
> [evidence limitations](./README.md#evidence-limitations) first.

> [!NOTE]
> **Corrections after independent review.** The report below is kept as
> written. Each statement in it that the [independent review](./adversarial-review.md)
> or the [evidence register, section 7](./evidence-register.md#7-differences-between-reports-noticed-while-compiling)
> found wrong, incomplete or overstated is listed here, and marked where it
> stands. Core was re-read at `831a3271` for each. The full record is in
> [corrections](./corrections.md#wp1a).
>
> - **Finding 11** reads the commission's phrase "subsequent operational qualification" as covering #7936.
>   That reading is this report's own, and no source confirms it. Review, gaps against the commission (WP1).
> - **Finding 23** dates commit `538f41cf` to 2026-11-30. That is its author date. Its committer date is
>   2026-12-01, the date WP1b and WP5 give for the merge of pull request #7959 (`git show -s 538f41cf`). The
>   statements do not conflict. Register row "Date of `538f41cf`".
> - **A limit the review names.** The "intended operational workflow" the commission asks for is thin for
>   #7881. No statement here was found wrong by the review; findings 8 and 16 are the readings it confirms
>   (review, (c) and (d)).

# WP1a: Cancelled lanes, dependants and cleanup (#7931, #7881)

## Scope

This report covers two incidents named in the commission, #7931 and #7881, and
two related records, #7941 and #7956. All code observations are at the Core
baseline `open-kitty/spec-kitty@831a3271` (origin/main, 2026-12-05), read in a
detached, clean checkout. History is shallow. The public issue pages for all
four numbers were read on the web on 2026-12-07 through a tool that returns a
summary, not the page text; anything taken from them is marked "issue page
(summarised)" and is never quoted. Core spells the word "canceled"; this report
writes "cancelled" except in identifiers and quotations.

Spec Kitty terms used: a *Mission* is one coordinated piece of work; a *work
package* (WP) is a unit of it; `accept` is the command that validates a Mission
before landing; `consolidate` is the command that lands it on the target branch.

## Findings

### A. What a "lane" is in the code

1. **[OBSERVATION]** At `831a3271` the lane model is defined as "A group of WPs
   sharing one worktree and branch", with the fields `wp_ids`, `write_scope`,
   `depends_on_lanes` ("Lane IDs that must complete before this lane starts")
   and `parallel_group`
   ([`lanes/models.py:74-91`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/lanes/models.py#L74)).
   The lanes of a Mission are stored in one file, `lanes.json`.

2. **[OBSERVATION]** A lane's branch is not created with the lane. The code
   states that "A lane branch is created only when a WP of the lane moves past
   those lanes (a claim creates it, and so does ``agent action review`` on a WP
   forced into ``for_review``)"
   ([`consolidation/wp_attribution.py:278-280`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/wp_attribution.py#L278)).
   So `lanes.json` can list a lane that has never had a branch or a worktree.

3. **[OBSERVATION]** A lane dependency is realised in Git history. The code
   says "the allocator fast-forwards a dependency lane into its dependent, so
   the canceled commits sit on the dependent lane's first-parent spine"
   ([`consolidation/reconciliation_canceled.py:721-723`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/reconciliation_canceled.py#L721)).

4. **[OBSERVATION]** A lane also has a recovery reference,
   `refs/spec-kitty/lane-tip/<branch>`. It is cleared "once EVERY WP sharing
   this lane is terminal"
   ([`lanes/claim_base.py:133-134`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/lanes/claim_base.py#L133)).

5. **[INTERPRETATION]** From 1 to 4: one identifier (`lane-a`) and one branch
   name stand for five things at once. (a) A scheduling group of work packages
   and their order. (b) A node in a dependency graph. (c) An execution
   environment: a worktree. (d) A carrier of contribution: the branch's commits.
   (e) Evidence: the branch range is what `consolidate` reads to attribute
   commits to work packages, and to *subtract* a cancelled lane's commits from
   a dependant (finding 12). There is no separate record for any of the five.
   The status of the work packages is a separate thing, kept in an event log.

6. **[INTERPRETATION]** Lane lifetime is therefore set by several independent
   rules: the planner writes the lane into `lanes.json`; a claim creates the
   branch and worktree; a terminal transition clears the lane-tip ref; `accept
   --mode pr`, `consolidate`, `mission close --discard`, `orchestrator-api
   consolidate-mission` and `doctor workspaces --prune` can each remove the
   branch and worktree (callers of `plan_lane_cleanup` at `831a3271`:
   `acceptance/__init__.py:2296`, `consolidation/phase_teardown.py:1390`,
   `cli/commands/mission_type.py:1120`, `orchestrator_api/consolidation.py:555`).
   The entry in `lanes.json` outlives all of them.

### B. Incident #7881: cancellation before claim

7. **[OBSERVATION]** Issue page (summarised): #7881 was opened on 2026-11-26.
   In a consuming repository's Mission, an operator cancelled a work package
   from `planned`; it was the only work package of its lane. The other work
   packages were approved. `accept` passed. `consolidate --dry-run` then failed
   reading the lane's branch, with Git's "unknown revision" error. The report
   attributes the missing branch to `accept`'s cleanup. It was reproduced on
   `main` at `11bfb62`. The page records an operator ruling that consolidate is
   a must-have and a hotfix is acceptable. The issue lists three acceptable
   outcomes, one of which is that accept and consolidate apply one rule for
   cancelled-only lanes.

8. **[OBSERVATION]** Conflicting evidence on the cause. A later comment on the
   same page (2026-12-04, summarised) reports a recurrence where the lanes
   "were never created, rather than deleted by accept", and where the real
   `consolidate` then exited 0 and landed. The fix commit itself allows both:
   the branch "may be absent: never created, or removed by accept's cleanup"
   (`4b203b0d` message). Finding 2 says a work package cancelled from `planned`
   never gets a lane branch.
   **[INTERPRETATION]** For the original incident (cancelled from `planned`) the
   likelier cause is that the branch never existed. Whether `accept` deleted
   anything in that Mission is **unresolved**; the consuming repository was not
   available.

9. **[OBSERVATION]** Mechanism, read from the diff of `4b203b0d` (2026-11-29).
   Before it, the dry-run forecast built its landing refs from "every lane
   branch" in `lanes.json`. The real run already skipped a fully cancelled
   lane: `phase_advance` skips it because "its lane branch may never have been
   created"
   ([`consolidation/phase_advance.py:402-409`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/phase_advance.py#L402)).
   At `831a3271` the forecast applies the same predicate
   ([`consolidation/forecast.py:413-423`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/forecast.py#L413)).

10. **[OBSERVATION]** Status at baseline. Fixed by `4b203b0d` and pinned by
    `4fa8b433`, both ancestors of `831a3271`. Changelog fragment
    [`docs/changelog/unreleased/7881-forecast-skips-canceled-lane.fixed.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/changelog/unreleased/7881-forecast-skips-canceled-lane.fixed.md)
    is under `unreleased/`; `pyproject.toml` reads `4.0.0rc9`. Issue page
    (summarised): closed twice early (once by a documentation pull request's
    closing keyword, once by pull request #7921), reopened each time, the
    second time because only a mocked test covered the real accept-then-consolidate
    path; finally closed 2026-12-05. I ran
    `tests/consolidation/test_forecast_canceled_lane_branch_7881.py` at the
    baseline with the repository's own virtual environment: it passed. The
    defective forecast behaviour is **not reachable at baseline** for a fully
    cancelled lane, verified by reading and by that run.

11. **[OBSERVATION]** "Subsequent operational qualification". A second defect
    met the same shape. `accept`'s strict validation asked a cancelled,
    never-claimed work package for an implementer, and "the repair it printed
    (`move-task --to canceled --agent <name>`) failed with an illegal `canceled
    -> canceled` transition, so only `--lenient` got past it"
    ([`docs/changelog/unreleased/7936.fixed.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/changelog/unreleased/7936.fixed.md)).
    Fixed by `214e8116` (2026-11-29). At baseline the check returns no issue for
    a `canceled` work package with operator provenance
    ([`acceptance/summary_core.py:86-113`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/acceptance/summary_core.py#L86)).
    **[INTERPRETATION]** I read the commission's phrase as covering both: the
    forecast (#7881) and the acceptance gate (#7936) each assumed that a work
    package in the Mission had been started. The #7936 issue page was not read.
    I did not run the #7936 tests. *Corrected: see the note at the top of this page.*

### C. Incident #7931: a cancelled lane that a live lane depends on

12. **[DECISION]** Consolidate must refuse when a fully cancelled dependency
    lane cannot be read. ADR "a mixed lane refuses commits outside every WP work
    window", status Accepted, amendment 2026-10-03 (#5569), with the 2026-10-16
    follow-up: "The 2026-10-03 amendment REFUSEs a fully-canceled dependency
    lane whose branch is deleted or unreadable"; the one exception is a lane the
    event log proves never started
    ([`docs/adr/3.x/2026-09-29-1-closed-world-refuse-on-mixed-lanes.md:126, 217-229`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/adr/3.x/2026-09-29-1-closed-world-refuse-on-mixed-lanes.md#L217)).
    The reason is in the code: without the cancelled lane's range "the canceled
    content would be attributed as approved authorship and ship"
    (`reconciliation_canceled.py:723-726`).

13. **[OBSERVATION]** A separate specified requirement told `accept` to remove
    lanes early. Mission spec `lane-worktree-model-hardening-01M6QY1M`, FR-036:
    "a committed pr-mode acceptance to remove, through the same module, each
    lane whose tip the pushed PR head absorbs, keep and report the rest ... so
    that nothing waits for the asynchronous merge"; SC-006: "After a committed
    `accept --mode pr`, 0 lane worktrees remain whose tips the pushed PR head
    absorbs, before the PR merges"
    ([`spec.md:267, 401`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/kitty-specs/lane-worktree-model-hardening-01M6QY1M/spec.md#L267)).
    The function was introduced on 2026-11-23 (`git log -S` on
    `def pr_mode_lane_cleanup`, within the shallow history).

14. **[OBSERVATION]** Issue page (summarised): #7931 was opened on 2026-11-29.
    It was found while landing the #7881 fix and deferred there on purpose. In
    pr mode `accept` removed a fully cancelled lane that a live lane depended
    on, once the pull-request head absorbed it, and deleted its lane-tip ref.
    `consolidate`, dry run and real run, then refused. The refusal told the
    operator to restore the branch from the lane-tip ref, which was gone. The
    page calls the refusal correct and fail-closed, and the defect the absence
    of a working recovery. The fix commit says the same: consolidate "refuses
    when its branch is gone, with a restore remedy that no longer worked"
    (`705ae3c6` message).

15. **[OBSERVATION]** The removal proof was satisfied by inheritance. The
    end-to-end test's #7931 shape is a lane "claimed and canceled with no
    commit" with an approved dependant
    ([`tests/integration/test_accept_consolidate_canceled_lane_7881.py:12-15`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/tests/integration/test_accept_consolidate_canceled_lane_7881.py#L12)).
    **[INTERPRETATION]** The cleanup guard asks one question: does the pushed
    head carry this lane's tip? For a cancelled lane the answer is yes for
    reasons that have nothing to do with its work being accepted: either the
    lane has no commits of its own, or its commits reached the head through the
    dependant (finding 3). The guard proves "no commit is lost". It does not
    ask "does a later operation still need to read this ref". Those are two
    questions, and the code had one check.

16. **[OBSERVATION]** Two details weaken the issue's account of the lane-tip
    ref. The test header says "The lane-tip ref is normally already cleared when
    the canceled lane became fully terminal, so the end-to-end test can only
    show accept leaves it as it was" (same file, lines 17-19), matching finding
    4. And the refusal text itself is conditional: "when a lane-tip ref was
    recorded, or from `git reflog`"
    ([`reconciliation_canceled.py:777-781`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/reconciliation_canceled.py#L777)).
    **[INTERPRETATION]** In the usual case the recovery ref was already gone
    before `accept` ran, removed by the terminal-transition hook. So three
    mechanisms, each locally justified, combined: the cancel cleared the
    recovery ref; `accept` removed the branch; `consolidate` required the
    branch and advertised the recovery ref.

17. **[OBSERVATION]** The fix (`705ae3c6`, 2026-12-01; on `main` at baseline).
    It did three things. It added one public predicate,
    `canceled_dependency_lane_ids`: "The fully canceled code lanes some live
    code lane depends on, transitively"; "The one rule both sides read"
    ([`consolidation/reconciliation_kernel.py:212-227`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/reconciliation_kernel.py#L212)).
    It made consolidate's refusal read that predicate instead of an inline set
    comprehension. And it made `pr_mode_lane_cleanup` filter those lanes out of
    the cleanup plan and report them `CANCELED_DEPENDENCY_LANE_KEPT`
    ([`acceptance/__init__.py:2296-2306`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/acceptance/__init__.py#L2296);
    [`consolidation/lane_cleanup.py:363-381`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/lane_cleanup.py#L363)).
    The kept result deliberately offers no prune command: "running one before
    ``consolidate`` would remove the lane".

18. **[OBSERVATION]** The guarantee was first written down by the fix. The
    end-to-end test header states: "The guarantee (operator ruling 2026-11-29):
    an ``accept`` followed by ``consolidate`` on a Mission with a fully canceled
    lane whose branch ``accept`` deleted completes, and no cleanup step destroys
    a lane that a live lane depends on, nor its lane-tip ref" (same file, lines
    3-5). I found no earlier statement of it in ADRs, specs or guides. The
    guides mention cancelled work only for attestation and for what the dry run
    does not check (`docs/guides/how-to/recovery/troubleshoot-merge.md:34, 212`).

19. **[OBSERVATION]** Status at baseline. I ran
    `tests/acceptance/test_pr_mode_lane_cleanup.py` and
    `tests/consolidation/test_canceled_dependency_lane_ids.py` at `831a3271`:
    all passed (22 tests in total with the forecast file of finding 10). They
    include `test_pr_mode_keeps_canceled_lane_a_live_lane_depends_on`. The
    end-to-end test lives in `tests/integration`, which "runs in the nightly
    lane, not per pull request" (its header, line 23); I did not run it.
    Fragment `docs/changelog/unreleased/7931.fixed.md`: unreleased. Issue page
    (summarised): closed 2026-12-05. The #7931 behaviour through `accept --mode
    pr` is **not reachable at baseline** for the statuses as they stand when
    `accept` runs: verified by reading and by the unit tests, not end to end.

### D. #7941 and #7956

20. **[OBSERVATION]** #7941 is a pull request, not an issue (page, summarised):
    it carried the #7931 fix, merged 2026-12-05, and closed #7931 and #7881.
    Four later commits on `main` cite "(#7941)" in their subjects: `49462066`,
    `803d0450`, `cba8a4b0`, `2bcbdb97` (all 2026-12-05). The page names a
    follow-up pull request #7994 for "reads the same canceled set"; which pull
    request carried the four commits was **not verified**.

21. **[OBSERVATION]** What those commits fixed. After `705ae3c6` the two sides
    shared the predicate but not its input. Changelog: "accept read every
    canceled work package from its summary while consolidate read only those
    with operator provenance, so the two agreed only because an earlier gate
    blocked a non-operator cancel"
    ([`7941-pr-mode-canceled-lane-wording.fixed.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/changelog/unreleased/7941-pr-mode-canceled-lane-wording.fixed.md)).
    At baseline `accept` reads `acceptably_canceled_wp_ids`, "The one source
    consolidate reads for its own hold"
    ([`acceptance/__init__.py:2309-2320`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/acceptance/__init__.py#L2309)),
    and a test fails if the sources diverge
    (`tests/acceptance/test_pr_mode_lane_cleanup.py:232`; it passed in my run).

22. **[OBSERVATION]** The stated guarantee is bounded in time. The docstring
    at baseline: "This holds for the work package statuses as they stand when
    accept runs. ``consolidate`` judges the lane again under the same guard
    after the landing" (`acceptance/__init__.py:2278-2280`).

23. **[OBSERVATION]** #7956 is of a different kind. Issue page (summarised): a
    bot-filed "nightly suite red" report of 2026-11-30; ten tests of `archive
    reclaim` failed; a bisect named the #7300 fix as the first bad commit.
    Commit `538f41cf` (2026-11-30, on `main` at baseline): "a retained
    coordination triple never reaches teardown, so the landed-coordination ref
    #7300 records at the landing tip never advanced past the merge's own
    birth-cutover commit, and `archive reclaim` refused every retained Mission
    (RECLAIM_UNABSORBED)". The repair: "The retained path now runs the same
    read-only late-window proof teardown runs". Fragment
    `7956-retained-coordination-reclaim.fixed.md`: unreleased. I did not run
    its tests; status at baseline is by reading the commit only. *Corrected: see the note at the top of this page.*

24. **[INTERPRETATION]** #7956 does not involve cancelled lanes. It is related
    by shape: a fix to one operation (#7300, recording what was landed) changed
    a fact that a later, independent operation (`archive reclaim`) relies on,
    and only one of two exit paths (teardown, not retention) kept the fact up
    to date. The refusal was fail-closed; nothing was lost. It was a
    regression caught by the nightly suite one day after it was introduced.

### E. Classification

25. **[INTERPRETATION]** #7881 (forecast): **local**, with an interaction as
    its trigger. One consumer of `lanes.json` out of about ten had not applied
    a predicate the others already applied (`lane_fully_canceled` is used in
    `claim_inputs`, `wp_evidence`, `phase_advance`, `reconciliation_bound`,
    `reconciliation_claim`, `reconciliation_canceled`, `reconciliation_kernel`
    and `git/origin_freshness` at baseline). The fix is one filter. The cost
    was high only because the dry run is the gate operators use.

26. **[INTERPRETATION]** #7931: **interaction-related**. Each side met its own
    stated contract: FR-036 for accept (finding 13), the #5569 amendment for
    consolidate (finding 12). The defect existed only in the sequence accept,
    then consolidate, on a particular lane graph. No requirement or ADR I found
    said which later operations still read a lane after acceptance.

27. **[INTERPRETATION]** #7941: **local consequence** of the #7931 fix: a
    shared rule with two different inputs. #7956: **interaction-related**
    regression, resolved.

28. **[HYPOTHESIS]** Taken together they suggest something **systemic** but
    narrower than the adviser's hypothesis: operations that remove or skip a
    lane decide alone, from a proof about commits, and no record says who else
    still needs the lane. Four records are too few to establish this. The
    remaining gaps listed under "Counterevidence and limits" are what would
    confirm or refute it.

### F. Incident-to-guarantee table

| Incident | Guarantee violated | Where stated | Mechanism | Status at `831a3271` |
|---|---|---|---|---|
| #7881 | A dry run does not refuse a landing the real run makes, for a fully cancelled lane | Implied, not stated. The guide says the opposite in general: "A clean `--dry-run` does not prove the real run will land" and it "can refuse a landing the real run makes" (`troubleshoot-merge.md:34`) | `forecast` read every `lanes.json` branch; `phase_advance` skipped cancelled lanes | Fixed (`4b203b0d`), unreleased; test run passed |
| #7936 (with #7881) | An operator-cancelled, never-claimed work package can be accepted without `--lenient` | Implied. ADR terminus-safety D2 treats cancelled work as exempt: "every non-cancelled work package is at an acceptable ending" (Accepted) | `missing_implementer_issue` asked every work package for an implementer | Fixed (`214e8116`), unreleased; read only |
| #7931 | No cleanup step destroys a lane that a live lane depends on, nor its lane-tip ref | Stated only after the incident: operator ruling 2026-11-29, recorded in the end-to-end test header | `pr_mode_lane_cleanup` (FR-036) removed any absorbed lane; `_unreadable_canceled_dependency_lanes` (#5569) required it | Fixed for `accept --mode pr` (`705ae3c6`), unreleased; unit tests run and passed; end-to-end test not run |
| #7931 | A refusal names a recovery that works | Implied, not stated | Refusal text names a ref that the terminal hook or the cleanup had cleared | Not changed: the text is the same at baseline (lines 777-781); the path to it through `accept` is closed |
| #7941 | Accept and consolidate judge the same lanes | Stated in the fix (`reconciliation_kernel.py:215`, "The one rule both sides read") | Same predicate, different cancelled sets | Fixed (`803d0450`), unreleased; test run passed |
| #7956 | `archive reclaim` works on a Mission consolidated with its coordination branch kept | Implied by the existing test fixture, which the regression broke | #7300 fix recorded the landing at a tip that only teardown advanced | Fixed (`538f41cf`), unreleased; read only |

## Counterevidence and limits

Against the adviser's hypothesis (that the implementation conflates the
lifetimes of undertaking, environment, contribution, evidence and
dependencies):

- **[INTERPRETATION]** #7881 is fully explained as an ordinary missed case. A
  known predicate was absent from one of its consumers. No lifetime had to be
  separated to fix it. The predicate's own docstring records an earlier
  instance of the same ordinary fault: "previously duplicated with divergent
  semantics"
  ([`lanes/compute.py:199-211`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/lanes/compute.py#L199)).
- **[INTERPRETATION]** #7936 is a validation rule that did not consider one
  status. It concerns no environment, contribution or dependency.
- **[INTERPRETATION]** The #7931 fix did not separate any lifetime. It added a
  shared predicate and a special case in one caller. A lane is still one
  branch that is group, node, environment, carrier and evidence. The code now
  passes its tests. So the defect was fixable as "a rule known to one side and
  not the other", which is the predicate-duplication reading. #7941 is that
  reading exactly.
- **[INTERPRETATION]** The existing design already distinguishes several of the
  five things in places. Work-package status is an event log, separate from
  branches. The lane-tip ref is a separate recovery record with its own rule.
  `lane_never_started` decides from the status log alone whether a branch ever
  existed. Removal goes through one guarded module with named proofs (ADR "a
  destructive git operation discharges named proof obligations", Accepted).
  Every refusal in these incidents was fail-closed; no cancelled content
  shipped and no work was lost in any record I read. This supports the
  Architect's expectation that existing capabilities may be closer to the
  intended architecture than they appear.
- **[INTERPRETATION]** The terminus-safety ADR (Accepted, 2026-09-19) already
  names a defect class for completion commands and calls `accept` "the
  **canonical precedent**" for gate-then-mutate. #7931 is not an instance of
  that class: accept did gate before mutating. The ADR's class does not predict
  #7931, and neither confirms nor refutes the lifetime hypothesis.

In favour of the hypothesis, to be weighed against the above:

- **[INTERPRETATION]** #7931 needed the branch to be evidence for a *different*
  lane's consolidation after its own work packages had ended and after the
  commit-preservation proof had passed (findings 12, 15). "Its commits are
  safe" and "nobody needs to read it" were treated as one condition.
- **[INTERPRETATION]** The fix is scoped to one caller and one moment. Finding
  22 states the limit. The held set is not consulted by `doctor workspaces
  --prune` (no reference to `canceled_dependency_lane_ids` or to cancellation
  in `workspace/landed_worktrees.py` or `cli/commands/_landed_worktree_doctor.py`
  at baseline). The pull-request page (summarised) lists as not established:
  approved live lanes are not held, and prune can still remove some held
  lanes; it records follow-up issues #8009 to #8012, opened after the
  baseline. A special case per caller is the shape one expects when the need
  ("something still depends on this") has no home of its own.

Limits of this report:

- Issue and pull-request pages were read through a summarising tool. I could
  not quote them and could not check the summaries against the page text.
- #7936's issue page, the consuming repository's Mission and the pull-request
  diffs as reviewed were not read.
- I did not run the nightly end-to-end test, the #7936 tests or the #7956
  tests. I did not reproduce any defect at a pre-fix commit.
- Whether prune can in fact remove a held lane at baseline is **not verified**;
  I only observed that it does not read the held set.
- "Released or unreleased" rests on the fragments being under
  `docs/changelog/unreleased/` and on `pyproject.toml`; the shallow clone has
  no tags to check against.
- Records named "Operation Legacy", "L0–L2" and "D1/D2" were not found in the
  sources available to this work package. The architecture-recovery assessment
  of 2026-11-28 mentions #7881 only as a ruling to fix it
  (`docs/reports/architecture-recovery-assessment/2026-11-28/direction/rulings-2026-11-29e.md:15`).

## Open questions

1. **[RECOMMENDATION]** Establish whether `accept --mode pr` at baseline can
   still remove an approved lane that `consolidate` then needs (#8009, assigned
   to another work package). It is the direct test of finding 28.
2. **[RECOMMENDATION]** Establish, by a probe, whether `doctor workspaces
   --prune` can remove a `CANCELED_DEPENDENCY_LANE_KEPT` lane before
   `consolidate`.
3. Is the original #7881 Mission a case of "never created" or "deleted by
   accept"? The two have different mechanisms and the public record conflicts
   (finding 8).
4. What happens to a kept cancelled dependency lane when its dependant is later
   cancelled, or re-opened, between `accept` and `consolidate`? Finding 22 says
   consolidate judges again; I did not trace that path.
5. The refusal still advertises the lane-tip ref as a recovery although the ref
   is normally cleared when the lane becomes terminal (finding 16). Is that
   remedy ever usable for a fully cancelled lane?
6. Is the dependency between lanes a statement about work ("B needs A's
   result") or about history ("B's branch contains A's commits")? Finding 3
   shows the code uses the second to implement the first. Cancelling A does not
   undo the second. No source I read addresses this.

## Sources read

| Source | Revision | Read for |
|---|---|---|
| Commission, sections 3 to 5 (`docs/context/architect-response-2026-12-07-cartography-and-independent-lives.md`) | Wayfinder working tree | Objective, hypothesis, WP1 items |
| Researcher common brief | Wayfinder working tree | Labels, constraints, format |
| `git log 538f41c..831a3271`; commits `4b203b0d`, `4fa8b433`, `214e8116`, `705ae3c6`, `fe028491`, `49462066`, `803d0450`, `cba8a4b0`, `2bcbdb97`, `538f41cf`, `2b940a68`, `3fda70a4` | Core `831a3271` | What each fix changed, dates, order |
| `src/specify_cli/acceptance/__init__.py`, `acceptance/summary_core.py` | Core `831a3271` | pr-mode cleanup, canceled-set source, implementer exemption |
| `src/specify_cli/consolidation/reconciliation_kernel.py`, `reconciliation_canceled.py`, `forecast.py`, `phase_advance.py`, `lane_cleanup.py`, `done_bookkeeping.py`, `wp_attribution.py` | Core `831a3271` | Predicate, refusal, forecast, real-run skip, cleanup module |
| `src/specify_cli/lanes/models.py`, `lanes/compute.py`, `lanes/claim_base.py` | Core `831a3271` | What a lane is; predicate history; lane-tip clearing |
| `tests/acceptance/test_pr_mode_lane_cleanup.py`, `tests/consolidation/test_canceled_dependency_lane_ids.py`, `tests/consolidation/test_forecast_canceled_lane_branch_7881.py` | Core `831a3271` | Read and run (22 passed) |
| `tests/integration/test_accept_consolidate_canceled_lane_7881.py` | Core `831a3271` | Read only: stated guarantee, incident shapes |
| `docs/changelog/unreleased/` fragments 7881, 7931, 7936, 7941, 7956 | Core `831a3271` | Before and after statements, release status |
| `docs/adr/3.x/2026-09-19-1-terminus-safety-invariant.md` | Core `831a3271` | Stated invariant, defect class (to D7) |
| `docs/adr/3.x/2026-09-29-1-closed-world-refuse-on-mixed-lanes.md` | Core `831a3271` | #5569 amendment and #5937 follow-up |
| `docs/adr/4.x/2026-11-06-1-a-destructive-git-operation-discharges-named-proof-obligations.md` | Core `831a3271` | Lane-tip ref recovery rules (lines 255-275) |
| `kitty-specs/lane-worktree-model-hardening-01M6QY1M/spec.md` | Core `831a3271` | FR-030 to FR-036, SC-006 |
| `kitty-ops/01M8KZHH9F1T27S28N9XDV2GBJ.jsonl`, `kitty-ops/01M8MA07ZZB51NNDP0K56Y232V.jsonl` | Core `831a3271` | The governed Op records for the two fixes |
| `docs/guides/how-to/recovery/troubleshoot-merge.md`, `docs/guides/how-to/missions/merge-mission.md` | Core `831a3271` | Operator-facing statements on dry run and cancelled work (grep) |
| `docs/reports/architecture-recovery-assessment/2026-11-28/` | Core `831a3271` | Mentions of #7881 (grep) |
| Issue pages #7931, #7881, #7956; pull-request page #7941 | Web, 2026-12-07, summarised by the fetch tool | Original reports, dates, closure, follow-ups |
