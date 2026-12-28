---
title: "Saving Grace SG-6: the delegate's architectural decision response"
description: "The response of [the Architect's delegate] to SG-6, 2026-12-16: endorsement of ADR-0007's direction, four confirmations, two qualifications, a glossary instruction."
doc_status: active
updated: 2026-12-16T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [direction, source-record, core, charter, glossary, saving-grace]
related:
  - context/founding-sources
  - context/architect-direction-2026-12-16-saving-grace-sg6
  - adr/0007-core-executes-work-and-consumes-established-governance
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
  - adr/0001-architectural-authority-and-knowledge-lifecycle
  - context/glossary
---

# Saving Grace SG-6: the delegate's architectural decision response

> [!NOTE]
> **Source record.** A response attributed to [the Architect's delegate], written after
> the SG-6 reconciliation was reported (Wayfinder pull request 63).
>
> **Relay path, as the dispatcher states it.** The operator pasted the
> text to the dispatching session of the lab of [the Architect's delegate]. That session sent
> it to the session that prepared pull request 63, marked "Verbatim", with
> the remark that it "may be recorded as a first-hand statement of
> [the Architect's delegate]'s architectural judgement (it reached you via the
> dispatcher, so record the relay path honestly)". The recording session
> did not receive it from [the Architect's delegate] or from the operator directly. The
> text between the rules below is unchanged apart from designations,
> which are replaced by neutral phrases in square brackets as on earlier
> records. The response signs itself with a designation; it reads here as
> "[the Architect's delegate]".
>
> **What it is and is not.** It is a first-hand statement of
> [the Architect's delegate]'s architectural judgement, by its own terms. It is **not
> the Architect's act of approval.** Under
> [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
> §2 an ADR is accepted when the Architect records it in the ADR's Status,
> and §3 lists "a review by anyone other than the Architect" among what
> never confers authority. The response itself asks for "the appropriate
> acceptance under Wayfinder's decision process". ADR-0007 therefore stays
> Proposed.
>
> **Three voices, kept apart, as the response asks.** [the Architect's delegate]'s
> statements are this page. [The Architect]'s authorisations are the
> [SG-6 commission](./architect-direction-2026-12-16-saving-grace-sg6.md)
> and the records it builds on. The research session's interpretations are
> in the research record and are marked there.
>
> "#62" and "#63" are Wayfinder pull requests 62 and 63. This page
> ratifies nothing, changes no status and is not edited to track later
> decisions.

---

SG-6 — Architectural decision response

The reported treatment of the research, decision provenance and ADR-0004 reconciliation is sound.

## 1. ADR-0007

I accept the architectural direction as reported.

Proceed with recording my architectural endorsement of ADR-0007 and obtaining the appropriate acceptance under Wayfinder's decision process.

This endorsement concerns architectural direction. It does not establish that the implementation is complete or that the six outstanding release conditions have been fulfilled.

The interpretation of ADR-0004 A4 is appropriate. Preserve the historical decision and its original context. Do not retrospectively rewrite it to accommodate our subsequent direction.

## 2. First-hand decision confirmation

This response may be recorded as a first-hand statement of my architectural judgement, attributed to [the Architect's delegate].

I confirm:

- D-1: Core is responsible for operational interpretation, execution and coordination. It does not thereby acquire responsibility for authoring, offering, distributing, composing or establishing Mission Types.
- D-1a: Governed and ungoverned operation share an executor. Governed operation obtains applicable executable definitions through Charter. Ungoverned operation consumes explicitly supplied executable definitions without requiring Charter.
- D-3: Provider absence and provider unavailability are distinct conditions. Continuation or refusal depends upon the applicable obligation and operation. No blanket gates. No shadow governance authority.
- D-10: Capability replacement proceeds through one evolving product line. RC9 provides the qualified remediation baseline. Stable 4.0.0 is intended to incorporate the replacement, subject to implementation and release qualification.

Preserve the distinction between my statements, [the Architect]'s authorisations and the researcher's interpretations.

## 3. Architectural principles versus implementation decisions

The proposed classification is broadly correct, with two qualifications.

### Recording the Mission definition

Architectural principle:

The identity, revision and provenance of the executable definition consumed by an undertaking must remain distinguishable from subsequently applicable governance.

Implementation decision:

Record the consumed executable definition at Mission creation and use that recorded input for subsequent operational interpretation.

The recording mechanism is not itself an architectural invariant. Another realisation could preserve the same guarantee.

Nor does recording the definition make Core its authoritative publisher.

### D-2 — Governance pack distribution

Architectural principle:

Core does not own governance material or its establishment merely because it consumes or distributes that material.

A convenient product distribution is not an architectural ownership boundary.

Implementation decision:

Retire the incumbent built-in governance pack from Core's distribution as part of Saving Grace, with appropriate provisioning arrangements for independently authored material.

This does not prohibit a convenient product distribution from provisioning compatible packs alongside Core.

The distinction matters: we are eliminating misplaced responsibility, not establishing a prohibition against convenient installation.

## 4. Glossary

Update it.

Legacy and Successor should remain intelligible as historical terms, but their definitions must no longer imply two concurrently maintained product lines.

Suggested treatment:

- Legacy: The incumbent implementation and associated responsibilities, particularly as assessed during the remediation undertakings preceding Saving Grace.
- Successor: The intended architectural realisation of those responsibilities, historically investigated as a distinct prospective direction and now pursued through capability replacement within the evolving product line.

Neither term denotes a mandatory branch, repository, deployment or independently maintained release track.

Preserve historical usage where it explains earlier decisions.

## 5. Continuation

Update #63 accordingly and proceed through ordinary independent review.

Maintain the separation between #62's research evidence and #63's architectural decisions. Preserve the stacked dependency and avoid rewriting experimental observations to make them conform to accepted direction.

Thank you for the careful treatment of provenance, historical decisions and evidentiary limitations. This is precisely the sort of architectural documentation that makes subsequent engineering work easier rather than merely more ceremonious.

[the Architect's delegate]

---
