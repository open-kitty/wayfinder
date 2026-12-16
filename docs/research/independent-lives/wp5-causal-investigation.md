---
title: "WP5: The repair-treadmill hypothesis and its competitors"
description: Tests an adviser's repair-treadmill hypothesis against Core's fix history, issue pages and retrospectives, link by link, beside six competing explanations.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Context
kind: Reference
tags: [research, independent-lives, research-evidence]
sidebar:
  order: 6
related:
  - research/independent-lives
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** Report WP5 of
> Operation Independent Lives. Read the
> [evidence limitations](./README.md#evidence-limitations) first.

> [!NOTE]
> **Corrections after independent review.** The report below is kept as
> written. Each statement in it that the [independent review](./adversarial-review.md)
> or the [evidence register, section 7](./evidence-register.md#7-differences-between-reports-noticed-while-compiling)
> found wrong, incomplete or overstated is listed here, and marked where it
> stands. Core was re-read at `831a3271` for each. The full record is in
> [corrections](./corrections.md#wp5).
>
> - **Link L1** counts #8009 as its second instance on a summarised page. By reading at the baseline the
>   cleanup does remove approved lanes (`acceptance/__init__.py:2296-2306`); the sequence was not run by
>   anyone. Review, minor 1 and check 4.
> - **Link L2** says "All but #7300 failed closed". That holds for the four cases the cell names. It does
>   not hold for the cases in the report's own table: #7887 "landed at exit 0" having rewritten another
>   Mission's status record, and in #7940 "the envelope reported success" (Core changelog fragments
>   `7887.fixed.md` and `7940-…fixed.md`). Review, M4; register row "Which cases did not fail closed".
> - **Finding 11** says WP1a and the relayed findings "reach a similar formulation independently". This
>   report had read both (its own sources table), so they are not independent of it. Review, (a).
> - **Row 8 and the limits** say the worsening of the second recovery defect by the #7956 fix "appears only
>   in the relayed findings". [WP1b](./wp1b-incidents-8009-7300.md), findings 17 to 21, later reproduced it by
>   probe with a counterfactual. This report did not read WP1b. Register row "Whether "D2" has been
>   verified".
> - **Sources table.** Five commits cited in the findings are absent from it: `a1163f93` (row 14),
>   `48a19ccb`, `c9c5a138` and `8fbf3d69` (finding 14), `9b55c6a6` (finding 17). All five exist in Core's
>   history at the baseline.

# WP5: The repair-treadmill hypothesis and its competitors

## Scope

The commission asks for a test of an adviser's hypothesis: "Responsibility
entanglement may produce inconsistent assumptions between operations, causing
operational failures that motivate additional corrective mechanisms. Those
mechanisms may increase implementation complexity and cross-operation coupling,
reinforcing the original problem." This report tests each link of that loop,
and gives equal effort to the six competing explanations the commission lists.

Baseline: Core `open-kitty/spec-kitty@831a3271` (origin/main, 2026-12-05),
detached and clean. **The history is shallow: 400 commits, author dates
2026-11-20 to 2026-12-05.** Anything older is known here only through Core's
own documents. Public issue and pull-request pages were read on 2026-12-07
through a tool that returns a summary, not the page text; they are marked
"page (summarised)" and never quoted. Nothing was run except read-only `git`
and `grep`. No defect was reproduced.

Terms. A *Mission* is one coordinated piece of work. A *lane* is a branch and
worktree shared by a group of work packages. `accept` validates a Mission;
`consolidate` lands it. A *fix chain* is a fix followed by a later issue that
names that fix.

The Architect's systems-thinking reference names building blocks and their
interactions, a holistic view, mental models, feedback loops and leverage
points. It defines no diagram notation. The notation used in section E is
stated there.

## Findings

### A. What "repair treadmill" refers to in the sources

1. **[OBSERVATION]** No record in the Core or planning checkouts uses "repair
   treadmill". A search for "treadmill" finds only the "ff-merge treadmill" of
   June 2026: manual fast-forward merges an operator had to repeat
   (`docs/archive/plans/engineering-notes/2026-06-12-coordination-topology-stabilization.md:34, 48`).
   That is a different thing. The reports called L0 to L2 are not in any
   repository; a paraphrase by their writer is in
   [the relayed findings](./relayed-release-assurance-findings.md), section 5.
   A reader cannot check it. It calls its own finding on the treadmill "mixed".

2. **[OBSERVATION]** Core has tested a neighbouring hypothesis before, with
   measures fixed in advance. H01, "Local fixes eroded orthogonality", ended
   **inconclusive**, in both the synthesis and the independent review
   ([hypothesis assessment][ha], lines 33-54). The review's ledger adds that
   "The verdict is close to contradicted" ([verdict ledger][vl], row H01).
   The share of code commits touching two or more components fell, and
   "corrective commits touch fewer components than capability-growth commits in
   every period, in both runs" ([ha], line 82). That verdict holds for
   2026-07-01 to 2026-09-05 only, a period this checkout cannot see.

3. **[OBSERVATION]** A day later the recovery assessment stated the opposite
   in words: "**It compounds.** Each fix adds a rule and names a new residual:
   five landing ADRs carry 41 amendment headings" ([02][c02], conclusion 5).
   Its consolidation assessor wrote "It mostly proves properties its own
   neighbours destroy" and "Each fix added a rule and named a new residual"
   ([M7][m7], lines 16, 101). These are graded *relayed* or *estimate* in the
   consolidated writeup, and its limits say "Nothing was run"
   ([21][c21], section 5.1).

4. **[INTERPRETATION]** From 2 and 3: Core's own retrospectives disagree. The
   measured study did not find that fixes spread coupling. The reading study
   says rules accumulate. They do not measure the same thing: the first counts
   imports and components per commit; the second counts amendments and
   refusal codes. Both can be true. Neither establishes the loop.

### B. Evidence table: issue, fix, kind of change, later issue

Attribution column: **S** = the later issue, pull request or commit says so;
**B** = a bisect named the commit; **I** = my inference; **R** = relayed only.

| # | Issue | Fix | Kind of change | Later issue attributable to the fix | How attribution was established |
|---|---|---|---|---|---|
| 1 | #7300: first `consolidate` deletes a coordination branch holding a commit made during the merge, exit 0 | PR #7932, merged 2026-11-29 (`a1b7dd51`, `c788f45c`) | New run-state field (`coord_landing_tip`); new module `pre_landing_window.py` (184 lines); new refusal; the landed-coordination ref now recorded at a different tip | #7956 (product regression: `archive reclaim` refused every Mission consolidated with its coordination branch kept) | **B** and **S**: bisect on the #7956 page names `a1b7dd5`; PR #7959 lists itself as caused by #7932 (pages, summarised); `538f41cf` message |
| 2 | same | same | same | #7955 (nightly red) | **S**, but it is a test defect: "the retention-override cell stubbed commit_merge_bookkeeping" and "the stricter #7300 window correctly refused" (`538f41cf`) |
| 3 | same | same | same | #7954 (git process count 506 against a ceiling of 500) | **S** (`538f41cf`). A budget overrun; no behaviour changed. PR #7959 also names the later reads of #7930 and #7940 as contributors (page, summarised) |
| 4 | same | same | same | #7935 (per-version proof covers only the status event log) | **S**: titled a #7300 residual. A known limit of the fix's scope, recorded open; no failure reported (page, summarised) |
| 5 | same | same | same | #7944 (a resume re-baselines its window; a coverage gap) | **S, against attribution**: the page says neither item is a regression introduced by #7932 (summarised) |
| 6 | same | same | same | #7940 (the same loss on the `orchestrator-api` path) | **S**: `acf03045` calls it "#7300 on the API path". Not caused by the fix: a second implementation of landing that the fix did not cover |
| 7 | #7956 | PR #7959, merged 2026-12-01 (`538f41cf`) | The retained path now runs the teardown's late-window proof; a teardown containment refusal now clears the landed-coordination ref | A new crash-window residual, recorded on #7944 | **S** (PR #7959 and #7944 pages, summarised). No failure reported |
| 8 | #7956 | same | same | "D2": after a containment refusal and a plain abort, a foreign commit is left reachable only from the reflog | **R**: [relayed findings](./relayed-release-assurance-findings.md), section 1. The mechanism half is in `538f41cf`'s message; the consequence I did not verify. The #7956 page does not mention `--abort`. *Corrected: see the note at the top of this page.* |
| 9 | #7881: dry-run forecast fails on a fully cancelled lane | `4b203b0d` (2026-11-29) | One filter: an existing predicate applied in one more consumer (15 source lines added) | #7931 | **S, against attribution**: #7931 was found while landing the fix and deferred; it existed before ([WP1a](./wp1a-incidents-7931-7881.md), finding 14) |
| 10 | #7931: pr-mode `accept` removes a cancelled lane a live lane depends on | `705ae3c6` (2026-12-01), PR #7941 | One shared predicate replacing an inline expression; a special case in one caller; a new result code | Four commits citing #7941: the predicate was shared, its input was not | **S** (changelog fragment, [WP1a](./wp1a-incidents-7931-7881.md), finding 21). Found in review; no operational failure reported |
| 11 | same | same | same | #8009 (an *approved* lane removed before `consolidate`) | **S, against attribution**: found while landing #7941, out of its scope; the page says the two landing models were never reconciled (summarised) |
| 12 | same | same | same | #8010 (`doctor workspaces --prune` can remove a kept lane) | **S, against attribution**: the page says this was already so before #7941, and has no reproduction (summarised) |
| 13 | same | same | same | #8011 (the lane-tip ref is cleared at cancel time, so the printed remedy cannot work) | **S, against attribution**: existing behaviour of the cancel hook; it corrects a premise of #7931 (page, summarised) |
| 14 | #7887: a squash landing rewrote `status.json` of other landed Missions | `2236eb12`, `a1163f93` (2026-11-29) | Scope of a refresh narrowed to the own Mission | #7929 (same shape through a conflict), #7930 (new gate axis `OTHER_MISSION_STATUS_CHANGED`) | **S**: `a425eb0b` calls #7929 "the #7887 shape, reached through a conflict". Further routes to one defect, not caused by the fix |
| 15 | #7886 (resolution-merge probe) | merged before 2026-11-28 | A new real `git` probe that fails closed | #7897, #7899: three test files returned a made-up commit id | **S** (`7cefef09`): "Test-only; the product's fail-closed behaviour is unchanged" |
| 16 | #7747, #7325: lane cleanup after a squash landing | 13 fix commits, 2026-11-23 to 24 | One guarded remover with named proofs; lanes with no proof are kept | none found in the window that names it as cause | Corrections were made in review before landing ("Tier R confirm", "review cycle 1" in the subjects) |

5. **[INTERPRETATION]** Reading the table by attribution. Of the later issues,
   **one** is a product regression caused by a fix and proven by bisect (row
   1). **Two** are consequences of that fix that are not product defects (rows
   2, 3). **Two** are new residuals a fix created, with no failure reported
   (rows 7, 10). **One** is relayed and unverified (row 8). **Seven** are
   pre-existing gaps that fix work *found* (rows 4, 5, 6, 9, 11, 12, 13). Two
   of those say so in terms (#7944, #8010); the others describe behaviour or
   scope that predates the fix. Row 14 is one defect with several routes.

6. **[INTERPRETATION]** So the dominant pattern in this window is not "a fix
   produces the next defect". It is "work on a fix exposes the next,
   already-present gap". The sequence of issue numbers looks the same in both
   cases. The causes differ, and only the first is the hypothesised loop.

7. **[OBSERVATION]** What kind of change each fix was. Every fix commit in the
   table added more source lines than it removed (`git show --numstat`, `src/`
   only: `a1b7dd51` +115/-19; `c788f45c` +305/-15; `538f41cf` +127/-2;
   `acf03045` +136/-28; `a1f1a5a5` +205/-14; `705ae3c6` +58/-10; `4b203b0d`
   +15/-8; `803d0450` +5/-1). Tests grew more than source in each. The kinds
   are mixed: a new module, new state fields and new refusal codes (#7300
   chain); a shared predicate that removed a duplicate (#7931); a filter
   (#7881); "One authority for the own set" (`a425eb0b`).

8. **[OBSERVATION]** Counts I made, with their limits. Method: `git log
   --format=%s` over the 400 available commits, subject beginning `fix`. Of
   400 commits, 89 are fixes. Of the 110 that touch `src/`, 77 are. By
   directory under `src/specify_cli/`: `consolidation` 31 of 41; `lanes` 23 of
   31; `acceptance` 7 of 15; `orchestrator_api` 7 of 12. Limits: sixteen days;
   a release-qualification period in which rulings directed fixes; 26 of the
   89 fix subjects name a review, fold, confirm, squad or nit, so they correct
   a change before it lands and are not repairs of shipped behaviour; commits
   are of unequal size. **[INTERPRETATION]** These counts show where fixing
   happened. They are not a rate and cannot show a trend.

9. **[OBSERVATION]** Core's own longer count says the fixing is not special to
   this area. Lane-model areas have a fix share of 67.8% of commits "against a
   65.3% baseline for all of `src/`"; only `consolidation/` is clearly above
   it ([friction research][fr], section 2.4). The same note warns that
   "regression chains such as #4981, #5570, #6871 and #7121 count one defect
   class several times" (section 2.2). Those chains predate this checkout's
   history; I could not trace them.

### C. Verdict on each link of the hypothesised loop

| Link | Verdict | Instance and source, or what would settle it |
|---|---|---|
| L1. Entanglement → inconsistent assumptions between operations | **DEMONSTRATED** in two instances; not as a general rule | #7931: one lane branch was working environment, carrier of commits and evidence for another lane's landing. `accept` cleaned it on the proof "no commit is lost"; `consolidate` required it as evidence ([WP1a](./wp1a-incidents-7931-7881.md), findings 12 to 15). #8009 has the same shape for approved lanes (page, summarised; not verified at baseline by me). In #7881, #7936 and #7887 no such sharing is needed to explain the inconsistency. *Corrected: see the note at the top of this page.* |
| L2. Inconsistent assumptions → operational failure | **DEMONSTRATED** | #7931: `consolidate` refused, with a remedy that could not work. #7881: the dry run refused a landing the real run made. #7956: `archive reclaim` refused. #7300: first run and resume used different window bases, and the first run lost a commit (page, summarised). All but #7300 failed closed. *Corrected: see the note at the top of this page.* |
| L3. Failure → corrective mechanism | **DEMONSTRATED** | Every fix commit in section B cites its issue. Kinds in finding 7 |
| L4. Corrective mechanism → more implementation complexity and cross-operation coupling | **DEMONSTRATED** for individual fixes; **PLAUSIBLE** for the system as a whole | Per fix: finding 7; `acceptance` now imports three names from `consolidation` (`acceptance/__init__.py:68, 2282-2283, 2311` at baseline); `orchestrator_api` reuses `pre_landing_window` and its contract changed so that "a call that answered success: true can now refuse" (`acf03045`); `archive reclaim` depends on a ref that `consolidate` writes on two exit paths. For the whole: the measured study was inconclusive (finding 2) and the reading study says yes (finding 3). Settled by: a coupling and size series for the landing packages over the full history, with the rules fixed first |
| L5. More complexity and coupling → the original problem reinforced (new inconsistent assumptions, new failures) | **DEMONSTRATED once**; otherwise **NOT SUPPORTED** by the follow-ups examined; as a standing loop, **PLAUSIBLE** | Once: #7932 → #7956. The fix moved where a ref is recorded; only teardown advanced it; the retention path did not; `reclaim` then refused (row 1). Seven other follow-ups were pre-existing (finding 5). Settled by: per-fix attribution over the full history that separates bisect-proven regressions from gaps found during fix work. Core's one attempt at a "refix" measure did not replicate in two of three periods ([ha], line 118) |
| The whole loop, once round | **DEMONSTRATED once**, as a sequence | #7300 → PR #7932 → new field, module and ref rule → #7956 → PR #7959 → a new recorded residual. One revolution and the start of a second. The first turn ended a data loss; the second ended a refusal; the third has no reported failure |

10. **[INTERPRETATION]** The loop exists in the weak sense that each link has
    at least one instance. It is not shown to be the main driver of defects in
    the execution layer, and one traversal does not show reinforcement:
    severity fell at each turn of the only complete instance.

11. **[HYPOTHESIS]** A narrower loop fits the evidence better than the
    adviser's. Each operation that removes or reads a shared artefact decides
    alone, by its own proof. A fix adds the missing condition to one caller.
    The same condition is still missing from the other callers, so the next
    report comes from one of them (#7931 for `accept`, then #8010 for the
    prune, then #8009 for approved lanes). This is repetition across callers,
    not growth caused by the fix. [WP1a](./wp1a-incidents-7931-7881.md),
    finding 28, and the relayed findings, section 6, reach a similar
    formulation independently. It is not established here. *Corrected: see the note at the top of this page.*

### D. Competing explanations and balancing effects: the best evidence for each

12. **Corrective mechanisms that genuinely reduce failures.**
    **[OBSERVATION]** The steelman examined 36 proposed removals and found
    seven where "a recorded failure that a user can meet would return"
    ([steelman][st], section 1); [02][c02] says "**Not all of the complexity
    is accidental**". Fixes held: the #7881 and #7931 tests pass at baseline
    ([WP1a](./wp1a-incidents-7931-7881.md), findings 10, 19). Guards failed
    closed: in #7931 and #7956 nothing was lost. A reproduced case, "a Mission
    lane mid-rebase was judged `landed` and pruned", preceded the guarded
    remover ([fr], section 3.3). Detection worked: #7956 was reported by the
    nightly run one day after the merge and closed the next day. Review
    caught defects before landing: in 11 Missions squads "caught HIGH defects
    that per-WP review missed" ([tracer recon][tr], headline 5). Removing a
    mechanism removed a failure class: the "writes then hangs" family "went
    away with the sync-transport retirement" ([tr], headline 6). The relayed
    findings report highest-severity consolidation intake falling month on
    month, with a confound they name (less searching).
    **[INTERPRETATION]** This is the strongest balancing effect. It is
    demonstrated, not hypothesised.

13. **Ordinary implementation defects.** **[OBSERVATION]** #7881 is one
    predicate missing from one of about ten consumers; #7936 is a validation
    rule that ignored one status ([WP1a](./wp1a-incidents-7931-7881.md),
    finding 25 and counterevidence). The tracker triage lists "git-layer
    defects that survive every topology": a porcelain misparse under a user's
    git configuration, a case-insensitive overwrite, a looping symlink
    ([landing deepening][td], section 2). The relayed findings class the four
    nightly failures that needed a product fix as ordinary bugs.

14. **Infrastructure and test failures.** **[OBSERVATION]** #7955 and #7897
    with #7899 were test doubles that skipped real behaviour (rows 2, 15).
    #7981 was a runner image on which every interval ran about 1.6 times
    slower: "It was not a hang" (`72fce0de`). Four commits of 2026-12-05 repair
    fixtures and fakes after one feature (`48a19ccb`, `c9c5a138`, `8fbf3d69`,
    `191bb436`). The
    tracker records "new safety gates get stubbed out of legacy mock-heavy
    harnesses" (#5345, in [landing summary][ts], section 4). Tests and CI are
    a larger friction class than any single lane cause code ([fr], section
    2.2). **[INTERPRETATION]** This is a second loop that looks like the
    first: a new guard breaks tests that faked the guarded behaviour, and
    the test repair is counted as a fix.

15. **Distributed-system consistency limitations.** **[OBSERVATION]** #7300
    and #7940 need a second writer committing while a landing runs. The
    steelman's first item is two clones writing one Mission's status, with
    rejected work once landed on `main` (#4941); it finds the cause survives
    "any design in which clones share the record through git" ([02][c02],
    M4 "Contested"; [st], S1). A rollback once reset the target past a
    teammate's commit (#5666, [fr], section 2.1). **[INTERPRETATION]** These
    failures need no entanglement. They need several writers, several
    checkouts, a remote and no transaction across them. Separating lifetimes
    would not remove them.

16. **Operational complexity inherent to the undertaking.**
    **[OBSERVATION]** M7 lists seven things "Any honest solution must handle",
    among them that an approval names a commit and cancelled work does not
    land ([M7][m7], section 3). Mixed-lane protection is essential "for as
    long as a lane holds more than one work package" ([02][c02], M7
    "Contested"). M7 also warns: "Remove only consolidation and keep lanes,
    and the holes it guards reopen." The friction research judged the
    operator's own observation about worktrees "qualified, not confirmed": the
    lane family is a quarter to a third of friction, an upper estimate ([fr],
    bottom line and section 2.2).

17. **Deficiencies in observability or recovery guidance.**
    **[OBSERVATION]** In #7931 the refusal was correct and the defect was the
    remedy: it named a ref already cleared (#8011 page, summarised;
    [WP1a](./wp1a-incidents-7931-7881.md), finding 16). In #7936 the printed
    repair failed. #7978 replaced "a misleading ancestry error" (`fcbbed95`).
    A kept lane once printed a remedy that did not run (`9b55c6a6`). "No step
    owns removal" (#7173, in [fr], section 3.3). The ten biggest tracer
    clusters "are process- or environment-shaped rather than product bugs"
    ([tr], headline 1). **[INTERPRETATION]** Several incidents became
    incidents because a safe refusal left the operator with no working next
    step. That is a cause of *reported failure* independent of how many
    mechanisms exist.

18. **A further competitor the sources name: accumulation without repair.**
    **[OBSERVATION]** "In no case was the older generation removed when the
    newer arrived" ([02][c02], conclusion 3). "The rules given to agents price
    removal above addition" ([21][c21], section 2.5, graded read). Root causes
    RC3 and RC6 are unfinished moves and no upgrade floor ([02][c02], section
    4). **[INTERPRETATION]** Code can grow because nothing is removed, without
    any failure asking for a fix. This explains part of link L4's growth by a
    cause outside the loop.

### E. Causal-relationship diagram

Notation. Boxes are conditions that can be more or less present. An arrow
means "tends to increase" unless its label says "reduces" or "limits". A solid
arrow is **demonstrated** by at least one named instance. A dashed arrow is
**hypothesised**. R marks the hypothesised reinforcing loop; B marks a
balancing effect; C marks a competing cause. This is a causal view: it shows
neither structure nor order in time. One instance demonstrates that an arrow
can occur, not how often or how strongly.

```mermaid
flowchart TD
    E["Entanglement: one artefact serves several needs"]
    A["Inconsistent assumptions between operations"]
    F["Operational failure: refusal, wrong verdict or loss"]
    M["Corrective mechanism: guard, predicate, special case, recovery step"]
    X["More code paths and cross-operation dependencies"]
    Q["Pre-existing gap found and reported"]

    E -->|"R1 demonstrated"| A
    A -->|"R2 demonstrated"| F
    F -->|"R3 demonstrated"| M
    M -->|"R4 demonstrated per fix"| X
    X -->|"R5 demonstrated once"| A
    X -.->|"R6 hypothesised"| E

    M -->|"B1 reduces, demonstrated"| F
    V["Review squads and the nightly suite"] -->|"B2 reduces, demonstrated"| F
    S["Simplifying acts: a shared rule, a retired mechanism"] -->|"B3 reduces, demonstrated"| F
    S -.->|"B4 reduces, hypothesised"| X
    G["Budget guards such as the git-spawn ceiling"] -->|"B5 limits, demonstrated"| X
    M -->|"B6 discovery, demonstrated"| Q

    O["Ordinary implementation defect"] -->|"C1 demonstrated"| F
    T["Test doubles and infrastructure"] -->|"C2 demonstrated"| M
    D["Several writers, checkouts and a remote, no transaction"] -->|"C3 demonstrated"| F
    N["Needs inherent to the undertaking"] -->|"C4 demonstrated"| M
    P["Refusal without a working next step"] -->|"C5 demonstrated"| F
    K["Old generations kept; removal priced above addition"] -.->|"C6 hypothesised"| X
```

*Exploratory. Not a design.*

| Arrow | Status | Instance and source |
|---|---|---|
| R1 | demonstrated | #7931, #8009 (link L1) |
| R2 | demonstrated | #7931, #7881, #7956 (link L2) |
| R3 | demonstrated | every fix in section B |
| R4 | demonstrated per fix; not for the system | finding 7; link L4 |
| R5 | demonstrated once | #7932 → #7956, by bisect (row 1) |
| R6 | hypothesised | no instance found where a fix made one artefact serve a further need. The nearest candidate, the landed-coordination ref serving both `consolidate` and `reclaim`, dates from #4041, before the #7300 fix (`a1b7dd51` diff) |
| B1 | demonstrated | finding 12: fixes that hold, fail-closed refusals, the steelman's seven |
| B2 | demonstrated | finding 12: #7956 caught in a day; squad findings; 26 review-fold fix commits (finding 8) |
| B3 | demonstrated | the sync-transport retirement ([tr], headline 6); the shared predicate of `705ae3c6` |
| B4 | hypothesised | plausible; no measurement found |
| B5 | demonstrated | #7954: 506 processes brought back to 500, "ceiling unchanged" (`538f41cf`) |
| B6 | demonstrated | #7944, #8009, #8010, #8011: gaps found while landing a fix (rows 5, 11 to 13). It raises the count of issues without raising the number of defects |
| C1 | demonstrated | finding 13 |
| C2 | demonstrated | finding 14: #7955, #7897, #7899, #7981 |
| C3 | demonstrated | finding 15: #7300, #7940, #4941 |
| C4 | demonstrated | finding 16 |
| C5 | demonstrated | finding 17: #7931 with #8011, #7936, #7978 |
| C6 | hypothesised | finding 18: the source's own reading, not tested |

19. **[INTERPRETATION]** On leverage points, the evidence supports only a
    modest statement. The arrows with the most instances in this window are
    B6, C2 and C5, not R5. Where the reinforcing loop was seen to close, the
    balancing effects B1 and B2 acted within two days.

### F. What a reader should not conclude

- **Not** that the loop is the cause of the execution layer's defects. One
  full traversal is demonstrated. The commission itself says the wider
  hypothesis "is not established as the universal cause".
- **Not** that the loop is absent. Each link has an instance, and Core's own
  assessors describe accumulation in strong words (finding 3).
- **Not** that a run of issue numbers after a fix shows the fix caused them.
  Seven of the follow-ups examined were there before (finding 5).
- **Not** that corrective mechanisms are net harmful. Seven removals would
  bring a recorded failure back, and the guards in these incidents lost
  nothing.
- **Not** that anything here is a rate, a trend or a strength. The counts are
  of a sixteen-day window during a release push. No count in this report
  measures productivity or effort.
- **Not** that the historical defects are current. Rows 1, 2, 3, 9, 10 and 14
  are fixed on `main` at baseline by the commits named; I verified that by
  reading commits, not by running tests. #7935 and #7944 were open on
  2026-12-07 (pages, summarised). #8009 to #8011 were opened after the
  baseline; whether their behaviour is reachable at `831a3271` is **not
  verified at baseline** by me.
- **Not** that separating lifetimes would have prevented the distributed
  cases (#7300, #7940, #4941) or the isolation case (#7887).
- **Not** that these Git-specific findings generalise. Every instance involves
  branches, refs and worktrees of the reference provider.

## Counterevidence and limits

- **[OBSERVATION]** Against the hypothesis: findings 2, 5, 9 and 12 to 18.
  The strongest single item: two follow-up issues state in terms that they
  are not regressions of the fix they follow (rows 5, 12), and two more
  describe behaviour that predates it (rows 11, 13).
- **[OBSERVATION]** Against my reading: the relayed findings report "28
  chains in which a fix is followed by a defect, 22 of them in November", and
  growth of the consolidation source and of ADR amendments. Their writer
  calls the chain count an upper bound of citations, not causation. I could
  not recount it. If most of those chains were bisect-proven regressions,
  link L5 would move from "once" to "often".
- **[INTERPRETATION]** "Pre-existing" and "caused by the fix" are not fully
  separable. A gap that nobody met before a fix made its neighbour strict is
  pre-existing in the code and new in effect. Row 2 is of that kind.
- The sixteen-day window is the largest limit. The chains the friction
  research names (#4981 to #7121) and the growth in amendments lie outside
  it. I rely on Core's documents for them and did not verify their counts.
  One example: M7 reports 18 strict `xfail` residuals in the consolidation
  tests; a one-line `grep` at baseline finds 5, and I did not reconcile the
  two methods.
- Issue pages were read through a summarising tool and cannot be quoted or
  checked against the page text. The reported lead that the #7956 fix
  worsened a `consolidate --abort` problem appears only in the relayed
  findings; the #7956 page (summarised) does not mention it. *Corrected: see the note at the top of this page.*
- I did not read pull-request diffs as reviewed, comments beyond the
  summaries, or the consuming repositories. I ran no test and reproduced no
  defect. "Fixed at baseline" rests on commit ancestry and on WP1a's runs.
- The classification of fixes by kind (finding 7) and of follow-ups by
  attribution (finding 5) is mine, by reading. Added lines are not a measure
  of complexity.
- The dialectic record ([19][c19]) argues release numbering, test rebuilding
  and the founding of Wayfinder. It does not argue the treadmill. The
  opposing positions that bear on this question are the assessors against
  the steelman, reported in findings 3, 12 and 16.

## Open questions

1. **[RECOMMENDATION]** Over the full history, classify each fix chain in the
   landing packages as bisect-proven regression, gap found during fix work,
   test or infrastructure, or residual with no failure. It is the direct test
   of link L5. The relayed count of 28 chains is a starting list.
2. **[RECOMMENDATION]** Test finding 11 directly: for one shared artefact
   (the lane branch, or the landed-coordination ref), list every operation
   that removes or reads it and the condition each applies. If the conditions
   differ by caller, the narrower loop is supported without any appeal to
   growth.
3. Does the fix for #8009 (in progress after the baseline, under an operator
   ruling of 2026-12-07 that excludes a consolidation redesign) add a
   per-caller condition or a shared one? It is a live instance of link L4.
4. Is the fall in highest-severity intake real or an effect of less
   searching? The relayed findings name the confound; no source resolves it.
5. How much of the growth in the landing packages is repair, and how much is
   old generations kept (finding 18)? No source separates the two.
6. Which of the distributed cases (finding 15) remain in any design that
   shares Mission state through Git? The steelman says all of them; the
   mechanism assessors treated the scenario as hypothetical.

## Sources read

| Source | Revision | Read for |
|---|---|---|
| Commission, sections 3 to 5 and 7 | Wayfinder working tree | The hypothesis, the competing explanations, the constraints |
| Researcher common brief | Wayfinder working tree | Labels, constraints, format |
| Architect's systems-thinking reference (web, summarised) | 2026-12-07 | Concepts named; absence of a notation |
| [WP1a](./wp1a-incidents-7931-7881.md), [WP6](./wp6-existing-realisations.md) (headings and finding 7.3), [relayed findings](./relayed-release-assurance-findings.md) | Wayfinder working tree | Inputs: #7881, #7931, #7941, #7956; D2; the relayed treadmill counts |
| `git log` (400 commits); `git show` of `a1b7dd51`, `c788f45c`, `538f41cf`, `acf03045`, `a1f1a5a5`, `a425eb0b`, `2236eb12`, `0339f4ab`, `4b203b0d`, `705ae3c6`, `803d0450`, `214e8116`, `906e8e23`, `2e54a71d`, `fdb5495b`, `72fce0de`, `fcbbed95`, `7cefef09`, `191bb436`, `48f8c80f`, `06866398` | Core `831a3271` | Kinds of change, cited issues, sizes, counts of finding 8. *Corrected: see the note at the top of this page.* |
| `src/specify_cli/acceptance/__init__.py`, `consolidation/lane_cleanup.py`, imports between `acceptance`, `consolidation`, `orchestrator_api`, `missions/archive_reclaim.py` | Core `831a3271` | Cross-operation dependencies (grep) |
| [02 essential versus accidental complexity][c02], [M7][m7], [steelman][st], [21 consolidated writeup][c21], [19 dialectic record][c19] (headings) | Core `831a3271` | The assessors' and the steelman's positions |
| [TR-core-landing summary][ts] and [deepening][td] | Core `831a3271` | Tracker evidence by class |
| [Lane and worktree friction research][fr] | Core `831a3271` | Shares, fix density, named chains, mechanisms |
| Field report of 2026-09-21 (`docs/plans/engineering-notes/2026-09-21-full-mission-driving-tactical-workarounds-field-report.md`) | Core `831a3271` | Workarounds L1 to L6; no fix chain found in it |
| [Tracer friction recon][tr] | Core `831a3271` | Process, environment and test causes; a retired failure class |
| Test-sanitation final report (`docs/reports/test-sanitation/assertive-test-suite-sanitation-01KZME3P/final-report.md`) | Core `831a3271` | Test-suite state in August 2026; not used in a finding |
| [Hypothesis assessment][ha], [verdict ledger][vl], pre-registration (first reconnaissance) | Core `831a3271` | H01 and the "refix" measure |
| Issue pages #7300, #7935, #7944, #7956, #8009, #8010, #8011; pull-request pages #7932, #7959 | Web, 2026-12-07, summarised by the fetch tool | Attribution statements, states, dates |

[c02]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/reports/architecture-recovery-assessment/2026-11-28/02-essential-vs-accidental-complexity.md
[m7]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/reports/architecture-recovery-assessment/2026-11-28/mechanisms/M7.md
[st]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/reports/architecture-recovery-assessment/2026-11-28/challenge/steelman.md
[c21]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/reports/architecture-recovery-assessment/2026-11-28/21-consolidated-writeup.md
[c19]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/reports/architecture-recovery-assessment/2026-11-28/19-dialectic-record.md
[ts]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/reports/architecture-recovery-assessment/2026-11-28/tracker/TR-core-landing-summary.md
[td]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/reports/architecture-recovery-assessment/2026-11-28/tracker/TR-core-landing-deepening.md
[fr]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/plans/engineering-notes/2026-11-06-lane-worktree-friction-research.md
[tr]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/reports/tracer-friction-recon/2026-09-26/README.md
[ha]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/reports/wayfinder-reconnaissance/2026-11-28/synthesis/hypothesis-assessment.md
[vl]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/reports/wayfinder-reconnaissance/2026-11-28/evaluation/verdict-ledger.csv
