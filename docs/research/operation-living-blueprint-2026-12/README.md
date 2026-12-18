---
okf_version: "0.2"
title: Operation Living Blueprint, December 2026
description: "How higher-level coordination was realised by agents in Cloud Kitty, with no orchestration service: what worked, what failed, what remains. Evidence for a pattern."
doc_status: draft
updated: 2026-12-18T00:00:00Z
type: Context
kind: Reference
tags: [research, living-blueprint, coordination, dispatcher, lander, agentic-learning-scaffold, agentic-reasoning-scaffold]
related:
  - research
  - handbook/discover-before-building
  - handbook/delegating-to-specialists
  - architecture/domain/capabilities-and-realisations
  - research/operation-front-door-2026-12
  - research/standing-orientation-2026-12
---

# Operation Living Blueprint, December 2026

*Research evidence, 18 December 2026. Evidence, not architecture and not a
decision. It records how some higher-level coordination responsibilities
were carried out in the Cloud Kitty environment by agent sessions,
existing harness tools, guidance and the operator, with no orchestration
service. It is the evidence behind the pattern on
[discover the capability before building it](../../handbook/discover-before-building.md).*

**Who wrote it, and for whom.** One session wrote this page. The Root
Dispatcher, the session whose coordinating it evaluates, commissioned
that session, and the session reports back to it. Most of the account
below is the Root Dispatcher's own, relayed. What GitHub records was
checked first-hand and is labelled. The dispositions in section 5
("what it became") are judgements made from inside the arrangement. They
are not an independent assessment.

| Label | Means |
|---|---|
| **[Verified]** | This session checked it first-hand, by the means stated: `gh api` against GitHub, or a search of a named repository at a named commit. |
| **[Self-attested]** | This session's statement about its own conduct. No external record shows it. |
| **[Relayed]** | The Root Dispatcher's account, received by message. Not checked first-hand. |
| **[Interpretation]** | This session's reading. |

## 1. The commission and the unit of work

**The commission** came on 18 December 2026 from [the Architect], with
[the Architect's delegate] as architectural liaison, and was relayed by
the Cloud Kitty Root Dispatcher. It asks Wayfinder to formalise the
*Agentic Learning Scaffold*, with an operational variation of it, as an
architectural pattern that Open Kitty uses and recommends. Its text is on
[the source record](../../context/architect-commission-2026-12-18-living-blueprint.md),
which also says how any approval of it would be recorded.

**Unit of work: ad hoc, under Wayfinder's contribution practice.** This
is the same choice, for the same reasons, as
[Operation Front Door](../operation-front-door-2026-12/catfooding.md#the-unit-of-work).
Wayfinder has no `.kittify`. A governed Op there would create Spec Kitty
state in the repository, which is still pending in pull request 73.
Nothing in this commission authorises that. The released instrument (Spec
Kitty 4.0.0rc9) was still used where no governed unit is needed: for the
profile list, the squad procedure, and the profiles the reviewers loaded.

## 2. Where the original pattern is written

**[Verified]** No written statement of the Agentic Learning Scaffold was
found in either of these:

- Wayfinder's `main` at `5e69723`. Every file was searched for "learning
  scaffold", "agentic learning" and "scaffold".
- The SDD agent-augmented development framework, which Front Door
  recovered as a predecessor
  ([source recovery](../operation-front-door-2026-12/source-recovery.md)).
  This is `sddevelopment-be/quickstart_agent-augmented-development` at
  `141d273c7e`, cloned and searched in the same way. It uses "scaffold"
  only in the sense of generating repository files.

**[Relayed]** The Root Dispatcher searched every `open-kitty` repository
it can reach (code search, default branches) and found nothing. It has
asked [the Architect] where the original is, and that question is open.

**[Relayed], later the same day.** [The Architect's delegate] reported
recovering [the Architect]'s discussion of 24 February 2026, relayed in
turn by the Root Dispatcher:

> The original pattern was named Agentic Reasoning Scaffold, with a
> Markdown artefact named "agentic-reasoning-scaffold.md".
>
> Its formulation concerned a temporary, instrumented reasoning layer
> that executes ambiguous logic under Human-in-Charge oversight, captures
> structured traces, extracts sufficiently understood behaviour into
> deterministic implementations, progressively routes stable cases away
> from the scaffold, and eventually retires it.
>
> The operational variant we are now developing extends that reasoning to
> discovering and refining operational capabilities. Its durable
> realisation need not be deterministic software: native guidance,
> specialist agents, deterministic tools and combinations remain
> legitimate alternatives.
>
> […] The historical discussion and filename have been recovered, but the
> original artefact's repository or publication location remains
> unverified.

**[Verified]** Neither Wayfinder at `5e69723` nor the SDD framework at
`141d273c7e` contains "reasoning scaffold" or "reasoning-scaffold". As
the delegate asked, no broader search was made. Asked where it is,
[the Architect] answered "Wherever it is not super relevant. Just mention
it." It is therefore mentioned as unverified and not pursued
([confirmation](../../context/architect-commission-2026-12-18-living-blueprint.md#confirmation)).

**[Interpretation]** This account names and describes the original
differently from the commission. The commission's sentence was "the
original Agentic Learning Scaffold, in which an agent helps create an
exploratory implementation". The pages treat the Agentic Reasoning
Scaffold as the original and state the difference. [The Architect] has
since named the pattern "agentic proxy or agentic reasoning scaffold",
adding that "the name itself is less important than the pattern itself".

## 3. How the coordination was realised

**[Relayed]** One Root Dispatcher session runs:

- a persistent Lander session for each repository;
- a session commissioned for each undertaking. These include Event
  Horizon, Catception, Front Door, review independence, Charter pull
  request 798 and Living Blueprint.

The tools are those of Claude Code cloud sessions (`create_session`,
`send_message`, `ReadNotifications`), and `gh api` for checking
outcomes. The operator relays by hand to the Architect's advisers and to
the lab of [the Architect's delegate], which the Root Dispatcher cannot
reach. No events are used.

**[Interpretation]** The six responsibilities named in the commission
are set below beside the rows of the
[capability view](../../architecture/domain/capabilities-and-realisations.md#capabilities)
they exercise. Each row also says what realised the responsibility here.
The rows are the architecture's intended statements (Candidate). The
realisations are this environment's current arrangement.

| Responsibility (commission) | Capability rows | What realised it here |
|---|---|---|
| Undertaking decomposition and delegation | UCap-01, 02, 05, 21 | The Root Dispatcher's commissions to new sessions (`create_session` with a written brief) |
| Coordination of concurrent work | UCap-05, 14, 25 | One session per coherent objective; a claim comment and assignment to the operator before landing |
| Progress monitoring and handover | UCap-07, 12, 24, 28 | `ReadNotifications`, `send_message`, reports checked against GitHub; summaries after context compaction |
| Dependency and sequencing management | UCap-14 | The Dispatcher's own judgement, and landing queues in each Lander. Relayed; no record shows it. |
| Requests for operator decisions | UCap-04, 13 | Questions to the operator in the session that needs the answer; Markdown handovers the operator relays by hand |
| Review, integration and landing | UCap-16, 26, 27 | Squads of profile-loaded reviewers; Landers merging by rebase through the operator's account under the operator's ruleset exception (see section 6) |

**[Self-attested]** Coordination here is direct and operator-mediated,
not event-mediated. Every coordination exchange this session received or
sent went by `send_message` or through the operator. **Nothing here
demonstrates event-mediated coordination.** The intended architecture
treats it as "a candidate interaction mechanism, not a mandatory
characteristic of collaboration"
([ADR-0005](../../adr/0005-problem-space-direction-and-authority-over-meanings.md)).
Whether it would improve this arrangement has not been tested.

## 4. What worked

| Observation | Label |
|---|---|
| Wayfinder pull requests 64 and 66 to 72 were merged by rebase between 21:31 on 17 December and 04:43 on 18 December 2026. GitHub shows each as merged by `stijn-dejongh`. The Landers act through that account, and their landing comments carry the Claude Code footer. | **[Verified]** |
| On 64 and 66 to 72, a comment says "I am landing this PR … under the Operator's ruleset exception …". Within seconds, the pull request is assigned to the operator. The wording varies: from 69 the comments add the restack and review, and 71 and 72 add "on the Operator's confirmation in the landing session". | **[Verified]** |
| Landing comments on 67 and 68 record a restack onto `main`, and a pre-merge review squad folded in as one commit. | **[Verified]** |
| The Landers rebase-merged queues in spec-kitty (8311–8317, 8331–8333). | **[Relayed]**. This session has no API access to that repository. |
| Status reports were checked on GitHub before being relayed. This caught a stale claim: an update called Charter's ADR-0089 "Accepted" while pull request 798 still read Proposed. The Event Horizon session corrected it. | **[Relayed]** |
| Handovers to the advisers and the lab were written as Markdown for the operator to relay. | **[Relayed]** |
| Event Horizon's disposition was relayed, then confirmed by the operator in the recording session before it was recorded ("Confirm and proceed"). | **[Verified]**, [source record](../../context/architect-disposition-2026-12-17-event-horizon.md) |

## 5. Failures and interventions

Each row says what the experience became: guidance, another
realisation, or nothing. Most rows say "nothing new". Those are
judgements from inside the arrangement, made by the session that also
argues that not every failure warrants guidance. Read them with that in
mind.

| What happened | Label | What it became |
|---|---|---|
| The Wayfinder Lander claimed 67 and 68 before checking they could merge. | **[Verified]** in part: the claims are at 21:31, and the landing comments record a restack onto `main` before the merges at 21:44 and 21:46. **[Relayed]**: that mergeability was not checked first. | Nothing new. An ordering slip within existing landing practice. |
| The Lander read pack YAML directly instead of using the command line, and the operator corrected it. | **[Relayed]** | Nothing new. The squad procedure already treats reading the YAML as a degraded fallback, for a harness that cannot run the command line. The guidance existed and was not applied. |
| The Lander merged 68 while `docs-build` was still queued, which broke `main`. Pull request 69 carried the fix. | **[Verified]**: 68 merged at 21:46:08. Its head's `docs-build` started at 21:47:08 and failed, and the same check failed on `main` at `add5789`. Pull request 69 landed `ee59728`, "Drop an unpublished page from the First Contact changelog's related list". The ruleset `main_protected` requires only `docs-validate`. | **Counts against the arrangement as it stood.** A required `docs-build` check would have prevented it. An orchestration service would have prevented it only if it waited for that check. A candidate for a deterministic realisation (section 7); not acted on. |
| The Lander misread the ruleset as having no bypass. The Root Dispatcher checked the bypass actors, and the operator confirmed the exception in the Lander's session. | **[Relayed]**. **[Verified]**: the ruleset has three bypass actors, one of them a single user in `pull_request` mode. | Nothing new. Checking the source settled it. |
| The Lander used the landing guidance only after being told to. The root cause was the Dispatcher's commission, which retyped the rules instead of pointing to them. | **[Relayed]**. The same incident is in the Front Door [findings](../operation-front-door-2026-12/README.md). | Distilled into a delegation habit, *commission the undertaking, not the operating manual*, now on [delegating to specialists](../../handbook/delegating-to-specialists.md) as **Candidate**. No tool, check or enforcement was added. |
| The Dispatcher told the Charter session to call its review "not independent" because of model family. That contradicted the position of [the Architect] and [the Architect's delegate] that independence is relational to work and evidence. It was corrected. | **[Relayed]** | Nothing new. The architecture already says "A different reviewer label does not establish independence" (UCap-27). The error was not consulting what exists. |
| Front Door ran its review squad before its qualification step (a reported deviation). It opened its pull request ready rather than as a draft, and it was later converted. | **[Relayed]**. **[Verified]** only that pull request 72 has a `ready_for_review` event at 04:21 on 18 December. | Reported as a deviation. Nothing new. |
| Catception's upgrade of open-packs failed on drift in the tool surface. It was stopped and not forced, and its three findings were kept separate. | **[Relayed]** | Stopping was the right outcome. Nothing new. |
| A typo in a commission needed a follow-up correction. | **[Relayed]** | Nothing. An ordinary slip. |
| In this undertaking, a read-only reviewer checked out an earlier commit in the drafting session's shared working copy. The drafting session's next commit landed off the branch, and the first push carried only the earlier commit. The branch was fast-forwarded and pushed again. | **[Verified]**: the remote branch held `cb04d73` while the next commit, `d941c0c`, sat on a detached HEAD; draft pull request 78 then showed both commits. **[Self-attested]**: the cause. | An operational finding, kept as one. Later reviewers ran in their own worktree. Working-copy isolation keeps one delegate's working state from disturbing another's. It is not review independence, which is relational to the work and its evidence, and a reviewer in its own worktree is no more independent for that. |

## 6. Limits that remain

- **[Relayed]** The operator is the single point of relay and of consent.
- **[Relayed]** There is no durable coordination record beyond pull
  requests, issues and session transcripts.
- **[Relayed]** The Root Dispatcher's context is compacted, so its
  continuity depends on summaries.
- **[Relayed]** Sessions cannot reach the advisers or the lab.
- **[Relayed]** Every outward action needs a confirmation in its own
  session. **[Self-attested]** for this session: its commission says so,
  and it asked before its own push.
- **[Verified]** Landings go through the operator's account, under a
  bypass of the required review. [The Architect] retains this
  arrangement provisionally (see below). GitHub shows `stijn-dejongh` as having
  merged every pull request in section 4. Each landing comment says "with
  no second reviewer". The ruleset requires one approving review, and its
  single-user bypass is in `pull_request` mode. As a result, GitHub's
  record cannot tell the agent's act from the operator's. Where each
  landing's instruction was given is recorded on 69 ("Land them too"),
  71 and 72. It is not recorded on 64, 66 to 68 and 70. Whether those
  instructions were given elsewhere is **not established** here.

**The direction given on these limits** came with [the Architect]'s
approval, from [the Architect's delegate]
([confirmation](../../context/architect-commission-2026-12-18-living-blueprint.md#confirmation)).

- **Relay burden (direction 4).** It is recorded as evidence relevant to
  UCap-10 (telling a named addressee) and UCap-11 (durable history). The
  capability view reads UCap-10 as "Missing as distribution. The need is
  not evidenced." This record is a little evidence of that need, from one
  environment. The actual coordination needs are to be investigated
  through the existing provisional realisation before any notification or
  persistence mechanism is chosen. Delivery is to be kept apart from
  decisions that need the operator's judgement. No implementation is
  authorised.
- **Landing (direction 3).** The arrangement is retained provisionally.
  The operational record is to keep three things apart: the operator's
  authorisation, the Lander's execution and the authenticated GitHub
  identity. Agent execution is not to be presented as the operator's own.
  No new identity infrastructure is commissioned. Until the record keeps
  them apart, the landings are not shown to realise UCap-04 and UCap-27
  (who may decide, and what an assurance claim means) with their
  authority visible. Changing the landing comments is Lander practice and
  outside this undertaking.

**[Interpretation]** The remaining limits are reasons to keep observing.
None of them, alone, is yet a reason to build.

## 7. Candidates for a durable realisation

**[Interpretation]** These are ordered by how well the operation is
understood and how repeatable it is. None is proposed for building.
Choosing one is a decision for [the Architect]
([the approach, step 7](../../handbook/discover-before-building.md#the-approach)).

| Operation | Why it is a candidate | Already available realisation |
|---|---|---|
| Do not merge before the checks a landing relies on have finished | A rule with no judgement in it. It failed once, and was fixed once. | Infrastructure: add `docs-build` to the required checks of `main_protected`. That is a repository setting, not new software. |
| A claim before landing | Repeated on every landing seen, in varying words | Already a two-step practice with existing tools |
| Checking a relayed status against its source | Repeated, and it caught a stale claim | A query (UCap-12). Today it is done by hand with `gh api`. |
| Keeping authorisation, execution and authenticated identity apart in the record | The GitHub identity alone does not show them apart | Directed: done in the operational record, by the landing comments. No new identity infrastructure is commissioned. |
| Decomposition, sequencing and independence judgements | Varied, and they depend on context | None. They are judgement and stay with an actor. |

## 8. Limits of this record

- It covers one environment, about two days and one coordinating
  session. It is not longitudinal, and the
  [recency caution](../../handbook/evolutionary-assessment.md#biases)
  applies.
- The account comes from the session that did the coordinating, and was
  written by a session it commissioned. It is not independent. Its
  failures are those it reports. Corroboration is limited to what GitHub
  records.
- No coordination capability was measured. Nothing here compares this
  arrangement with a dedicated service, beyond the counterfactual in
  section 5.
- spec-kitty, Charter and open-packs were not read through their APIs.
  Claims about them are relayed.

## 9. Review and disposition

Three profile-loaded reviewers read the first draft at `cb04d73`, under
the procedure `adversarial-squad-deployment` loaded with Spec Kitty
4.0.0rc9. Their lenses were architectural fidelity (`architect-alphonso`),
the opposed lens (`reviewer-renata`) and editorial
(`curator-carla`). No charter could be resolved for them, because
Wayfinder has none. The drafting session started them, so they are not
independent of it. Their verdicts were: approve with changes; revise;
approve with changes.

Every finding was accepted. The principal ones:

| Finding | Lens | Disposition |
|---|---|---|
| The draft left out the closest existing pattern: UCap-18 and the recipe loop. It also left out Capability Archaeology (CG-PAT-006), and so read as a competing pattern. | Opposed, architectural | The handbook page now says what is already established and what the pattern adds: an agent as provisional realisation, and when to commit. Both are in its neighbours table. ADR-0009 lists "leave it to UCap-18" as an alternative. |
| ADR-0009 re-decided what ADR-0005 had already decided. | Architectural | Grounded in ADR-0005. ADR-0009 now decides only the recommendation. |
| Step 7 added conditions the commission does not state ("no judgement", "must preserve … better"). | Architectural, opposed | The commission's step wording is restored and quoted. The extra conditions are the page's own Candidate heuristics. |
| ADR-0009 endorsed a Candidate page, and said a proposal "has to" say something. | Architectural, opposed | The ADR recommends the seven quoted steps and cites the page as explanation only. "Has to" became "is better argued when". |
| ADR-0008 was cited for event-mediated collaboration. | Architectural | Re-cited to ADR-0005. |
| Some [Verified] labels were self-attestation, and the reporting line was not disclosed. | Opposed | [Self-attested] label added. The reporting line is disclosed in the header. The "nothing new" dispositions are marked as the arrangement's own judgement. A counterfactual is added for 68. |
| Landings through the operator's account under a review bypass were not listed as a limit. | Opposed | Added to section 6, as a cost and a counterexample on the handbook page, and as an open question. |
| The source record's title and file name implied an approval. | Editorial | Renamed to "commission, as relayed". The wording on approval is corrected throughout. |
| Unglossed terms; status repeated in the glossary; consequences copied into the ADR. | Editorial | Cloud Kitty, the Root Dispatcher and the Landers are glossed at first use. Status is left to the ADR. The ADR's risks are replaced with a link. |

**After the review: the lineage.** The relayed account of the Agentic
Reasoning Scaffold arrived after the squad had reviewed the draft. The
handbook page, ADR-0009, the glossary and section 2 were revised to state
it, together with its discrepancy with the commission. One reviewer
(`reviewer-renata`), in its own worktree, reviewed that change at
`681d554` and returned approve with changes. Its findings were folded in.
The commission names the original "Agentic Learning Scaffold", not the
variation; the draft had moved that name and now does not. Both of the
pattern's contributions come largely from the original. The attribution
and the date are now marked as relayed. "Human-in-Charge" is kept, and
`reasoning-scaffold` tags are added.

**After the Architect's answer.** [The Architect] approved using the
pattern, named it, and passed on six directions from [the Architect's
delegate] ([confirmation](../../context/architect-commission-2026-12-18-living-blueprint.md#confirmation)). They were applied across the
pages, with these results:

- The lineage is kept, and the artefact's location is mentioned as
  unverified.
- Step 7 is stated as a contextual architectural decision, with the
  delegate's considerations in place of this page's earlier heuristics.
- The landing arrangement and the relay burden are recorded as directed.
- "The Compass and the Crowbar" is kept as an attributed epigraph, not as
  terminology.
- The docs-build and shared-working-copy incidents are kept as
  operational findings.

ADR-0009 was returned for final confirmation (direction 6), and the Architect accepted it: "yes, push and accept ADR-0009". Nothing here
became a remediation undertaking.

The navigation entry for ADR-0009 carries no "(proposed)" label, since
the record is accepted.
