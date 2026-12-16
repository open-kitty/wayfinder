---
title: "WP3: Capabilities and collaboration guarantees in the execution vertical"
description: An evidence-bound inventory of eleven capabilities and interactions of the execution vertical, five distinctions, the availability question and an incident-to-guarantee table.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Context
kind: Reference
tags: [research, independent-lives, research-evidence]
sidebar:
  order: 4
related:
  - research/independent-lives
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** Report WP3 of
> Operation Independent Lives. Read the
> [evidence limitations](./README.md#evidence-limitations) first.

> [!NOTE]
> **Corrections after independent review.** The report below is kept as
> written. Each statement in it that the [independent review](./adversarial-review.md)
> or the [evidence register, section 7](./evidence-register.md#7-differences-between-reports-noticed-while-compiling)
> found wrong, incomplete or overstated is listed here, and marked where it
> stands. Core was re-read at `831a3271` for each. The full record is in
> [corrections](./corrections.md#wp3).
>
> - **B6, existing candidate realisations,** says integration "Fails closed in every reported case except
>   the original #7300 and "D2"". #7887 "landed at exit 0" having rewritten another Mission's status record,
>   and in #7940 "the envelope reported success" (Core changelog fragments `7887.fixed.md` and
>   `7940-…fixed.md`). Review, M4.
> - **Finding 9 and the #8009 row of table E** repeat the counter-reading that what was missing is "a
>   recorded fact (how this Mission lands)". Not confirmed: Core computes that judgement and uses it for the
>   wording of the instructions only (`acceptance/__init__.py:2323-2365`, 2412-2426). Review, M5.
> - **Finding 20** says the #7881 predicate was "used by about eight consumers and missing from a ninth".
>   WP1a 25 says "One consumer of `lanes.json` out of about ten" and names eight modules. At the baseline
>   eleven modules besides the defining one name `lane_fully_canceled`. Register row "Consumers of the
>   cancelled-lane predicate".
> - **Findings 24 and 30, and B9,** say every retirement check is a preservation check "with one
>   exception" and that Core asks about need in one case only. Other checks concern current use or need:
>   consolidate keeps every lane after a coordination teardown refusal
>   (`consolidation/lane_cleanup.py:342-360`); the prune keeps a Mission-owned lane unless the Mission is
>   released, and while a consolidation record is active (`workspace/landed_worktrees.py:451-452, 485-510`);
>   obligation O2 is a live-process check. What holds: no check asks about dependent lanes or pending
>   operations, except the one predicate. The reading of its two call sites in finding 24 is right. Review,
>   M1 and (f).
> - **Findings 24 and 30** say two incidents "passed through that gap" or "followed", as observation. That
>   is a causal reading, and one of the two, #8009, was verified by reading only and never run. Review,
>   minor 1.
> - **Finding 28** repeats that in "D2" a commit is "left reachable only from the reflog". The kept probe
>   artefacts show that no ref contains the commit and that the object exists; they do not run `fsck` or read
>   a reflog. Review, probes.
> - **Table E, row #7881,** says "The absent branch was never created". WP1a 8 calls that the likelier
>   cause and leaves it "unresolved". Review, minor 4 and (d); register row "Why the lane branch was
>   missing in #7881".
> - **Finding 32** counts "sixteen rows" with "yes" for three. The count depends on how the rows were cut:
>   #7931 is two rows, while #7954 with #7955 and #7887 with #7929 and #7930 are one row each. Review, M3.
> - **Finding 33 and table E, row "D2",** treat the guide's sentence on `--abort` as a guarantee stated
>   before the incident and violated. That is arguable: the guide protects a commit added "since then", the
>   probe's commit sat beneath the recorded tip, and Core documents a same-phase foreign-commit residual
>   (`consolidation/rollback.py:66-70`; ADR 2026-09-19-1, Accepted, lines 239-241). Review, minor 2.
> - **Counterevidence and limits** lists as re-read "the changelog fragments for #7887, #7929 and #7930".
>   The sources table lists two. Core has no fragment named for #7930 at the baseline; #7930 is named inside
>   `7929.fixed.md`.

# WP3: Capabilities and collaboration guarantees in the execution vertical

## Scope

This report answers work package WP3 of the [commission][commission] (section 5). It is a second-phase report. Its evidence base is the sibling reports [WP1a][1a], [WP1b][1b], [WP2][2], [WP4][4], [WP5][5], [WP6][6] and the [relayed findings][R], all read in full on 2026-12-07 in the Wayfinder working tree (branch `cartography/domain-architecture`). It did not redo their work. It covers one vertical only, the one the Architect's [supporting material][notes] draws: a committed undertaking, followed through allocation and taking-on, execution context, collaborative execution and consolidation, to outcome and fulfilment. It states semantic contracts only. It names no transport, schema, interface, store, lifecycle state, entity, service or deployment boundary, and proposes no architecture.

How to read the labels here. **[OBSERVATION]** means "read in the cited sibling finding", which in turn gives its own baseline (Core `open-kitty/spec-kitty@831a3271` unless it says otherwise). Where this researcher re-read Core at `831a3271`, the text says "re-read". Nothing was run. Anything that rests on the relayed findings alone is marked **relayed**: no reader can check it. Sibling findings are cited by number, for example "WP1a 15". Scenarios 3 to 11 of WP4 and the illustrations of WP2 are constructed, not observed; a cell that rests on them says so. "Not stated in any source" is a finding, not an omission.

## Findings

### A. What is in the inventory, and why

1. **[INTERPRETATION]** A capability or interaction is included only where an incident, a scenario or an existing mechanism in the sibling reports shows that it matters in this vertical. Eleven passed that test. The table gives the evidence for inclusion and the existing Wayfinder [interaction][ix] each one refines. Those eight interactions are candidates; the mapping is this report's reading and establishes nothing about them.

| # | Capability or interaction | Step of the vertical | Evidence that it matters | Refines which existing interaction |
|---|---|---|---|---|
| 1 | Allocating work and taking it on | Allocation and acceptance | #7881 and #7936 (WP1a 7 to 11); WP2 6; WP6 M5, M21; DA-08, DA-12 | 4, "Requesting work and reporting what happened": its open point on declining and withdrawing |
| 2 | Providing an execution context | Execution context | WP6 M6, M7, 4.4, 4.6; WP4 scenarios 6, 8, 9; #7887 (WP5 row 14) | 8, "Providing what the work needs" |
| 3 | Declaring and settling dependencies | Collaborative execution | WP6 M2 to M4, 4.2, 4.3; WP1a 3; WP2 4.4 | None directly. It sits inside operational coordination and touches 4 and 8 |
| 4 | Keeping required things available | Execution context to consolidation | #7931, #8009, #8010 (WP1a C, WP1b D); WP6 5.1, 5.2, 7.1; WP2 9; WP4 scenario 11 | 8: its "Unmet need" open question |
| 5 | Publishing a contribution | Collaborative execution | WP2 3; WP6 M8, 2.1, 1.2; WP4 scenarios 6, 7 | 4: the contribution reported back |
| 6 | Integrating contributions | Consolidation | #7300, #7940, #7887 (WP1b A, WP5 rows 6, 14); WP2 10; WP4 scenarios 3, 4, 5 | None. No existing interaction covers it |
| 7 | Establishing evidence and judging whether it applies | Collaborative execution to outcome | #7956 (WP1a 23, WP1b 20); WP2 7; WP6 M9 to M12; WP4 scenarios 2, 9 | 4 (an outcome is evidence) and 7 |
| 8 | Disposing of a contribution: acceptance and the other dispositions | Outcome and fulfilment | #8009, #7936, #7941; WP2 8; WP4 scenarios 2, 4; WP6 M13, M14 | 4 and 5, "Referring a decision to an authority holder" |
| 9 | Retiring or preserving an environment or resource | Consolidation and after | WP6 M16, M17, M19, M20, 2.5; WP1b 34, 35; "D2" | 8. Work context names no decision of this kind (WP2 9.8) |
| 10 | Forecast, refusal and recovery guidance | Every step | "D1", "D2", #8011, #7881, #7936 (WP1b B, C; WP1a 9, 11); WP5 17; WP6 5.4 | 7, "Making work intelligible and asking for attention", and the failure rows of all eight |
| 11 | Assessing outcome and fulfilment | Outcome and fulfilment | DA-10; WP4 scenarios 2, 5, 7, 9; WP2 5. No incident | 6, "Returning outcomes and assessing fulfilment" |

2. **[INTERPRETATION]** Items 4 and 9 are kept apart on purpose. Item 9 is seen from the party that holds a thing and may release it. Item 4 is seen from the party that needs it. Section D asks whether the first is a special case of the second. What was left out, and why, is in section F.

### B. The inventory

Every table has the nine rows the commission lists and a tenth, "Where it collapses or fails", so that the counterexamples of WP4 and WP2 stay beside the capability they limit. Each guarantee is flagged Git-specific or not. The last row's adequacy view is this researcher's **[INTERPRETATION]**; DA-21 makes adequacy relative to "an intended contribution, its consumers, applicable guarantees and operational context", and the judgement is the Architect's.

#### B1. Allocating work and taking it on

| Aspect | What the evidence gives |
|---|---|
| Contribution and consumers | [INTERPRETATION] Settles who holds a piece of work at each moment, so that whoever coordinates, the participant and every later check know whether anything was started (WP2 6.2 to 6.4; WP1a 11). |
| Semantic inputs and outputs | [INTERPRETATION] In: a piece of work addressed to a role or participant. Out: it is taken on, declined, handed back, or withdrawn by the allocator (WP2 6.2, 6.4). [OBSERVATION] In Core a work package moves from planned to claimed to in progress, and a cancellation is a status event (WP6 M5, M21). |
| Responsibility and authority | [DECISION] DA-12: "Distinguish standing organisational responsibility, allocation of work within an undertaking, and acceptance of that work by a participant." DA-08 calls commissioning, allocation and acceptance "candidate distinct acts". Both are directions of 2026-12-07, not accepted decision records. [OBSERVATION] In Core a cancellation counts as an acceptable ending only with operator provenance (WP6 M13). Who "the operator" is in terms of organisational authority: not stated in any source. |
| Preconditions and guarantees | [OBSERVATION] A dependant is not claimed before its dependencies end acceptably (WP6 M3). Not Git-specific. [INTERPRETATION] Guarantee met by the incidents: work withdrawn before it was taken on leaves nothing that a later step may demand, neither an implementer nor a branch. Implied, not stated (WP1a table F). The meaning is not Git-specific; "no branch was created" is. |
| Dependency and availability commitments | [OBSERVATION] A claim is what creates the lane branch and environment (WP1a 2); claiming is separate from creating the workspace (WP6 2.6). [INTERPRETATION] Whether anything was set up in anticipation of work not yet taken on is a separate fact about resources (WP2 6.4). |
| Provenance and evidence applicability | [OBSERVATION] Cancel provenance decides acceptability; actor checks run at claim (WP6 M13, M5). Whether a recorded taking-on still applies after a hand-back: not stated in any source. |
| Failure and uncertainty (work acceptance) | [OBSERVATION] Two consumers assumed that every work package had been started: the forecast (#7881) and the acceptance gate (#7936), whose printed repair failed (WP1a 9, 11). [OBSERVATION] Wayfinder: whether a participant may decline is "not stated in any source" ([interaction 4][ix]). [INTERPRETATION] A refusal returns the work to the allocator and is not a failure of execution (WP2 6.4). Work taken on and never reported: not stated in any source, and no incident. |
| Retained autonomy | [INTERPRETATION] The participant decides whether to take on, unless it has a duty to act (WP2 6.7). No report found a Core mechanism by which a participant declines an allocation. |
| Existing candidate realisations | [OBSERVATION] Core: claim and start under a Mission lock (M5); cancel as a status event (M21); the acceptable-ending rule (M13). Human: an operator cancels. [INTERPRETATION] Adequate for recording who has started. The withdrawn-before-start case needed two fixes, both ordinary (WP1a 25 and counterevidence). |
| Where it collapses or fails | [INTERPRETATION] A sole author, a volunteer or a participant under a duty allocates and takes on in one act (WP2 6.7). Constructed: bidders produce contributions without being allocated any work (WP4 scenario 4); trustees share a text with no division of labour (scenario 6). |

#### B2. Providing an execution context

| Aspect | What the evidence gives |
|---|---|
| Contribution and consumers | [OBSERVATION] The Architect's material gives the step as "Isolation, resources, baseline" ([notes][notes]). [INTERPRETATION] Consumers: the participant doing the work, and later readers of the baseline (review, attribution). |
| Semantic inputs and outputs | [OBSERVATION] In: what the undertaking needs. Out: whether a needed thing is available, and the information the work needs ([interaction 8][ix], candidate). In Core: one helper creates every lane checkout (WP6 M6); one record per lane carries work-package id, branch, base commit and dependencies (M7). |
| Responsibility and authority | [OBSERVATION] "Who is responsible for providing a resource, and who decides when a need cannot be met: not stated in any source" ([interaction 8][ix]). [INTERPRETATION] The provider is often not whoever coordinates the undertaking (WP2 9.7, from unsourced illustrations). |
| Preconditions and guarantees | [OBSERVATION] One checkout per lane isolates parallel work (WP4 scenario 1): Git-specific. Status records are not visible in a lane checkout and a status write aimed at one refuses (WP6 2.2): a Git-specific realisation of "the coordination record is apart from the environment". [OBSERVATION, relayed] One Mission's work never changes another Mission's records (guarantee G4 of the relayed findings): not Git-specific in meaning; not stated in Core before the incident so far as any report found. |
| Dependency and availability commitments | [OBSERVATION] A lane checkout can be recreated from a reference (WP4 14; WP6 M22): Git-specific. Constructed counter-cases: a rig, a closed laboratory, a locked workshop (WP4 scenarios 8, 9, 11). |
| Provenance and evidence applicability | [OBSERVATION] The base commit is recorded; evidence names commits and so survives the checkout (WP6 2.2). Constructed: evidence made in an environment that no longer exists cannot be reproduced (WP4 scenario 9). |
| Failure and uncertainty (unavailable resources) | [OBSERVATION] Allocation refuses when a live work package's lane lineage is gone (WP6 M22): detection after the fact. The review lock lives in the lane worktree (WP6 4.6). A stale lane's refresh re-materialised other Missions' status records, which then landed (#7887; changelog fragment re-read at `831a3271`). What follows when a needed thing is unavailable: "not stated in any source" ([interaction 8][ix]). |
| Retained autonomy | Not stated in any source ([interaction 8][ix], autonomy row). |
| Existing candidate realisations | [OBSERVATION] Core: M6, M7, M22, M24. A proposed, not accepted, amendment would make the checkout short-lived and the branch long-lived (WP6 6.3). Human or other: a shared document, a laboratory (constructed). [INTERPRETATION] Adequate for creating and recreating a Git checkout. One record binds four of the five things, and the maintainers have already moved one fact out of it (WP6 4.4). |
| Where it collapses or fails | [INTERPRETATION] Isolation is optional (WP2 11.1). Constructed: the place of work is the result itself (WP4 scenario 6); the environment is trivial (scenarios 7, 10). |

#### B3. Declaring and settling dependencies

| Aspect | What the evidence gives |
|---|---|
| Contribution and consumers | [OBSERVATION] Orders work so that a dependant starts only after its dependencies end acceptably, "for the claiming agent and the scheduler" (WP6 3.2). |
| Semantic inputs and outputs | [OBSERVATION] In: dependencies declared in the task files, and the status of the upstream work (WP6 M2, M3). Out: a readiness verdict. Separately, the upstream lane's content is merged into the dependant's checkout (M4). |
| Responsibility and authority | [OBSERVATION] Declared at task finalisation (WP4 scenario 1). In Core a cancelled upstream with operator provenance counts as satisfied (WP6 M3). Who may call a dependency settled, or waive one, as a matter of the domain: not stated in any source. |
| Preconditions and guarantees | [OBSERVATION] Readiness is one rule used by the claim guard, the pre-flight check and the merge gate (WP6 3.2): not Git-specific. The dependant's workspace has the upstream change "already present" (WP4 scenario 1): Git-specific, since it is satisfied by copying (WP4 14). [DECISION] Consolidation refuses when a fully cancelled dependency lane cannot be read, so that cancelled content does not land as approved (Core ADR of 2026-09-29, Accepted, as amended; WP1a 12): Git-specific. |
| Dependency and availability commitments | [OBSERVATION] Readiness "reads status only, never a branch or checkout"; content is served from the upstream lane's branch, and a branch that no longer resolves is "skipped with a warning" (WP6 M3, 4.2). [INTERPRETATION] "Satisfied" and "still available" are two conditions that no one mechanism states together (WP6 4.2). Who owes the availability to whom is named by none of the four candidate relationships (WP2 4.2). |
| Provenance and evidence applicability | [OBSERVATION] Approval satisfies a dependency because the done state "is emitted only by the whole-mission merge" (WP6 2.3). |
| Failure and uncertainty (dependency settlement) | [OBSERVATION] A cancelled upstream counts as settled for ordering while its commits may already sit on the dependant (WP6 4.3; WP1a 3). What a dependant lacks after a skipped upstream branch: not verified in any report. [INTERPRETATION] "Dependency" bundles ordering, need for availability and need for validity, which end differently (WP2 4.4). No report found a realisation, or an incident, of the validity sense. |
| Retained autonomy | Not stated in any source. |
| Existing candidate realisations | [OBSERVATION] Core: M1 to M4; the hold of M18; a reverse-dependency query that feeds warnings only (WP6 5.1). [INTERPRETATION] The ordering sense appears adequate within Core's scope: no report records an incident against it (WP6 3.2). The availability sense exists as one special case plus later detection (WP6 7.1). |
| Where it collapses or fails | [INTERPRETATION] A dependency can be on a contribution with a negative disposition, kept so that it can be taken out (WP4 scenario 1). Constructed: none declared (scenario 6); one that arises after the producing undertaking ended (scenario 8); a rival resource that copying cannot satisfy (scenario 11). |

#### B4. Keeping required things available

| Aspect | What the evidence gives |
|---|---|
| Contribution and consumers | [INTERPRETATION] Lets work that needs a contribution, a resource or a reference rely on it until the need ends. Consumers found in the incidents: a dependent lane, a later consolidation, a recovery instruction (WP1a 15, 16; WP1b 35). |
| Semantic inputs and outputs | [INTERPRETATION] In: a need, with who needs what, in what form, until when. Out: continued availability, or timely word that it has gone (WP2 9.3). [OBSERVATION] Wayfinder's "Resource availability" is catalogued as a present fact, which says nothing about whether it will continue (WP2 9.8). |
| Responsibility and authority | [OBSERVATION] Work context lists "Decisions it concerns: none identified" (WP2 9.8). [HYPOTHESIS] In Core each operation that removes a lane decides alone, by its own proof (WP1a 28; WP5 11). [INTERPRETATION] The holder is often under another authority, so a constraint on release is a request that can be refused (WP2 9.7). Who owes continued availability: not stated in any source. |
| Preconditions and guarantees | [OBSERVATION] "no cleanup step destroys a lane that a live lane depends on, nor its lane-tip ref": stated only after the incident, as an operator ruling recorded in a test header, and bounded to "the work package statuses as they stand when accept runs" (WP1a 18, 22). Git-specific as worded. [OBSERVATION] An accepted Mission can still be consolidated: implied at baseline, first stated by an operator ruling of 2026-12-07 (WP1b 28; page summarised). Not Git-specific in meaning. A general guarantee: not stated in any source. |
| Dependency and availability commitments | [INTERPRETATION] This item is the commitment the other items lack. In Core the upstream contribution's availability "rides on the upstream environment's cleanup" (WP6 4.2). |
| Provenance and evidence applicability | [OBSERVATION] The one hold is computed from the lane plan and the set of acceptably cancelled work packages; the two callers must read the same set (WP1a 21). No mechanism states the live consumers of a contribution or environment (WP6 7.1). |
| Failure and uncertainty (unavailable resources) | [OBSERVATION] Retired while needed: #7931 (fixed for one caller), #8009 (open at baseline, by reading), #8010 (rule in code, not reproduced). Never there at all: the branch of a lane cancelled before any claim (#7881; WP1a 8). Core meets absence at the point of use and refuses (WP4 scenario 11). Uncertain or undated unavailability: no realisation in any report; "Absence is a definite, testable fact" is Git-specific (WP4 14). |
| Retained autonomy | [OBSERVATION] A holder may keep more than is needed: keep flags and a per-Mission retention setting (WP6 2.7, 9.3). |
| Existing candidate realisations | [OBSERVATION] Core: the cancelled-dependency hold (M18), called from accept's pull-request-mode cleanup and from consolidate's refusal (re-read: two call sites at `831a3271`); the destroyed-lane guard, which detects. Human: the operator rulings of 2026-11-29 and 2026-12-07. A draft, unmerged change defers cleanup (WP1b 26). [INTERPRETATION] One special case plus detection. Whether that is a gap or an exposure deficiency of data Core already holds is unresolved (WP6 7.1). |
| Where it collapses or fails | [INTERPRETATION] Nothing is kept where the environment is the work itself (WP2 9.9). A substitute may serve, so "is this still referenced" is narrower than the need (WP2 9.5). Keeping can itself be wrong (WP2 9.6). |

#### B5. Publishing a contribution

| Aspect | What the evidence gives |
|---|---|
| Contribution and consumers | [INTERPRETATION] Makes an output identifiable and available apart from the place it was made (WP2 3.2). Consumers: reviewers, dependants, whoever integrates. |
| Semantic inputs and outputs | [INTERPRETATION] In: an output inside an environment. Out: a contribution others can find. [OBSERVATION] In Core: commits on a lane branch; pushing and opening a pull request is a human or hosting-service step (WP6 1.2). |
| Responsibility and authority | [INTERPRETATION] The producer publishes and may withdraw (WP2 2.1, 8.1). |
| Preconditions and guarantees | [OBSERVATION] Committed lane work "stays detectable (and recoverable)" after branch, worktree and record are gone (WP6 2.1): Git-specific. [INTERPRETATION] "an environment may be ended without loss only once everything in it that anyone still needs exists somewhere else" (WP2 3.4): not Git-specific; rests on unsourced illustrations. |
| Dependency and availability commitments | [OBSERVATION] The default landing is a squash, so a lane's commits are not ancestors of the target (WP4 14). [HYPOTHESIS] A branch name is used as the handle of a contribution (WP6 open question 4). |
| Provenance and evidence applicability | [INTERPRETATION] That an output was made by this work is history and cannot end (WP2 4.1). [OBSERVATION] Core attributes commits to work packages by reading the branch range (WP1a 5). |
| Failure and uncertainty | [OBSERVATION] A work package approved with no change to its files is refused unless an attestation is in force (WP4 scenario 7). The lane's recovery reference is cleared when all its work packages are terminal, though others may need it later (WP1a 4, 16). [OBSERVATION, relayed] Upgrade commits can be attributed to a contribution's reviewed content. |
| Retained autonomy | [INTERPRETATION] The producer decides when to publish and may withdraw (WP2 8.1). |
| Existing candidate realisations | [OBSERVATION] Core: commit and lane branch; the lane work-tip reference (M8); the discarded-tip references. Human: opening a pull request. [INTERPRETATION] Within Git, "the contribution outlives its environment" is realised three times over (WP6 6.2). |
| Where it collapses or fails | [INTERPRETATION] Work done in place has no moment of publication (WP2 3.5). Constructed: contributions that cannot be told apart (WP4 scenario 6); contributions owned by outsiders (scenario 4); an outcome that is a decision, not an artefact (scenario 7); one thing that is contribution and evidence at once (scenario 5). WP2 treats contribution and evidence as two things; WP4 says they may be two roles of one. The disagreement stands. |

#### B6. Integrating contributions

| Aspect | What the evidence gives |
|---|---|
| Contribution and consumers | [OBSERVATION] The Architect's material gives the step as "Reconciliation, integration, conflicts" ([notes][notes]). [INTERPRETATION] It yields a new result with a producer of its own (WP2 10.2). |
| Semantic inputs and outputs | [INTERPRETATION] In: several contributions with their dispositions and evidence. Out: one result and what became of each input (WP2 10.1). [OBSERVATION] In Core: "lane branches -> mission branch -> target branch" (WP4 scenario 1). |
| Responsibility and authority | [OBSERVATION] The operator runs consolidation (WP4 scenarios 1, 2). An adviser's hypothesis in the glossary: "a Mission definition may prescribe integration, selection, reconciliation or another treatment of outputs" ([glossary][gl], exploratory). Who answers for a reconciled result as its author: not stated in any source. |
| Preconditions and guarantees | [OBSERVATION] "The guarantee: at exit 0 the change is on the target; otherwise teardown kept the branch with the commit" (stated by the fix's test, WP1b 2). Git-specific as worded. [INTERPRETATION] Its meaning, that integration never reports success while losing another contributor's work, is not Git-specific. [DECISION] Completion commands "gate-then-mutate-with-rollback" (Core ADR of 2026-09-19, Accepted; WP1b 2): evidence from Core, not Wayfinder architecture. [OBSERVATION] "Incorporation can be undone" is Git-specific (WP4 14). |
| Dependency and availability commitments | [OBSERVATION] Needs lane branches readable, including some cancelled ones (WP6 M15). [INTERPRETATION] What must stay available afterwards differs by treatment (WP2 10.1). |
| Provenance and evidence applicability | [INTERPRETATION] The result is a new subject; evidence about the parts is at best partial evidence about the whole (WP2 7.4). |
| Failure and uncertainty (integration) | [OBSERVATION] A second writer during the run (#7300; a second entry point, #7940); a rollback that restores below another writer's commit ("D2"); a landing that rewrites another Mission's records (#7887). [INTERPRETATION] The first two "need no entanglement"; they need several writers and no transaction across them (WP5 15). At baseline the gate against other-Mission changes judges status files only: "Another Mission's other planning files are not judged" (changelog fragment, re-read). |
| Retained autonomy | [OBSERVATION] The order relative to acceptance is free: the guide gives a legitimate consolidate-before-accept order (WP4 scenario 2). |
| Existing candidate realisations | [OBSERVATION] Core: consolidate (M15) and a second entry point through the orchestrator interface (WP1b 6). Outside Core: pull-request merge and a merge queue (WP6 9.1). [INTERPRETATION] Fails closed in every reported case except the original #7300 and "D2" (WP1b counterevidence). *Corrected: see the note at the top of this page.* It runs landing, the done bookkeeping and retirement in one run; whether that is a conflation is not established (WP6 4.5). |
| Where it collapses or fails | Constructed (WP4): incorporation that cannot be undone and ends the contribution as a separable thing (scenario 3); a contradiction that must be kept, not resolved (5); no act of incorporation at all (6, 7); a purely mechanical one (10). WP2 10.3 offers a common core (several contributions in, one attributable result out, a disposition for each input). WP4's scenarios 6 and 7 do not fit it. Whether a domain-independent "consolidation" exists stays open, as the glossary says. |

#### B7. Establishing evidence and judging whether it applies

| Aspect | What the evidence gives |
|---|---|
| Contribution and consumers | [INTERPRETATION] Lets a decision rest on a recorded observation, and lets the decider know whether that observation still bears on the decision (WP2 7.1). Consumers: reviewers, the operator, every gate. |
| Semantic inputs and outputs | [OBSERVATION] In: "Historical evidence (what was observed)" and "current context (what is now true)". Out: applicable, uncertain or inapplicable, "leading to a decision under applicable authority" ([notes][notes]; exploratory). |
| Responsibility and authority | [OBSERVATION] "the applicability assessment may itself be mechanical, discretionary, or subject to an authorised exception" ([notes][notes]; exploratory, not a decision). Who assesses in a given case: not stated in any source. |
| Preconditions and guarantees | [OBSERVATION] An approval with no recorded commit refuses instead of falling back to the lane tip (WP6 3.3): Git-specific. An acceptance is fresh only if "newer than the board's latest WP transition" (WP2 7.8; re-read): not Git-specific; it uses time order in place of "the subject is unchanged". [OBSERVATION] "An outcome is evidence, not authority to advance state" ([glossary][gl]). |
| Dependency and availability commitments | [INTERPRETATION] Evidence can oblige someone to keep its subject, so that the observation can be repeated (WP2 7.6). [OBSERVATION, relayed, inferred by its writer] Approval records point at lane commits that a squash landing makes unreachable. |
| Provenance and evidence applicability | [OBSERVATION] The status record is append-only with one way in to read it; review independence is checked (WP6 2.2, M11). [OBSERVATION] Wayfinder does not yet say what makes evidence apply (WP2 7.7). |
| Failure and uncertainty (evidence applicability) | See section C3. [OBSERVATION] Core's freshness rule fails "toward `AWAITING_ACCEPTANCE`, never toward a wrong `terminal`" (docstring, re-read). What a decider does with "uncertain": not stated in any source. |
| Retained autonomy | [OBSERVATION] A per-work-package attestation lets an operator vouch where the mechanical evidence is missing (WP6 9.2). |
| Existing candidate realisations | [OBSERVATION] Core: M9 to M12; the landed-coordination reference (WP1b 20); the two freshness rules (WP2 7.8). Human: review; attestation. [INTERPRETATION] "Knowing what review approved" appears adequate within Git-hosted Missions (WP6 3.3). Applicability across operations rests on each reader's own convention (#7956). |
| Where it collapses or fails | Constructed (WP4): evidence that is the contribution in another role (scenarios 5, 7); evidence about a set, not a contribution (4); evidence bound to an environment that is gone (9). |

#### B8. Disposing of a contribution: acceptance and the other dispositions

| Aspect | What the evidence gives |
|---|---|
| Contribution and consumers | [INTERPRETATION] A ruling by someone entitled, about a contribution as it then stood (WP2 4.1, 7.5). Consumers: whoever integrates, dependants, whoever judges the undertaking. |
| Semantic inputs and outputs | [INTERPRETATION] In: a contribution, the evidence that applies, the criteria. Out: acceptance, conditional acceptance, rejection, return, deferral, selection, revocation (WP2 8.1). |
| Responsibility and authority | [OBSERVATION] In Core the reviewer approves a work package and the operator accepts the Mission (WP4 scenarios 1, 2). Executors "do not advance state" ([interaction 4][ix], confirmed there). [INTERPRETATION] A disposition may be mechanical, a judgement, or both (WP2 8.3). |
| Preconditions and guarantees | [OBSERVATION] Accept gates before it writes anything (WP6 3.5). Approval and integration are distinct (Core ADR of 2026-04-03; header Superseded, core decision "remains in force"; WP6 2.3). Terminality, acceptability and provenance "are three separable decisions" (WP6 2.4). None is Git-specific. [OBSERVATION] That acceptance does not of itself release what a later landing needs: implied; first stated by the ruling of 2026-12-07 (WP1b 26, 28). |
| Dependency and availability commitments | [OBSERVATION] Pull-request-mode acceptance removes lanes once its record is committed (WP6 4.1). [INTERPRETATION] What must be kept after a disposition differs: unselected inputs for a challenge period, accepted ones until landed (WP2 10.1; #8009). |
| Provenance and evidence applicability | [INTERPRETATION] "This was accepted" is itself evidence, with the same limits as any other (WP2 7.5). |
| Failure and uncertainty (work acceptance) | [OBSERVATION] A gate that asked a never-started, cancelled work package for an implementer (#7936). Two sides reading different sets of cancelled work (#7941). An acceptance record read as release (#8010). An acceptance that stands "subject to" later evidence (WP4 scenario 2). Revocation after acceptance: no realisation named in any report. |
| Retained autonomy | [OBSERVATION] Lenient acceptance and attestation exist as operator choices (WP1a 11; WP6 9.2). |
| Existing candidate realisations | [OBSERVATION] Core: M13, M14, the review loop. Human: review. [INTERPRETATION] The gate appears adequate for its consumer (WP6 3.5). What accept does after its record is committed is a current coupling (WP6 4.1). |
| Where it collapses or fails | [INTERPRETATION] "Acceptance" names two acts in opposite directions (WP2 6.6) and two grains in Core (WP4 scenario 2). Constructed: selection among valid contributions. WP2 8.1 lists it as a disposition of each contribution; WP4 scenario 4 says it is a decision about a set and not on the accept or refuse axis. The disagreement stands. Also: acceptance of soundness or of truth (5); a rule authorised in advance, with no decision at the instance (10). |

#### B9. Retiring or preserving an environment or resource

| Aspect | What the evidence gives |
|---|---|
| Contribution and consumers | [INTERPRETATION] Releases what is no longer required, without loss. Consumers: the operator, and everyone whose things are kept or removed. |
| Semantic inputs and outputs | [OBSERVATION] In Core: a landing proof, a process probe and a retention policy in; "removed", "kept" or "retained_by_policy" out (WP6 M16). A question about continued need is an input in one case only (M18). *Corrected: see the note at the top of this page.* |
| Responsibility and authority | [OBSERVATION] Five callers can remove a lane (WP1a 6). Core's friction research said "No step owns removal" (WP6 counterevidence). [INTERPRETATION] In the domain the decider is the provider of the resource (WP2 5.3). |
| Preconditions and guarantees | [DECISION] Removal discharges eight named proof obligations (Core ADR of 2026-11-06, Accepted; WP6 2.5; table re-read). Git-specific as worded. [INTERPRETATION] Their common meaning, that nothing which exists nowhere else is lost, is not Git-specific. [OBSERVATION] None of the eight asks about continued need (WP6 5.2). |
| Dependency and availability commitments | [INTERPRETATION] "Recovery references are retired on their own schedule" (WP1b 35). |
| Provenance and evidence applicability | [OBSERVATION] A landing is proven against a named remote; a reference is deleted only while it still holds the commit the proof was about (WP6 2.5). |
| Failure and uncertainty (recovery) | [OBSERVATION] What cannot be proven safe is kept, and cleanup never fails the run (WP4 scenario 11; WP6 4.5). The status doctor advises a raw removal outside the guard (WP6 8.1). [OBSERVATION, relayed] Bookkeeping references are deleted unconditionally. [INTERPRETATION] The opposite error also occurred: `archive reclaim` refused to release what nothing needed (#7956; WP2 9.6 names the error). |
| Retained autonomy | [OBSERVATION] The operator may keep by flag or by policy and reclaim later (WP6 9.3). |
| Existing candidate realisations | [OBSERVATION] Core: M16, M17, M19, M20. Human: retention as a decision. [INTERPRETATION] Appears adequate for not losing content, with repeated correction shortly before the baseline (WP6 3.1). Silent on need. |
| Where it collapses or fails | Constructed (WP4): bids lapse and nobody decides (scenario 4); custody passes to someone else (8); the retirement is decided outside the undertaking (9). |

#### B10. Forecast, refusal and recovery guidance

| Aspect | What the evidence gives |
|---|---|
| Contribution and consumers | [INTERPRETATION] Tells whoever must act what an operation will do, why it refused, and what works next. Consumers: operators and agents. |
| Semantic inputs and outputs | [INTERPRETATION] Out: a forecast; a refusal with its reason; a named recovery. In Wayfinder's terms the first two read as Signals and the third as a Signpost; that reading is this report's. |
| Responsibility and authority | [INTERPRETATION] A refusal is the consequence a Guard enforces; choosing among recoveries is the operator's judgement. Who answers for a recovery statement being true: not stated in any source. |
| Preconditions and guarantees | [OBSERVATION] A refusal "names its own repair" (Core guide, WP1b 15): not Git-specific. An abort never overwrites "A commit that someone else added since then" (guide, WP1b 16): Git-specific as worded. A forecast is explicitly not guaranteed: "A clean `--dry-run` does not prove the real run will land" (guide, WP1a table F). |
| Dependency and availability commitments | [INTERPRETATION] A recovery depends on its source still existing. Three refusal texts at baseline point at a source that may be gone or does not work as described (WP1b 35). |
| Provenance and evidence applicability | [OBSERVATION] The containment refusal reuses the remedy of an older refusal (WP1b 10). No test drives that refusal to a clean exit (WP1b 14). |
| Failure and uncertainty (recovery) | [OBSERVATION] "D1": neither named recovery cleared the refusal in a probe, and an unnamed one did. "D2": the path into the loss runs through the refusal's own text. #8011: the named reference is normally already cleared. #7936: the printed repair failed. #7881: the forecast refused what the real run would land (WP1b 11, 12, 19, 27; WP1a 9, 11). [INTERPRETATION] "a safe refusal left the operator with no working next step" is a cause of reported failure of its own (WP5 17). |
| Retained autonomy | [INTERPRETATION] The operator chooses among recoveries. In "D1" the working one is the one the text warns against (WP1b 12). |
| Existing candidate realisations | [OBSERVATION] Core: refusal texts that carry the remedy; recovery guides in two homes; a dry run; doctors (WP6 5.4). Human: operator rulings. [INTERPRETATION] Refusal is the consistent failure direction and loses nothing (WP1b counterevidence). The statements about recovery are the weak part. |
| Where it collapses or fails | Constructed: a resource whose state is unknown for a time gives no moment at which to refuse (WP4 scenario 11). |

#### B11. Assessing outcome and fulfilment

| Aspect | What the evidence gives |
|---|---|
| Contribution and consumers | [OBSERVATION] Tells those who committed what the undertaking produced, so they can judge it ([interaction 6][ix]). |
| Semantic inputs and outputs | [OBSERVATION] Out: an outcome and an assessment of fulfilment; the assessment's kind and producer are open ([interaction 6][ix]). |
| Responsibility and authority | [DECISION] DA-10: "Lifecycle termination, undertaking fulfilment and broader objective achievement are distinct." Fulfilment "may involve mechanical evaluation, authorised judgement, or both." A direction, not an accepted decision record. Who judges: open. |
| Preconditions and guarantees | [OBSERVATION] In Core an acceptance may stand while an invariant is deferred, and "the mission cannot reach `done` while the deferral is outstanding" (WP4 scenario 2). Not Git-specific. |
| Dependency and availability commitments | Not stated in any source. |
| Provenance and evidence applicability | [OBSERVATION] A later verification fails "**that verification op**, not the already-completed consolidation" (WP4 scenario 2). |
| Failure and uncertainty | [OBSERVATION] No incident in any report concerns fulfilment. That is a gap in the evidence, not a finding that the capability is sound. Constructed (WP4): fulfilment that is periodic and never final (scenario 9); an undertaking fulfilled by "unresolved" (5); an outcome that is a decision (7). |
| Retained autonomy | Not stated in any source for this vertical. |
| Existing candidate realisations | [OBSERVATION] Core: Mission review after landing (WP4 scenario 1). In Core the done state of a work package is a by-product of the merge, not a decision anyone takes (WP4 scenario 2). [INTERPRETATION] Not assessed by any sibling report; adequacy is unresolved. |
| Where it collapses or fails | [INTERPRETATION] Acceptance and fulfilment are one judgement where the undertaking has a single contribution that is its objective (WP2 5.5). |

### C. The five distinctions

#### C1. Control-flow ordering and dependency structure

3. **[OBSERVATION]** What the evidence shows. Core realises a dependency twice: readiness reads status only, and content reaches the dependant through the upstream lane's branch (WP6 4.2). The Architect's material says "Acceptance before consolidation is a valid workflow. It tells us remarkably little about when an execution environment can safely be retired" ([notes][notes]). WP2 4.4 splits dependency into ordering, need for availability and need for validity.
4. **[INTERPRETATION]** Where the two came apart. #7931: the cancelled lane was settled for ordering, yet the dependant's consolidation still had to read it (WP1a 12, 15; WP6 4.3). #8009: the cleanup inferred "may be removed" from a position in the flow, after acceptance, on the premise that the pull request was the landing (WP1b 24, 33). WP4 scenario 2: the guide allows consolidate before accept, so the order is not fixed while the needs are. Scenario 8 (constructed): a dependency arises after the first undertaking has ended.
5. **[INTERPRETATION]** Where they did not. No report records an incident against the ordering rule itself (WP6 3.2). #7881, #7936, #7300, "D1" and "D2" need no dependency structure to explain them (WP1a 25; WP1b 8, 30, 31). In Git a content dependency is met by copying, so for content the need for the original usually ends when the dependant has started (WP4 14). What #7931 still needed from the original was its role as evidence for attribution, not its content. That makes the incident Git-specific in form.
6. Open. Whether "dependency" on Wayfinder's pages means ordering, availability, validity or all three (WP2 open question 2). Whether a lane dependency is a statement about work or about history (WP1a open question 6). Who reads an upstream branch after approval (WP6 open question 2). **[HYPOTHESIS]** The validity sense matters to this vertical; no incident or mechanism in the reports shows it.

#### C2. Contribution acceptance and resource retirement

7. **[OBSERVATION]** What the evidence shows. In pull-request mode, accept commits its record and then removes lanes; that coupling is current at baseline (WP6 4.1). It was a specified requirement, so that "nothing waits for the asynchronous merge" (WP1a 13). The removal guard asks only whether content is safe (WP1b 28). The prune rule treats a Mission "accepted in pr mode" as released (WP1b 27; re-read).
8. **[INTERPRETATION]** Where the two came apart. #8009, which WP1b 33 calls "The strongest support in this report": a decision about the work retired lanes that the later landing needed. #7931, the same seam for a cancelled lane. #8010, if it is real. WP1b 35: "A record of a decision is read as permission to retire." The operator ruling of 2026-12-07 separates acceptance from landing in terms (WP1b 26; page summarised).
9. **[INTERPRETATION]** Where they did not. On the consolidate path retirement is already a separate matter: keep flags, a retention policy, a guard that keeps what it cannot prove safe, a later reclaim (WP6 2.7, 9.3; WP4 scenarios 2, 8). For a Mission that really does land by pull-request merge, acceptance is the last reader, and the ruling keeps the current behaviour there (WP1b 26). WP1b 33 gives the counter-reading: the cleanup did not confuse acceptance with completion; "What was missing is a recorded fact (how this Mission lands)". Accept did gate before it mutated (WP1a counterevidence). *Corrected: see the note at the top of this page.*
10. Open. How a Mission's way of landing is, or is not, recorded (WP1b open question 4). Whether prune can remove a held lane (not reproduced). The draft change for #8009 is not merged. **[INTERPRETATION]** Which acceptance is meant matters: Core has two grains (WP4 scenario 2), and only the Mission-level one was tied to cleanup.

#### C3. Historical evidence and its applicability to a current decision

11. **[OBSERVATION]** What the evidence shows. Core records evidence apart from the environment and names commits in it (WP6 2.2). It has two explicit freshness rules (WP2 7.8). WP2 7.2 gives seven conditions for evidence to apply and finds that four can lapse with nobody acting. The Architect's material: "An observation can remain historically accurate while losing its relevance to a current decision" ([notes][notes]).
12. **[INTERPRETATION]** Where a record stayed true and stopped applying, or was applied to a question it did not answer. Each line is this researcher's reading of the cited finding.
    - #7956: a reference recorded what a landing covered; a fix changed which tip it names; another command "read it with the old meaning" (WP1b 32).
    - #7300: the proof judged a window read late, so it did not cover a commit made during the run (WP1b 3).
    - #7931: "the pushed head carries this lane's tip" was true, and was used to answer "may this be removed" (WP1a 15).
    - "D2": equality of two tips was taken as proof that everything beneath was the run's own (WP1b 18).
    - #8010: an acceptance record read as present permission (WP1b 27).
    - WP4 scenario 2: an acceptance that stands only if evidence not yet available turns out well.
13. **[INTERPRETATION]** Where they did not come apart. No report records a defect of the approval record, the status record or the readiness rule (WP6 3.3, 3.4, 3.2). #7881, #7936 and "D1" involve no stale or misapplied evidence.
14. Open. Wayfinder does not say what makes evidence apply (WP2 7.7). Whether the seven conditions are one concern or several (WP2 open question 5). Whether evidence can depend on an environment (WP4 open question 6). **[INTERPRETATION]** Of the three kinds of assessment the Architect names, Core shows the mechanical kind and, through attestation, the authorised exception (WP6 9.2). No report found a discretionary applicability judgement with a named judge.

#### C4. Mechanical enforcement and authorised judgement

15. **[OBSERVATION]** What the evidence shows. Core tells the two apart in three places: operator provenance on a cancel, an attestation flag, an explicit confirmation on discard (WP6 9.2). [DECISION] DA-17: "Distinguish applicable governance, signal evaluation, enforcement and execution" (direction, not an accepted record). In two incidents the guarantee itself was first stated by an operator ruling after the fact (WP1a 18; WP1b 26); a third ruling directed the fix for #7881 (WP1a 7).
16. **[INTERPRETATION]** Where the two came apart.
    - #7941: accept read every cancelled work package; consolidate read only those cancelled with operator provenance (WP1a 21). One side used a status, the other an authorised act.
    - #7936: a mechanical gate did not recognise an operator's cancellation, and "only `--lenient` got past it" (WP1a 11).
    - #7931 and #8009: the guard discharged every obligation it has, and the removal was still wrong. The judgement "is this still needed" was nobody's to make (WP6 5.2).
    - "D1": the refusal asks the operator to merge by hand, and a second mechanical check then refuses the result (WP1b 11, 13).
    - WP4 scenario 10 (constructed): the judgement is made once, in advance, for a class; at the instance there is only a rule.
17. **[INTERPRETATION]** Where they did not. Preservation of content needs no judgement, and the guard handles it mechanically (WP6 3.1). The readiness rule is mechanical and has no reported defect. In Wayfinder's terms the removal guard is a Guard whose conditions are evaluated against Signals; that reading fits without strain.
18. Open. Whether an override such as lenient acceptance is an authorised exception or a workaround: not stated in any source. Who may waive a hold on a resource held under another authority (WP2 9.7). Who holds the authority the "operator" exercises: a matter for the organisational domain, on which the reports are silent.

#### C5. A shared enforcement mechanism and semantic ownership

19. **[OBSERVATION]** What the evidence shows. The removal guard is one shared mechanism and is "git-plumbing pure", so any question about need "would have to come from a caller"; one caller supplies it, for one case (WP6 5.2). [OBSERVATION, relayed] Every counted deleter of lane branches and worktrees goes through that guard, and none of the deleters of the bookkeeping references does. [DECISION] Core's ADR of 2026-09-19 (Accepted) rejects one shared completion predicate and gives each command its own through one authority (WP6 2.4).
20. **[INTERPRETATION]** Where the two came apart. A shared mechanism existed and nobody held the meaning.
    - #7931, #8009, #8010: all removals share the guard; "may this be retired" has no owner.
    - #7941: the fix shared a rule, "The one rule both sides read", and left its input unowned (WP1a 21).
    - #7956: one reference, two readers, two meanings (WP1b 32).
    - "D1": two checks in one teardown "hold different ideas of when a change to a file both branches author counts as landed" (WP1b 13).
    - #7881: a predicate used by about eight consumers and missing from a ninth, once "previously duplicated with divergent semantics" (WP1a 25 and counterevidence). *Corrected: see the note at the top of this page.*
    - #7887 (relayed reading): checks "enumerate file names instead of asking which Mission owns a path".
21. **[INTERPRETATION]** The reverse case also occurred: one meaning, two mechanisms. The forecast and the real run (#7881), and the two entry points to landing (#7940), each implemented one decision twice (WP5 rows 6, 9; relayed section 6).
22. **[INTERPRETATION]** Where they did not come apart. The readiness rule (one authority, three users), the one way to read status, and the eight obligations for content each have a single stated meaning and no reported divergence (WP6 3.2, 3.4, 2.5). A shared predicate is also listed among the acts that reduced failures (WP5, arrow B3). [OBSERVATION, relayed, inferred by its writer] Extending the shared guard to more references "would fix neither #7931 ... nor D2".
23. Open. Where decisions to preserve or retire sit: WP2 9.8 finds none on the work context page, and the Architect "would not yet conclude ... that work context owns every retention decision" ([notes][notes]). Whether the missing piece in Core is a capability or an exposure of data it holds (WP6 7.1). Whether the pending fix for #8009 adds a condition per caller or a shared one (WP5 open question 3).

### D. Is safe retirement a special case of continuity of required availability?

24. **Established, within the sources.** **[OBSERVATION]** Every retirement check found in Core is a preservation check, with one exception: the hold for a cancelled lane that a live lane depends on (WP1b 35; WP6 5.2, 7.1). Re-read at `831a3271`: that predicate has two call sites, accept's pull-request-mode cleanup and consolidate's refusal. **[OBSERVATION]** Two incidents passed through that gap: #7931, now closed for one caller, and #8009, open at baseline by reading (WP1a 19; WP1b 23). **[OBSERVATION]** The data to answer "does anything live still need this" largely exists in Core and feeds warnings only (WP6 5.1). *Corrected: see the note at the top of this page.*
25. **Hypothesis, convergent.** **[HYPOTHESIS]** Retirement decisions ask whether content is preserved and not whether a live consumer still needs the thing. It appears in WP1a 28, WP1b 35 with open question 3, WP5 11, WP6 7.1 and, relayed, section 6 of the relayed findings. **[INTERPRETATION]** The convergence is weaker than five voices suggest. WP1b and WP5 had read WP1a. WP5 had read the relayed findings. WP1a, WP1b and WP6 read the same code. The relayed formulation cannot be checked. WP1a says of its own version that "Four records are too few to establish this".
26. **Counterevidence to the narrower hypothesis as a general account.** **[INTERPRETATION]** It explains a family, not the field.
    - The cross-Mission isolation case (#7887, #7929, #7930): "Nothing outlived or outran anything"; the cause was a missing ownership boundary on paths (relayed section 6; consistent with the changelog and WP5 row 14).
    - Races between writers (#7300, #7940): they need "several writers, several checkouts, a remote and no transaction across them" (WP5 15).
    - "D2": the restore rule tests a tip and not ancestry, which is "a Git plumbing gap" (WP1b 31).
    - Ordinary missed cases: #7881, #7936, "D1", #7954, #7955 (WP1a 25; WP1b 30, 32).
    - #7956 is the opposite error: a refusal to release, not a release too soon (WP1a 24).
    - Of the follow-up issues WP5 examined, seven were gaps already present and found during fix work (WP5 5).
27. **The wider question.** **[INTERPRETATION]** WP2 9.3 answers yes: retirement is the one cause of unavailability that has a decider, among at least eight causes. That answer rests on reasoning and unsourced illustrations. WP4 scenario 11 is constructed and says the five-decision model "FAILS on the cause". The two reports agree in substance: occurrences matter as well as decisions. They differ in confidence.
28. **[INTERPRETATION]** Observed support for the wider reading is thin but not nil. In #7881 the likelier cause is that the branch "never existed" (WP1a 8): a consumer required a thing that no operation had retired. In "D2" a commit is left reachable only from the reflog (WP1b 17), where its eventual loss would be an occurrence, not a decision. In #8011 a recovery reference is cleared by a hook, a rule fixed in advance; WP4 scenario 10 shows that this is not a decision taken at the instance. Core's only response to absence is to refuse at the point of use, or in one place to skip with a warning (WP4 scenario 11; WP6 4.2). *Corrected: see the note at the top of this page.*
29. **What is not established.** **[HYPOTHESIS]** That a continuity-of-required-availability concern is a concern of the domain, with someone who owes the availability. WP2 4.2 finds that none of the four candidate relationships names that commitment, and no source read by any researcher states one. **[INTERPRETATION]** Three cautions against lifting the incident pattern into a domain rule. First, what #7931 needed was a branch in its role as evidence; the content was safe (finding 5). Second, in the incidents the "live consumers" are operations of one tool reading references. The Architect warns: "We must not accidentally design a distributed worktree manager and call it a domain architecture" ([notes][notes]). Third, keeping is not always safe, so a concern framed only as "do not retire too soon" covers one of two errors (WP2 9.6; #7956).
30. **Plainly.** Established: Core asks about preservation and, save one case, not about need, and two incidents followed. Supported by reasoning and by a few observed cases: deliberate retirement is one of several ways a required thing stops being available. Hypothesis: that the missing need-question is the general cause of retirement defects, and that the wider concern has a home in the domain. Not supported: that it explains the execution layer's defects at large. *Corrected: see the note at the top of this page.*

### E. Incident-to-guarantee correlation

31. One row per incident or closely tied group. "Bears on" gives the section B item. "Classification" is the reporting researcher's, not this report's. "Lifetime hypothesis" is the adviser's principal hypothesis, that the implementation conflates the lifetimes of undertaking, environment, contribution, evidence and dependencies. The cell contents are **[OBSERVATION]** of the cited findings, except the last column, which is **[INTERPRETATION]** drawn from the reporters' own assessments.

| Incident | Guarantee violated | Stated where, or "implied, not stated" | Bears on | Classification by the reporter | Status at `831a3271`, and how verified | Does the lifetime hypothesis explain it? |
|---|---|---|---|---|---|---|
| #7300 | A consolidation never loses a committed coordination-branch commit while reporting success | Stated by the fix's test; before it, a named residual of an Accepted Core ADR (WP1b 2) | B6 | Interaction-related (WP1b 8) | Fixed on `main`, unreleased; one test and a probe run by WP1b; original loss not reproduced (WP1b 5) | Partly, and disputed. WP1b 29: "Mostly counterevidence", a race. Relayed section 6 counts it as support |
| #7940 | The same, through the second entry point | Implied by the above | B6 | Not classified. WP5 row 6: a second implementation the fix did not cover | Closed by a later change; presence of its commit only (WP1b 6). Not verified at baseline | No. Two implementations of one decision (relayed section 6) |
| #7935, #7944 | None reported broken; recorded limits of the #7300 proof | Not applicable | B6, B7 | Unresolved. Residuals, open (WP1b 6); #7944 says it is not a regression (WP5 row 5) | Open on 2026-12-07 (pages summarised). Not verified at baseline | Unresolved |
| "D1" | A refusal names a repair that clears it | Stated: refusal text and Core guide (WP1b 15) | B10 | Local (WP1b 15) | Open; reproduced by probe, one fixture (WP1b 11) | No. Wrong text over an untested path; a question of who owns a document (WP1b 30) |
| "D2" | An abort never overwrites a commit someone else added | Stated: Core guide (WP1b 16) | B6, B9, B10 | Interaction-related (WP1b 21) | Open; reproduced by probe, one sequence (WP1b 17) | Partly. Its existence is a plumbing gap; its worsening came from one reference serving as evidence and as retention (WP1b 31). *Corrected: see the note at the top of this page.* |
| #7956 | `archive reclaim` works on a Mission consolidated with its coordination branch kept | Implied by an existing test fixture (WP1a table F) | B7, B9 | Interaction-related regression, resolved (WP1a 27) | Fixed on `main`, unreleased; read only, tests not run (WP1a 23) | Partly. One reference with two readers (WP1b 32). Nothing was retired too soon; it refused to release |
| #7954, #7955 | None of the vertical's guarantees | Not applicable | None | Ordinary (WP1b 32) | Fixed with #7956; read only | No. A process budget and a test stub |
| #7881 | A dry run does not refuse a landing the real run makes, for a fully cancelled lane | Implied, not stated; the guide disclaims it in general (WP1a table F) | B1, B4, B10 | Local, with an interaction as trigger (WP1a 25) | Fixed, unreleased; test run by WP1a passed (WP1a 10) | No. An ordinary missed case (WP1a counterevidence). The absent branch was never created (WP1a 8). *Corrected: see the note at the top of this page.* |
| #7936 | An operator-cancelled, never-claimed work package can be accepted without leniency | Implied; an Accepted Core ADR exempts cancelled work (WP1a table F) | B1, B8, B10 | Ordinary: a rule that ignored one status (WP1a counterevidence; WP6 8.4) | Fixed, unreleased; read only | No |
| #7931 | No cleanup step destroys a lane that a live lane depends on, nor its recovery reference | Stated only after the incident: operator ruling of 2026-11-29 in a test header (WP1a 18) | B3, B4, B9 | Interaction-related (WP1a 26) | Fixed for pull-request-mode accept, unreleased; unit tests run by WP1a; end-to-end test not run (WP1a 19) | Yes, for its core: "Its commits are safe" and "nobody needs to read it" were one condition (WP1a, in favour; WP5 link L1). Caveat: the fix separated no lifetime (WP1a counterevidence) |
| #7931, second guarantee; #8011 | A refusal names a recovery whose source exists | Stated in the refusal text (WP1b table G); otherwise implied | B5, B10 | #7931: as above. #8011: not classified; existing behaviour of the cancel hook (WP5 row 13) | Text unchanged at baseline; the path to it through accept is closed (WP1a table F). #8011 open; hook present in code; not run (WP1b 27) | Yes. The reference's life follows its own lane's work packages while others need it later (relayed section 6; WP1a 16) |
| #7941 | Accept and consolidate judge the same lanes | Stated in the fix (WP1a 21) | B4, B8 | Local consequence of the #7931 fix (WP1a 27) | Fixed, unreleased; test run by WP1a passed (WP1a 21) | No. A shared rule with two inputs (WP1a counterevidence) |
| #8009 | An accepted Mission can still be consolidated | Implied at baseline; stated by an operator ruling of 2026-12-07 (WP1b 28; page summarised) | B4, B8, B9 | Interaction-related, with an unreconciled contract behind it (WP1b 28) | Open; by reading only; sequence not run (WP1b 23). WP6 7.3 could not judge it from Core | Yes, with a counter-reading: the missing thing was a recorded fact about how the Mission lands (WP1b 33). *Corrected: see the note at the top of this page.* |
| #8010 | A lane held for consolidation stays until consolidation has run | Implied, not stated (WP1b table G) | B4, B9 | Not classified; its author calls it speculative (WP1b 27) | Open; rule present in code (re-read); removal not reproduced | Unresolved. Yes if reproduced: a decision record read as permission (WP1b 35) |
| #7887, #7929, #7930: cross-Mission isolation | Landing one Mission never changes another Mission's records | Stated as guarantee G4 of the relayed findings (relayed); in Core, by the fix's changelog only | B2, B6 | WP5 row 14: one defect with several routes. WP6 8.4: ordinary. Relayed: a defect of scoping by ownership | Fixed per changelog fragments (re-read); not run by anyone. The gate judges status files only. Relayed: residuals remained at `538f41cf`; not checkable | No. "It is not a lifetime problem" (relayed section 6); no report disputes that |
| Relay-only cases: the orchestrator interface deleting a branch without recording the landing; an abort clearing the only stored copy of recovery identifiers; upgrade commits on a lane | Parts of the relayed G1 | Relayed only | B6, B9, B10 | Relayed as "retired while still needed" | Observed by the relay's writer at `538f41cf`; not verified by any researcher | Relayed: yes for the first two. Not checkable |

32. **[INTERPRETATION]** Reading the table by its last column. Of sixteen rows, the reporters' own assessments give "yes" for three (#7931, its recovery reference with #8011, #8009), "partly" for three (#7300, "D2", #7956), "no" for seven, and three unresolved or uncheckable. The "yes" rows are one family: the lane branch and its recovery reference as read by later operations. This is a count of rows in one table, not a rate. *Corrected: see the note at the top of this page.*
33. **[INTERPRETATION]** Reading it by its third column. Of the guarantees that were violated, only those of "D1", "D2" and the second guarantee of #7931 were stated before the incident, and all three are statements about recovery. #7300's was a named residual. The rest were implied, or were first stated by the fix or by an operator ruling. This agrees with Wayfinder's own finding that for its interactions "Guarantees are borrowed, not specific" ([interaction semantics][ix]). *Corrected: see the note at the top of this page.*

### F. What was left out, and why

34. **[INTERPRETATION]** Left out for want of evidence in the sibling reports, not because they are judged unimportant.
    - Commissioning an undertaking, asking what applies, and governance changing under work in flight (interactions 1 to 3). No incident or Core mechanism in the reports bears on them. WP2 7.7 notes only that a governance change is a case of a changed criterion.
    - Referring a decision to an authority holder (interaction 5) as an interaction of its own. Operator rulings appear in three incidents, but no report studied how a referral is made or fails.
    - Readouts and notifications (interaction 7) beyond forecast and refusal.
    - Selection, synthesis, supersession and transfer of custody as capabilities of their own. They rest on constructed scenarios and unsourced illustrations only (WP4 scenarios 4, 5, 8; WP2 4.7). They are recorded as limits in B5, B6, B8 and B9.
    - Process budgets, test doubles, runner images and upgrade behaviour (WP5 14). They are causes of reported failure, not collaboration guarantees.
    - Harness adaptation, Charter and the Events responsibility. No sibling report assessed them.

## Counterevidence and limits

- **[INTERPRETATION]** This inventory is second-hand. Its observations are readings of sibling findings, and it inherits their limits: issue pages read through a summarising tool; "D1" and "D2" shown in one fixture each; #8009, #8010 and #8011 verified by reading only; shallow history; nothing run by WP5 or WP6.
- **[INTERPRETATION]** The inventory is drawn from one implementation on one workspace provider. Every observed guarantee in section B is either Git-specific as worded or has a non-Git meaning supplied by this researcher's interpretation. The non-Git side rests on WP2's unsourced illustrations and WP4's constructed scenarios. Neither is field evidence.
- **[INTERPRETATION]** Strongest counterevidence to treating the inventory as a map of missing responsibilities. WP6 2.1 to 2.7 show that Core already keeps apart contribution from environment, evidence from environment, approval from integration, terminality from acceptability, claim from workspace creation and retention from removal. The conflations found "cluster on one seam: the availability of an upstream lane *branch* to later readers" (WP6 counterevidence). Every item has some realisation in Core or in human practice. For B3 (ordering), B7 (what review approved), B8 (the gate) and B9 (content safety) a sibling report calls it adequate within a scope (WP6 3.1 to 3.5). B11 was not assessed by any report.
- **[INTERPRETATION]** A conflicting source remains. Core's own recovery assessment gives several of these mechanisms a remove or replace disposition, on a different premise (WP6 counterevidence). This report adopts neither view.
- **[INTERPRETATION]** The eleven items are a selection, and the selection shapes the result. B10 groups forecast, refusal and recovery because they share a consumer; another researcher could split them. B4 and B9 could be merged, which would pre-judge section D.
- **[INTERPRETATION]** The mapping of items to Wayfinder's eight interactions, and the readings of forecast and refusal as Signals and of a recovery as a Signpost, are this report's. The pages they map to are candidates.
- **[INTERPRETATION]** Where WP2 and WP4 disagree, this report records both and does not settle it: whether the five are things or roles (B5, B7); whether selection is a disposition or a decision about a set (B8); whether a common core of "consolidation" exists (B6).
- Not verified by this researcher: any behaviour by running; any issue page; the relayed findings; the draft change for #8009. Re-read at `831a3271` only: the two call sites of the cancelled-dependency predicate; the absence of the foreign-commit list from the rollback module; the prune's release rule; the acceptance freshness rule; the eight obligations; the changelog fragments for #7887, #7929 and #7930. *Corrected: see the note at the top of this page.*

## Open questions

1. **[RECOMMENDATION]** For each guarantee in section E that was only implied, establish whether the Architect regards it as intended. Four were first written down by a fix or a ruling (#7300, #7931, #7941, #8009).
2. **[RECOMMENDATION]** Look at who owes continued availability to whom, and whether that is a commitment between authorities (WP2 4.2, 9.7), before deciding whether it is a concern of work context, of operational coordination, or of neither.
3. **[RECOMMENDATION]** Examine the failure rows of B1, B2, B4 and B7 against the open failure rows of Wayfinder's interactions 4 and 8. The incidents give concrete cases for "declining and withdrawing" and for "unmet need".
4. **[RECOMMENDATION]** Test B11 against a real case. No report has evidence on fulfilment in this vertical.
5. **[RECOMMENDATION]** Check the non-Git meanings given in section B against a real case from another application domain before any is worded as a guarantee (WP4 14 makes the same request).
6. Is integration an interaction between domains at all? None of the eight existing interactions covers it (finding 1, item 6).
7. Is a recovery statement a guarantee that someone owns? All three guarantees stated before their incident are of this kind (finding 33), and no source says who answers for them.
8. Unresolved between WP2 and WP4: things or roles; selection; the common core of consolidation.

## Sources read

| Source | Revision | Read for |
|---|---|---|
| [Commission][commission], sections 2 (DA-08, DA-10, DA-12, DA-14, DA-17, DA-18, DA-20, DA-21), 4 and 5 | Wayfinder working tree, branch `cartography/domain-architecture`, 2026-12-07 | Assignment, distinctions, limits |
| [Supporting material][notes] | Wayfinder working tree | The vertical; control flow and dependency structure; evidence applicability; the worktree-manager warning |
| Researcher common brief | Wayfinder working tree | Labels, constraints, format |
| [WP1a][1a], [WP1b][1b], [WP2][2], [WP4][4], [WP5][5], [WP6][6] | Wayfinder working tree, in full | Evidence base |
| [Relayed findings][R] | Wayfinder working tree, in full | Relayed evidence; not checkable |
| [Interaction semantics][ix]; [glossary][gl] | Wayfinder working tree | The eight interactions; Guide, Signpost, Signal, Guard; exploratory terms |
| Core [`consolidation/reconciliation_kernel.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/consolidation/reconciliation_kernel.py#L212), [`acceptance/__init__.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/acceptance/__init__.py#L2297), `consolidation/reconciliation_canceled.py`, `consolidation/rollback.py` (search only) | `831a3271` | Call sites of the cancelled-dependency predicate; absence of the foreign-commit list from the rollback |
| Core [`workspace/landed_worktrees.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/specify_cli/workspace/landed_worktrees.py#L485) lines 485 to 489; [`runtime/next/runtime_bridge_io.py`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/src/runtime/next/runtime_bridge_io.py#L1007) lines 1007 to 1021 | `831a3271` | The prune's release rule; the acceptance freshness rule |
| Core [ADR 2026-11-06-1](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/adr/4.x/2026-11-06-1-a-destructive-git-operation-discharges-named-proof-obligations.md#L55), lines 53 to 66 | `831a3271` | The eight obligations |
| Core changelog fragments [`7887.fixed.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/changelog/unreleased/7887.fixed.md) and [`7929.fixed.md`](https://github.com/open-kitty/spec-kitty/blob/831a32710f591b9620091d799cbade1046bcab43/docs/changelog/unreleased/7929.fixed.md) | `831a3271` | The cross-Mission isolation case and the limit of its gate |

[commission]: https://github.com/open-kitty/wayfinder/blob/main/docs/context/architect-response-2026-12-07-cartography-and-independent-lives.md
[notes]: https://github.com/open-kitty/wayfinder/blob/main/docs/context/architect-notes-2026-12-07-independent-lives-supporting-material.md
[ix]: https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/interaction-semantics.md
[gl]: https://github.com/open-kitty/wayfinder/blob/main/docs/context/glossary.md
[1a]: ./wp1a-incidents-7931-7881.md
[1b]: ./wp1b-incidents-8009-7300.md
[2]: ./wp2-semantic-distinctions.md
[4]: ./wp4-scenarios-and-counterexamples.md
[5]: ./wp5-causal-investigation.md
[6]: ./wp6-existing-realisations.md
[R]: ./relayed-release-assurance-findings.md
