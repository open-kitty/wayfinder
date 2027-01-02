---
title: "The ecosystem field study: the Architect's assessment and disposition of 2 January 2027"
description: "Sixteen performer debriefs after Spec Kitty 4.0.0, and the Architect's direction on workspace integrity, a governance check-in, guidance delivery and assurance."
doc_status: draft
updated: 2027-01-02T00:00:00Z
type: Context
kind: Reference
tags: [source-record, disposition, field-study, governance, guidance, workspace, assurance, identity]
authors:
  - The Architect and the Navigator
audience:
  - profile: architect
    guidance_text: The words of the disposition, what the field study observed, and what is left to design.
  - profile: kitty-maintainer
    guidance_text: What is direction, what is only observed, and what is not commissioned.
related:
  - context/founding-sources
  - context/architect-disposition-2026-12-30-execution-service
  - context/operator-disposition-2027-01-01-custody-service-lifecycle
  - context/architect-direction-2026-12-08-purpose-before-proxy
  - design/execution-domain-and-undertaking-custody
  - plans/open-decisions
---

# The ecosystem field study: the Architect's assessment and disposition of 2 January 2027

> [!NOTE]
> **Source record.** The Operator, who also holds the Architect role, gave
> this assessment first-hand, as their own message, in the agent session
> that coordinated the field study and wrote this record. It is signed "The
> Architect and Navigator". In a later message in the same session the
> Operator instructed that it be recorded here, after a confidentiality
> review.
>
> **Reproduced with omissions.** Two passages refer to matters outside the
> public record. They are replaced by `[…]`. Nothing
> else is changed. The text inside the block, as published, hashes to
> SHA-256 `8d3447c7f52b3e9e5ac274ea0e2075a48da5a646a7d431a64871f0daa1d87e4e`
> (UTF-8, one trailing newline). The field study's reports are private working papers and
> are not published; the section "What the field study observed" is this
> record's own summary of them.
>
> **Standing.** The Architect's direction
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
> §2). It accepts no decision record and approves no page. The baseline
> governance check-in and the guidance-delivery direction are direction
> whose interaction and contract remain to be designed. This page is not
> edited to track later decisions.

## How to read this record

It keeps three things apart.

| Kind | Where | Standing |
|---|---|---|
| Observed | [What the field study observed](#what-the-field-study-observed) | Evidence from self-reports, with the limits stated there. Not intended architecture. |
| Direction | [The assessment and disposition](#the-assessment-and-disposition) | The Architect's stated direction, until superseded. |
| Prospective design | [What it leaves to design](#what-it-leaves-to-design) | Named by the direction, not designed. Nothing here is a contract. |

## What the field study observed

The recording session's summary. It is evidence, not a ruling.

**The sample.** Sixteen AI agent sessions ("performers") did ordinary
engineering work in four repositories, `spec-kitty`, `spec-kitty-charter`,
`open-packs` and `pack-composer`, between 24 December 2026 and 2 January
2027, around the release of Spec Kitty 4.0.0. Each wrote a debrief to one
commission. A research squad read fifteen of them through three lenses,
and a fourth member read every issue and pull request they cite. A
reviewer with a fresh context checked the result. The sixteenth debrief
arrived later and was read by the coordinating session alone.

**What the sessions report.**

- **Charter and Wayfinder were useful on their own.** Fifteen sessions
  read guidance from a Charter service, and none reports a failed read.
  Twelve of the fifteen the squad read used Wayfinder; for six it settled
  or changed a named decision.
- **Fresh-context review found real defects** in eleven of sixteen
  sessions, in all four repositories. Two sessions say their own tests or
  checks were green at the time.
- **Thirteen sessions used neither a Mission nor an Op.** Most were
  landing, triage, release or research. Six say the hosting platform
  already held the record, and five that the work did not fit. Two
  sessions ran a Mission on 4.0.0; both say its bookkeeping cost more than
  it should, and both keep the review gate.
- **Commands acted on a checkout other than the one they ran in.** Four
  sessions report four commands. A maintenance command that closes stale
  Op records made commits on 22 branches in other sessions' worktrees and
  did not say so. That reach had been asked for earlier
  ([spec-kitty issue 6661](https://github.com/open-kitty/spec-kitty/issues/6661)).
- **Some results shown as successful were not.** An integration test was
  skipped in every CI job and shown green
  ([spec-kitty issue 8844](https://github.com/open-kitty/spec-kitty/issues/8844)).
  A missing agent profile on a claim could be repaired only by recording a
  rejected review that had not happened. A decision opened by an agent was
  stored as made by a human
  ([spec-kitty issue 8870](https://github.com/open-kitty/spec-kitty/issues/8870)).
- **Guidance changed decisions when its text was read.** Eleven of fifteen
  sessions name a decision that guidance changed. The four that read only
  titles say it changed little or nothing. Eight say one guidance answer
  is too long. One repository's entry instruction file is about 129 KB.
- **The same fact was kept by hand in several places and drifted:** which
  versions of two components work together, which set of adopted guidance
  a repository uses, and who may merge.
- **Coordination depended on the Operator.** A session could not check
  authority that another session relayed. Questions written in reply text
  did not reach the Operator. Sessions changed a shared service without
  knowing of each other.

**Limits.**

- The debriefs are self-reports by the agents that did the work.
- The sessions are not independent. They form four groups, one per
  repository, and sessions inside a group started each other or landed
  each other's work. Most findings with several witnesses sit inside one
  group.
- One debrief describes a release candidate in scratch projects, before
  the release.
- No Mission with several authors ran, and all sessions worked in one
  environment.
- Of 133 checkable claims in fifteen debriefs, 103 were confirmed against
  the hosting platform, 18 were contradicted or out of date, and 12 could
  not be checked. All 124 cited references exist.
- That a journey is absent from these sixteen debriefs does not show it
  was never exercised.

## The assessment and disposition

```text
# RE: Ecosystem field report — Architectural assessment and disposition

Excellent work. We appreciate the breadth of the investigation, the fact-checking, the opposed review and the explicit preservation of evidential limitations.

The findings provide substantial practical value. Our assessment and direction follow.

## 1. Independent utility

We consider the independently useful consumption of Charter and Wayfinder particularly encouraging.

Thirteen sessions working without a Mission or Op does not inherently constitute a failure. Open Kitty is an ecosystem, not a synonym for Spec Kitty Core.

The choice of execution instrument should serve the undertaking and applicable repository governance.

Do not attempt to increase Mission adoption merely to improve an adoption statistic.

## 2. Operational integrity and workspace context

The reported cross-checkout behaviour is the most consequential immediate concern.

Avoid using the mutating stale-Op sweep pending correction of its scope and behaviour.

Repository-wide discovery and diagnosis do not confer permission to modify other sessions' work. Maintenance operations affecting multiple workspaces must be explicitly scoped and their effects made visible.

We already possess a repository identity: the assigned repository/activation UUID. Use this as the shared repository/project identifier across Charter, Events and Execution.

Distinguish:

- Repository identity.
- Undertaking identity.
- Concrete workspace or checkout.
- Intended mutation target and revision.
- Applicable authority.

We favour an undertaking ULID accompanied by a human-readable name, persisted and resolved through the developing Execution service.

Address the existing context and custody integrity defects in conjunction with Second Light where appropriate. Avoid comprehensively renovating incumbent machinery that we intend to retire.

## 3. Governance and baseline activation check-in

We agree that expectations concerning the use of Missions and Ops need clarification.

However, these should be expressed through applicable repository governance rather than a universal requirement imposed by Core.

We envisage a baseline governance check-in capability available through Charter and provisioned as part of each activation.

Its purpose would be to establish:

- Applicable governance and guidance.
- Repository working arrangements.
- Expectations concerning ordinary work, Ops and Missions.
- Relevant authority and decision ownership.
- Where further applicable material can be discovered.

This must be available independently of an undertaking's lifecycle. A performer should not need to create a Mission to discover whether it needs one.

The check-in should not itself require an elaborate tracked procedure.

For now, rely on repository-local descriptions of authority, CODEOWNERS, who-is-who material and existing technical access controls. We do not intend to commission an organisational or authenticity domain at this stage.

## 4. Guidance delivery

The oversized instruction files, contradictory statements and duplicated activation information point towards a broader capability gap.

Our preferred direction is for Charter-provisioned material to become the applicable guidance authority, consumed through MCP or the API.

AGENTS.md, local charter.md and harness-specific representations should progressively become minimal bootstrap entry points or generated projections of that material, rather than independently maintained doctrine.

Repository-specific authored guidance remains legitimate. Its relationship to Charter needs to be explicit.

Source provenance, freshness, offline behaviour and the precise check-in interaction remain design concerns.

Please preserve this direction without treating it as a new implementation commission.

## 5. Assurance and landing

We agree with the performers that review provides considerable value.

We do not agree that its value requires uniform expenditure or procedural depth.

Retain proportionate fresh-context review and identify the actual guarantees relevant to a contribution. Reuse existing verification evidence where appropriate.

In particular:

- A skipped test must not be presented as evidence that the tested capability works.
- Nightly-only verification is not inherently a defect.
- Coverage reporting does not automatically justify a compulsory coverage threshold.
- Operational records must represent what actually happened.
- Repairing absent metadata must not require inventing a rejection or approval.
- A small contribution should not require an elaborate Mission merely to obtain legitimate review.

Resolve contradictory attribution and landing instructions according to the actual applicable repository governance. Preserve truthful attribution without manufacturing consent, identity or history.

## 6. Coordination and environmental fitness

The debrief provides useful supporting evidence for our prospective Studio, communication and coordination capabilities.

Missed questions, unverifiable relayed decisions, uncoordinated service changes and cross-workspace interference are genuine consumer problems.

They do not yet justify a universal orchestration engine.

[…]

Distinguish environmental configuration and service discovery from applicable methodological governance.

## 7. Immediate disposition

Please relate the findings to the existing repository trackers and responsible engineering sessions.

Prioritise consequential integrity defects and misleading operational outcomes. Verify the current state of the corresponding issues before proposing further work.

Continue the already commissioned Second Light, Pack Composer […] work.

Preserve prior Departure II and RC11 qualification evidence alongside this sample. The absence of a particular journey from these sixteen debriefs does not establish that it has never been exercised.

No comprehensive qualification programme, mandatory adoption target, organisational domain, new orchestration undertaking or blanket remediation campaign is commissioned.

Our objective is a useful, coherent ecosystem in which independent capabilities can collaborate without compelling unnecessary composition.

**Let the consumer's undertaking determine the appropriate instrument, within applicable governance. Do not let the instrument determine the undertaking.**

— The Architect and Navigator
```

## What it settles, and what it does not

The recording session's reading, not a ruling.

**Direction.**

- **The instrument follows the undertaking.** Work done without a Mission
  or an Op is not in itself a failure, and Mission adoption is not to be
  raised merely to improve a statistic.
- **Expectations about Missions and Ops belong to repository governance,**
  not to a universal rule in Core.
- **Discovery does not permit mutation.** A maintenance operation that
  reaches several workspaces is explicitly scoped and shows its effects.
  The mutating stale-Op sweep is not to be used until it is corrected.
- **Five things are kept apart:** repository identity, undertaking
  identity, the concrete workspace or checkout, the intended mutation
  target and revision, and the applicable authority.
- **The repository identity already exists:** the assigned
  repository/activation UUID, to be used as the shared identifier across
  Charter, Events and Execution. Whether that is the `project_uuid`
  retained on 26 December 2026
  ([Ghost Town](./architect-disposition-2026-12-26-ghost-town.md)) the
  disposition does not say.
- **Records say what happened.** A skipped test is not evidence, and
  repairing missing metadata does not take an invented rejection or
  approval.
- **Review stays, in proportion** to the guarantees a contribution needs.
  Nightly-only verification is not in itself a defect, and coverage
  reporting does not justify a compulsory threshold. This agrees with
  [proportionate review and corroboration](./architect-definition-2026-12-13-proportionate-review-and-corroboration.md)
  and with
  [Purpose before proxy](./architect-direction-2026-12-08-purpose-before-proxy.md).

**Favoured, not decided.** An undertaking ULID with a human-readable name,
persisted and resolved through the Execution service.

**Preferred direction, not a commission.** Charter-provisioned material as
the applicable guidance authority, with `AGENTS.md`, a local `charter.md`
and harness-specific files as minimal entry points or generated
projections.

**Envisaged, to be designed.** The baseline governance check-in through
Charter.

**Not commissioned.** A comprehensive qualification programme, a mandatory
adoption target, an organisational or authenticity domain, a new
orchestration undertaking, a blanket remediation campaign, and a
comprehensive renovation of incumbent machinery that is to be retired.

## What it leaves to design

The questions are on the
[worklist](../plans/open-decisions.md#the-field-study-disposition-what-the-direction-leaves-to-design).
In short:

- what the check-in returns, how a performer asks for it, and how it stays
  free of an undertaking's lifecycle and of an elaborate tracked
  procedure;
- how repository-authored guidance relates to Charter-provisioned
  material;
- provenance, freshness and offline behaviour of provisioned guidance, and
  how a generated projection is kept from becoming a second source;
- where the five identities above are carried, and who resolves an
  undertaking's identity;
- how a maintenance operation states its scope across workspaces.
