---
okf_version: "0.2"
title: "Operation Crossroads, evidence: trace of places to work, landing and composition"
description: "A delegate's trace of Core after Saving Grace: places to work, consolidation and landing, distribution, and a map of the test estate. Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, crossroads, trace, core, saving-grace, consolidation, worktrees, tests]
related:
  - research/operation-crossroads-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the Operation
> Crossroads research session, on places to work, consolidation, composition and the test estate of the merged Core (commission section 3) (profile `python-pedro`; a top-tier model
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

# Trace, lane 4: places to work, incorporation, composition and verification (B1, Core `e7ad884e`)

Profile applied: `python-pedro` (implementer; I wrote no product code), with `analyst-annie` read for evidence handling.
I share the lead's harness, model family and brief; I am not an independent reviewer.

Labels: **[Run]** I ran it on the B1 build; **[Read]** I read the code or record, not run; **[Inferred]** my conclusion.
Paths are under `core-b1/src/specify_cli/` unless given in full. "Yardstick" is `needs-and-definition-semantics.md`.
"State" means a work-package state; "lane" here always means a worktree group.

Scripts, transcripts and measurement code: `post-merge/lane4-scratch/` (`j1l-b1.sh`, `x/x1.sh`, `x/x2.sh`, `x/x3.sh`,
`closure.py`, `testmap.py`, `guardforces.json`). J1L transcripts: `journeys/out/j1l/b1-lane4`, `b1-lane4-clean`, `b1-lane4-x3`.

---

## 0. Headlines

1. **This lane is RC9.** `consolidation`, `lanes`, `coordination`, `workspace` and `git` together are 85,058 lines (23% of B1's
   372,964). Between RC9 and B1, six files in them differ, by a few lines each, and one is gone (`lanes/lane_packs.py`). J1L gives the same results on B1 as on
   RC9 at every step, once a Mission Type is supplied [Run].
2. **B1 has two arrangements of places, and neither is general; the rule beneath them is.** The default for small work is one shared checkout on one
   Mission branch, taken in turn. The other is a branch and checkout per lane, joined by merges. What generalises is the *rule*
   (declared scopes that overlap share a place and so serialise; disjoint ones may be isolated). What does not is the
   *representation*: a place exists only for a Mission's work package, in git. An Op gets no place at all.
3. **Consolidation's knowledge is real and mostly about one question: "is what lands what was approved?"** It refuses before
   changing anything, verifies the tree after changing it and before deleting anything, and restores by compare-and-swap. I saw
   both a pre-change refusal and a rollback work [Run]. It is the strongest realisation of R4 and I-08 in Core. It is also bound
   to git, to lanes, to `kitty-specs/`, to state names and to a 150,000-line import closure.
4. **"Done means landed" (R3, I-03) fails open on the default arrangement.** On a `single_branch` Mission, `move-task WP01 --to done`
   succeeds, unforced, with nothing landed anywhere. The guard reports "Merge ancestry verified: X is merged into X" because it
   compares the Mission branch with the branch currently checked out, which is the same branch [Run]. The code is identical in RC9 [Read].
5. **A landing made outside the tool still cannot be recorded truthfully.** Default arrangement, protected `main`, squash merge,
   branch deleted: status, accept and `move-task` all refuse; the only way on is to recreate the branch. If the branch is kept, the
   record is written on that branch and never reaches `main` [Run]. This is the largest unmet need in recorded use, still unmet.
6. **The code can tell misfires from correct refusals for most quoted reasons.** The two commonest quoted misfires were real
   defects, since fixed. The "no claim base" refusal is usually *correct* where work was done elsewhere: the reviewer's printed range
   would not contain the work. Forcing past it is accepted, and `consolidate` then refuses with no cheap remedy [Run].
7. **The conflict remedy works, at the price of one re-review**, and the review it asks for is aimed at the resolution itself [Run]. RC9's journey had left this open.
8. **`removed_tests.json` has 1,973 records, not 1,939, and does not carry "guarantee, consumers, consequence" as fields.** Those three words
   occur together in 51 records. It is a removal ledger with reasons, useful mainly as an index.

---

## 1. Places to work

### 1.1 The arrangements and what selects them

`mission_runtime/context.py::MissionTopology` has four values on two axes, (separate status branch?) × (lanes?):

| Value | Places | Status records go to | How it is selected |
|---|---|---|---|
| `single_branch` | One: the repository root checkout, on a Mission branch (always by default); on the target itself only when asked for explicitly on an unprotected target | the same branch | default, or explicit |
| `lanes_with_coord` | One checkout and branch per lane, plus a coordination checkout | coordination branch | default when large, or explicit |
| `lanes` | One checkout and branch per lane | the target branch, so an unprotected target is required (`LANES_PROTECTED_TARGET_REFUSED`) | explicit `--topology lanes` only |
| `coord` | One | coordination branch | explicit only |

**What makes the difference on B1** [Run + Read]: a Mission created without `--topology` is provisional, stored as
`single_branch`. Its first `finalize-tasks` settles it once by size
(`lanes/topology_settlement.py::decide_topology_by_size`): at most two live work packages, or at most one code lane, gives
`single_branch`; otherwise `lanes_with_coord`. In X1 a two-package Mission recorded
`topology_decision: {rule: wp_count_le_2, code_lane_count: 2, to: single_branch}`. So two independent packages get **no** isolation and three do.
The constants are `_WP_COUNT_LIMIT = 2` and `_CODE_LANE_LIMIT = 1`. The definition has no say, and neither does the performer unless
they know the flag. I did not run `lanes_with_coord` or `coord`.

### 1.2 One allocation end to end (J1L, WP03, which depends on WP01 and WP02)

1. `agent action implement WP03` (`cli/commands/agent/workflow.py`) checks dependencies. Before WP01 and WP02 are approved it refuses [Run].
2. The place comes from `lanes.json`, written at `finalize-tasks` by `lanes/compute.py::compute_lanes`: a union-find over (a) overlapping
   `owned_files`, (b) shared predicted topic unless ownership is provably disjoint, (c) frozen membership of work already started.
   A dependency does not merge lanes; it orders them.
3. `lanes/worktree_allocator.py::allocate_lane_worktree` chooses among a closed set of routes: `fresh_coord`, `fresh_legacy`,
   `reuse`, `crash_recovery`. Before any git change it checks that the stored topology agrees with the manifest.
   - *reuse*: refuses if the checkout is dirty (`DirtyWorktreeError`), then brings in planning and dependency commits.
   - *crash_recovery*: branch present, directory gone: re-attaches it.
   - *neither present*: `_refuse_if_lane_destroyed` consults the hidden ref `refs/spec-kitty/lane-tip/<branch>`; if work was recorded there, it
     refuses rather than cut an empty lane.
4. `_create_lane_worktree` → `lanes/lane_checkout.py::open_lane_checkout`, the one place that runs `git worktree add` for a lane. It hides the
   Mission's status files by sparse exclusion.
5. `adopt_lane_ancestry` merges the recorded planning commit and each approved dependency lane. A conflict aborts the merge and refuses
   (`DEPENDENCY_LANE_MERGE_CONFLICT`); the message gives the manual merge.
6. `record_tip` writes the custody ref; a git hook repeats that for every later commit. A second hook warns when a commit leaves `owned_files`.
7. A workspace context file and claim provenance (base branch, base commit, time) are written; a per-lane test database name is printed.

In the shared-checkout case (`implement_support.py::guard_repo_root_claim`) nothing is created. The claim is refused if the checkout is on
the wrong branch, **occupied by another in-progress package of any `single_branch` Mission on that branch**, or dirty. The checkout's HEAD is then
recorded as the claim base, `refs/spec-kitty/wp-base/<mission>/<wp>`.

### 1.3 What gives any undertaking a place, and what assumes a branch per package

| Element | Need (E1, E2, R6, R7) | Class | Assumption, literally |
|---|---|---|---|
| Overlapping scopes share a place; disjoint ones may run apart (`compute_lanes` rules a and c) | E1 exactly: "overlapping places serialise the work" | **Domain**, in a specialised form | Scope is a list of file globs |
| Topic heuristic (rule b, `_SURFACE_KEYWORDS`) | none found | **Incidental** | Keywords `dashboard`, `tracker`/`saas`/`sync`, `api`, `test suite`: one product's vocabulary |
| Shared-checkout refusals: wrong branch, occupied, dirty | E1, R7 (exclusive holding of a place) | **Domain** in substance; enforced under a lock | "Holder" means a package in state `in_progress`; the place is the repository root |
| Lane checkout and branch | E1 isolation, on request | **Specialised** (delivery in git) | `.worktrees/<slug>-<lane>`, `kitty/mission-<slug>-<lane>` |
| Dependency lanes merged into the dependent's place | R8 for work whose product is commits | **Specialised** | A dependency is satisfied by a merge commit |
| Custody ref for committed work; "work is never silently dropped" | E2, R6 rule 4 | **Guarantee**, enforced | Covers *commits* only. Local ref, "never-pushed": another clone cannot see it |
| Destructive guard (`git/destructive_guard.py`) | E2 | **Guarantee**, enforced by a routing test | git worktrees; otherwise generic |
| Status kept out of work checkouts | R3 (record not mistaken for work) | **Incidental** mechanism for a real need | The record is files in the same repository as the work |
| Size rule for topology | none sourced | **Incidental** | 2 packages, 1 lane |
| Every package of one kind of place: `code_change` or `planning_artifact` | — | **Incidental** | Planning work always sits in the root checkout |
| `--owned-checkout`: use a checkout the operator made, validated by `mission_runtime/owned_checkout.py::OwnedCheckout` | E1: isolation available, not imposed | nearest thing to a general answer | One Mission, `single_branch` only; the flag has to be passed to each command |

**Gaps against E1, E2, R6 and R7** [Read]:

- **Ops have no place.** `invocation/` allocates nothing. `op_custody.py` decides only which checkout the *record* goes in.
- **No release and no expiry.** A place is held by a state. If the holder vanishes, the shared checkout stays occupied until someone
  moves the other package; the refusal prints how. This fits R6 rule 1 (silence establishes nothing), but nothing raises it (U-9).
- **No fencing (R6 rule 4).** A former holder can still commit to the lane branch. The commit is caught later by the approval bound, not refused
  at the time. That does deliver "arrive as conflict", for committed content only.
- **Isolation cannot be asked for per package**, only per Mission, once, before any work starts.
- **Silent choice on R8/U-2:** a dependency is satisfied by state `approved`, and that is also what triggers the merge.

### 1.4 The record's own routing

`coordination/` (15,802 lines) answers "on which branch, in which checkout, does this record file go?" It has one commit entry
(`commit_router.py::commit_for_mission`, which groups files by partition), a transaction that appends, commits and on failure truncates only its own
bytes (`transaction.py::BookkeepingTransaction`), a refusal to write if history would be lost (`status_surface_guard.py`), a one-time seed
with fork refusal (`coord_seed.py`), and repair (`coherence.py`). `git/protection_policy.py` holds which branches are protected.

**[Inferred]** Most of this package exists because the operational record is stored as files in the branches that carry the work. If the
record lived elsewhere, the *guarantees* (one writer at a time, no lost event, no silent fork) would still be needed; the routing, seeding,
flattening, strand-healing and projection would not. This is the largest incidental mass in the lane. Counter-argument: storing the record with the work is
also what makes it travel with a clone and survive without a service (R12), and nothing recorded says that is unwanted.

In the clean J1L run, a three-package Mission put 62 commits on `develop`; about 54 were the tool's or the fixture's bookkeeping, not work [Run].

---

## 2. Incorporation

### 2.1 The sequence

`accept` → `consolidate` → (mission review, retrospective) → `archive create` → `archive reclaim`.

**accept** (`acceptance/`, 6,362 lines) checks states, artefacts, per-criterion verdicts, path conventions, evidence and review independence, then
records `accepted_at`. It changes no code branch. It is now required: `consolidate` refuses an unaccepted Mission (`ACCEPTANCE_NOT_RECORDED`).

**consolidate** (`consolidation/executor.py::_run_lane_based_consolidation_locked`) in order:

| Stage | What happens | If it fails |
|---|---|---|
| Entry checks, no lock held | accepted; remote not ahead; no sparse or hidden files; manifest readable; branch exists; target not protected against the record; every checkout clean and on its branch | exit 1, nothing changed |
| One global lock per repository | serialises all landings | refuse, names the holder |
| Gates | review evidence, risk, dependencies, issue matrix | exit 1, nothing changed |
| **Claim** (`reconciliation_claim.py::build_approved_wp_set`) | states per package what is approved, from git branch tips bounded by approval stamps, never from status rows alone; the refusal order is fixed here | exit 1, "before any change" |
| Snapshot | every branch tip recorded once, on disk | — |
| Mutation | lanes → Mission branch; number; Mission → target (squash or merge); states → `done`; bookkeeping commit | rollback |
| **Verification before teardown** (`reconciliation_verifier.py::MergeOutcomeVerifier`) | re-reads the *target tree* | rollback |
| Teardown | removes checkouts and branches; each refusal is reported as `Kept`, not raised | landing stands; `--resume` finishes |

A static search finds 57 distinct declared refusal codes in this package and about 190 across the six packages of the lane (approximate).

**After**: `archive create` accepts only a merged or cancelled Mission and refuses while a recorded violation is unresolved, so archiving is not an
escape from acceptance. `archive reclaim` removes a leftover coordination branch only if it proves the content is on the target.
`doctor workspaces --prune` removes a worktree only if the work is proven on the remote's primary branch, nothing is uncommitted and no process stands
in it (`workspace/landed_worktrees.py`, a 12-step verdict). [Read]

### 2.2 What the consolidation package knows

Stated as knowledge, with the incident that taught it where the code cites one. The package cites 254 distinct issue numbers 1,558 times.

1. **Never let the run's own bookkeeping prove the run.** "Git reachability is the only authority the wrong bookkeeping cannot fake" (`reconciliation.py`).
2. **Refuse before mutate; verify before destroy.** Two separate gates, because some failures only show in the merged tree.
3. **Verification must answer both ways.** Everything approved is present (#5571); nothing unapproved is present: cancelled work, copies of it under another commit
   id, unattributable content (#5001, #5046).
4. **Squash destroys commit identity**, so the check then has to compare content by file, not commits (#5013).
5. **An empty claim is not a pass** (PP-F3); an unreadable probe is a refusal, not an absence.
6. **Merges lie.** Clone-local merge settings such as `merge=union` can produce text neither side wrote (`merge_attribute_guard.py`). A merge resolution is new content that somebody must review
   (`RESOLUTION_MERGE_UNREVIEWED`).
7. **Undo is compare-and-swap, not revert.** A revert leaves the lanes looking already merged, so the next run finds nothing to land (#5318). A branch somebody else moved is
   never restored over (`rollback.py`, guarantees 1 to 5, with its residual gaps written down).
8. **Say intent before moving a branch**, so a kill between write and record can be explained (#5931, #8030).
9. **Independent work must survive.** Records on the target newer than the Mission's are merged by meaning, by seven drivers (`drivers.py`, #2709). Another Mission's status or files changed by
   this landing is refused (#7930, `cross_mission_scope.py`). This is I-08 (no silent reversal of independent changes).
10. **Only a few conflicts are safe to settle automatically**: dependency lists, import blocks, URL lists, `uv.lock` (`conflict_classifier.py`). Everything else is for a person.
11. **Teardown is where work is lost.** Late commits made after landing are kept and exit code 75 says so.
12. **Some doubts can never be cleared by evidence**, so an operator attests, by name, with a reason, for a stated scope: `--attest-canceled-superseded`, `--attest-approved-reviewed`,
    `--attest-no-implementation`. Each lifts one refusal and is recorded. This is close to S20 and unlike `--force`.

Items 1 to 9, 11 and 12 are guarantees or method that hold for any incorporation in git. Items 4, 6 and 10 are git or Python specific.

### 2.3 How an approval is bound to content (R4)

- At approval the status pipeline writes `policy_metadata.lane_head`: the commit the reviewer's branch was at [Run: seen in the event]. It also records where the review
  window opened.
- `approved_bound.py::check_lane`: content after the stamp refuses `LANE_MOVED_AFTER_APPROVAL`; a stamp no longer on the branch refuses
  `APPROVAL_STAMP_NOT_ON_LANE`; no stamp refuses `APPROVAL_STAMP_MISSING`. Merge commits and bookkeeping-only commits are exempt.
- `write_branch_bound.py`: where packages share a branch, every content commit must also fall inside some approved package's window.

**Content changed under a standing approval** (X1-C) [Run]: `consolidate` refused, named the commit and file, changed nothing. On the shared branch it asked for **both** packages
to be sent back, although only WP01's file changed; the bound is by position on the branch, not by ownership.

**Its limits.** (a) It is checked at landing, not when the content changes; status went on showing `approved`. (b) `accept` does not check it.
(c) It binds to a git commit; nothing binds an approval of a document or a decision unless that is a commit too.
(d) Restamping means moving backwards and forwards (S13): there is no "approve again, same state" command I found.
(e) The separate guard on `done`, below, fails open.

**Finding: `done` can be reached with nothing landed** (X4) [Run]. On the accepted two-package `single_branch` Mission, before any landing:
`move-task WP01 --to done --note "nothing landed anywhere"` → "Moved WP01 from approved to done", `force: false`, evidence
`auto-approval:WP01:20261221`; `greet.py` was not on `main`. Cause: `cli/commands/agent/tasks_shared.py::_ensure_target_branch_checked_out` returns
`resolution.current` (the checked-out branch), and `_wp_branch_merged_into_target` tests the package's branch against it. In `single_branch` the two are the same. Called
directly it returned `(True, 'Merge ancestry verified: kitty/mission-… is merged into kitty/mission-….')`; against `main` it returned False.
Consequence: R3 and I-03 are not enforced for the default arrangement by this command. `lanes/landing_route.py` already says a `done` state proves nothing about landing, so
`consolidate` does not rely on it. I did not test whether the later landing still works after such a move. RC9 has the same code [Read].

### 2.4 Conflict between lanes: J1L on B1 compared with RC9 [Run]

| Step | RC9 | B1 |
|---|---|---|
| create | works | refused `MISSION_DEFINITION_NOT_FOUND` until `mission-type add <path>`; then the same |
| WP03 allocation, two approved lanes edit the same line | refused, manual merge printed | same |
| `consolidate --dry-run` | exit 0, says nothing of the conflict | same |
| `consolidate` | lane-a merged; lane-b conflicts; rollback; exit 1 | same, same text |
| `--resume` / `--abort` | same refusal / clears the record | same |
| clean variant | lands; "Reconciliation verified" before cleanup; recreate hints | same |

The original script cannot run on B1 unchanged; my copy adds one supply step. The conflict is found by git, late; the overlap in `shared.txt` was outside both declared scopes and produced only a commit-time
warning. **[Inferred]** The system knew at commit time that two lanes had touched one undeclared file and did not use it.

**The printed remedy, followed to the end** (`x3`, `x3b`; RC9's journey left this open) [Run]. It works. Reopen WP02 → `implement WP02` → `implement WP02 --incorporate lane-a` (stops with exit 3 and leaves the merge to
resolve; it merges lane-a at its approval stamp, not its live tip) → resolve, commit → for review → a second review → `consolidate` lands, with both lines and all three modules on `develop`. Cost: about eight commands, one extra review.
Four observations:
- The remedy omits a step: reopening reset WP02's subtask, so `for_review` refused until it was marked again. (The reopening command does mention it.)
- **The second review is properly aimed.** The review prompt lists `shared.txt` as changed outside owned files, "review rationale required", and gives a command showing the *resolution itself* ("operator-authored, review these bytes").
  The short range printed on screen is filtered to `b.py` and does not show it; a reviewer who skips the prompt file misses it. (`review/wp_range.py`.)
- After a verified landing, cleanup kept lane-a: `NOT_LANDED_ON_NAMED_REMOTE … has work not on refs/heads/develop`. Its line in `shared.txt` had been superseded by the reviewed resolution. A safe error, but a false statement, and a leftover the user must judge.
- WP03's earlier hand resolution of the same conflict was reused by nothing; the conflict was resolved twice.

### 2.5 A landing made outside the tool (R3, S24) [Run, X1-D and X2]

`accept --mode pr --merge-commit <sha>` exists for this (#4231). Default arrangement, accepted Mission, squash-merged on protected `main`:

| Situation | Result |
|---|---|
| On `main`, no attestation | refused: a squash commit cannot prove where the target stood; asks for `--attest-first-landing-commit` |
| On `main`, attested | refused `ACCEPT_RECORD_COMMIT_FAILED`: HEAD is `main`, expected the Mission branch. **`meta.json` was left modified on `main`** |
| On the Mission branch, attested | accepted; the landing reference is stored on the Mission branch. Both packages stay `approved`. It then advises running `consolidate`. `main` records 0 `done` events and no landing |
| Branch deleted after the merge, on `main` or a topic branch | `status`, `accept`, `consolidate` and `move-task` (even with `--force --done-override-reason`) all refuse. Remedy: recreate the branch |

So `R14`'s "PR-landed work with stale administrative state" is what the default produces. The code comment says verifying the PR on the forge is open work (#4277). The user guide mentions the
flag once, for recording acceptance. My keyword recount finds 161 forces in 49 Missions about landing outside, February to November 2026 (an order of magnitude; the lead has 399 by a wider pattern).
**[Inferred]** The refusals are each defensible; together they mean the tool can only record a landing it performed. **Class:** the need is domain (S24); the merge-through-the-tool assumption is incidental.

---

## 3. R4 and the topology guards

| Guard | Need it serves | Arrangement it assumes |
|---|---|---|
| `for_review` needs a commit beyond a base (`lanes/for_review_gate.py`) | something exists to review | Work appears *after* the claim, on the claimed place |
| Evidence axis: owned files changed in the window (`consolidation/wp_evidence.py`) | R4: an approval has content behind it | `owned_files` globs, disjoint owners, one branch window |
| Approval stamp and window (`approved_bound.py`, `write_branch_bound.py`) | R4 | The approved thing is a commit on a branch that is not rewritten |
| Lane currency (`_check_branch_currency`) | review sees an up-to-date base | Base branch and lane move independently |
| No `kitty-specs/` on a lane (`lane_specs_hygiene.py`, `commit_guard.py`) | the record has one home | The record is files in the same repository |
| Closed-world attribution (`reconciliation_closed_world.py`) | nothing unapproved lands | Every content commit belongs to a package |
| Other-Mission checks (`cross_mission_scope.py`) | I-08 | Each Mission owns a directory and declared files |
| Occupied, dirty, wrong branch (`implement_support.py`) | E1, R7 | One shared checkout |
| `done` needs merge ancestry (`_guard_done_ancestry`) | R3, I-03 | True merge; a branch per package. Refuses every squash; passes vacuously on `single_branch` |
| Destroyed lane; destructive guard | E2 custody | git |
| Protected branch | authority over the target | Names `main`, `master`, remote default |

### Misfire or correct refusal?

I re-read the forced moves in the five repositories' logs (4,973 with a reason; 796 free-text ones mention branch vocabulary) and matched the commonest groups to code and changelog.
Counts are by pattern and approximate.

| Reason as recorded | Forces / Missions | When | Verdict from the code |
|---|---|---|---|
| "single_branch lane-diff guard unsatisfiable (both compared refs at same sha)" | 11 / 3 | Aug–Sep | **Misfire, certain.** No work could have satisfied it: there was no lane branch to differ. Redesigned: such packages now use a claim base in the shared checkout (#5100) |
| "flatten misfires lane-purity guard", "kitty-specs-on-lane false-positive" | 50 / 18 | mostly June | **Misfire, near certain.** The changelog (3.2.6, #3271) says it flagged *inherited* files and that its remedy "would have deleted other missions' artifacts". Now measured against the planning branch |
| "no claim base", tool did not record one | about 15 of 38 / 7 | Oct–Nov | **Misfire.** #5459: `agent action implement` skipped recording. Fixed in rc6. Some later Charter entries say the same; I could not tell their CLI version |
| "implemented in a side worktree and cherry-picked, so no claim base", "implemented before the claim" | about 23 of 38 / 8 | to Nov | **Correct refusal on a narrow arrangement.** See below |
| "lane behind", "flatten lane-currency" | 57 / 15 | June, Nov | **Mixed.** The June ones cite bookkeeping commits counted as divergence (misfire; commits touching only planning or status files are now ignored). 18 of the 19 November ones are one Mission where the lane *was* behind and an orchestrator ruled to skip it (a judgement, not a misfire) |
| Merged outside | 161 / 49 | all year | **Neither.** An unmet need (2.5) |

**The side-worktree case, run** (X1-A). I committed WP01's work, then claimed it. `for_review` refused: "no implementation commit since claim". That looks pedantic, but the review step then printed
`REVIEW RANGE fa26eac..e07f8f`, which **starts after** the work, and the review prompt says `IMPLEMENTATION COMMITS (0)`: a reviewer following it sees nothing. The refusal was protecting R4. I forced it as recorded users did; review and approval
succeeded, `accept` passed, and `consolidate` refused: "in no work package's review window … approving again moves a window's end, never its start. Take the commit off the branch (for example rebuild the branch without it)".

So: the need is right (say what was reviewed), the inference is narrow (time of claim stands for scope of work), `--force` converts a cheap early refusal into an expensive late one, and nothing offers the direct answer, which is to state the
range. **[Inferred]** On B1 a cherry-pick *after* the claim should pass this gate, since it counts commits after the base in the shared checkout; I did not run it.

**Overall** [Inferred]: of the named groups, most of the 2026 guard forces outside landings were defects of arrangement, and most of those were fixed, which matches the falling force rate. That evidence cuts both ways: the
guards were wrong often, and the present ones embody the corrections. 352 of the 796 matched none of my patterns. A log entry still does not name the guard that refused (S19).

---

## 4. Composition and distribution

**What installing B1 gives** [Read; build metadata checked]: a wheel with `kernel`, `mission_runtime`, `runtime`, `specify_cli`; one script, `spec-kitty`; 36 skills and command templates; schemas; and the two pin files. It needs
`spec-kitty-events >=12,<13`, which since 12.0.0 is on the project's own release index, not PyPI, so a plain `pip install` needs the extra index. There is no `hatch_build.py` any more: the pack-fetching build hook went with the built-in pack.

**What a consumer must fetch or run besides:**

| For | Needed | How it is told |
|---|---|---|
| Any Mission | A Mission Type definition: get Open Packs, then `mission-type add <path>` | `init` prints it; `create` refuses with the remedy [Run] |
| Work in general | git; an agent harness | assumed |
| A governed project | The `charter` extra (`openkitty-charter-client==0.2.0rc6`), and a running Charter `service-v0.1.0-rc.6` (Java 25; qualified on linux-x64) with a pack registered; exact contract match or `CHARTER_CONTRACT_MISMATCH` | how-to page |
| Nothing | the Events services | not used by the CLI |

So B1 fits ADR-0011's decision 5 as written: standalone needs no service; governed needs a documented manual installation. (ADR-0011 is Proposed. I did not run the governed journey.)

**The `service` group and pins.** `services/` (2,067 lines) fetches, attests, launches and stops pinned binaries. Only the `service` command imports it. Its policy makes only `write-service` launchable, and **no
write-service is pinned**. The pinned read service and Charter jar are never launched; they serve CI and qualification. An installed CLI therefore carries launcher code and pins with no use for a consumer. The command now describes itself as "Maintainer and CI tooling".
Against ADR-0011 decision 6 ("Do not acquire, pin or bundle service artefacts without an established consumer need") this is the clearest candidate for moving to the product role.
`pins/README.md` says the read service is pinned at `rc.1`; the pin file says `rc.5` (observation).

**What the repository does as aggregator, as distinct from Core's executor** [Read]: the release index (a simple package index over GitHub Releases, also serving Events and the Charter client); pins and vendoring; the governed qualification; the
Cucumber-JVM acceptance runner (`acceptance-jvm/`, 72 scenarios in `tests/scenarios`, Java 25, nightly only, runs the real CLI); user docs, per-harness skills and plugin bundles. These are repository activities, not in the engine, except `services/` and `_pins`, which ship inside it.
There is no record of component releases qualified together beyond the pins and the dependency ranges; ADR-0011 calls one desirable, not required.

---

## 5. The verification estate, mapped

**Size** (static count, `testmap.py`; a parametrised test counted once): 3,647 Python files, 1,083,922 lines, 3,253 files with tests, **37,718 test functions**. That is about 2.9 lines of test per line of source. The repository's timing file has 46,539 collected cases in 21 modules, plus 11,728 outside them, but it was captured in parts
between October and December, partly *before* Saving Grace (it still lists 9,315 Charter cases), so treat its totals as upper bounds.

| Area | Tests | | Kind (marker or directory) | |
|---|---|---|---|---|
| `specify_cli/cli` | 4,836 | | architectural | 2,368 tests in 304 files |
| consolidation (all dirs) | 3,332 | | integration directory | 1,103 |
| status (all dirs) | 2,061 | | contract | 628 |
| lanes (all dirs) | 1,310 | | terminus (landing invariants) | 267 |
| coordination (all dirs) | 1,127 | | unit directory | 536 |
| ci (tests of the CI scripts) | 1,920 | | e2e | 18 |
| docs | 1,048 | | Cucumber scenarios | 72 |

**Entry points, by textual signal** (non-exclusive; share of 37,718): imports internal modules 87%; uses a mock or patch in the file 57%; touches a private name 49%; uses git 45%; uses a CLI runner 20%; mentions the machine interface 4.5%.
For `tests/consolidation` (3,257): private 73%, mock 61%, git 80%, CLI 5%. **[Inferred]** The behaviour is richly tested but mostly *through this code's internals*; few of these tests would run against another
implementation unchanged. The scenarios, `e2e`, much of `terminus` and the CLI-level tests are the portable part. X-D should test that inference; a file-level signal overstates.

**Time** (repository's shard timings, summed seconds, not wall clock): consolidation 2,599 (4,772 cases); Charter 1,060; execution context 904; core 870; upgrade 593; CLI 572; lanes 328; CI scripts 295; status 138; kernel 13. Total 7,990 s, of which consolidation is a third.
Pull requests run a routed selection; performance, e2e, stress, a Python 3.13 matrix and the JVM scenarios are nightly.

**Reusable by a successor** [Read]:
- `tests/scenarios/*.feature` with `tests/scenarios/absorption-ledger.json`: CLI-level behaviour in prose.
- `tests/_support/two_clone.py`, `git_template/`, `git_cli.py`: real repositories, remotes, unreachable remotes. Independent of Core's model.
- `tests/_support/default_mission_journey.py`: drives the installed CLI through a Mission.
- `tests/fixtures/mission_definitions/checks`, `tests/_support/mission_definition.py::write_unfamiliar_definition`: a definition that is not software delivery (relevant to R13).
- `tests/_factories/coord_mission.py`: four fork shapes of a record. Valuable as *cases*; tied to this layout as code.
- `tests/consolidation/merge_driver_goldens`: expected results of merging records.
- The case list itself: test names and issue numbers in `tests/consolidation` and `tests/terminus` are the best index of ways landing goes wrong.

**What the architectural tests pin**: package direction (`kernel` ← `runtime`, `mission_runtime` ← `specify_cli`); one owner for each dangerous act (lane creation, destructive git, branch movement, protected writes, status reads); that the governance package stays gone; the command tree and
delivered files against snapshots (`cli_tree_base.json`, `delivered_surface_base.json`); no dead symbols; and many rules about tests and CI themselves. The "one owner" tests are what keep guarantees true today; the last group is self-maintenance.

**`removed_tests.json`**: 1,973 records over 1,463 files. Fields: `file`, `kind` (`subject_deleted` 817, `retired` 1,156), `subject`, `reason`; 1,195 name a `work_package`; 745 name a single `test`. 547 distinct reasons, 160 characters on average, so many share one (333 say only "tests of the deleted governance package src/charter").
The pull request says 1,939 records "each naming the guarantee, its consumers and the consequence of removal"; the words "guarantee", "consumer" and "consequence" occur together in 51. **Worth:** good as an index of what left Core and under which ruling, and for finding the 95 records that do discuss a guarantee. Not evidence that every guarantee was weighed.
For this lane the loss is small: lane pack placement and some callers of the destructive guard.

---

## 6. Cards (commission §4)

Import closure is measured by `closure.py` including function-local imports. **Any** of `consolidation`, `lanes`, `coordination`, `workspace`, `mission_runtime` or `acceptance` reaches about 336 to 403 modules, 150,000 to 186,000 lines: they are one
connected mass. `kernel` (43 files, 8,160 lines) reaches nothing outside itself.

### C1. Consolidation: proving and undoing a landing

| Field | |
|---|---|
| Purpose | Land accepted work so that what lands is what was approved, nothing else is reversed, and a failure leaves things as they were |
| Guarantees | R4, I-02, I-03, I-08; part of R1; "not landed as reviewed without an independent review" |
| Utility | J1L clean and conflict, X1-C [Run]. 254 incidents cited, among them work landed unreviewed (#5668) and approved content dropped (#5571). Recorded use: consolidations done outside it are common (161 or more forces) |
| Fit | Fits after change. The *questions* belong to incorporation. It reads software states by name (33 sites), `kitty-specs` (126), topology names (92). It also couples incorporation to the record's storage, which ADR-0008 would separate |
| Coupling | Imports `lanes` 83, `core` 58, `kernel` 43, `git` 36, `coordination` 35, `status` 23. Imported by CLI 43, `lanes` 20, machine interface 18. Closure 403 modules |
| Cost to adapt | High. About 250 literal sites, and the claim's inputs (what is approved, by whom, bounded by what) are derived from Core's event shapes |
| Extraction | Not tried as a whole; not plausible as it stands. Method extractable: the claim/verify/restore protocol and its case list |
| If retired | Silent loss of approved work, landing of late or cancelled work and reversal of others' changes return, unless the tests in `consolidation` and `terminus` are met some other way. A forge's branch protection covers part (checks, stale-approval dismissal), not cancelled work, cross-Mission changes or records |
| Candidate | **Adapt** the claim, verification and rollback; **retire** what exists only for in-branch records if the record moves. *Strongest argument against:* the parts have been debugged together over 254 incidents; separating them discards the evidence that they work |

### C2. Approval bound to content

| Field | |
|---|---|
| Purpose | Say which content an approval covered, and notice when it changed |
| Guarantees | R4 directly |
| Utility | X1-C [Run]; six restamps in Saving Grace |
| Fit | Fits. Stamp + window is a small idea; the rule needs only an identity for content and a reachability question |
| Coupling | `approved_bound.py` 996 lines, `write_branch_bound.py` 483; closure 374 modules, though the logic needs events and git reads |
| Cost | Medium: generalise "commit" to "content identity"; let an approver state a range; restamp without moving |
| Extraction | Not tried; its inputs are a status event list and git probes, so a small core looks separable |
| If retired | R4 lapses |
| Candidate | **Extract** or **adapt**. *Against:* its exemptions (merge commits, bookkeeping) are where the difficulty lives, and they are layout-specific |

Belongs with it: `review/wp_range.py` (what the reviewer must look at: range, provenance, out-of-scope paths, merge resolutions). Outside this lane by directory; it is the reviewer-facing half of R4, and it worked in J1L.

### C3. Git safety primitives

| Field | |
|---|---|
| Purpose | Never destroy the only copy of work; never move a branch that somebody else moved |
| Guarantees | E2, R6 rule 4 (in part), I-08 |
| Utility | Rollback and cleanup in J1L [Run]; #4752, #4753, #1826 |
| Fit | Fits as it is; no Mission Type, state or step names |
| Coupling | `git/destructive_guard.py` (1,423) and `git/ref_advance.py` (1,239): closures of **16 and 14 modules**, `kernel` plus git siblings |
| Cost | Low |
| Extraction | Not tried; the measured closure says feasible |
| If retired | Loss of uncommitted or unmerged work returns |
| Candidate | **Extract or retain.** *Against:* git-only, and a successor that never deletes checkouts might not need it |

### C4. Lane computation and allocation

| Field | |
|---|---|
| Purpose | Give each piece of work a place that does not collide with others |
| Guarantees | E1; E2 through the custody ref |
| Utility | J1L, J6L; 80% of Missions with packages declare dependencies. Saving Grace itself ran one at a time because scopes overlapped |
| Fit | The rule fits; the artefact assumes a branch per lane and a merge as delivery |
| Coupling | `lanes` 17,101 lines; `compute.py` 1,337, pure, but 133 modules even at top level, through `mission_runtime` |
| Cost | Medium: drop the topic keywords; let place be requested per piece of work; separate place from landing |
| Extraction | Not tried. The grouping algorithm is easily restated; the custody and recovery behaviour is the harder asset |
| If retired | Parallel work needs hand-made worktrees; loss of a lane goes unnoticed |
| Candidate | **Adapt**; retire the topic heuristic and the size rule. *Against:* agent harnesses increasingly make isolated worktrees themselves, so Core may only need to *accept* a place (`--owned-checkout`) and guard it |

### C5. Coordination and commit routing

| Field | |
|---|---|
| Purpose | Keep the operational record on one branch while work happens on others |
| Guarantees | E4 (no lost events), in part R12 (no service) |
| Utility | 141 distinct issues cited; recorded forces mention split coordination state from June on (not counted reliably) |
| Fit | Contradicts, in part: the arrangement of the record is entangled with the arrangement of the work |
| Coupling | Imported by CLI 90 times, consolidation 35, lanes 15, runtime 11 |
| Cost | High either way |
| Extraction | The atomic append-and-commit transaction: possible, not tried |
| If retired | Needs a home for the record with the same no-loss guarantee, and a path for 1,062 existing Missions (E9) |
| Candidate | **Replace** if the record moves; otherwise **retain**. *Against:* it is the working offline store, and the replacement's failures are unknown |

### C6. Evidence and independence predicate (`wp_evidence.py`)

Purpose: an approved package has owned content behind it and was approved by someone else. Serves R4 and the independence guarantee; one predicate is shared by `accept`, `move-task`, `consolidate` and the machine interface. It is specialised to
review-bearing file work: globs, disjoint owners. Independence is judged on identity strings, which the yardstick calls incidental. Closure 374 modules. Candidate: **adapt**; the independence test's *input* needs replacing. *Against:* it is the only thing standing between self-approval and landing.

### C7. Verification estate

Purpose: keep the guarantees true. Utility: high for this code. Portability: low except as listed in section 5. Candidate: **retain** scenarios, git fixtures and the case list as capital for either option; judge the rest in X-D. *Against treating it as capital:* 73% of consolidation tests sit in files that touch private names, so
for a reconstruction most of it is a specification to re-derive, not a suite to run.

### C8. `services/` and pins

Purpose: fetch and run pinned service builds. Utility for a consumer: none found. Fit: product composition, not the executor. Closure: used by one command. Candidate: **extract** to the repository's product role or **retire** the launcher. *Against:* attestation and pin verification were hard to get right and any composed product will want them.

---

## 7. Checklist items in this lane

| Item (prior-art §4 / supplying side) | B1 |
|---|---|
| `consolidate` requires a Mission | Confirmed |
| `archive reclaim` requires archived and proven landed | Confirmed [Read] |
| Op records reusable without a Mission; written on the checked-out branch | Not re-traced; confirmed that Ops get no place |
| Implementation evidence for code-producing only; `_IMPLEMENT_STEP_ID = "implement"` | Confirmed; now in `kernel/mission_runtime_shape.py`. A step renamed is a Mission without package iteration (T17) |
| Survivor sizes: lanes 17,101; coordination 15,802; consolidation 39,995 | Confirmed exactly |
| Default `software-dev` artefact fallback in `core/worktree.py` | Changed: reads the recorded definition; raises when none |
| One strongly connected mass over about 57 subpackages | Consistent; closures of about 336 modules measured |
| RC9: a two-package Mission has one branch and no worktree | Confirmed; the size rule is why |
| Requirement kinds, Charter client, step sources | Other lanes |

**Decided on 21 December, checked against the code here:** *registration to execution kept distinct, outcomes unavailable / unauthorised / failed / passed kept apart* (S17a): the consolidation gates separate
FAIL from REFUSE (could not judge) and from an attested pass, which is the right shape; no gate here distinguishes "unauthorised".

---

## 8. Not covered, limits, bias

- Not run: `lanes_with_coord`, `coord`, `--owned-checkout`, `archive`, `--retarget`, attestations, a kill during consolidation, the governed journey, any test suite. J6L was not re-run.
- Read selectively: about a third of `consolidation` by text (every module docstring, the driver, bound, claim, verifier, evidence, rollback contracts); `coordination` and `acceptance` mostly by docstring. Docstrings are the authors' claims; where a guarantee matters I say whether I ran it.
- Force counts are by pattern, without a manual sample.
- A shared, heavily loaded machine; no timing of mine is quoted.
- An early copy experiment of mine and a duplicate run left broken transcripts under `journeys/out/j1l/b1` and `b1-clean`; the usable ones are `b1-lane4*`.
- **Bias.** *For* retention: the comments are eloquent about incidents, and 40,000 lines invite respect for sunk cost; many incidents were caused by the arrangement the code then defends. *Against*: I went looking for guards that misfire and found two live faults; I did not look for the faults an alternative would have. Runs of two or three
  small packages in one clone do not exercise the concurrency these packages were written for.

## 9. Questions for the lead

1. The vacuous `done` guard (2.3) and the unrecordable outside landing (2.5) are live defects on released RC9 and on B1. Do you want them reported to the Operator now, apart from the research? I filed nothing.
2. Is a landing made outside the tool to be treated as a *definition* outcome (S24, U-5) or as something incorporation must reconcile? The assessment of C1 differs.
3. Should X-D sample `tests/consolidation` for guarantees rather than for tests? The portable asset may be the case list.

## 10. Open Packs artefacts used

- `foundation/tactics/analysis/split-brain-authority-detection`: useful. "Which actor may decide, and against what evidence" led me to ask what the `done` guard compares with what. Shortcoming: written for clusters; far too long for this use.
- `foundation/tactics/analysis/reverse-speccing`: read, not followed. It asks for a naive pass over 50 to 100 tests; this scope has thousands. Its framing (what tests say versus why) helped with section 5.
- `foundation/tactics/analysis/safe-to-fail-experiment`: read; my probes were small and disposable, but I did not write success criteria first.
- `python-pedro` is an implementer's profile and gave little for tracing; `analyst-annie` fitted better.
- Missing: a tactic for tracing an existing system's guarantees (enforced, advised, vacuous). I improvised one: for each guard, name the need, the arrangement, and what it compares; then try to pass it wrongly.
