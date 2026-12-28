---
title: "Forward Bearings: operational and architectural dispositions, as relayed"
description: 'Dispositions of 2026-12-20 headed "Authority: Operator / Architect": Core 4.0.0 qualification, release commitments, the interview, RC9 findings, review independence.'
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, disposition, forward-bearings, release, charter, core, review]
authors:
  - The Operator
related:
  - context/founding-sources
  - context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers
  - adr/0007-core-executes-work-and-consumes-established-governance
  - adr/0011-product-composition-provisioning-and-the-core-4-0-0-boundary
  - plans/open-decisions
  - context/architect-direction-2026-12-20-canary-mutation-signal
---

# Forward Bearings: operational and architectural dispositions, as relayed

> [!NOTE]
> **Source record.** "Forward Bearings — Operational and architectural
> dispositions", dated 20 December 2026 and headed "Authority: Operator /
> Architect". As the Custodian Lab dispatcher reports it, the Operator
> pasted the document into the dispatcher's session
> (`session_01E5wJU8baCXrqRPo7NdkXTY`) at about 09:10 UTC on 20 December
> 2026, as their own message, with no further comment. The dispatcher
> relayed the text verbatim to the agent session that recorded it, which
> did not receive it first-hand. The text below is the relayed text with
> the relay's indentation removed and no headings added. It hashes to
> SHA-256
> `712eb3c29fc9b47e09afd7f45eaa3568731bda93b99aaf70e448f28e5704bb3b`
> (UTF-8, one trailing newline, the text between the markers). That hash
> has not been compared with a copy held by the dispatcher.
>
> **Standing.** It gives operational dispositions and commissions work.
> Where it decides architecture or release commitments, it does so under
> the heading it carries. It accepts no decision record and ratifies no
> page. Under the [glossary](./glossary.md#responsibility-and-authority),
> the Operator's position confers no architectural authority by itself;
> the heading names both roles. Not confirmed in a public record. It is
> not edited to track later decisions.
>
> **What it bears on in Wayfinder.**
>
> - Section 2 asks for the Forward Bearings research record.
> - Section 3 asks for the recovery of ADR-0007's release conditions 1
>   and 4.
> - Section 8 asks for the correction of stale release descriptions.
> - Section 9 states how review independence is to be assessed.

> [!NOTE]
> **Superseded in part** (pointer added on 28 December 2026). The Operation
> Canary disposition of the same day records that its "Items 1 and 3
> supersede item 6" of these dispositions "on cadence and on storage". See
> [Operation Canary: the Operator's disposition, as
> relayed](./architect-direction-2026-12-20-canary-mutation-signal.md). This
> note is a pointer; the record above is unchanged.

<!-- disposition: begin -->
Forward Bearings — Operational and architectural dispositions

Authority: Operator / Architect
Date: 20 December 2026
Recipients: Root Dispatcher and relevant active sessions

1. Core #8334 and #8373

Proceed with the Lander's recommendation.

Return #8334 to the A2 session to investigate and remediate all four confirmed findings.

In particular:

- Core is responsible for the safety of its own filesystem operations. This does not confer responsibility for validating Charter's domain model.
- Resolve the applicable governance context before determining the operational consequence of a refusal. Do not introduce a universal refusal policy contrary to the established distinction between operations requiring provider input and those that do not.
- Ensure that recorded revision and provenance information corresponds to the definition actually consumed.
- Qualify successful governed Mission creation as part of the end-to-end consumer journey.

Investigate the cause of each problem rather than introducing compensatory checks around it.

Repeat the applicable integration qualification against the actual candidate release combination. Distinguish evidence obtained against Charter rc.5 from evidence obtained against rc.6, and ensure the evidence corresponds to the resulting code.

The Lander subsequently conducts a proportionate review of the remediations and any affected integration behaviour.

Clean the redundant rc.6 bump and reversal commits from #8334 where appropriate. Retain the separation between #8334 and #8373.

Do not merge #8334 as it stands merely to unblock #8373.

Re-run the failed CI job on Core main. If a genuine product failure emerges, investigate it accordingly.

2. Forward Bearings research

Open the draft Wayfinder PR containing the consolidated recommendation and Charter addendum.

Preserve the findings, dissent, evidence and limitations. Do not present candidate recommendations as accepted architectural decisions.

No large new implementation programme is required.

The present objective remains completing Saving Grace and qualifying Core 4.0.0.

3. Release commitments

Silent loss of work

A confirmed defect that silently loses user work or authored intellectual material in a supported 4.0.0 consumer journey is a consequential release defect.

Have Core's owners assess the six candidates individually.

Distinguish:

- Defects in machinery being retired.
- Defects that survive the retirement.
- Historical damage requiring recovery or an advisory.
- Defects affecting supported migration and upgrade journeys.
- Unreproduced or insufficiently substantiated findings.

Do not introduce a universal enforcement mechanism or indiscriminately expand Saving Grace.

Charter qualification

A pinned, published Charter release candidate is acceptable for qualifying Core 4.0.0.

The qualification must exercise the actual released artefact and intended consumer journey rather than only a development build.

Foundation-pack provisioning automation is not a release prerequisite. A documented, qualified manual registration journey is sufficient.

Recover the exact wording, rationale and current standing of ADR-0007 conditions 1 and 4.

Reconcile the discrepancy between Wayfinder and Charter #804. Do not infer an additional release commitment from an outdated or ambiguous decision record.

Events

Core 4.0.0 may continue using Events 12.x.

Integration with independently deployed Events services remains successor work.

Do not establish a separate maintenance branch without a demonstrated maintenance requirement.

4. Interview-assisted establishment

The retirement of Core's incumbent interview and synthesis implementation may proceed.

Preserve its intellectual capital, intended capabilities, known limitations and useful examples through existing records and source history.

The intended successor is an intellectual authoring and decision-support capability, not a reinstatement of governance establishment inside Core.

Consider agent-assisted interviews and synthesis using existing specialist guidance and Charter interfaces. Open Packs is a candidate home for reusable authored guidance; Charter retains deterministic establishment responsibilities.

This is a candidate evolutionary direction, not a commission for a new service or a 4.0.0 prerequisite.

Do not retain thousands of lines of obsolete implementation merely because the successor has not yet been built.

5. RC9 integrity findings

Forward K5's five surviving concern classes to the Saving Grace Mission as investigation and qualification inputs:

1. Historical overwritten governance material: prepare proportionate known-issues and recovery guidance using available version history and backups.
2. Historical ".kittify/doctrine" path: qualify the applicable upgrade journey and accuracy of migration notices.
3. Orphaned projected skills, profiles and SPDD skills: establish ownership and appropriate cleanup scope.
4. Configuration fingerprint recheck window: investigate whether the relevant integrity guarantee survives.
5. Archive safety and atomic placement: qualify the actual behaviour where applicable.

These are not unconditional additional Work Packages.

The Mission shall assess their relevance to its intended responsibilities, supported consumer journeys and existing scope.

Escalate consequential surviving defects and scope decisions.

No RC9 patch release, new legacy governance machinery or retrospective compliance mechanism is authorised.

6. Charter mutation testing

The reported evidence suggests that targeted mutation testing with meaningful examination of surviving mutants has produced value.

The recurring weekly execution has not demonstrated comparable value despite substantial execution and maintenance costs.

Recommend:

- Remove storage mutation testing from the recurring weekly run.
- Permit proportionate, targeted mutation testing during relevant undertakings, including review of surviving mutants.
- Challenge whether the remaining weekly execution and enforced numerical floor provide a guarantee worth retaining.
- Examine actual mutation reports before relying on claims concerning equivalent, harmless or ignored mutants.

Reconcile ADR-0062 and its amendments accordingly.

Do not substitute mutation-score compliance for assurance of meaningful behavioural guarantees.

Return any remaining consequential trade-off before establishing another mandatory recurring gate.

7. Nine legacy Core issues in Charter

Proceed with the proposed responsibility-oriented reconciliation, subject to the applicable issue-management authorisation.

- Close #332, #334, #337 and #342 once Saving Grace's landing and qualification substantiate their disposition.
- Preserve the underlying needs represented by #338, #339 and #340. Reframe them as one definition-driven lifecycle undertaking against the current Wayfinder direction.
- Refer the pack-supplied executable-code safety question to the architectural discussion.
- Retain #341 with subsequent Events work.
- Reframe #343 against the intended post-4.0 architecture.

Do not copy obsolete implementation assumptions or acceptance criteria into successor issues.

Use existing deferral conventions, identify reopening conditions and link the relevant architectural records.

None of these successor undertakings is automatically a 4.0.0 prerequisite.

8. Immediate component-owned work

Proceed under existing authorisation with the bounded work identified by Forward Bearings:

- Doc Kitty #506: address the security advisory.
- Charter: protect read-only built-in packs against unintended modification.
- Charter: correct and qualify its installation guidance.
- Wayfinder: correct stale roadmap and release-commitment descriptions.

The proposed fixes to shipped-artefact qualification should be undertaken by their respective component owners. No shared qualification framework is implied.

Present the two drafted Charter #811 follow-up issues for review, including their purpose and relationship to existing work, before filing them.

9. Operational governance and review

Whether Open Packs or Wayfinder establishes governance is an operational choice distinct from Core release readiness.

Do not introduce a compulsory Charter activation merely to satisfy the operational instrument.

Continue to disclose missing guidance, unavailable capabilities and environmental limitations.

On review independence: the shared model family and commissioning session do not by themselves establish that a review is non-independent. Assess the actual relationship of the reviewer to the work, its framing, evidence and conclusions.

Consult and reconcile the existing guidance reflecting the Architect's earlier ruling. Do not commission new directives.

The substantive changes resulting from the opposed reviews are useful evidence.

10. Coordination

Relay the relevant dispositions to the active sessions, particularly Saving Grace, A2, the Core Lander, Charter and the Wayfinder reconciliation session.

Ask each session to reconcile its current understanding, outstanding assumptions and immediate work against these decisions.

Avoid restarting investigations that have already established the necessary facts.

Continue through the existing operational and landing arrangements.

Our priority is to complete and qualify the intended architectural increment, not to introduce additional obligations while removing the incumbent implementation.
<!-- disposition: end -->
