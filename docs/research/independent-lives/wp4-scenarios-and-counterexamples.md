---
title: "WP4: Cross-domain scenarios and counterexamples"
description: Eleven scenarios, software and not, run against the five-lifetimes hypothesis to find where it explains, where it adds nothing and where it fails.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Context
kind: Reference
tags: [research, independent-lives, research-evidence]
sidebar:
  order: 5
related:
  - research/independent-lives
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** Report WP4 of
> Operation Independent Lives. Read the
> [evidence limitations](./README.md#evidence-limitations) first.

> [!NOTE]
> **Corrections after independent review.** The report below is kept as
> written. Each statement in it that the [independent review](./adversarial-review.md)
> or the [evidence register, section 7](./evidence-register.md#7-differences-between-reports-noticed-while-compiling)
> found wrong, incomplete or overstated is listed here, and marked where it
> stands. Core was re-read at `831a3271` for each. The full record is in
> [corrections](./corrections.md#wp4).
>
> - **Scenario 2** says retirement happened "once, wrongly, at acceptance", by "formerly also `accept`",
>   and that "The conflation observed was in one cleanup path, now changed". The change was for a cancelled
>   lane that a live lane depends on. By reading at the baseline, accept's pull-request-mode cleanup still
>   removes approved lanes, which a later consolidation needs: only the held lanes are set aside
>   (`acceptance/__init__.py:2296-2306`). That is issue #8009, which this report did not read. The sequence
>   was not run by anyone. Review, (g) and check 4.
> - **Sources table** names the Wayfinder branch `research/independent-lives`. That was an earlier name of
>   the working branch, which later became `cartography/domain-architecture`. Review, nit 6; register row
>   "Wayfinder branch read".

# WP4: Cross-domain scenarios and counterexamples

## Scope

This report acts as the adversary of an adviser's hypothesis, stated in section 4 of [the commission][commission]. The hypothesis says five things have independent lifetimes: the undertaking, the environment, the contribution, the evidence and the dependencies. It adds that "Completion, acceptance, incorporation, fulfilment and retirement may be independent decisions", and section 5 offers four candidate relationship distinctions: production, dependency, disposition and retention. The report runs the eleven scenarios of WP4 against that model, in the commission's order. It was written without reading the WP2 report. Scenarios 1 and 2 describe the intended workflow of Spec Kitty Core, read at `spec-kitty@831a3271` (2026-12-05). Every other scenario is **constructed** by this researcher from general knowledge, with no source behind it; those are labelled [HYPOTHESIS] and are illustrations, not observed cases. Scenarios 3 to 9 and 11 are told outside software; 10 is told twice.

### Reading rules used here

- **[INTERPRETATION]** The commission does not define the five decisions. This report reads them so: *completion* is the producer saying the work is finished; *acceptance* is an authority's favourable ruling on a contribution; *incorporation* is taking a contribution into a shared result; *fulfilment* is the judgement that the undertaking met its objective; *retirement* is deliberately giving up a resource. Where a scenario shows the reading is ambiguous, that is recorded as a finding.
- **[INTERPRETATION]** "May be independent" cannot be refuted by a case in which two lifetimes are coupled. So a verdict of FAILS here means something narrower and checkable: the scenario holds a legitimate thing, decision or relationship that has no place among the five things, the five decisions or the four relationships.
- Verdicts: **EXPLAINS** (the distinctions do work), **UNNECESSARY** (they add nothing), **FAILS** (something cannot be expressed). A scenario may earn more than one; each is stated.
- In each table, a thing's row gives when it begins and ends; a decision's row gives its place in the order and who makes it.

## Findings

### 1. Scenario 1: parallel software contributions with dependencies and isolated environments

**[OBSERVATION]** At `831a3271`, Core plans a Mission into work packages (WPs) and groups them into lanes. "Each code lane gets exactly one git worktree and one lane branch", "Sequential work packages in the same lane reuse that same worktree", and independent lanes run in parallel ([execution-lanes.md:19-21][el19]). A dependency edge does not merge lanes; it becomes a lane-level dependency, and "the WP that depends on them is the synchronization point" ([execution-lanes.md:129][el129]). Starting a dependent WP resolves a workspace "with WP01's changes already present" ([handle-dependencies.md:53][hd53]). A WP moves through `planned`, `claimed`, `in_progress`, `for_review`, `approved`, `done`, with `blocked` and `canceled` beside them ([status/models.py:60-68][sm60]). Consolidation "always follows `lane branches -> mission branch -> target branch`" ([execution-lanes.md:29][el29]).

| Item | Present | Begins, or order | Ends, or decided by |
|---|---|---|---|
| Undertaking | Yes: the Mission | At commitment | After landing and review |
| Environment | Yes: one worktree per lane | At first claim in the lane | At cleanup, or kept |
| Contribution | Yes: a WP's commits on the lane branch | At the first commit | Never, if landed by merge; see finding 14 |
| Evidence | Yes: review verdicts, approval stamps | At review | Kept in the Mission record |
| Dependencies | Yes: WP to WP, lifted to lane to lane | At task finalisation | When the dependent has landed |
| Completion | Yes | 1st, per WP (`for_review`) | The implementer |
| Acceptance | Yes | 2nd, per WP (`approved`) | The reviewer |
| Incorporation | Yes, twice | 3rd: lane to Mission branch, then to target | `consolidate`, run by the operator |
| Fulfilment | Yes | After landing | Mission review |
| Retirement | Yes | Last | `consolidate` cleanup, under a guard |

**[INTERPRETATION]** Verdict: **EXPLAINS**. This is the case the model was drawn from, and it fits. One environment serves several contributions in turn, so environment and contribution visibly have different lifetimes. Two strains are recorded and not smoothed over:

- **[INTERPRETATION]** The lane branch is three of the five things at once. It is the stored state of the environment, the carrier of the contribution and the thing a dependent lane depends on. The model separates the three by meaning; Git stores them as one ref. From observation [el19].
- **[OBSERVATION]** A lane can be depended on after every WP in it is cancelled. `consolidate` "reads that lane to subtract its commits from the dependent lane and refuses when its branch is gone" ([lane_cleanup.py:367-373][lc367]). **[INTERPRETATION]** The dependency here is on a contribution with a *negative* disposition, kept so that it can be taken out. "Dependency" still names it, so this is not a failure, but a dependency is plainly not only "I need your accepted output".

### 2. Scenario 2: acceptance followed by consolidation

**[OBSERVATION]** At `831a3271`, the guide says acceptance runs "after the implement-review loop approves every WP and before consolidation. This is a readiness nudge for humans and LLMs; consolidation still performs its own gates and remains the mission-close operation" ([accept-and-merge.md:30-32][ag30]). After a verified landing, `consolidate` removes lane worktrees and deletes lane branches by default; flags and a recorded Mission retention policy can keep either ([merge-mission.md:166-186][mm166]).

**[OBSERVATION]** Three further facts at the same baseline bear on the model.

- Pull-request-mode `accept` runs its own lane cleanup, to "remove every code lane the pushed PR head absorbs, before the PR merges" ([acceptance/\_\_init\_\_.py:2260-2280][ac2260]). The changelog records that this cleanup used to delete a fully cancelled lane that a live lane depended on, after which `consolidate` "refused with a restore remedy that could no longer work"; it now keeps that lane ([7931.fixed.md][cl7931]). Read, not run. Issue #8009 is not mentioned anywhere in the Core checkout and was not read.
- The guide gives a legitimate reversed order: for a Mission whose invariants assert the consolidated state, run `consolidate` into local `main` "**before** `spec-kitty accept`"; "This inverts the usual accept-then-consolidate order" ([accept-and-merge.md:188-203][ag188]).
- An invariant that cannot be judged yet is recorded as `deferred_to_consolidation` and the verdict as `pass_pending_consolidation`: "acceptance is **not blocked**, but the mission cannot reach `done` while the deferral is outstanding". A later verification fails "**that verification op**, not the already-completed consolidation" ([accept-and-merge.md:229-250][ag229]).
- The accepted terminus-safety ADR notes that "merge is what bakes `approved`→`done`" ([ADR 2026-09-19-1:85][adr85]). **[DECISION]** That ADR is `Accepted` in Core; it is evidence here, not Wayfinder architecture.

| Item | Present | Begins, or order | Ends, or decided by |
|---|---|---|---|
| Undertaking | Yes | At commitment | After post-consolidation review |
| Environment | Yes: lane and coordination worktrees | At claim | At cleanup; or kept, then reclaimed later |
| Contribution | Yes, at two grains: a WP's change; the Mission's whole change | At commit | See finding 14 |
| Evidence | Yes: approvals, acceptance matrix, live re-run of invariants | Some of it only *after* consolidation | Kept |
| Dependencies | Yes, including on a cancelled lane | At finalisation | After the verified landing |
| Completion | Yes | 1st, per WP | Implementer |
| Acceptance | Yes, twice | WP approval, then Mission `accept`; or after incorporation | Reviewer; then operator |
| Incorporation | Yes, twice | Usually after acceptance; legitimately before | Operator, through `consolidate` |
| Fulfilment | Yes | After incorporation | Mission review |
| Retirement | Yes | After the verified landing; once, wrongly, at acceptance | `consolidate`; formerly also `accept`. *Corrected: see the note at the top of this page.* |

**[INTERPRETATION]** Verdict: **EXPLAINS**, and **FAILS in part**.

- EXPLAINS: the #7931 defect is exactly an acceptance that also retired a resource a later incorporation needed. Acceptance, incorporation and retirement are three decisions here, and the legitimate reversed order shows acceptance and incorporation have no fixed sequence. From [cl7931] and [ag188].
- FAILS, grain: there are two acceptances (of a WP, of the Mission) and two incorporations (lane to Mission branch, Mission branch to target). The model's single words do not say *of what*, and `done` for a WP is not a decision anyone takes; it is a by-product of incorporation [adr85].
- FAILS, provisional decisions: `pass_pending_consolidation` is an acceptance whose standing depends on evidence that cannot exist until after incorporation. The model has decisions that are independent or not; it has no way to say "decided, subject to".
- **[INTERPRETATION]** Counter to the hypothesis that the implementation *conflates* these lifetimes: at this baseline Core already separates retirement from acceptance and from incorporation in several places (keep flags, a retention policy, a guard that keeps what it cannot prove safe, a later `archive reclaim` [cl4041]). The conflation observed was in one cleanup path, now changed. *Corrected: see the note at the top of this page.*

### 3. Scenario 3: integration before meaningful verification or acceptance

**[HYPOTHESIS]** (constructed) A contractor pours a concrete floor slab into a building under construction. The slab can only be load-tested once it has cured in place, as part of the structure. The client's engineer accepts or refuses it weeks after it became part of the building. **[OBSERVATION]** Core has the same order in a mild form: see the reversed order in finding 2 [ag188].

| Item | Present | Begins, or order | Ends, or decided by |
|---|---|---|---|
| Undertaking | Yes: the building contract | At contract | At handover |
| Environment | Yes: formwork, site | Before the pour | Formwork struck before acceptance |
| Contribution | Yes: the slab | At the pour | As a separable thing, at the pour |
| Evidence | Yes: cube tests, load test | After incorporation | Kept for the building's life |
| Dependencies | Yes: upper floors rest on it | At design | With the building |
| Completion | Yes | 1st | Contractor |
| Incorporation | Yes | 2nd, the same act as production | Contractor |
| Retirement | Yes: formwork | 3rd | Contractor |
| Acceptance | Yes | 4th | Client's engineer |
| Fulfilment | Yes | Last | Client |

**[INTERPRETATION]** Verdict: **EXPLAINS the order; FAILS on what incorporation does.**

- The model allows any order, so incorporation before acceptance is no difficulty.
- FAILS: once incorporated, the slab is no longer a separable contribution. Evidence is gathered about the structure, not about the slab alone. Refusal no longer means "do not incorporate"; it means demolition or reinforcement. So incorporation changes which dispositions remain available. The model lists the two as independent decisions and has no relationship for "is now part of". None of production, dependency, disposition or retention says that one thing has become a constituent of another.
- In Git a merge can be reverted and the contribution keeps its identity, which hides this; see finding 14.

### 4. Scenario 4: procurement with several valid proposals, one selected

**[HYPOTHESIS]** (constructed) A hospital invites tenders for an imaging scanner. Four suppliers submit proposals. Three meet every requirement. A panel scores them against published criteria and awards the contract to one. The other two valid proposals are not defective and are not refused on their merits. The hospital must keep all bids and the scoring for audit; the suppliers keep ownership of their own proposals. The hospital could also have cancelled the tender and awarded nothing.

| Item | Present | Begins, or order | Ends, or decided by |
|---|---|---|---|
| Undertaking | Yes: the procurement | At approval to tender | At award, or at cancellation |
| Environment | Barely: each bidder's own office, invisible to the buyer | n/a | n/a |
| Contribution | Yes: four proposals, made by outsiders at their own cost | At submission | Held by the buyer for audit; owned by the bidder throughout |
| Evidence | Yes: compliance checks and comparative scoring | At evaluation | At the end of the audit period |
| Dependencies | Yes: on the winner's later delivery; on bid validity dates | At award | At delivery |
| Completion | Yes | 1st, per bidder | Each bidder |
| Acceptance | Unclear | "Compliant" is one ruling; "awarded" is another | Panel |
| Incorporation | Not of a proposal; the contract is a new thing | After award | Both parties |
| Fulfilment | Yes | Long after: the scanner works | Hospital |
| Retirement | Not decided: bids lapse on their validity date | n/a | Nobody |

**[INTERPRETATION]** Verdict: **FAILS.** What it cannot express:

- **Selection.** The central decision is a choice *among* contributions. It is not completion, acceptance, incorporation, fulfilment or retirement. Reading it as "acceptance" makes the two valid losers "not accepted", which is false: they were found valid and not chosen.
- **A disposition that is neither acceptance nor refusal.** "Valid, not selected" has to be recorded, and reasoned, for each loser.
- **Evidence about a set.** The scoring supports a decision about the proposals relative to one another. The model's evidence concerns "the contribution", singular.
- **Contributions the undertaking does not own.** Each proposal was produced outside the undertaking, by a party not assigned any work, and stays that party's property. "Production" as a relationship between an undertaking and its contribution does not hold.
- **Retention opposed to use.** Losing bids must be kept and must not be used. The model's retention does not distinguish keeping for availability from keeping for accountability.
- **An undertaking that ends well with nothing incorporated** (a cancelled tender).

### 5. Scenario 5: contradictory research findings that must remain visible in a synthesis

**[HYPOTHESIS]** (constructed) A public-health agency commissions two teams to review whether a screening programme reduces mortality. One finds a benefit; the other finds none. Both reviews are competent. The agency's synthesis must present both, explain the disagreement and state what remains unknown. A policy decision is then taken on the synthesis.

| Item | Present | Begins, or order | Ends, or decided by |
|---|---|---|---|
| Undertaking | Yes: the evidence review | At commissioning | At publication of the synthesis |
| Environment | Yes but irrelevant: each team's own data and tools | n/a | n/a |
| Contribution | Yes: two reviews, then the synthesis, which contains both | At each report | Not at all: superseded later, never retired |
| Evidence | Yes, and it is the same objects: each review is evidence for the policy decision | With the reviews | With the reviews |
| Dependencies | Yes: synthesis on both reviews; policy on the synthesis | At synthesis | Open-ended |
| Completion | Yes | 1st, per team | Each team |
| Acceptance | Split | "Methodologically sound" is ruled for both; "true" is ruled for neither | Agency's editor |
| Incorporation | Yes | Both, although they contradict | Synthesis author |
| Fulfilment | Yes | The question is answered "unresolved", and that fulfils the commission | Agency |
| Retirement | No | n/a | n/a |

**[INTERPRETATION]** Verdict: **FAILS.** What it cannot express:

- **Contribution and evidence are not two things here; they are two roles of one thing.** A review is the contribution of its team and the evidence for someone else's decision. A model with separate lifetimes for each has to say they are identical in this case.
- **Incorporation without reconciliation.** Both contradictory contributions are incorporated and both must stay distinguishable inside the result. In scenario 1 two contributions that conflict are a fault to be resolved before landing. Here resolving the conflict would be the fault.
- **Acceptance of what claim?** Accepting a review as sound is not accepting its conclusion. The model's one acceptance per contribution cannot hold two rulings on different questions.
- **A relationship between contributions.** "Contradicts" is neither production, dependency, disposition nor retention.
- **Composition**, as in finding 3: the synthesis is a contribution made of contributions.

### 6. Scenario 6: collaborative editing without execution isolation

**[HYPOTHESIS]** (constructed) Five trustees draft a charity's safeguarding policy together in one shared online document, some of it during a meeting. They type into the same paragraphs, rewrite one another's sentences and settle wording aloud. At the end of the meeting the chair says the text is agreed.

| Item | Present | Begins, or order | Ends, or decided by |
|---|---|---|---|
| Undertaking | Yes: agree the policy | At the board's resolution | At adoption |
| Environment | Not as a separate thing: the place of work is the document itself | With the document | Never; it is the result |
| Contribution | Not individuated: no trustee's part can be bounded | n/a | n/a |
| Evidence | Thin: the minute that the text was agreed; perhaps a revision history | At the meeting | Kept with the minutes |
| Dependencies | None declared: every edit sees every other at once | n/a | n/a |
| Completion | Once, for the whole | Simultaneous with acceptance | The chair |
| Acceptance | Once, for the whole | As above | The trustees together |
| Incorporation | Not a decision: each keystroke is already in the shared result | Continuous | Nobody |
| Fulfilment | Yes | At adoption | The board |
| Retirement | None | n/a | n/a |

**[INTERPRETATION]** Verdict: **UNNECESSARY for three of the five things, and FAILS on one.**

- UNNECESSARY: environment, dependencies and incorporation add nothing. There is no isolation to end, nothing to integrate and no order to respect.
- FAILS: the model presumes contributions that can be told apart, each with a producer and a disposition. Here the only thing that can be completed or accepted is the whole. Attribution exists (who took part) without any attributable contribution. A model that requires a contribution per participant would force the trustees to pretend to a division of labour they did not have.
- **[INTERPRETATION]** The scenario also shows environment and contribution as roles of one object, as in finding 5.

### 7. Scenario 7: investigation resulting in a decision without modified implementation artefacts

**[HYPOTHESIS]** (constructed) After a near-miss on a ward, a hospital commissions an investigation into whether its medication-checking procedure should change. The investigator interviews staff, reviews records and reports that the procedure was sound and was not followed because of staffing on the night. The medical director decides: no change to the procedure. Nothing that the procedure consists of is altered.

**[OBSERVATION]** Core, at `831a3271`, treats the software analogue as an exception to be attested: a WP approved with no change to its owned files is refused `IMPLEMENTATION_MISSING` "unless a no-implementation attestation is in force for it" ([merge-mission.md:219][mm219]).

| Item | Present | Begins, or order | Ends, or decided by |
|---|---|---|---|
| Undertaking | Yes: the investigation | At commissioning | At the director's decision |
| Environment | Not meaningfully: interviews and records access | n/a | Access lapses |
| Contribution | Disputable: the report; or the decision; or neither | At the report | Kept as a record |
| Evidence | Yes: interview notes, records, and the report itself | During the work | Kept under records rules |
| Dependencies | Yes: on witnesses and records being available | At the start | At the report |
| Completion | Yes | 1st | Investigator |
| Acceptance | Yes | 2nd: the report is received as adequate | Director |
| Incorporation | None: nothing is taken into anything | n/a | n/a |
| Fulfilment | Yes | 3rd, and the same act as the outcome | Director |
| Retirement | None decided | n/a | n/a |

**[INTERPRETATION]** Verdict: **FAILS in part; UNNECESSARY in part.**

- FAILS: the outcome of the undertaking is a *decision*, "no change". It is not a contribution to be incorporated, not evidence, and not one of the five decisions, which are all decisions *about* contributions and resources. The model has no place for the substantive decision an undertaking exists to reach.
- FAILS: the report is contribution and evidence at once (as in finding 5).
- UNNECESSARY: environment, incorporation and retirement do nothing here.
- **[INTERPRETATION]** The Core observation [mm219] suggests the existing implementation also assumes a contribution is a changed artefact, and admits the other case only by attestation. That is consistent with the model's blind spot, not a correction of it.

### 8. Scenario 8: completed undertakings whose environments remain useful

**[HYPOTHESIS]** (constructed) A university group builds a wind-tunnel rig for one measurement campaign. The campaign ends and its paper is published. The rig stays in the laboratory and a second group uses it for unrelated work for years. **[OBSERVATION]** Core's analogue at `831a3271`: `consolidate --keep-worktree --keep-branch`, a recorded retention policy, and a later, separate `archive reclaim` ([merge-mission.md:166-186][mm166], [4041-archive-reclaim.added.md][cl4041]).

| Item | Present | Begins, or order | Ends, or decided by |
|---|---|---|---|
| Undertaking | Yes: the campaign | At funding | At publication |
| Environment | Yes: the rig | Built during the campaign | Years after it, if ever |
| Contribution | Yes: the dataset and paper; arguably also the rig | At measurement | Not retired |
| Evidence | Yes: calibration records, peer review | During and after | Kept; calibration ages |
| Dependencies | Yes: the second group on the rig | *After* the first undertaking ended | With the second group's work |
| Completion | Yes | 1st | First group |
| Acceptance | Yes | 2nd: peer review | Journal |
| Incorporation | Yes | 3rd: publication | Journal |
| Fulfilment | Yes | 4th | Funder |
| Retirement | Not yet | Open | Unclear who: the first group has dissolved |

**[INTERPRETATION]** Verdict: **EXPLAINS.** The environment outlives the undertaking that created it, and retirement is separate from completion and fulfilment. Two things the model does not say:

- Who now answers for the rig. Its custody passed from an undertaking that no longer exists to a laboratory. A transfer of responsibility for a resource is not among the five decisions, and "retention" says that something is kept, not who keeps it.
- The rig is a contribution of the first undertaking and the environment of the second. This is the role point again.
- **[INTERPRETATION]** This scenario is counterevidence to the claim that Core conflates undertaking and environment lifetimes in general: the capabilities observed above already let an environment outlive a landed Mission.

### 9. Scenario 9: continuing undertakings whose original environments have been retired

**[HYPOTHESIS]** (constructed) A cohort study follows the health of several thousand people for forty years. The laboratory that ran the first assays has closed, its instruments are scrapped and its staff have retired. Samples moved to another institution's freezers. The study continues. **[OBSERVATION]** Core's analogue at `831a3271`: one helper creates every lane checkout, including "the lifecycle recreate" and `implement --recover` ([execution-lanes.md:62][el62]).

| Item | Present | Begins, or order | Ends, or decided by |
|---|---|---|---|
| Undertaking | Yes: the study | Year 0 | Still running |
| Environment | Yes, a succession of them | Each in its time | The first was closed by its own institution |
| Contribution | Yes: successive data waves and papers | Each wave | Not retired |
| Evidence | Yes: assay results, method records | Each wave | Kept, but early results cannot be re-run |
| Dependencies | Yes: later waves on earlier data and samples | From wave 2 | Open |
| Completion, acceptance, incorporation | Yes, per wave, repeatedly | Cyclic | Study team; journals |
| Fulfilment | Never as a single act | Assessed at each funding renewal | Funders |
| Retirement | Yes, of the first laboratory | Mid-undertaking | A party outside the undertaking |

**[INTERPRETATION]** Verdict: **EXPLAINS**, with one limit.

- The undertaking outlives its environment, and the decision to retire was taken by someone else. Independence of the two lifetimes is exactly what the scenario needs.
- Limit: early evidence was produced in an environment that no longer exists, so it cannot be reproduced and its applicability to today's questions has to be argued. The model gives evidence a lifetime; it does not say that evidence can depend on an environment. The commission's wording for dependencies ("upon those contributions and resources") leaves the dependent party unstated, so this is recorded as an ambiguity, not a failure.
- Whether the successor laboratory is "the same environment" matters to the study and has no answer in the model. In Git the question does not arise; see finding 14.
- Fulfilment here is periodic and never final, which strains "fulfilment" as one decision.

### 10. Scenario 10: deterministic integration and verification with no further discretionary judgement

**[HYPOTHESIS]** (constructed, non-software) A finance team's bank reconciliation: each statement line that matches a ledger entry on amount, date and reference under a rule approved by the controller is matched and posted with no person looking at it. (Constructed, software) A change whose branch is a fast-forward of the target and whose required checks pass is merged by an automatic rule.

| Item | Present | Begins, or order | Ends, or decided by |
|---|---|---|---|
| Undertaking | Yes: the month-end close | Month end | Sign-off |
| Environment | Trivial | n/a | n/a |
| Contribution | Yes: each matched line | On import | Posted |
| Evidence | Yes: the match record | At matching | Kept for audit |
| Dependencies | Yes: on the bank feed | Daily | Daily |
| Completion, acceptance, incorporation | One mechanical event | Simultaneous | Nobody at the time; the rule |
| Fulfilment | Yes | After all lines | Controller |
| Retirement | None | n/a | n/a |

**[INTERPRETATION]** Verdict: **UNNECESSARY at the instance; FAILS to place the decision.**

- UNNECESSARY: three of the five decisions are one event with one outcome. Separating them adds nothing a reader could act on.
- FAILS: nobody decides anything when a line is matched. The discretion was exercised earlier and once, when the controller authorised the rule, and it concerned a class of future contributions, not this one. "Independent decisions" about each contribution misdescribes a case in which there is a standing authorisation and then only events. **[DECISION]** The commission's own response DA-10 already says fulfilment "may involve mechanical evaluation, authorised judgement, or both" ([commission][commission], a direction, not an accepted decision record); the five-decision phrasing does not carry that distinction.

### 11. Scenario 11: resources becoming unavailable without an explicit retirement operation

**[HYPOTHESIS]** (constructed) A theatre company is three weeks from opening. The firm building its set becomes insolvent and its workshop is locked by administrators, with the half-built set inside. Nobody in the production decided anything. For some days it is not known whether the set can be recovered. Software analogues: a disk fails; a collaborator deletes a remote branch; unreachable commits are garbage-collected.

**[OBSERVATION]** Core, at `831a3271`, meets absence at the point of use and refuses: in a dry run, "a missing branch of any other lane still refuses" ([7881 changelog][cl7881]); cleanup keeps what it cannot prove safe, for example where the process probe is unavailable ([lane_cleanup.py:15-21][lc15]).

| Item | Present | Begins, or order | Ends, or decided by |
|---|---|---|---|
| Undertaking | Yes: the production | At programming | At the last performance |
| Environment | Yes: the workshop | Before | Locked, not retired |
| Contribution | Yes: the half-built set | In progress | Unknown: it exists and cannot be reached |
| Evidence | Yes: drawings, progress photographs | During the build | Kept by the company |
| Dependencies | Yes: rehearsals and opening on the set | At scheduling | Still live |
| Completion, acceptance, incorporation | Not reached | n/a | n/a |
| Fulfilment | At risk | n/a | n/a |
| Retirement | **No decision was taken by anyone with authority in the undertaking** | n/a | n/a |

**[INTERPRETATION]** Verdict: **EXPLAINS the consequence; FAILS on the cause.**

- EXPLAINS: the dependency relationship says who is hurt, and that is the useful part.
- FAILS: the model's only vocabulary for a resource ceasing to be available is retirement, a decision. Here there is an occurrence and no decision. There is also no moment: the resource may be unavailable, may return, and its state is unknown for a time. And the end may be found late; a garbage-collected commit is gone before anyone looks. A lifetime with a decided end cannot describe an end that was not decided, not dated and not certain.
- **[DECISION]** The commission's response DA-20 already names "unavailable resources" among the failure and uncertainty semantics to prioritise ([commission][commission]; a direction). The five-decision list does not yet reflect it.

### 12. Cross-scenario table

**[INTERPRETATION]** Summarises findings 1 to 11. "Role" means the thing exists only as a role of another listed thing. "n/a" means absent or doing no work.

| # | Scenario | Undertaking | Environment | Contribution | Evidence | Dependencies | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | Parallel software lanes | Yes | Yes | Yes | Yes | Yes | EXPLAINS |
| 2 | Accept, then consolidate | Yes | Yes | Yes, two grains | Yes, some after the fact | Yes | EXPLAINS; FAILS in part (grain, provisional acceptance) |
| 3 | Integration before verification | Yes | Yes | Ends as a separable thing at incorporation | About the whole | Yes | EXPLAINS order; FAILS (composition) |
| 4 | Procurement, one selected | Yes | n/a | Yes, owned by outsiders | About the set | Yes | FAILS (selection) |
| 5 | Contradictory findings | Yes | n/a | Yes, nested | Role of the contributions | Yes | FAILS (role; contradiction kept) |
| 6 | Shared editing, no isolation | Yes | Role of the result | Not individuated | Thin | n/a | UNNECESSARY; FAILS (individuation) |
| 7 | Investigation, decision only | Yes | n/a | Disputable | Yes | Yes | FAILS in part; UNNECESSARY in part |
| 8 | Environment outlives undertaking | Yes | Yes | Yes | Yes | Yes, arising later | EXPLAINS |
| 9 | Undertaking outlives environment | Yes | Yes, a succession | Yes | Yes, tied to a dead environment | Yes | EXPLAINS |
| 10 | Deterministic integration | Yes | n/a | Yes | Yes | Yes | UNNECESSARY; FAILS (decision by rule) |
| 11 | Unavailability nobody decided | Yes | Yes | Yes, unreachable | Yes | Yes | EXPLAINS effect; FAILS (cause) |

**[INTERPRETATION]** The undertaking is the only one of the five present and doing work in all eleven. The environment does work in five (1, 2, 8, 9, 11) and partly in 3. From the table.

### 13. Which decisions came apart, and which never did

**[INTERPRETATION]** From the scenario tables. Every one of the ten pairs among the five decisions separated in at least one scenario:

| Pair | Came apart in |
|---|---|
| Completion / acceptance | 1, 2, 4, 5 |
| Completion / incorporation | 1, 2, 5 |
| Completion / fulfilment | 2, 8, 9 |
| Completion / retirement | 1, 8 |
| Acceptance / incorporation | 2 (both orders), 3, 4 |
| Acceptance / fulfilment | 2, 4, 5 |
| Acceptance / retirement | 2 (the #7931 case), 3 |
| Incorporation / fulfilment | 3, 4, 8 |
| Incorporation / retirement | 2, 3, 8 |
| Fulfilment / retirement | 8, 9 |

- **[INTERPRETATION]** No pair never came apart. On this evidence the list is not over-split. This supports the hypothesis's weak claim.
- **[INTERPRETATION]** The same decisions legitimately collapsed into one act in scenarios 6, 7 and 10. Independence is possible, not general.
- **[INTERPRETATION]** The list is incomplete. Decisions and occurrences that the scenarios needed and that are not among the five: selection among contributions (4); non-selection and withdrawal (4); cancellation of a contribution or an undertaking (1, 4); provisional or deferred acceptance (2); authorising a rule in advance (10); transfer of custody (8); the substantive decision that is the undertaking's outcome (7); and loss of availability as an event (11).
- **[INTERPRETATION]** Each of the five words was ambiguous as to its object in at least one scenario: acceptance of a WP or of a Mission (2), of soundness or of truth (5), of compliance or of award (4); completion of a contribution or of the undertaking (8); fulfilment once or periodically (9).

### 14. Git-specific guarantees mistaken for domain rules

**[INTERPRETATION]** Each row is a guarantee that scenarios 1 and 2 lean on, with the non-software scenario in which it does not hold. Core references are observations at `831a3271`.

| Guarantee in scenarios 1 and 2 | Why it holds | Where it does not |
|---|---|---|
| An incorporated contribution remains retrievable after its branch is deleted | Merge commits keep ancestry reachable | 4: losing bids are kept only by an audit duty. Not even all of Core: the default landing is `squash` ([merge-mission.md:65][mm65]), so the lane's commits are not ancestors of the target; cleanup prints a `git branch <b> <sha>` recreate hint and may keep a lane-tip ref ([lane_cleanup.py:117-119][lc117]) |
| An environment can be recreated at will from a ref | A worktree is derived from the object store [el62] | 8, 9, 11: a rig, a closed laboratory, a locked workshop |
| Incorporation can be undone | Revert; rollback is "a compare-and-swap `update-ref`" ([git-worktrees.md:266][gw266]) | 3: cured concrete. 5: a published synthesis |
| A contribution has a fixed, checkable identity | Content-addressed commits; cleanup compares an expected tip ([lane_cleanup.py:96-107][lc96]) | 4: a bid may be clarified. 6: text has no bounded parts |
| "Is it incorporated?" has a mechanical answer | Ancestry or tip containment: "the pushed PR head absorbs" the lane [ac2260] | 5: whether a finding is fairly represented is a judgement |
| A dependency is satisfied by copying | The dependent's workspace has the upstream change "already present" [hd53]; copying costs nothing and the upstream is not used up | 11: a set, a crane, a specialist. Use is rival and the thing itself must stay available |
| A cancelled contribution can be subtracted from what was built on it | `consolidate` reads the cancelled lane "to subtract its commits" [lc367] | 3, 5: what was built on a slab or a finding cannot have it taken out |
| Isolation is cheap and complete | One worktree per lane [el19] | 6: none. 4: isolation is a legal duty between bidders, not a facility |
| Conflict between contributions is detectable and must be resolved | Textual overlap; ownership rules group overlapping WPs into a lane ([execution-lanes.md:125][el125]) | 5: contradiction is not textual and must be kept |
| Absence is a definite, testable fact | A ref resolves or it does not | 11: unavailability can be uncertain and undated |

**[RECOMMENDATION]** When the dossier's findings are reviewed, check each proposed guarantee in the other reports against this table before it is worded as a rule of the domain.

### 15. Strongest counterexamples

**[INTERPRETATION]** In descending order of force against the model as stated.

1. **Selection (4).** Several valid contributions, one chosen, the rest neither accepted nor refused, kept but not usable, and not the undertaking's property. A decision not among the five and a disposition not on the accept/refuse axis.
2. **One thing in two roles (5, 6, 7, 8).** A review is contribution and evidence. A shared document is environment and result. A rig is one undertaking's contribution and another's environment. If the five are *things* with their own lifetimes, these cases need one lifetime counted twice. If they are *roles*, the hypothesis "independent lifetimes of five things" has to be restated, and that restatement is not this report's to make.
3. **Unavailability nobody decided (11).** The model speaks of decisions. The commission's own incidents and DA-20 concern resources that stopped being available; an account built on "retirement" covers only the deliberate half.
4. **Contradiction that must be kept (5).** Incorporation in scenario 1 means reconciliation. Here it means the opposite.
5. **Irreversible incorporation (3).** Incorporation ends the contribution as a separable thing and narrows what acceptance can still decide. The two are not independent in consequence, even when independent in time.
6. **No decision at the instance (10)** and **a decision as the only outcome (7).** Between them: the five decisions are neither necessary nor sufficient to describe what an undertaking decides.

## Counterevidence and limits

- **[INTERPRETATION]** Nine of eleven scenarios are constructed, not observed. A constructed scenario can be shaped, without intent, to make a point. Each should be checked against a real case by someone who works in that field before weight is put on it.
- **[INTERPRETATION]** The commission calls the four relationships "analytical starting points, not prescribed entities, aggregates or lifecycle states" and says the decisions "may" be independent. Most failures recorded here are failures of *completeness of two short lists*, not refutations of independence. Finding 13 supports independence: every pair separated somewhere.
- **[INTERPRETATION]** The role objection (counterexample 2) may dissolve if the hypothesis was always meant as roles. The commission's wording, "independently meaningful things", does not settle that.
- **[INTERPRETATION]** For scenarios 1 and 2 the hypothesis explains the #7931 case well, and nothing found here offers a better explanation of that case.
- **[OBSERVATION]** Core behaviour was read in guides, one ADR, changelog fragments and two source modules at `831a3271`. Nothing was run. The claim that the pr-mode cleanup now keeps a cancelled dependency lane rests on the docstring and code at [ac2260] and the changelog; it was not verified by execution.
- **[OBSERVATION]** Issue #8009, "Operation Legacy" and the "relevant Legacy workflow" named in WP4 item 2 were not found in the Core checkout by search. Scenario 2 therefore describes Core's documented accept-and-consolidate workflow, which may not be the workflow the commission meant. Issue pages were not fetched.
- **[INTERPRETATION]** The reading of the five decisions under "Reading rules" is this researcher's. A different reading, for example completion as the undertaking's own lifecycle end, would move some cells in finding 13 but not, as far as can be seen, empty any row.
- **[OBSERVATION]** Wayfinder lists "Contribution" as an exploratory, unratified term ([collaborative-execution.md][ce]). This report used the commission's sense and did not test the glossary's.

## Open questions

1. Are the five meant as kinds of thing or as roles a thing can play? Scenarios 5 to 8 give different answers under each reading.
2. Is choosing among valid contributions a disposition of each contribution, or a decision about a set? What is the standing of a valid contribution that was not chosen?
3. Is "has become part of" a relationship the model needs alongside the four? Scenarios 3 and 5 need it in opposite ways: one loses the part's identity, the other must preserve it.
4. Does the model need to speak of occurrences as well as decisions, so that loss of availability, expiry and lapse can be described without inventing a decider?
5. Where does a decision made once by rule sit, relative to the contributions it later governs?
6. Can evidence depend on an environment, and if so what becomes of the evidence when the environment goes (scenario 9)?
7. Is the outcome of an undertaking always a contribution, or may it be a decision (scenario 7) or an honest "unresolved" (scenario 5)?
8. Which workflow did the commission mean by "the relevant Legacy workflow" in scenario 2?

## Sources read

| Source | Revision | Read for |
|---|---|---|
| Wayfinder `docs/context/architect-response-2026-12-07-cartography-and-independent-lives.md` | working tree, branch `research/independent-lives`. *Corrected: see the note at the top of this page.* | The hypothesis, WP4, DA-10 and DA-20 |
| Wayfinder `docs/research/independent-lives/researcher-common-brief.md` | working tree | Constraints and format |
| Wayfinder `docs/architecture/domain/collaborative-execution.md` (searched, not read in full) | working tree | Status of the term "contribution" |
| Core `docs/guides/how-to/missions/accept-and-merge.md` | `831a3271` | Accept, reversed order, deferred invariants |
| Core `docs/guides/how-to/missions/merge-mission.md` (parts) | `831a3271` | Landing strategy, cleanup, retention, `IMPLEMENTATION_MISSING` |
| Core `docs/guides/how-to/missions/handle-dependencies.md` | `831a3271` | Dependency workflow |
| Core `docs/guides/how-to/collaboration/parallel-development.md` | `831a3271` | Parallel workflow |
| Core `docs/architecture/execution-lanes.md` (lines 1-140) | `831a3271` | Lanes, worktrees, cleanup |
| Core `docs/architecture/git-worktrees.md` (searched) | `831a3271` | Rollback wording |
| Core `docs/adr/3.x/2026-09-19-1-terminus-safety-invariant.md` (lines 1-90) | `831a3271` | Accept, merge and close as one defect class; `approved` to `done` |
| Core `src/specify_cli/consolidation/lane_cleanup.py` (lines 1-150, 367-412, searched) | `831a3271` | Lane cleanup, cancelled dependency lane |
| Core `src/specify_cli/acceptance/__init__.py` (lines 2255-2330) | `831a3271` | Pull-request-mode lane cleanup |
| Core `src/specify_cli/consolidation/retention.py` (lines 1-80) | `831a3271` | Retention constraint |
| Core `src/specify_cli/status/models.py` (searched) | `831a3271` | WP states |
| Core `docs/changelog/unreleased/` fragments 7931, 7881, 7941, 7956, 4041 | `831a3271` | Remediation status of the cancelled-lane cases |
| Scenarios 3 to 11 | none | Constructed by the researcher; no source |

[commission]: https://github.com/open-kitty/wayfinder/blob/main/docs/context/architect-response-2026-12-07-cartography-and-independent-lives.md
[ce]: https://github.com/open-kitty/wayfinder/blob/main/docs/architecture/domain/collaborative-execution.md
[el19]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/architecture/execution-lanes.md#L19
[el29]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/architecture/execution-lanes.md#L29
[el62]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/architecture/execution-lanes.md#L62
[el125]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/architecture/execution-lanes.md#L125
[el129]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/architecture/execution-lanes.md#L129
[hd53]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/guides/how-to/missions/handle-dependencies.md#L53
[sm60]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/status/models.py#L60
[ag30]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/guides/how-to/missions/accept-and-merge.md#L30
[ag188]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/guides/how-to/missions/accept-and-merge.md#L188
[ag229]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/guides/how-to/missions/accept-and-merge.md#L229
[mm65]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/guides/how-to/missions/merge-mission.md#L65
[mm166]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/guides/how-to/missions/merge-mission.md#L166
[mm219]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/guides/how-to/missions/merge-mission.md#L219
[gw266]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/architecture/git-worktrees.md#L266
[lc15]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/lane_cleanup.py#L15
[lc96]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/lane_cleanup.py#L96
[lc117]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/lane_cleanup.py#L117
[lc367]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/lane_cleanup.py#L367
[ac2260]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/acceptance/__init__.py#L2260
[adr85]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/adr/3.x/2026-09-19-1-terminus-safety-invariant.md#L85
[cl7931]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/changelog/unreleased/7931.fixed.md
[cl7881]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/changelog/unreleased/7881-forecast-skips-canceled-lane.fixed.md
[cl4041]: https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/changelog/unreleased/4041-archive-reclaim.added.md
