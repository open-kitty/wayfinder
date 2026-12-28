---
title: "Operation Canary: the Operator's disposition, as relayed"
description: "The Operator's disposition of 2026-12-20 on Charter's mutation testing after Operation Canary, relayed verbatim by the Cloud Kitty Root Dispatcher."
doc_status: active
updated: 2026-12-20T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, direction, charter, assurance, mutation-testing, canary]
authors:
  - The Operator, as relayed
related:
  - context/founding-sources
---

# Operation Canary: the Operator's disposition, as relayed

> [!NOTE]
> **Source record, relayed verbatim.** The Operator's disposition of 20
> December 2026 on Operation Canary's findings, given in the Cloud Kitty
> Root Dispatcher's session. The Dispatcher first passed it, abridged, in
> the brief of the curator session that prepared this page. It then
> relayed the text below to that session as "the Operator's own words"
> and asked that it be recorded verbatim. **The recording session did not
> receive it from the Operator directly.** The text is copied unchanged,
> except that it is set as paragraphs and a numbered list.
>
> **Standing.** It is the Operator's direction on how Charter's work is
> done. Under the [glossary](./glossary.md#responsibility-and-authority),
> such a ruling governs work in that environment, not what Wayfinder
> intends. It decides no architectural question here and approves
> nothing. It is not confirmed in a public record. Canary's findings, which
> the disposition acts on, are recorded as evidence in
> [Operation Canary](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-canary-2026-12.md).
>
> **Supersession.** Items 1 and 3 supersede item 6 of the
> [Forward Bearings dispositions of the same day](./architect-disposition-2026-12-20-forward-bearings.md)
> on cadence and on storage, as the Operator confirmed in the session
> landing pull request 104 on 20 December 2026.
>
> **Terms in it.** "Forward Bearings R5" is recommendation R5 of the
> Forward Bearings addendum in Charter's repository. "Keystone" is
> Operation Keystone, the Charter architectural-coherence investigation,
> by the Dispatcher's account. Its assessment, as evidence:
> [`keystone-architectural-coherence-2026-12-20.md`](https://github.com/open-kitty/spec-kitty-charter/blob/64f2002da1a1241fd57e33034a7aacec197c4e90/docs/plans/engineering-notes/keystone-architectural-coherence-2026-12-20.md) at `64f2002`
> (branch `op/keystone-charter-coherence`). "PR #817" and "ADR-0062" are
> Charter's. This page is not edited to track what Charter does with the
> disposition.

## The disposition

Operation Canary has provided valuable evidence. Its findings substantiate the utility of mutation testing when accompanied by contextual examination and engineering judgement.

The following is my intended disposition.

1. Establish an owned, monthly mutation-testing review Op for Charter, preceded by a full mutation sweep. Review the cadence after several actual review cycles rather than treating it as permanent.
2. Restore permission for targeted mutation testing during research, implementation and review, where it provides meaningful evidence. It is not a mandatory Mission activity or definition-of-done requirement. Canary's local research runs are accepted as a proportionate execution of the commission.
3. Adopt report-only mutation testing as the basis of the periodic full sweep. Retain the missing-report failure signal and informative mutation statistics. Retire numerical mutation floors as blocking gates. Retain storage in the full sweep; Forward Bearings R5's original justification is contradicted by Canary's findings.
4. Investigate correcting the measurement scope to account for existing cross-module and contract-test assurance. Do not blanket-exclude adapters or other code without establishing that its relevant behaviour is adequately qualified.
5. Begin with existing reports and lightweight, human-readable triage records. Automated deltas, persistent equivalence suppression and other reporting machinery are candidates for subsequently demonstrated needs, not immediate requirements.
6. Commission the consequential storage-integrity and profile-inheritance remediation. Define its scope in terms of intended behavioural guarantees, not achieving particular mutant kills.
7. Refer the minor findings for contextual triage. Refer the potentially redundant implementation and typed factories to Keystone for architectural assessment. Do not manufacture test coverage for machinery whose continued existence has not been justified.

Reconcile PR #817 and ADR-0062 with these dispositions. Preserve the historical rationale and distinguish explicitly superseded decisions.

Preserve Canary's report and supporting evidence. Record its transferable findings in Wayfinder, particularly the difference between producing assurance signals and interpreting and acting upon them.

Do not expand the current 4.0.0 critical path through the mutation-testing changes themselves. Escalate any substantiated consequential product-integrity defect separately.

The objective is to improve Charter's engineering integrity, not its mutation score.
