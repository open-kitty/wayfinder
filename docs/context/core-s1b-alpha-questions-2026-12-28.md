---
title: "Core S1b-α's successor-behaviour questions of 28 December 2026: evidence, verification and mapping"
description: "Five questions and six candidate changes from Core's reconstruction session, kept as evidence, checked at source and mapped to what Wayfinder decided and leaves open."
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Context
kind: Reference
tags: [evidence, source-record, core, reconstruction, approval, incorporation, assurance]
authors:
  - Core's S1b-α session (the questions and their evidence)
  - The reconciling session, commissioned by the Custodian Lab (verification and mapping)
audience:
  - profile: architect
    guidance_text: Which of Core's questions were already decided, which you answered, and which stay open.
  - profile: kitty-maintainer
    guidance_text: What held up at source, who owns each candidate change, and what can proceed.
related:
  - context/founding-sources
  - context/architect-answers-2026-12-28-landing-and-approval
  - context/architect-direction-2026-12-08-purpose-before-proxy
  - context/architect-ruling-2026-12-22-lifecycle-outcomes-and-executable-capabilities
  - context/architect-answers-2026-12-24-events-13
  - context/architect-guidance-2026-12-26-delivery-and-preservation
  - architecture/domain/guarantees
  - plans/open-decisions
---

# Core S1b-α's successor-behaviour questions of 28 December 2026: evidence, verification and mapping

> [!NOTE]
> **Evidence, not direction.** This page keeps what Core's reconstruction
> session S1b-α (`session_019C2Tk3Ai76yPcSxrPgCnHz`) reported from its own
> work, what a check at source found, and how each point relates to
> Wayfinder's decisions. It decides nothing. The Architect's answers have
> [their own record](./architect-answers-2026-12-28-landing-and-approval.md).

**In short.** Most of the questions were already decided in substance. The
Architect answered two on 28 December: landing part of an undertaking is
allowed for S1b-α only, and an approval stands on a changed base unless a
dependency moved. Four of S1b-α's claims did not hold as stated: that the
issue-matrix check has moved, that any rewrite loses an approval, that no
fact type exists for incorporation, and that permission to retire a check
exists only in governance text.

## The questions and evidence, as received

Relayed by the Custodian Lab dispatcher as "verbatim from S1b-α"; the
opening lines are the relay's. The block's SHA-256 is
`d57eded24ebfb97e6fa73e054da9eea8d9239732126327e9652e2cf06b1db753`
(UTF-8, one trailing newline).

```text
Triage figures: a stratified sample of 52 of 738 ledger-referencing test files, ±13 points, run 28 Dec, not yet in the Mission's research files.
Q1. Does review evidence survive a change to how the work is split?
- Only by one git choice: #8626 merged the approved lanes rather than rebasing, so all 8 approval-stamp SHAs remain ancestors.
- Approval is keyed to the SHA, not the reviewed content. Any rewrite (rebase, squash, even adding a DCO Signed-off-by) discards review that still applies. DCO was left unticked on #8626 for this reason.
- Mission records lag: status.json says "approved"; only free-text notes say "proposed to main in #8626". There's no event fact type for it.
- Fixes made after approval on the PR branch are covered only by the PR's own integration review.
Q2. Does incremental incorporation force changes to unrelated administrative artefacts?
- Yes. The issue matrix refused WP14's approval twice (8, then 20 "unknown" rows, mostly other repos), and WP11 after a review-time planning edit (since moved to accept/consolidate, #8598).
- Analysis staleness fired on any planning edit, forcing about 10 re-records of an unchanged report.
- #8626 had to add entries to another Mission's command inventory (tests/architectural/data/added_commands.json, owned by core-consumes-only-01MA3P9W).
Q3. Does evolving an authored definition trigger disproportionate maintenance?
- Yes. One Open Packs fixture re-pin caused 612 golden insertions in 25722c9983: the same 8 paths ×44, git porcelain lines, and base_commit, which is written on regeneration and never compared. The goldens were captured from the implementation, with no independent basis.
- It also caused new command-inventory entries, and a regenerated CLI reference and completion manifest. Those two are real consumer guarantees; only their regeneration is manual.
- Contrast a legitimate re-verification: tests/agent/test_workflow_review_lane_gate.py.
Q4. Does guidance push performers to preserve inherited checks?
- What performers meet while fixing red CI speaks only of preservation: the golden docstring, the PR convention "no test skipped, xfailed or loosened", the CLAUDE.md gate wording, the charter's "No regressions".
- Permission to retire exists only in governance text: charter Standing Orders 4–5, DIRECTIVE_056, the Operator's 28 Dec Decision Moments.
- Observed: a remediation subagent regenerated and registered without asking whether either check was needed. The Operator ruled: "establish the guarantee before repairing its witness".
Q5. Methodology versus what Core or its infrastructure imposes:
- Methodology (keep): independent review before landing; attribution.
- Core implementation choices: approval bound to a SHA; all-or-nothing consolidate.
- Core, disproportionate: the issue matrix on lane moves (now moved); analysis staleness on any edit.
- Test infrastructure that protects no consumer: golden enumeration; the additions half of the command inventory; base_commit.
- Consumer guarantee (keep): CLI reference and completion parity.
Candidate changes, each with the guarantee it must keep:
1. A typed per-WP "incorporated via PR X at SHA Y" status fact, without manufacturing Mission acceptance.
2. Approval that also covers content (same tree or per-path blobs), so an equivalent rewrite keeps it. It must still refuse new content (LANE_MOVED_AFTER_APPROVAL).
3. Mission-create goldens narrowed to topology, branch and refusal outcomes, plus a direct "recorded tree equals supplied tree" check. Must keep residue and wrong-checkout detection.
4. Retire the additions half of the command inventory, keeping the governance-removal checks.
5. Issue matrix and analysis staleness scoped to what an edit touched. Must keep "every cited issue has a verdict before landing".
6. Name retirement explicitly in harness docstrings and CI-fix guidance ("name the guarantee, or retire"), keeping never-retry-to-green and honest reds.
Not verified by S1b-α: whether a later consolidate copes with lanes already on main; the goldens' original rationale. S1b-α is assessing items 3 and 4 now, on branches stacked on #8626.
```

**Later the same day**, also relayed: S1b-α retired the command inventory
(Core pull request 8627, `183b5525`) and the Mission-create goldens (8628,
`3dd15f28` and `6b20f25f`). Both are drafts on top of 8626. So candidates 3
and 4 became retirements, with two new direct tests in place of the goldens.

## What the check at source found

Core was read at `main` `2f857788`, pull request 8626 `25722c99` and the
Mission branch `c7d42759`; Events at `main` `8f2c59a2`. Core's code was read,
not run, except where a trial is named.

| Claim | Finding |
|---|---|
| Q1: all 8 approval stamps remain ancestors | **Confirmed** for the branch. It will not hold on `main` by an ordinary landing: both active rulesets there require linear history, so a squash or rebase makes new commits. |
| Q1: any rewrite discards the review | **Overstated.** The check reads the work package's *lane branch* ([`approved_bound.py`](https://github.com/open-kitty/spec-kitty/blob/25722c99838909dda730986ab1f4d897108442b1/src/specify_cli/consolidation/approved_bound.py)). Rewriting that branch loses the approval (`APPROVAL_STAMP_NOT_ON_LANE`); new content on it is refused (`LANE_MOVED_AFTER_APPROVAL`). Signing or squashing a *copy* on a pull-request branch does not. |
| Q1: no event fact type for incorporation | **True for Core today, not for Events 13.** Core pins `spec-kitty-events>=12.0.0,<13`. The 13 contract has a per-work-package [`LandingFact`](https://github.com/open-kitty/spec-kitty-events/blob/8f2c59a275d8c9f15c92930e09aa3f90f1b0533a/contracts/mission-write/schemas/LandingFact.yaml), and no producer was found in Core. |
| Q1: later fixes are covered only by the pull request's own review | **Consistent.** The merge `eed32398` also resolved conflicts between two work packages, which neither approval covers. |
| Q2: the issue matrix refused WP14 twice and WP11 once | **Confirmed** from the Mission's own notes; a refusal leaves no event. |
| Q2, Q5: the matrix check has since moved (#8598) | **Contradicted.** The move is decided and planned, not made: the guard is still in [`tasks_transition_core.py`](https://github.com/open-kitty/spec-kitty/blob/25722c99838909dda730986ab1f4d897108442b1/src/specify_cli/cli/commands/agent/tasks_transition_core.py). The gates at `consolidate` default to `warn`, and none was found in `accept`. |
| Q2: staleness on any planning edit, about 10 re-records | **Corrected.** 60 records, 47 with an identical body. For 40, no compared file had changed, so the rule did not require them. |
| Q3: 612 golden insertions, 8 paths ×44, `base_commit` never compared | **Confirmed**; the 8 paths account for 352 of the 612. The goldens' origin is now known: a deliberate freeze for one refactoring, since completed. |
| Q4: only governance text permits retirement | **Contradicted.** Core's contributor guide says "Retire completion checks" and to ask whether a gate is still needed "rather than feeding it" ([`contributing.md`](https://github.com/open-kitty/spec-kitty/blob/2f8577882a87574a184c5b1bb8094648cd0ba8e3/docs/development/contributing.md)). It does not name the goldens' folder, and the golden docstring speaks only of preserving. The gap is reach, not permission. |
| Q4: the Operator's words | The recorded answer is "Establish the guarantee first; retire or narrow" ([decision](https://github.com/open-kitty/spec-kitty/blob/c7d42759dbadf56b05372d2f7b60ec360a80f18c/kitty-specs/authored-states-and-asset-guards-01MAPJKZ/decisions/DM-01MAYAXY5PNMD09EMT5TTF0YDT.md)). The quoted form is a commit subject. |
| 52 of 738 test files, ±13 points | The arithmetic holds for a simple random sample. The definition behind 738 was not found. |
| Not verified by S1b-α: consolidating lanes already on `main` | From the code: the approval check passes for them, but `consolidate` skips only lanes already in the *Mission branch*, and it needs acceptance of the whole Mission. |

**Not checked:** the "no test skipped, xfailed or loosened" convention (not
found in the repository), who did the regeneration, the pull requests' CI
results, and Core's own merge drivers.

**A side effect, since ruled on.** 8626 leaves out the Mission's planning
folder, which git reads as a deletion. Merging it back into the Mission
branch, in a plain git trial, gave 26 conflicts and kept 54 of 121 record
files; Core reports 24 conflicts and none kept in its own simulation. The
Operator ruled on it in Core's session the same day: "Ignore the Mission
directory for now; merge it in after all the PRs are in"
([decision](https://github.com/open-kitty/spec-kitty/blob/b4b6e1c16902e0a68b6372718cd8bb54944e6a8f/kitty-specs/authored-states-and-asset-guards-01MAPJKZ/decisions/DM-01MAYD5T09W47VMVKXVWCKRWS8.md)). Until then
nobody merges `main`, or a branch containing 8626, into the Mission branch or
its lanes, and the Mission is not consolidated. This is an interim
arrangement for one Mission.

*Interpretation.* It shows a wider point: while records live only on a
Mission branch, landing part of the work separates the content on the
Target from the record of how it was reviewed. That bears on
[SA-1](../plans/open-decisions.md#questions-from-core-s1b-α) and on
[where an undertaking's records are kept](../plans/open-decisions.md#where-an-undertakings-records-are-kept).

## The questions against what is decided

| | Already decided | Conflict or gap | Now |
|---|---|---|---|
| Q1 | Assessment, acceptance and incorporation are distinct, and "None is inferred solely from another" ([placement](../architecture/domain/placement-and-lifetimes.md)). Landing is recorded, not adjudicated ([24 December](./architect-answers-2026-12-24-events-13.md)). | Core's accepted [ADR 2026-10-04-5](https://github.com/open-kitty/spec-kitty/blob/25722c99838909dda730986ab1f4d897108442b1/docs/adr/4.x/2026-10-04-5-approval-stamp-bounds-the-approved-claim.md) binds approval to a commit. That an acceptance names *content* is only a [Candidate](../architecture/domain/organisational-domain.md#the-basis-of-an-acceptance). | **Answered:** approval stands on a changed base unless a dependency moved. |
| Q2 | Capabilities are "invoked by the applicable authored definition", not implicitly applied ([22 December](./architect-ruling-2026-12-22-lifecycle-outcomes-and-executable-capabilities.md)). Mandatory checks stay in force until changed ([purpose before proxy](./architect-direction-2026-12-08-purpose-before-proxy.md)). | A check that Core applies to every lane move departs from the first. | Decided in substance. Partial landing: **answered**, this case only. |
| Q3 | Guarantees are kept apart from observed behaviour ([guarantees](../architecture/domain/guarantees.md)); verification should survive changes that preserve behaviour (purpose before proxy). | None. | Decided. |
| Q4 | Purpose before proxy, and Core's own standing orders. Withdrawing a *supported guarantee* needs an explicit authorised decision (guarantees). | None. | Decided. Core improves the reach of its guidance. |
| Q5 | As above. "Avoid imposing universal independent-review requirements" ([Hidden Treasure](./architect-disposition-2026-12-11-hidden-treasure.md)). | Independent review is methodology where the definition declares it, not everywhere. | S1b-α's split holds, with that correction. |

**Rulings S1b-α was pointed to.** Of the three Crossroads II rulings, A
(progression in the committed `mission-events.jsonl`) was superseded as to
placement on
[25 December](./architect-rulings-2026-12-25-events-persistence-and-continuity.md).
B was found only as a label in Core. C is now confirmed as an excerpt. Core
quotes it for Missions without work packages, so it does not settle partial
landing.

## The candidates

| | Guarantee to keep | Owner | Kind of matter | Disposition |
|---|---|---|---|---|
| 1. A typed "incorporated" fact | The record says what landed and where, and implies no acceptance | Events holds the contract; Core produces the fact | Decided architecture; Core reconstruction | **Produce the Events 13 `LandingFact`** at the cut-over; add no Core status or store. Events should confirm that a "consolidation" may be a pull-request landing. The contract has no field for the pull request. |
| 2. Approval that covers content | Unreviewed content is refused | Principle: the Architect. Mechanism: Core | Both | **Principle answered.** An identical tree is not a safe test: in a git trial, the approved tree on a newer parent undid a fix. A change needs an amendment of Core's ADR and a way to judge dependence. No approval has been lost so far. |
| 3. Mission-create goldens | The recorded definition is the supplied one; refusals leave nothing behind | Core's test infrastructure | Core reconstruction | **Proceed, with one gap to close.** In a trial, a stray file left by any of four refusals (owned-root mismatch, detached HEAD, target without a commit, `--commit-to-target` with lanes) passed the 796 create tests selected; the goldens caught it. One "refusal leaves the repository unchanged" test closes it. |
| 4. Command inventory | Core does not regain governance ([ADR-0007](../adr/0007-core-executes-work-and-consumes-established-governance.md)) | Core's test infrastructure | Core reconstruction | **Proceed.** Correct the test's docstring: a removed capability returning under a new command name now also escapes it. |
| 5. Matrix and staleness scope | Every cited issue has a verdict before landing | The authored definition says when; Core provides the check | Decided direction; Core reconstruction | **Proceed**, order agreed: Core accepted the correction. Whichever pull request removes the lane-move guard adds a blocking verdict check at accept or consolidate (recorded in the Mission's [status log](https://github.com/open-kitty/spec-kitty/blob/b4b6e1c16902e0a68b6372718cd8bb54944e6a8f/kitty-specs/authored-states-and-asset-guards-01MAPJKZ/status.events.jsonl)). |
| 6. Name retirement in guidance | Honest reds; no retrying to green | Core's guidance; Open Packs only if generalised | Guidance | **Proceed.** Point the failure text to the existing contributor guidance. Add no new gate. |

**Is NFR-001 a standing contract?** S1b-α asked this of
`core-consumes-only-01MA3P9W`, whose NFR-001 wants a check that fails on
reintroduction "under any name". The reconciling session's reading: it was
that Mission's acceptance criterion. The standing guarantee is ADR-0007's,
and the inventory was one witness to it. By its own docstring, the test
never detected every renamed capability. This needs no ruling by the
Architect; the Operator decides when merging.

## The review performed

Three agent reviewers worked for the reconciling session. One checked the
claims at source and one mapped them to Wayfinder's decisions, in parallel.
The third then opposed both reports, S1b-α's framing and the Operator's
assumptions. The coordinating session rechecked selected points itself: the
landing contract, the matrix guard, the record loss, the golden counts and
the decision records. A page-reading agent read the rulesets and pull
request 8626 on GitHub. The planted-defect trials and the tree trial are the
opposed reviewer's and were not repeated.

The opposed review changed the result. It found the linear-history rule and
the four uncovered refusals, and showed that an identical tree is unsafe. It
advised against asking the Architect what an approval attaches to in Git
terms, so the principle was asked instead. It also warned that "establish
the guarantee first" can become a licence to retire, and suggested planting
a defect for each retired family of checks rather than relying on a mapping.

## Addendum, 28 December 2026: how 8626 lands

*Added after the record above, which is left as it was.* Relayed by the
Custodian Lab dispatcher from Cloud Kitty's Root Dispatcher, and checked at
source: the Operator has ruled how Core pull request 8626 lands. This
settles the Operator's earlier "Decide at landing" for 8626
([answers of 28 December](./architect-answers-2026-12-28-landing-and-approval.md)).

**At source.** S1b-α recorded the ruling as Decision Moment
[`01MAYH71GDHQJ4HCEY6YJ5GJ8P`](https://github.com/open-kitty/spec-kitty/blob/6f28a32dbce5a2a2a0c04bc42f3aca2ef679ac48/kitty-specs/authored-states-and-asset-guards-01MAPJKZ/decisions/DM-01MAYH71GDHQJ4HCEY6YJ5GJ8P.md),
`kitty-specs/authored-states-and-asset-guards-01MAPJKZ/decisions/DM-01MAYH71GDHQJ4HCEY6YJ5GJ8P.md`
on the Mission branch `kitty/mission-authored-states-and-asset-guards-01MAPJKZ`
at `6f28a32d` (evidence). It is resolved, and its record reads:

```text
Question: May the Core Lander rewrite #8626's history at landing, so the approval-stamp commits are not ancestors on main?
Options: "Keep the merges as reviewed" / "Clean history at landing; #8626 review supersedes the SHA-keyed record"
Final answer: Clean history at landing; #8626 review supersedes the SHA-keyed record
Rationale: Operator ruling 28 Dec (relayed by the Root Dispatcher, confirmed first-hand): the Core Lander cleans #8626's history fully at landing (rebase/squash, tree verified unchanged). The approval-stamp commits of WP01-04, WP11 and WP16-18 will not be ancestors on main; #8626's own review supersedes that SHA-keyed record. S1b-alpha does not push to #8626 after handover; #8627, #8628 and #8630 are rebased onto main after it lands. Evidence for the Custodian Lab's Q1: approval keyed to commit identity does not survive a history rewrite, and the Operator chose review of the integrated result over preserving it.
```

The record is S1b-α's, opened by its agent; its rationale says the ruling
was confirmed first-hand there. This session did not see the Operator's own
words.

**Confirmed first-hand.** The Operator confirmed that the ruling is his,
first-hand in the question dialog of the Custodian Lab lander
(`session_01E5wJU8tSDcj5XFeug4UgvZ`) on 28 December 2026, while the lander
landed Wayfinder pull request 188. Asked "Is that ruling yours, and should I
land #188?", he answered: "Mine; record, merge".

**What it changes here.**

- *Q1.* The finding that the 8 approval stamps "will not hold on `main` by
  an ordinary landing" is now the plan, chosen deliberately. The record of
  each work package's approval, keyed to its commit, will not be in `main`'s
  history; the review of 8626 as a whole takes its place.
- *Candidate 2.* "No approval has been lost so far" stops holding once 8626
  lands. The loss is chosen, with the integrated result reviewed instead, so
  it is not a case for building approval keyed to content. Candidate 2 still
  waits: the principle is answered, and no mechanism is commissioned.

*Interpretation.* One observation, from one ruling: for this integrated
landing, the review evidence that counts attaches to the reviewed integrated
result, not to the identity of the lane-approval commits. It is not a general
rule. Ruling C asks to "Retain work-package approval bounds where
applicable"; whether that applies to a landing like this one is not ruled.
Both bear on
[SA-2](../plans/open-decisions.md#questions-from-core-s1b-α).
