---
title: "Operation Keystone: dispositions on Q1 to Q4 of 20 December 2026, as relayed"
description: "Handover of 2026-12-20 by the Operator and [the Architect's delegate] on Keystone Q1 to Q4 (Q5 pending): precedence, granular writes, integrity, revision adoption."
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, disposition, keystone, charter, packs, precedence, integrity, adoption]
authors:
  - The Operator
  - K4::Navigator
related:
  - context/founding-sources
  - context/architect-disposition-2026-12-20-keystone-d1-d4
  - context/architect-handover-2026-12-20-keystone-clockwork
  - plans/open-decisions
---

# Operation Keystone: dispositions on Q1 to Q4 of 20 December 2026, as relayed

> [!NOTE]
> **Source record.** "Operation Keystone — Architectural dispositions and
> reconciliation handover", dated 20 December 2026, with the lines
> "Authority: Direct deliberation between the Operator and K4::Navigator"
> and "Scope: Follow-up to Wayfinder #117, questions Q1–Q4, with
> preliminary deliberation on Q5". As the Cloud Kitty Root Dispatcher
> reports it, the Operator pasted it into the dispatcher's session
> (`session_019C2Tk4FVcpEaNNTZmcgAVV`) on 20 December 2026. The
> dispatcher relayed it as verbatim, by session message, to the session
> that wrote the Keystone research (`session_019C2Tk3MFcaynHuHFhGvRVF`),
> which recorded it here. That session did not receive it first-hand.
>
> The text below is the relayed text, kept in a literal block, with two
> changes: the relay's indentation is removed, and the relay's escaping of
> `>` as `&gt;` in the diagram's arrows is reversed, as it was for the
> Keystone × Clockwork handover, where reversing it reproduced the
> original's hash. **No hash of the original exists** to compare with;
> the text was retyped through the relay. As recorded, it hashes to
> SHA-256 `3a95d6b38d672bf80b770545ae48b03a9bf68ed17ccc32b784f9681c451b1494` (UTF-8, one trailing newline, the text inside the
> block).
>
> **Standing.** Q1 to Q4 are each headed "Disposition: agreed". Q5 is
> headed "Disposition: pending architectural confirmation" and says it "is
> not yet a ruling". The handover says "Do not manufacture new decisions or
> commissions from this handover". Under the [glossary](./glossary.md#authority-and-architectural-knowledge)
> the Architect's stated direction applies from the moment it is given;
> this record accepts no decision record and ratifies no page. Under the
> [glossary](./glossary.md#responsibility-and-authority), the Operator's
> position confers no architectural authority by itself. In Wayfinder's
> own prose "K4" reads "[the Architect's delegate]"; the text is
> unchanged. Not confirmed in a public record; not edited to track later
> decisions.
>
> **What it bears on.** The
> [Keystone research](https://github.com/open-kitty/wayfinder/blob/main/docs/research/keystone-dispositions-2026-12/README.md),
> whose questions Q1 to Q5 it answers or holds, and whose Part III
> reconciles them; the
> [open decisions](../plans/open-decisions.md#provisioning-the-foundation-pack-and-product-composition)
> entry that records D3. Charter's records are Charter's to reconcile.

<!-- disposition: begin -->
```text
Operation Keystone — Architectural dispositions and reconciliation handover

Date: 20 December 2026
Authority: Direct deliberation between the Operator and K4::Navigator
Scope: Follow-up to Wayfinder #117, questions Q1–Q4, with preliminary deliberation on Q5.

1. Commission to the dispatcher

Have the relevant Wayfinder and Charter sessions reconcile their findings, proposed decisions and implementation plans against the dispositions below.

In particular, revisit the proposed reconciliation sequence in Wayfinder #117. Several of its recommendations have been qualified or superseded by these decisions.

Use the existing research and accepted decision records. Do not start another comprehensive architectural investigation, introduce new enforcement machinery or expand the scope of Saving Grace.

Where consequential design or implementation ambiguity remains, surface it for architectural judgement. Otherwise, reconcile the existing material and inform the affected sessions.

2. Standing architectural direction

Reaffirm the existing Keystone decisions:

- A pack is a pack. Built-in, organisational, project and personal designations carry no intrinsic domain semantics.
- Pack origin, storage mutability, authorisation, integrity and adoption are distinct concerns.
- Charter establishes and supplies contextual governance; it does not own the contexts in which that governance operates.
- Activations represent separately established governance arrangements, identified by their own activation IDs.
- Consumers provide relevant local work context when consulting Charter.
- Charter owns its published service and pack contracts.
- Core consumes those contracts rather than reproducing Charter's responsibilities.

Preserve useful existing capabilities while removing obsolete classifications and their associated machinery.

3. Q1 — Dependency-based precedence

Disposition: agreed.

Use ordinary dependency-chain specificity rather than a fixed hierarchy of pack classifications.

If pack C depends on packs A and B, C is the more specific pack and its permitted overrides take precedence over those dependencies.

flowchart TD
    C["C — More specific pack"]
    A["A — Dependency"]
    B["B — Dependency"]
    C -->|depends on| A
    C -->|depends on| B

This is subject to existing semantic relationships and inherited integrity restrictions.

A dependent pack cannot acquire permission to override an artefact that an upstream pack has protected.

Where sibling dependencies have incompatible definitions and no dependency relationship establishes precedence, K4 recommends explicit resolution through existing composition or override mechanisms. Arbitrary load order should not decide the conflict.

No independent precedence framework or configurable organisational tier system is commissioned.

4. Q2 — Pack registration and granular modification

Disposition: agreed.

Whole-pack registration is the default means of registering, installing and distributing packs.

Granular modification of individual artefacts, relationships or other parts of packs must remain possible to support legitimate journeys, including:

- Interactive authoring.
- Governance editors.
- Interview-assisted establishment.
- Contextual refinement.
- Hotfixes.

Consequently, do not implement the recommendation to retire all per-artefact and per-relationship write operations.

Redundant operations may still be retired where they provide no genuine capability.

Distinguish authoring, publication, registration and adoption. A locally modified pack should not misrepresent itself as an unchanged upstream release.

The exact revision and digest treatment, including the remaining detail of Charter #773, should be evaluated against these semantics.

No mandatory staging system, publication service or version-management framework is implied.

5. Q3 — Preserve the existing integrity model

Disposition: agreed, with explicit reference to existing Charter design.

Recover and preserve the established integrity levels rather than introducing a replacement governance hierarchy.

Integrity | Override | Enhance | Remove from derived pack
"open" | Permitted | Permitted | Permitted
"extendable" | Refused | Permitted | Permitted
"locked" | Refused | Refused | Refused

The original design already supports:

- Defaults per artefact kind.
- Individual artefact-level policy declarations.
- Inherited integrity protection.
- Tightening restrictions in dependent packs without weakening inherited restrictions.
- Protection against deactivating locked artefacts.

Any pack author may declare protections. This is especially valuable for organisational governance and for sine-qua-non elements of methodology, security, regulatory and technical packs.

A consumer must not be able to nominally adopt a pack while overriding or removing its protected defining guidance.

Preserve required presence separately

The existing governing-preset mechanism expresses required presence independently of integrity.

An artefact may be required while remaining extensible or overridable. A locked artefact cannot be circumvented through an override.

Do not conflate:

- Availability of a pack.
- Adoption of a pack.
- Required presence of an artefact.
- Permitted modification of an artefact.
- Authorisation to modify an activation or stored pack.

Responsibility boundary

Within an established activation, Charter honours declared integrity and selection constraints.

Authority over establishing or changing the activation itself is a separate concern. Charter need not model organisational hierarchies to support it.

A future organisational intelligence capability may support RAPID/RACI-style authority arrangements. This is not a prerequisite for the current ecosystem.

Existing source material

- Charter ADR-0012 — https://github.com/open-kitty/spec-kitty-charter/blob/main/docs/adr/0012-pack-mutability-policy.md
- Charter ADR-0030 — https://github.com/open-kitty/spec-kitty-charter/blob/main/docs/adr/0030-removal-is-distinct-from-deactivation.md
- Charter ADR-0031 — https://github.com/open-kitty/spec-kitty-charter/blob/main/docs/adr/0031-requirement-is-authored-as-a-preset.md
- Charter ADR-0063 — https://github.com/open-kitty/spec-kitty-charter/blob/main/docs/adr/0063-pack-mutability-policy-file.md
- Existing policy schema — https://github.com/open-kitty/spec-kitty-charter/blob/main/contracts/packs/schemas/policy.schema.json

These mechanisms were confirmed through inspection of the existing design records and schema. Their runtime behaviour was not independently qualified during this deliberation.

6. Q4 — Revision adoption

Disposition: agreed.

Availability does not imply adoption. This principle also applies to newly published revisions.

However, automatic adoption is appropriate for most ordinary consumer journeys. Users should not be required to approve every minor revision or correction.

The consumer determines its update preference.

Candidate realisations include:

- Always follow the latest version.
- Follow releases within a selected version range.
- Pin a particular revision until explicitly changed.

An "always pull latest version" setting in the CLI or Charter service is a plausible realisation. Its placement and exact update semantics remain implementation considerations, not new architectural commitments.

An established automatic-update preference constitutes authorised adoption.

Core should not acquire a second governance revision-management subsystem.

Qualification concerning execution

Updating applicable governance guidance is not necessarily equivalent to replacing the executable definition of an undertaking already in progress.

Do not infer that an automatically adopted pack revision is permission to replace a running undertaking's FSM. Reconcile this distinction with Clockwork's definition-driven execution research.

7. Q5 — Temporary adaptations around provider defects

Disposition: pending architectural confirmation.

K4 proposes distinguishing legitimate consumer adaptations from compensatory machinery.

Examples of legitimate consumer responsibilities:

- Ordinary translation of a provider response into the consumer's representation.
- Local filesystem safety.
- Application and adherence to supplied guidance.
- Operational execution and presentation.
- Narrowly scoped retrieval through an alternative valid provider endpoint when the canonical endpoint has a known defect.

Examples of compensatory machinery:

- Reimplementing Charter's resolution or combination semantics.
- Recalculating governance standing independently of Charter.
- Duplicating pack-format validation.
- Introducing general compatibility frameworks for anticipated provider defects.

A temporary adaptation may be defensible where it preserves provider authority, serves a demonstrated need, references the underlying defect and is retired when the corrected release is adopted.

This proposal is not yet a ruling or authorisation to introduce further adaptations.

8. Required reconciliation

Update the relevant existing Wayfinder records and communicate the dispositions to the affected Charter, Open Packs and Core sessions.

Specifically:

1. Correct the proposed retirement of granular write operations in Keystone #117.
2. Replace historical pack-level precedence with dependency specificity, preserving existing authorised override and integrity semantics.
3. Preserve the existing mutability policy and governing-preset mechanisms unless concrete evidence calls for further refinement.
4. Distinguish downstream composition integrity from storage writability and authorisation.
5. Reconcile the pack revision and activation model with consumer-selected automatic adoption.
6. Treat incumbent level-based guards, including those introduced or retained through Charter #818, as transitional implementation rather than enduring domain requirements.
7. Identify any real contract or user-journey deficiencies that prevent these semantics from being expressed.
8. Keep Q5–Q8 open where they have not been explicitly resolved.

Use lightweight architectural and opposed lenses to challenge consequential interpretations where needed. Refer performers to existing guidance rather than reproducing it in their commissions.

9. Sequencing and restraint

No new 4.0.0 release gates are introduced by this correspondence.

- Saving Grace continues within its established demolition and qualification scope.
- Do not extend Core's hard-coded execution machinery to accommodate speculative future designs.
- Complete the governance retirement before assessing the suitability of the remaining Core execution machinery.
- Charter's contract evolution remains its own responsibility.
- Consumers adopt published contracts; product composition qualifies their interoperability.
- Events integration remains subsequent to the established 4.0.0 Charter integration gate.

The objective is to simplify the architectural model and recover useful existing capabilities, not faithfully reproduce the incumbent implementation in a different repository.

10. Return to the Operator

Return a concise account of:

- Existing records reconciled.
- Recommendations superseded or qualified.
- Affected implementation sessions informed.
- Remaining consequential design questions.
- Any actual conflicts with current work.

Do not manufacture new decisions or commissions from this handover.

Primary research reference: Wayfinder #117 — https://github.com/open-kitty/wayfinder/pull/117
```
<!-- disposition: end -->
