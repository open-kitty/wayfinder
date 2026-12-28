---
okf_version: "0.2"
title: "Constraint-aware delivery: two accounts compared and checked"
description: "What two dispatchers said limited delivery on 27 and 28 December 2026, what held up at source, where they differ, and where each point belongs. Evidence, not guidance."
doc_status: draft
updated: 2026-12-28T00:00:00Z
type: Context
kind: Reference
tags: [research, delivery, assurance, coordination, evidence]
related:
  - research
  - research/constraint-aware-delivery-2026-12/testimony
  - research/common-ground/mechanisms-and-models
  - context/architect-disposition-2026-12-28-constraint-aware-delivery
  - context/core-s1b-alpha-questions-2026-12-28
  - plans/open-decisions
audience:
  - profile: architect
    guidance_text: Which reported causes survived a check, which did not, and the questions left for you.
  - profile: kitty-maintainer
    guidance_text: The public evidence behind two accounts of slow delivery, with its gaps.
agent:
  priority: 0.2
---

# Constraint-aware delivery: two accounts compared and checked

*Research evidence. Not architecture, not guidance and not a decision.*

**In short.** Two dispatchers, each coordinating many agent sessions, were
asked what limited their delivery. One named the Operator's decisions, the
other large integration batches. Both said that writing the changes was not
the limit. The [accounts](./testimony.md) cover about two days, one
coordinator each, and were asked for, so they show what the dispatchers could
recognise when prompted. A check of the public record corrected several of
their figures.

## What the check at source found

Read on 28 December 2026, about 16:15 UTC. Wayfinder was read through the
GitHub API. Core was not open to this session's API access, so its public web
pages were read by a page-reading agent, which is weaker evidence. A pull
request's own description is a claim, marked *stated*.

| Claim | Finding |
|---|---|
| Core [8626](https://github.com/open-kitty/spec-kitty/pull/8626) held 356 commits | **Not reproduced.** It landed as 3 commits after its history was cleaned (`965f1a20`). An earlier head, `25722c99`, was 353 commits ahead of the base it was compared with. |
| It was merged over its checks | **Confirmed.** By the Operator's decision, with 49 checks pending and none red (*stated* in the landing comment). They completed afterwards. |
| Three pull requests moved within minutes | **Confirmed as movement, not landing.** 8627, 8628 and 8629 were updated within about three minutes. None had merged when read. |
| The override left four known findings | **Partly.** The review lists more than four open points. "Four" fits if it means three fail-open paths and one process-cleanup defect. |
| [8627](https://github.com/open-kitty/spec-kitty/pull/8627) and [8628](https://github.com/open-kitty/spec-kitty/pull/8628) retire checks and recover what they guaranteed (the commission's illustration) | **Stated by both, landed by neither.** 8627 keeps "no removed command is registered again", with a planted violation. 8628 adds two direct tests in place of the goldens. |
| The goldens "caught none of four planted defects" (Lab) | **Not established.** 8628's own table credits other tests with two and says nothing existing caught the other two. An [earlier trial](../../context/core-s1b-alpha-questions-2026-12-28.md#the-candidates) found that the goldens did catch stray files left by four refusals, which 796 other tests missed. 8628's page does not mention that gap; its code was not read. |
| 8627 to 8630 depended on 8626 | **Confirmed for 8627, 8628 and 8630.** 8629 needed a rebase. It retires nothing. |
| The timing recapture: about 3,100 lines, failing since at least 19 December, for at most 2.5 minutes (Cloud Kitty) | **Partly** ([8633](https://github.com/open-kitty/spec-kitty/pull/8633), a draft). The lines and the failures hold: all 25 daily runs visible had failed, back to 4 December. The 2.5 minutes leaves out one module, for which the draft gives about 8.7 minutes over the mean now and 12.9 under the simpler split. All are projections. |
| CI takes 11 to 41 minutes; consolidation shards about 27 | **Not reproduced.** Nine completed runs, picked for convenience, took 1 to 47 minutes. Shard times were not readable. |
| The curation review overturned 15 of 71 "ready" calls | **Confirmed**, with a limit: they were moved to "ready after a small fix", not found unfit ([method](../curation-publish-pass-2026-12/README.md)). |
| 40 of 60 re-records were not required | **Confirmed** ([record](../../context/core-s1b-alpha-questions-2026-12-28.md)), for analysis-staleness records. |
| #181, #182 and #183 conflicted on shared hubs | **Consistent.** All three changed the changelog hub, the Context hub, the source records and the navigation. |
| Work ordered too early needed #184 (Lab) | **Consistent.** #184 brought a design article into line with research that landed after it. This is an ordering cost, not a file conflict: the commission's summary, which put it down to shared hubs, was wrong. |
| Wayfinder's required review is bypassed on every pull request (Lab) | **Confirmed** for eight merged ones: no GitHub review, and an Operator-confirmed bypass recorded on each. The Architect's answer on [#11](https://github.com/open-kitty/wayfinder/issues/11), "Keep 1 and the bypass", is [recorded here](../../context/architect-decisions-2026-12-28-required-review-and-merge-authority.md). |
| Permission to retire checks is in Core's contributor guide and DIRECTIVE_056 | **Half confirmed.** The guide says "Retire completion checks". The direction behind the directive keeps mandatory checks in force until changed; reading it as a permission to retire is interpretation. |

**Contrary evidence, from the accounts themselves.** The Lab reports that
work split across repositories (the Doc Kitty slices, six adoption pull
requests and four licence ones) ran side by side "with almost no
interference". That speaks against limiting work in general; the reported
clashes were on shared surfaces. Cloud Kitty reports that re-checking code
after each history rewrite "caught nothing today", and keeps it because it is
cheap.

**Not checkable here, so testimony only:** messages up to two hours late,
conflicting rulings by two routes, the lander's idle time, how long items
waited for the Operator, and the effect on parallel work in other
repositories.

## Debt taken on at landing, and its resolution

Two separate facts. A merge shows neither that a finding was wrong nor that it
was fixed.

- **Taken on.** 8626 landed with known open findings. One, R1, is a security
  path that fails open, described on its own pull request. The review that found it did its work.
- **Resolved, as read at about 16:15 UTC: nothing found merged.** R1's fix
  ([8637](https://github.com/open-kitty/spec-kitty/pull/8637)) was an open draft with checks unfinished. The other
  two fail-open findings ([8639](https://github.com/open-kitty/spec-kitty/pull/8639), [8641](https://github.com/open-kitty/spec-kitty/pull/8641)), the
  process clean-up ([8642](https://github.com/open-kitty/spec-kitty/pull/8642)) and the missing decision record
  ([8640](https://github.com/open-kitty/spec-kitty/pull/8640)) were drafts too. Three further points were filed as
  issues 8634 to 8636.
- **`main` after the merge.** The main test workflows for that commit were
  cancelled when a newer commit arrived, so it has no complete result of its
  own.

This page is not kept up to date. The pull requests hold the current state.

## Where the accounts agree and differ

| | Custodian Lab | Cloud Kitty |
|---|---|---|
| What limited delivery | The Operator's decisions, confirmations and tags | One large integration batch, then CI, then the Operator's confirmation |
| What wasted effort | Clashing edits to shared hubs, work ordered too early, crossed messages | Dependent stacks, repeated CI, evidence lost at each rebase |
| Review that paid for itself | The curation review; the gap found in review of #187 | The review that found R1 |
| What they would try | Admit work at the pace of the Operator's queue | Keep one or two ready contributions; limit only overlapping ones |

*Interpretation.* The accounts agree on three points: implementation was not
the limit, opposed review was worth its cost, and capacity may be left idle.
They do not agree on the constraint, and Cloud Kitty saw it move twice in
a day. That supports looking again at each milestone. It does not support
naming one permanent constraint.

*Other explanations.* Both dispatchers judged their own work. The Operator was
present for nearly all of the Lab's window, so "decisions are the limit" may
describe an unusually decision-heavy pair of days. A large batch and a scarce
decision can also be the same delay seen from two sides.

## Where each point belongs

| Point | Already covered | Added on 28 December |
|---|---|---|
| The constraint may move; three kinds of cost | Legitimate verification against debt ([research programme](../../plans/research-programme.md#mechanisms)) | [CG-MEC-021](../common-ground/mechanisms-and-models.md#cg-mec-021-assurance-bottleneck-migration) |
| Evidence that stops applying | [Historical evidence and current applicability](../../architecture/domain/decisions-and-operational-history.md#historical-evidence-and-current-applicability); SA-2 | [CG-MEC-022](../common-ground/mechanisms-and-models.md#cg-mec-022-assurance-depreciation), a name and a distinction |
| Landing in parts; approval on a changed base; the landing fact | [SA-1 to SA-3](../../plans/open-decisions.md#questions-from-core-s1b-α), unchanged | Nothing |
| Three kinds of adaptability; the dispatcher's trial | Partly: Open Packs' [`cloud-session-dispatch`](https://github.com/open-kitty/open-packs/blob/d62f6a765c7a60f15ab2d0adab1b1b80b43ce98f/packs/internal/procedures/cloud-session-dispatch.procedure.yaml) already caps runners per repository and says never to put two on "the same file family at once" ([read by Crossroads](../operation-crossroads-2026-12/orchestration.md)) | The [source record](../../context/architect-disposition-2026-12-28-constraint-aware-delivery.md) and one Candidate habit. New: asking what limits the flow, and idling by choice |
| Standing authority for low-risk landings | In Wayfinder, only the Architect may instruct a merge | An [open question](../../plans/open-decisions.md#standing-authority-to-land-low-risk-changes); nothing granted |
| Late, crossed and duplicate messages | The [relay burden](../../plans/open-decisions.md#what-the-design-does-not-yet-answer), whose needs are not yet stated | Evidence there; [requirements deferred](../../plans/open-decisions.md#shared-operational-context-and-authority), for [#163](https://github.com/open-kitty/wayfinder/issues/163) (a shared canvas) and [#162](https://github.com/open-kitty/wayfinder/issues/162) (provisioning governance and authority) |
| Permission to retire a check is hard to find at the point of failure | [Q4 and candidate 6](../../context/core-s1b-alpha-questions-2026-12-28.md#what-the-check-at-source-found): "The gap is reach, not permission" | Nothing |
| Overriding known findings | [An override is an authorised decision](../../architecture/domain/organisational-domain.md#decision-authority); known defects that defeat the purpose are not acceptable ([principles](../../context/principles.md#delivery-and-preservation)) | The record above |
| Dispatchers recognising their own habits | Second Nature asks what a fresh dispatcher discovers | [CG-EXP-010](../common-ground/experiments-and-hypotheses.md#cg-exp-010-second-nature-fresh-dispatcher-qualification): prompted and unprompted judgement kept apart |

## Limits

Two accounts, each from the coordinator it describes, over about two days.
Nothing was timed. The check covered what is public and read no Core code. The
comparison should be looked at again after a stretch of ordinary delivery
before anyone generalises from it.

## The review performed

Three agent reviewers worked for the session that wrote this. In parallel, one
mapped the corpus and one checked the claims. The third then opposed the
draft. All were started by that session and are not independent of it.

The opposed review changed the result. It found that the draft tested claims
the accounts had not made, left out the Lab's evidence against limiting
parallel work, missed Open Packs' existing procedure, misread an earlier
study, and gave both dispatchers a proposal only one had made. The session
corrected all of these, and had the states of six Core pull requests read
again: none had merged. A second pass by the same reviewer also covered the
[deferred requirements](../../plans/open-decisions.md#shared-operational-context-and-authority)
and corrected how that entry stated decided architecture; those corrections
were reviewed again only by the lander's opposed review at landing.
