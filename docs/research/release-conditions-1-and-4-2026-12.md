---
okf_version: "0.2"
title: ADR-0007 release conditions 1 and 4, recovered
description: "The wording, rationale and standing of ADR-0007's release conditions 1 and 4, the discrepancy with Charter #804, and a proposal for the Architect's ruling. Decides nothing."
doc_status: draft
updated: 2026-12-20T00:00:00Z
type: Context
kind: Reference
tags: [research, release, adr-0007, charter, forward-bearings, open-questions]
related:
  - research
  - adr/0007-core-executes-work-and-consumes-established-governance
  - adr/0011-product-composition-provisioning-and-the-core-4-0-0-boundary
  - context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers
  - plans/open-decisions
---

# ADR-0007 release conditions 1 and 4, recovered

*Research evidence and a proposal, 20 December 2026. It decides nothing.
It does not record either condition as met: that is the Architect's to
rule. It adds no release commitment.*

## Why this record exists

The Forward Bearings disposition of 20 December 2026, section 3, as the
Custodian Lab dispatcher relayed it: "Recover the exact wording, rationale
and current standing of ADR-0007 conditions 1 and 4. Reconcile the
discrepancy between Wayfinder and Charter #804. Do not infer an additional
release commitment from an outdated or ambiguous decision record." The
disposition reached this session by relay; it is recorded as a
[source record](../context/architect-disposition-2026-12-20-forward-bearings.md).

Two returns of Operation Forward Bearings raised the matter:

- **Wayfinder's.** Condition 4 is the one condition that could become a
  4.0.0 gate by implication (`kitty-ops/forward-bearings-2026-12-20-findings.md`,
  recommendation 1, branch `ops/forward-bearings-wayfinder` at `e65a31b`).
- **Charter's.** "ADR-0007's release-conditions table shows condition 1
  as 'Not met', but #804 recorded it met on rc.6 with Open Packs v0.2.1.
  One of the two records is now wrong, and Core's release check will read
  Wayfinder" (spec-kitty-charter, branch `ops/forward-bearings-charter`,
  `.kittify/evidence/01MA96SN1XXXD6PHQYGKEXKQN0/forward-bearings-charter.md`,
  at `2a46fb94`; evidence, not intended architecture).

## 1. Wording

[ADR-0007](../adr/0007-core-executes-work-and-consumes-established-governance.md#release-conditions),
*Release conditions*. The text is unchanged since it was merged with pull
request 63 (merge commit `b11e4bd`, 17 December 2026).

| # | Condition | Whose | State, as recorded |
|---|---|---|---|
| 1 | "A Charter release that reads the packs it is released with, with a contract version that identifies its contract" | Charter | "Not met. The research found none" |
| 4 | "A route for a project's own governance material into Charter" | Charter and Core | "Not met. Core's project-local pack was refused at registration" |

The table opens: "Outstanding. None is decided by this record, and the
release decision is [the Architect]'s."

## 2. Standing

*Observation*, from ADR-0007 itself:

- **Whose words.** The record's table of voices attributes "the release
  conditions as a list" to the research session's interpretations, not to
  the Architect or the delegate.
- **What the acceptance covers.** The acceptance of 16 December 2026
  covers Decision sections 1 to 5 and section 7. It "does not establish …
  that the release conditions are met". The record's table of kinds gives
  release conditions the authority "Not decided here".
- **What the endorsement says.** The delegate's endorsement says only
  that it "does not establish … that the six outstanding release
  conditions have been fulfilled"
  ([response](../context/delegate-response-2026-12-16-saving-grace-sg6.md),
  section 1). It does not adopt the list.
- **What ADR-0011 says.** [ADR-0011](../adr/0011-product-composition-provisioning-and-the-core-4-0-0-boundary.md),
  section 7, Proposed: "The conditions table is not restated; whether each
  is met is still for qualification."

*Interpretation.* The six conditions are a research session's list of
what would have to be true before a release embodies ADR-0007's
direction. They are not an architectural decision, and not a release
commitment. The Architect's own statement of what Core 4.0.0 must
demonstrate is A2 of the
[answers of 19 December 2026](../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md):

> Standalone undertaking execution without requiring an active external
> service. Governed undertaking execution against an actual released
> Charter service. A documented and qualified consumer journey for
> connecting Core to Charter.

## 3. Rationale and origin

**Condition 1.**

- **Origin.** The Bring Down the House extension, section 8, *Release
  qualification, for the 4.0.0 question*: "A Charter release exists that
  reads the packs it is released with, and its contract version
  identifies its contract"
  ([extension](./operation-bring-down-the-house/extension.md#8-transition-installation-and-release)).
- **Rationale.** ADR-0004 A4 frees Charter and Open Packs from
  compatibility with rc9. ADR-0007 reads A4 so: "It is why a release that
  embodies the replacement needs a Charter release that reads the packs it
  ships with."
- **Evidence then.** "The latest Charter release cannot read current Open
  Packs or Core's pinned pack" (*Evidence*, at release
  `service-v0.1.0-rc.3`), "Demonstrated on one release".

**Condition 4.**

- **Origin.** The same section of the extension. Core's project-local
  pack, `.kittify/charter-packs`, was refused by Charter at registration
  with 13 faults; Charter #452 records the refusal.
- **Rationale.** A governed project must be able to keep the governance it
  authored itself. In the governance-transfer research this is G-3, "A
  project keeps the governance it authored itself", marked "ADR-0007
  release condition 4. Not met"
  ([proposal](./governance-responsibility-transfer-2026-12/proposal.md),
  section 2).

## 4. Current state (evidence)

**Charter #804.** Read first-hand by the Custodian Lab dispatcher through
the GitHub API on 20 December 2026, and relayed to this session. This
session did not read it.

- **The issue.** Its body quotes ADR-0007: "A Charter release that reads
  the packs it is released with", which "is still not met. No published
  Charter service release reads current Open Packs (v0.2.1 is the latest
  Open Packs release, 2026-12-17)." It asks: "When a release is
  published, verify that it reads the current Open Packs release, and
  record which one." The dispatcher routed it on the Operator's approval
  on 18 December.
- **The closing comment.** Comment 7878230681, 20 December 01:26 UTC,
  Op `01MA8GRH`: "Verified: the published service-v0.1.0-rc.6 reads the
  current Open Packs release, v0.2.1".
  - The published jar was checked against `SHA256SUMS` and run on Temurin
    25.0.5. `/info` reports `serviceVersion` 0.1.0-rc.6, `contractVersion`
    0.2.0-rc.6 and `packsContractVersion` 0.1.0-rc.3.
  - All 19 v0.2.1 archives were checked and placed, the seven built-in
    ones placed only. Pack-doctor found 0 violations.
  - Offering, activation and read calls answered as expected, including
    the software-dev specify context and the foundation `research` Mission
    Type.
  - Verdict: "The condition of Wayfinder ADR-0007, 'a Charter release that
    reads the packs it is released with', is **met** by
    service-v0.1.0-rc.6 with Open Packs v0.2.1. Closing as completed."
  - Stated as not covered: runtime registration; Open Packs `main` beyond
    v0.2.1; platforms other than Linux x64, which are covered per platform
    by the release's jar-journey jobs.
- **Its standing.** The verdict is a Charter session's own judgement,
  closed under the Operator's account. It is not an Architect ruling, and
  this page does not adopt it.
- **Earlier on #804.** Comment 7875360932 (19 December, Op `01MA7Z6A`) is
  the install-journey analysis. It is "analysis, not a decision".

**Condition 1, first half: reads current packs.** #804 records a check
that answers it on rc.6 with Open Packs v0.2.1, the release it names.
Charter's Forward Bearings return reran the jar with the same result
(at `2a46fb94`).

- **Interpretation.** "The packs it is released with" assumes that
  Charter is released with packs, which it is not. #804 reads the phrase
  as "the current Open Packs release", which is reasonable.

**Condition 1, second half: a contract version that identifies its
contract.**

- **Interpretation.** #804's closing comment did not judge this half, but
  it records that rc.6 reports `contractVersion` 0.2.0-rc.6. Whether a
  reported pre-release version is the "contract version that identifies
  its contract" the condition meant is not settled here.
- Who owns it, D-11, is "proposed as Charter's, for the Architect to
  confirm" ([register](../plans/open-decisions.md#adr-0007s-undecided-list-and-the-governance-transfer-questions)).
- Charter's return reports a breaking contract fix still pending: #796, 12
  route collisions, "4.0 GA milestone". Core pins Charter by tag, commit
  and SHA-256 (Charter ADR-0021 D2, as that return cites it).

**Condition 4.**

- On 18 December 2026 the Architect ruled that incumbent governance is
  re-authored as pack material, not salvaged. Confirmed as the Architect's
  at the landing of pull request 74.
- The research record then observes: "the route exists. Project authors
  sort and re-author the material … Charter registers `org` and `project`
  packs … Charter #452 refused Core's *incumbent-format* project pack …
  re-authoring removes that cause"
  ([proposal](./governance-responsibility-transfer-2026-12/proposal.md#97-incumbent-governance-is-re-authored-not-salvaged-18-december-later),
  section 9.7).
- What remains, as reported:
  - registration is off by default (`charter.registration.enabled`);
  - the foundation pack, being `built-in`, can be placed but not
    registered (Charter #773; the ADR-0065 D3 review asked for by B5);
  - no user-facing journey for a project pack is qualified.

  None of these is a missing route for a project's own material.
- Saving Grace leaves the re-authoring of Core's own governance "outside
  this Mission" (Core, `kitty-specs/core-consumes-only-01MA3P9W/spec.md`,
  Assumptions, at `67324b32`; evidence).

## 5. The discrepancy

*Interpretation.* Neither record is wrong about what it observed.

- **What each record observed.** ADR-0007's *State* column records the
  state found by the research at rc.3 on 16–17 December. #804 records
  rc.6 on 20 December, and its verdict is a Charter session's judgement.
- **Why the column will not update itself.** The column sits in an
  Accepted ADR, which is immutable under ADR-0001. It is a dated snapshot,
  not a status that tracks releases.
- **The risk.** A reader takes the snapshot as current, or takes the list
  as a release gate. The disposition names this: "Do not infer an
  additional release commitment from an outdated or ambiguous decision
  record."

## 6. Proposal, for the Architect's ruling

*Proposal only.*

**P1. A2 states the 4.0.0 gate. The six conditions are not release
commitments.** They stay in ADR-0007 as written: a research checklist that
evidence may be read against. The same disposition also makes a confirmed
defect that silently loses user work in a supported 4.0.0 consumer
journey a consequential release defect; P1 concerns the six conditions
only. That needs no change to ADR-0007, and
ADR-0011 section 7 already reads so.

**P2. Condition 1.** The same disposition, section 3, as relayed: "A
pinned, published Charter release candidate is acceptable for qualifying
Core 4.0.0. The qualification must exercise the actual released artefact
and intended consumer journey rather than only a development build."

- **The reading half.** Under A2 it is part of "Governed undertaking
  execution against an actual released Charter service". It is
  qualified there, by Core's #8334 journey against the release Core pins,
  not by a separate condition.
- **The contract-version half.** It is not named by A2. It is proposed
  not to gate 4.0.0, because Core's pin identifies the contract it
  consumes. It stays with D-11.
- **Recording "met".** #804's verdict is evidence for the reading half on
  rc.6. Recording the condition as met is for the Architect, and not for
  this page or for #804.

**P3. Condition 4.** It is not named by A2 and is proposed not to gate
4.0.0.

- **Why.** The route exists in mechanism (section 9.7). Re-authoring a
  project's material is the project's work. Neither of A2's journeys,
  standalone or governed against a released Charter, needs a project's
  incumbent material.
- **What stays open, as Charter's.** Whether registration is on by
  default, and #773.

**P4. Where a ruling would be recorded.** In ADR-0011 before its
acceptance (section 7, the row for ADR-0007's release conditions), or in a
source record if ADR-0011 is accepted first. Not in ADR-0007, and not on
this page.

## 7. Questions for the Architect

1. Is A2 the whole of the Core 4.0.0 gate, so that ADR-0007's six
   conditions are a research checklist and not release commitments (P1)?
2. Condition 1. Is its reading half qualified through A2's governed
   journey on the pinned Charter release, and does its contract-version
   half stay off the 4.0.0 gate (P2)?
3. Condition 4. Does it stay off the 4.0.0 gate (P3)?
4. Where is a condition recorded as met, and by whom (P4)? Charter's
   return asks the same question (its question 5).

## Limits

- **Charter #804** was not read first-hand by this session. Its text comes
  from the dispatcher's relay of 20 December (read through the API), and
  from Charter's Forward Bearings return at `2a46fb94`. Both agree.
- **Nothing was run.** The rc.6 reading is Charter's observation, not
  this session's.
- **History.** Wayfinder's history in this checkout is shallow. The
  wording was taken from the merge commit of pull request 63 (`b11e4bd`)
  and from `main` at `01ab24c`, and the two are identical.
- **Who wrote this, and how independent it is.** One session prepared it:
  the session that wrote Wayfinder's Forward Bearings return, which raised
  condition 4. It is therefore not independent of that return's framing.
  No other reviewer read it.
