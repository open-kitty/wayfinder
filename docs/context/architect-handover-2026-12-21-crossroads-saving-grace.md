---
title: "Crossroads and Saving Grace: research context of 21 December 2026"
description: "Operation Crossroads opens by recovering the yardstick; a Saving Grace PR snapshot as evidence; Common Ground candidates; dispositions. Sections 1 and 4 confirmed first-hand."
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, handover, crossroads, saving-grace, core, common-ground]
authors:
  - The Operator
related:
  - context/founding-sources
  - context/architect-commission-2026-12-21-wayfinder-reconciliation
  - context/architect-handover-2026-12-21-keystone-consolidated
  - plans/open-decisions
---

# Crossroads and Saving Grace: research context of 21 December 2026

> [!NOTE]
> **Source record.** "Crossroads and Saving Grace — research context for
> Wayfinder reconciliation", dated 21 December 2026. Its standing line
> reads "confirmed commission direction plus labelled evidence. Research
> only; no implementation authority."
>
> **How it reached Wayfinder.** The Operator supplied it to the Cloud
> Kitty Root Dispatcher's session (`session_019C2Tk4FVcpEaNNTZmcgAVV`)
> with the [commission of the same day](./architect-commission-2026-12-21-wayfinder-reconciliation.md).
> The Root Dispatcher relayed its text by session message to the session
> that made this record (`session_019C2Tk5ocvaE42HzYaVq9jL`, Spec Kitty Op
> `01MACWECNXWFMSRZ57HXSTW22M`). No hash of the original exists. The text
> below is the relayed text, inside a fenced block so that its headings
> and diagrams stay as written; between the fences, with one trailing
> newline, it hashes to SHA-256 `e34f7d605b455be8a27f216dfd137630d6bf0221e7d1b13c005f3f449aeb19eb`.
>
> **Confirmation.** In the recording session on 21 December 2026, the
> Operator, who also holds the Architect role, answered a question
> asking whether sections 1 and 4 of this record are to be recorded as
> the Architect's direction or only as commission context for Operation
> Crossroads. The answer was "Direction, Decided".
>
> **Standing.** Sections 1 and 4 are the Architect's direction, which
> applies from the moment it is given
> ([glossary](./glossary.md#authority-and-architectural-knowledge)). Section 2 is evidence: a snapshot of Core pull request 8393 taken
> by [the Architect's delegate], "PR-reported changes, not independently
> tested here". Section 3 names research candidates, not guidance. The
> record authorises no implementation, publication or release gate. Not
> edited to track later decisions.
>
> **Where it is applied.** [Operation Crossroads on the
> roadmap](../plans/roadmap.md#operation-crossroads-the-yardstick-first);
> [definition-driven
> execution](../architecture/domain/operational-coordination.md#definition-driven-execution);
> the [Common Ground
> catalogue](https://github.com/open-kitty/wayfinder/blob/main/docs/research/common-ground/README.md)
> (section 3).

<!-- handover: begin -->
````markdown
# Crossroads and Saving Grace — research context for Wayfinder reconciliation

Date: 21 December 2026
Standing: confirmed commission direction plus labelled evidence. Research only; no implementation authority.

## 1. Establish the yardstick before assessment

The Operator endorsed K5's proposal to incorporate U1 into the opening activity of Operation Crossroads. Recover actual needs from representative undertaking journeys and determine the minimum expressive and execution semantics those journeys require before assessing surviving Core.

Compare two coherent options against the same grounded understanding: evolutionary adaptation of the surviving implementation; selective reconstruction using recovered intellectual and engineering capital. Do not use the historical Core implementation as the normative yardstick. Retain, adapt, compose, extract, replace, introduce or retire at the appropriate capability/asset level.

Crossroads remains conditional on Saving Grace landing. It is not a comprehensive new requirements programme, a successor FSM design commission or permission to implement. Recover Keystone, Clockwork, Event Horizon and existing Open Packs material first. Explicitly assess Core's FSM–Events entanglement, scope and implications for 4.0 release readiness; do not mistake previous scheduling assumptions for decisions about whether a resulting product works. Surface consequential release recommendations for Operator decision. Do not declare new release gates independently.

Preserve distinctions:
- operational reality and execution state;
- contribution completion and integration;
- undertaking fulfilment and authorised acceptance;
- lifecycle terminality and migration safety;
- applicable governance and availability of its provider;
- execution versus coordination and event recording;
- lifecycle legality versus record continuity and integrity;
- higher-level coordination versus individual execution and delegation.

Examples: research with no WPs; approved contributions awaiting integration; PR-landed work with stale administrative state; cancelled but unfulfilled undertaking; genuine active work. A merge is evidence of integration, not universal fulfilment. Assess which facts establish what; no universal files, machines, fields, roles or services are implied.

## 2. Saving Grace: direct PR inspection

[Core #8393](https://github.com/open-kitty/spec-kitty/pull/8393), inspected on 21 December 2026. Head at inspection: a277de478a2dd367d9821905ec9a7f8bf08bc231. Open, non-draft, mergeable; not merged at inspection. Refresh before relying on this snapshot. No independent CI or code qualification was performed by K4.

GitHub PR metadata at inspection:

| Metric | Value |
|---|---:|
| Changed files | 3,127 |
| Added lines | 78,099 |
| Deleted lines | 527,179 |
| Net reduction | 449,080 |
| Commits | 59 |

Repository-wide diff includes production, test, generated, documentation and history/evidence artefacts. Do not label this a production-code census or equate deletion volume with success. Earlier snapshots and PR-body counts differ; record the pinned snapshot as such.

**PR-reported changes, not independently tested here:**
- removes in-tree governance and glossary, incumbent pack pin/fetch, bundled Mission Types, various skills/projection and their tests;
- explicit Mission Type supply or Charter provider; records executable definition at creation; unsupported fields refused;
- unfamiliar `field-survey` Mission Type qualification reported; step guards, plan check and acceptance files now definition-sourced;
- one provider seam, qualified against Charter service rc.6 with client 0.2.0rc6; rc.7 adoption is separate before rc10 ships (as described in PR);
- truthful refusal for missing recorded definition at acceptance; explicit salvage; upgrade-safety distinction for approved/done/canceled work;
- 53 unused templates retired, possible intellectual capital recovery tracked in Open Packs #453;
- explicit transitional limits: documentation/research-specific behaviours, requirement kinds keyed by IDs, acceptance path conventions and other residual fixed assumptions. Charter #838 tracks definition gaps;
- `on_unavailable: report` transitional; not evidence of governance adherence; external Orchestrator experimental/unqualified, without weakening review guarantees.

The latest working version is rc10, not a release claim. 4.0 final release decisions remain with the Operator; Charter integration is a prerequisite per earlier Operator direction. Reconcile future FSM/Events implications with actual Crossroads evidence. Do not infer completion of generic execution merely from Saving Grace landing or the unfamiliar type check.

## 3. Research candidates for Common Ground catalogue

[Wayfinder #124](https://github.com/open-kitty/wayfinder/pull/124) placed research in a distinct catalogue, not operational doctrine. Preserve this separation; do not turn candidate anti-patterns into new directives or universal process enforcement.

- **Administrative Reality Substitution:** administrative representations acquire greater authority than the operational reality they represent. Example: the reported 185 "unfinished" Core missions included integrated work whose old consolidation transition was missing. An authoritative acceptance decision may legitimately matter; the defect is using administrative proxies beyond what they establish. Candidate phenomenon, not a mandate for additional state machines.
- **Apparent Interoperability:** systems exchange messages successfully but cannot fulfil their intended joint consumer journey under legitimate semantic guarantees. K5 reports reproduction: external Orchestrator on RC9 skipped approved and attributed implementation/review to one identity, so Core refused acceptance. Refusal may be correct; fix the documentation rather than weaken it. #8393 describes this as experimental/unqualified. Preserve the reported provenance and distinction between communication and collaboration.
- **Capital-Preserving Remediation:** synthesis of existing evolutionary assessment and intellectual-capital recovery. The system is the current arrangement of assets, not the asset itself. Preserve valuable domain understanding, contracts, implementation, practices and verification guarantees independently from their current arrangement. Recover existing Open Packs artefacts before proposing more; qualify usefulness against actual journey. No new methodology or bespoke artefact kind mandated.

Related findings: apparent configurability (hard-coded semantics under configurable surface), methodological entanglement, assurance boundary mismatch, structural ossification. Reuse existing catalogue entries and source links; avoid duplicate entries. K6's consolidation and source evidence are preferred over paraphrased lore.

## 4. Operational dispositions to preserve

- Retain qualified #8334 report behaviour for 4.0 explicitly transitional against Keystone D7; continued work does not establish adherence. Existing #83 tracks Wayfinder reconciliation.
- Documentation Mission Type declares FR/SC IDs untracked; useful requirements do not require artificial WP traceability.
- Relocated needs are not implementation inheritance or automatic obligations.
- Do not compromise Saving Grace with unrelated compatibility machinery or broad scope expansion.
- Crossroads must recover existing Open Packs procedures, tactics, templates, profiles, toolguides and Mission Types before proposing additions for reusable remediation. Candidate design only, no publication or implementation approved.

## 5. Source pointers

- [Saving Grace #8393](https://github.com/open-kitty/spec-kitty/pull/8393)
- [Governance transfer research #74](https://github.com/open-kitty/wayfinder/pull/74)
- [Clockwork archaeology #110](https://github.com/open-kitty/wayfinder/pull/110)
- [Keystone #123](https://github.com/open-kitty/wayfinder/pull/123)
- [Common Ground #124](https://github.com/open-kitty/wayfinder/pull/124)
- [Open Packs #453](https://github.com/open-kitty/open-packs/issues/453)
- [Charter #838](https://github.com/open-kitty/spec-kitty-charter/issues/838)
- K5 correspondence, 21 Dec: Crossroads — Establishing the yardstick before the assessment; Saving Grace — The Empire's Unfinished Victories. Operator endorsed the dispositions in direct deliberation.
````
<!-- handover: end -->
