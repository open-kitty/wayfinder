---
okf_version: "0.2"
title: Operation Living Blueprint, December 2026
description: "How higher-level coordination was realised by agents in Cloud Kitty, with no orchestration service: what worked, what failed, what remains. Evidence for a pattern."
doc_status: draft
updated: 2026-12-18T00:00:00Z
type: Context
kind: Reference
tags: [research, living-blueprint, coordination, dispatcher, lander, agentic-learning-scaffold]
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
have been carried out in the Cloud Kitty environment by agent sessions,
existing harness tools, guidance and the operator, with no orchestration
service. It is the evidence behind the pattern on
[discover before building](../../handbook/discover-before-building.md).
One session wrote it. Most of the account comes from the Root Dispatcher,
the session that did the coordinating, and is relayed. What could be
checked on GitHub was checked and is labelled.*

| Label | Means |
|---|---|
| **[Verified]** | This session checked it on GitHub with `gh api`, at the time given. |
| **[Relayed]** | The Root Dispatcher's account, received by message. Not checked first-hand. |
| **[Interpretation]** | This session's reading. |

## 1. The commission and the unit of work

**The commission** came on 18 December 2026 from [the Architect], with
[the Architect's delegate] as architectural liaison. The Cloud Kitty Root
Dispatcher relayed it. It asks Wayfinder to formalise the *Agentic
Learning Scaffold* as an architectural pattern that Open Kitty uses and
recommends, together with an operational variation of it. The commission's
text, and the instruction under which its approval is recorded, are on
[the source record](../../context/architect-approval-2026-12-18-living-blueprint.md).

**Unit of work: ad hoc, under Wayfinder's contribution practice.** This is
the same choice, for the same reasons, as
[Operation Front Door](../operation-front-door-2026-12/catfooding.md#the-unit-of-work).
Wayfinder has no `.kittify`. A governed Op there would create Spec Kitty
state in the repository, and that is pending in pull request 73. Nothing
in this commission authorises it. The released instrument (Spec Kitty
4.0.0rc9) was still used for the things that need no governed unit: the
profile list, the squad procedure, and the profiles and charter context
the reviewers loaded.

## 2. Where the original pattern is written

**[Verified]** No written statement of the Agentic Learning Scaffold was
found. The following were searched:

- Wayfinder's `main` at `5e69723`, every file, for "learning scaffold",
  "agentic learning" and "scaffold".
- The SDD agent-augmented development framework that Front Door recovered
  as a predecessor
  ([source recovery](../operation-front-door-2026-12/source-recovery.md)),
  `sddevelopment-be/quickstart_agent-augmented-development` at
  `141d273c7e`. It has "scaffold" only in the sense of generating
  repository files.

**[Relayed]** The Root Dispatcher searched every `open-kitty` repository
it can reach (code search, default branches) and found nothing either. It
has asked [the Architect] where the original is. That question is still
open.

So this record takes the pattern's original form only from the
commission's one sentence: "the original Agentic Learning Scaffold, in
which an agent helps create an exploratory implementation". It does not
reconstruct the original beyond that sentence.

## 3. How the coordination was realised

**[Relayed]** One Root Dispatcher session runs two kinds of session:

- a persistent Lander session for each repository;
- a session commissioned for each undertaking: Event Horizon, Catception,
  Front Door, review independence, Charter pull request 798 and Living
  Blueprint.

The tools are those of Claude Code cloud sessions (`create_session`,
`send_message`, `ReadNotifications`). `gh api` is used to check outcomes,
and the operator relays by hand to advisers and to the lab of [the
Architect's delegate]. The Root Dispatcher cannot reach those directly. No
events are used.

**[Interpretation]** The table below sets the six responsibilities named
in the commission beside the rows of the
[capability view](../../architecture/domain/capabilities-and-realisations.md#capabilities)
they exercise, and says what realised each one here. The capabilities are
established, as Candidate rows. The realisations are this environment's
current arrangement.

| Responsibility (commission) | Capability rows | What realised it here |
|---|---|---|
| Undertaking decomposition and delegation | UCap-01, 02, 05, 21 | The Root Dispatcher's commissions to new sessions (`create_session` with a written brief) |
| Coordination of concurrent work | UCap-05, 14, 25 | One session per coherent objective; a claim comment and the operator's assignment before landing |
| Progress monitoring and handover | UCap-12, 24, 28 | `ReadNotifications`, `send_message`, reports checked against GitHub; summaries after context compaction |
| Dependency and sequencing management | UCap-14 | The Dispatcher's own judgement; landing queues in each Lander |
| Requests for operator decisions | UCap-04, 13 | Questions to the operator in the session that needs the answer; Markdown handovers the operator relays by hand |
| Review, integration and landing | UCap-16, 26, 27 | Squads of profile-loaded reviewers; Landers merging by rebase under the operator's ruleset exception |

**[Verified]** The communication is direct and operator-mediated, not
event-mediated. Every coordination exchange this session received or
sent went by `send_message` or by the operator. **Nothing here
demonstrates event-mediated coordination.** The intended architecture
allows it
([operational coordination decides transitions; Events records them](../../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md),
Proposed). Whether it would improve this arrangement has not been tested.

## 4. What worked

| Observation | Label |
|---|---|
| Wayfinder pull requests 64 and 66 to 72 were merged by rebase between 21:31 on 17 December and 04:43 on 18 December 2026. GitHub shows each as merged by `stijn-dejongh`; the Landers act through that account, and their landing comments carry the Claude Code footer. | **[Verified]** |
| A claim before landing: on 67, 68 and 69 a comment "I am landing this PR, by rebase merge, under the Operator's ruleset exception …", followed within seconds by assignment to the operator. | **[Verified]** |
| Landing comments record a restack onto `main` and a pre-merge review squad folded in as one commit (67 and 68). | **[Verified]** |
| The Landers rebase-merged queues in spec-kitty (8311–8317, 8331–8333). | **[Relayed]**. This session has no API access to that repository. |
| Status reports were checked on GitHub before being relayed. This caught a stale claim: an update called Charter's ADR-0089 "Accepted" while pull request 798 still read Proposed. The Event Horizon session corrected it. | **[Relayed]** |
| Handovers to advisers and to the lab were written as Markdown for the operator to relay. | **[Relayed]** |
| Event Horizon's disposition was relayed and then confirmed by the operator in the recording session before it was recorded ("Confirm and proceed"). | **[Verified]**, [source record](../../context/architect-disposition-2026-12-17-event-horizon.md) |

## 5. Failures and interventions

Each row says what the experience became. It could become guidance,
another realisation, or nothing. **Not every failure warranted new
guidance**, and the last column says so where none was added.

| What happened | Label | What it became |
|---|---|---|
| The Wayfinder Lander claimed 67 and 68 before checking they could merge. | **[Verified]** in part: the claims are at 21:31, and the landing comments record a restack onto `main` before the merges at 21:44 and 21:46. **[Relayed]** that mergeability was not checked first. | Nothing new. An ordering slip within existing landing practice. |
| The Lander read pack YAML directly instead of using the command line. The operator corrected it. | **[Relayed]** | Nothing new. The squad procedure already names reading the YAML as a degraded fallback for a harness that cannot run the command line. Guidance existed and was not applied. |
| The Lander merged 68 while `docs-build` was still queued, which broke `main`. Pull request 69 carried the fix. | **[Verified]**: 68 merged at 21:46:08, and its head's `docs-build` started at 21:47:08 and failed. The same check failed on `main` at `add5789`. Pull request 69 landed `ee59728`, "Drop an unpublished page from the First Contact changelog's related list". The ruleset `main_protected` requires only `docs-validate`. | A candidate for a deterministic realisation (see section 7). Not acted on. |
| The Lander misread the ruleset as having no bypass. The Root Dispatcher checked the bypass actors, and the operator confirmed his exception in the Lander's session. | **[Relayed]**. **[Verified]** that the ruleset has three bypass actors, one of them a single user in `pull_request` mode. | Nothing new. Checking the source settled it. |
| The Lander used the landing guidance only after being told to. The root cause was the Dispatcher's commission, which retyped the rules instead of pointing to them. | **[Relayed]**. The same incident is recorded by Front Door ([findings](../operation-front-door-2026-12/README.md)). | Distilled into a delegation habit: *commission the undertaking, not the operating manual*. It is now on [delegating to specialists](../../handbook/delegating-to-specialists.md), as **Candidate**. No tool, check or enforcement was added. |
| The Dispatcher told the Charter session to call its review "not independent" because of model family. That contradicted the position of [the Architect] and [the Architect's delegate] that independence is relational to work and evidence. It was corrected. | **[Relayed]** | Nothing new. The architecture already says it: "A different reviewer label does not establish independence" (UCap-27). The error was not consulting what exists. |
| Front Door ran its review squad before its qualification step (a reported deviation). It opened its pull request ready rather than as a draft, and was later converted. | **[Relayed]**. **[Verified]** only that pull request 72 has a `ready_for_review` event at 04:21 on 18 December. | Reported as a deviation. Nothing new. |
| Catception's upgrade of open-packs failed on drift in the tool surface. It was stopped and not forced, and its three findings were kept separate. | **[Relayed]** | Stopping was the right outcome. Nothing new. |
| A typo in a commission needed a follow-up correction. | **[Relayed]** | Nothing. An ordinary slip. |

## 6. Limits that remain

**[Relayed]**, except where marked.

- The operator is the single point of relay and of consent.
- There is no durable coordination record beyond pull requests, issues
  and session transcripts.
- The Root Dispatcher's context is compacted, so its continuity depends
  on summaries.
- Sessions cannot reach the advisers or the lab.
- Every outward action needs a confirmation in its own session.
  **[Verified]** for this session: it was told so in its commission, and
  it asked before its own push.

**[Interpretation]** Each of these limits is a reason to keep observing.
None of them, alone, is yet a reason to build. The first two bear on
UCap-10 (telling a named addressee) and UCap-11 (durable history). The
capability view reads UCap-10 as "Missing as distribution. The need is not
evidenced." This record is a little evidence of that need, from one
environment.

## 7. Candidates for a durable realisation

**[Interpretation]** These are ordered by how well the operation is
understood and how repeatable it is. None is proposed for building.
Choosing one is a decision for [the Architect]
([pattern, step 7](../../handbook/discover-before-building.md#the-approach)).

| Operation | Why it is a candidate | Already available realisation |
|---|---|---|
| Do not merge before the checks a landing relies on have finished | A rule with no judgement in it. It failed once, and was fixed once. | Infrastructure: add `docs-build` to the required checks of `main_protected`. That is a repository setting, not new software. |
| A claim before landing | Repeated identically on every landing seen | It is already a two-step practice with existing tools |
| Checking a relayed status against its source | Repeated, and it caught a stale claim | A query (UCap-12). Today it is done by hand with `gh api`. |
| Decomposition, sequencing and independence judgements | Varied, and they depend on context | None. They are judgement and should stay with an actor. |

## 8. Limits of this record

- It covers one environment, about two days and one coordinating session.
  It is not longitudinal, so the
  [recency caution](../../handbook/evolutionary-assessment.md#biases)
  applies.
- The account comes from the session that did the coordinating. It is not
  independent, and its failures are those it reports. Corroboration on
  GitHub is limited to what GitHub records.
- No coordination capability was measured. Nothing here compares this
  arrangement with a dedicated service.
- spec-kitty, Charter and open-packs were not read through their APIs.
  Claims about them are relayed.
