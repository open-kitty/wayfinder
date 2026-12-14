---
okf_version: "0.2"
title: "Operation Parallax: proposed dispositions of Wayfinder's open issues"
description: "A reviewable disposition for each of the eleven issues open in Wayfinder on 14 December 2026, with evidence. Proposals only; no issue was closed, edited, relabelled or created."
doc_status: draft
updated: 2026-12-14T00:00:00Z
type: Context
kind: Reference
tags: [research, issues, triage, governance, parallax]
related:
  - research/operation-parallax-2026-12
  - research/operation-parallax-2026-12/inventory
  - research/operation-parallax-2026-12/synthesis
  - plans/open-decisions
  - operations/repository-governance
---

# Operation Parallax: proposed dispositions of Wayfinder's open issues

*Research evidence and advice. Proposals for the Architect and the
dispatching session.*

> [!NOTE]
> **Nothing was changed.** No issue was closed, edited, relabelled,
> linked or created. Each row is a proposal with its evidence. The
> starting state of each issue, with the Architect's disposition of
> 7 December, is in the [inventory](inventory.md#open-issues); it is
> not repeated here.

## In short

- **Eleven issues inspected, all that were open.** No milestone,
  parent, sub-issue or issue type exists in this repository, so there
  were no relationships to read. Access to this tracker was complete;
  the Core and Charter trackers were not readable from this session.
- **One issue is architectural (40). Ten are about this repository's
  own governance, editorial practice and tooling,** and none of them
  bears on the Charter integration or on any step of the roadmap.
- **No issue needs a decision before the next increment.**
- **Proposed:** two closures on the Architect's word (15 in part, 16;
  both since withdrawn, [15](#adjusted-after-the-source-export) and
  [16](#after-the-closeout)),
  one consolidation by link (11 under 12), labels for one (40), and
  nothing for the rest.
- **No new issue is proposed.** The questions raised by commissions A
  and B belong on the worklist, on the roadmap or in the integration
  epic, and the [synthesis](synthesis.md#4-decision-agenda) places them
  there.

## The dispositions

The classes are the commission's: *decision now*; *active work with a
clear objective*; *later refinement*; *duplicate or superseded*;
*apparently resolved*; *misallocated*; *unclear*.

| # | Issue | Class | Proposed disposition | Evidence |
|---|---|---|---|---|
| 40 | Confirm the restated Charter exchanges and the guidance contracts | **Later refinement**, in two parts of different weight. Not a prerequisite of offering reads | **Keep open. Add `type:decision`, `area:charter`, `needs:decision`** (it has no labels). Re-read after pull request 53 lands, since that revises both pages the issue names. Then narrow it: see [below](#issue-40-in-more-detail) | The roadmap needs the semantic contracts (D-A) for no step and normative force (D-C) only for consultation. Commission B recommends keeping R1 to R8 as local labels and dropping their mapping onto the ten responsibilities (finding 11), and writing a semantic contract only for what an increment moves (finding 18) |
| 10 | Add docs-build as a required status check | **Active work with a clear objective.** Decided on 29 November; one administrative action outstanding | **Keep open.** It closes with one ruleset edit by an administrator and one dated line on the governance page. No further analysis is useful | The ruleset for `main` requires only `docs-validate` (API, 14 December). `docs-build` ran and passed on this pull request's head and is not required. The Architect's comment of 7 December holds the exact change and says "Apply only on the Architect's approval" |
| 11 | Decide whether required approving reviews on main should be 0 | **Later refinement.** One question with 12 | **Keep open, and link it under 12 as a sub-issue**, as the Architect's disposition already says to consider them together. No closure | Pull requests 47, 49 and 50 were each merged by their author with no review recorded (API), so the bypass the issue describes is still routine. The Architect: "Repeated administrative bypasses should prompt examination of the intended authorisation model; they do not by themselves justify removing approval requirements" |
| 12 | Verify the merge-authority section and name maintainers | **Later refinement.** The canonical issue of the pair | **Keep open as the parent of 11.** Optionally retitle to "Decide the merge-authorisation arrangement, and make the ruleset reflect it", which is what the two together ask | The section still says the page is a draft the Architect has not verified. Practice today is that the Architect's lander merges by rebase. Nothing in the integration depends on it |
| 13 | Decide on consolidating the elaboration page, question catalogue and evidence pointer page | **Later refinement**, decidable now | **Keep open.** The condition the Architect set, "pending semantic reconciliation", has been met by the reconciliation of 11 December, so it can be decided when convenient. *Recommendation:* decline both moves and close | After 11 December the plans hub classes the question catalogue as "design-session or historical material", the handbook already links to it as the catalogue, and the pointer page is retitled "Historical implementation evidence". Moving the pointer page into research would unpublish it, because research is excluded from the site. The moves would change links and no reader's path |
| 14 | D-12: decide the page status of historical records kept as written | **Duplicate of a worklist entry**, by its own account | **Keep open as the Architect asked, and correct its link.** Its anchor `#d-12-approval-granularity-delegation-and-page-status` no longer resolves; the entry is now [approval in Wayfinder beyond ADR-0001](../../plans/open-decisions.md#approval-in-wayfinder-beyond-adr-0001), third point. Alternatively close it as tracked there | The issue says it "tracks only that part of D-12". The worklist is "the one worklist". Pull request 43 has since required a verified stamp on every active page, which narrows the question to which act could set one on a record that holds no architectural knowledge. Research records are not published, so the misleading "may change" banner now shows only on source records |
| 15 | Reconcile glossary entries (Mission, Mission type, Fulfilment, Objective) with the distinctions | **Apparently resolved in its first two criteria; the third is not evidenced** | **Close on the Architect's word after pull request 53 lands,** with the remaining point carried explicitly: whether the wording for Pack, Activation and Successor is the Architect's. If that confirmation is not wanted now, retitle to that one point | Criterion 1: Mission has one Candidate description with its earlier sense noted; Mission Type is marked Decided; fulfilment has one definition; Goal and Objective are distinguished, following the response of 7 December. Criterion 2: the distinctions page was revised to the same wording ("How this changed"), and the domain-language page left the reference on 11 December. Criterion 3: no record of a confirmation was found. Pull request 53 changes 67 lines of the glossary, so the check is repeated after it |
| 16 | Decide whether the Architect's expletives stay in published diagram labels and quotes | **Apparently resolved**; its premise has changed | **Close on the Architect's word,** citing the disposition of 7 December as the decision. One residue to confirm in the closing note | The diagram labels the issue names are no longer published: both pages left the reference on 11 December and are kept as written under research, which is not on the site. That is the distinction the Architect's disposition draws, "authored explanatory material from preserved source records". Residue: one quotation of the Architect remains in a published authored page (`architecture/assurance.md`, a block quotation), and one in a source record (`context/inception-brief.md`) |
| 17 | Navigation check: a local run can pass against a stale dist/ | **Later refinement**; tooling | **Leave as it is.** | By the issue's own account continuous integration is not affected. This session built before checking and met no problem |
| 18 | Navigation check: per-page checks have no self-test cases | **Later refinement**; tooling | **Leave as it is,** or close as not planned if the Architect prefers fewer open items. *No recommendation between them* | The issue itself says "Add a case only where it guards real behaviour". No misfire of the check is recorded since it was opened |
| 24 | Consider consolidating the evolutionary assessment handbook page | **Later refinement** | **Leave as it is.** Take it up when the handbook is next revised | The page is 345 lines beside two of 103 and 126. Commission B's finding 20, on the cost of the reference, supports consolidation in general and says nothing of this page |

No issue was found to be *misallocated* to Wayfinder from an
operational concern, and none was *unclear* for want of grounding.

## Issue 40 in more detail

The issue holds two matters, and the day's evidence separates them.

**1. The five restated exchanges (X-37 to X-40, X-42).** They were
restated inside the deterministic boundary. The boundary itself was
ratified on 14 December, and commissions A and B and pull request 53
each found the Charter service already inside it. So the restatement's
premise is now Decided, and what remains is a confirmation of five
wordings. *Proposed:* confirm them when the consultation increment is
scoped, because that is the first increment that moves one of these
exchanges; confirming the wording of exchanges no increment is about to
move is the work commission B's finding 18 recommends dropping.

**2. R1 to R8, K-1 to K-7, the mapping to the ten responsibilities, and
the rename of R5.** *Proposed:*

- Drop the mapping as a question. Five of the eight fall outside the
  ten because they are acts of people, "which is an answer and not a
  gap" (B, finding 11).
- Let the rename of R5 follow from the one-verb rule, if the Architect
  takes it (B, finding 10; [agenda](synthesis.md#4-decision-agenda)).
  Pull request 53 already writes of "whoever may establish (R5)".
- Leave "are these the intended semantic contracts" open as D-A, where
  the worklist holds it.

Taken together the issue would shrink to one confirmation at a known
moment, and could be retitled "Confirm the restated Charter exchanges
when consultation is scoped". The original text and the
[discussion input](../operation-open-book/wayfinder-issue-40-input.md)
keep the rest.

**Reassessed on 14 December at about 15:45 UTC.** A later dispatch
recommends an establishment-and-consultation journey as the first
increment. If the Architect takes it in place of offering reads, "when
consultation is scoped" is the first increment and this confirmation
comes forward with it
([synthesis, section 10](synthesis.md#10-reassessment-after-the-dispatch-charters-conceptual-centre)).
No other disposition on this page is affected.

## Adjusted after the source export

Added on 14 December at about 16:30 UTC, after a source export from the
side of the Architect's assistant was relayed
([synthesis, section 11](synthesis.md#11-after-the-architectural-source-export)).
The table above is kept as first written.

- **Issue 15: the proposed closure is withdrawn.** The export records a
  clarification of 14 December in which a Pack is any collection of
  intellectual material made available for use, project-local ones
  included, and establishment is what gives an arrangement standing. The
  glossary's Pack and activation entries predate it, so the issue's
  third criterion now asks for revised wording, not a confirmation.
  *Proposed instead:* keep open; retitle to the remaining point, "Bring
  the glossary's Pack, activation and establishment entries to the
  wording of 14 December"; take it with the canonical revision in pull
  request 53 or what follows it. Its first two criteria remain
  apparently met.
- **Issue 40: unchanged, with support.** The delegate's own order of
  discussion places "collaboration contracts and mapping separately"
  last of six, in a sequence it calls a discussion agenda and not a list
  of prerequisites.
- **The others are not touched by the export,** as far as it was read.
  Nothing in the parts read mentions issues 10 to 14, 16 to 18 or 24.

## After the closeout

Added on 14 December at about 17:30 UTC and brought up to date at about
18:30 UTC. The closeout dispatch of that evening asks that five
administrative corrections be made
([synthesis, section 13](synthesis.md#13-closeout)). This session made
none of them: its commission forbids changing the tracker, and it did
not act against that on a relayed message. **The dispatching session
made them**, and this session then read the tracker to confirm each.

| Issue | State on 14 December, about 18:30 UTC, as read through the API |
|---|---|
| 15 | Open, retitled to "Bring the glossary's Pack, activation and establishment entries to the wording of 14 December", with a comment |
| 11 | Open, a sub-issue of 12 |
| 40 | Open, labelled `type:decision` and `area:charter` |
| 14 | Open, with a comment giving the working link; the Architect's own text is not edited |
| 16 | **Closed as completed**, on a disposition of the Architect recorded on the issue |

**Issue 16.** This session first proposed closing it, then found that
its own first criterion, "The decision is recorded, with where it was
given", was not met: the comment of 7 December, "Retain as an editorial
decision, distinguishing authored explanatory material from preserved
source records", keeps the question open, as "Retain" does on issues 13
and 14 that day, and the direction of 1 December covers source records
only. It said so, and the proposal was withdrawn. The decision has
since been given and recorded on the issue, as the Architect's
disposition "given in the dispatcher session, 14 December 2026": the
quotation in `architecture/assurance.md` is retained, "Neutral
terminology is appropriate for authored architectural explanations and
diagram labels, but attributed quotations may preserve their original
expressive character where it serves a meaningful purpose." With that
record the criterion is met, and the closure stands on it and not on
the earlier misreading.

## Questions that have no issue, and why none is proposed

| Question | Where it belongs |
|---|---|
| What the first increment comprises (A-1) | The integration epic in Charter's tracker, and the roadmap's step 3 |
| The unreadable pack on an offering read (B, RS-3) | Charter's tracker, with the contract changes before the commitment |
| Force, declared circumstances, unreadable governance | The worklist, under D-C and the referrals of pull request 53 |
| What a relation may do | The worklist, with pull request 53's referral 2 |
| Who holds the legality of a change of standing | The worklist already; Core issue 8177 |

Wayfinder's tracker holds requests for consideration; its worklist
holds what is undecided. Opening an issue for each row above would put
the same question in two places.

## Limits

- State was read through the API on 14 December 2026 at about 12:30Z
  and may have changed.
- The closures proposed for 15 and 16 rest on reading the pages at
  `c390458`. Pull requests 51 and 53 were open and change some of them.
- "Apparently resolved" means the acceptance criteria written in the
  issue were checked against the repository. It does not mean the
  Architect has accepted the result; a merged pull request is not
  acceptance.
- Whether a review was recorded on pull requests 47, 49 and 50 was read
  from the reviews endpoint, which returned none.
