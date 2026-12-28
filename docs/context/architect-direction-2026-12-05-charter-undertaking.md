---
title: Architect's direction on the Charter undertaking
description: The Architect-endorsed direction of 2026-12-05 - finish Wayfinder's ways of working, respect the compositional design, diagnose friction before remediation.
doc_status: active
updated: 2026-12-07T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, direction, charter]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-interview-2026-12-04-wayfinder-charter
  - context/architect-direction-2026-12-03-charter-proposal
  - plans/charter-composition
---

# Architect's direction on the Charter undertaking

> [!NOTE]
> **Source record.** "Wayfinder / Architect direction", dated 5 December 2026
> and marked "Architect-endorsed direction | Engineering source record". It
> was supplied by the Architect as a PDF to the agent session conducting the
> [charter interview](./architect-interview-2026-12-04-wayfinder-charter.md),
> with the instruction to transcribe it here. Its own words describe what it is:
> it "consolidates the Architect's spoken direction and subsequent explicit
> endorsement of [the Architect's delegate]'s interpretation". [The Architect's delegate] is an adviser.
>
> The text is unchanged. The page headers and footers are left out, and the
> six-row table in section 4 is set as a Markdown table. The PDF is not
> committed. This page is not edited to track later decisions.
>
> **Status, in the record's words:** "a direction record for the current
> undertaking, not an accepted ADR, completed Charter, implementation
> specification or release decision." It sets priorities and direction. It
> authorises no implementation, remediation or architectural ratification.
> On the Architect's instruction of 7 December 2026 ([pull request
> #8](https://github.com/open-kitty/wayfinder/pull/8#issuecomment-7492597079)),
> advisers' designations are replaced by neutral phrases in square brackets.

## How it relates to other records

The record is linked here, not restated elsewhere.

- **Section 2 restates the Architect's clarification of the same day.** That
  clarification is in the
  [interview record](./architect-interview-2026-12-04-wayfinder-charter.md#architectural-clarification-on-the-composition-findings-2026-12-05).
  Both say the same thing, and neither supersedes the other.
- **Section 1 agrees with interview answers 2, 3 and 4.** The ways of working
  are settled now, independently of their technical representation. They are
  kept in a ratified page under `docs/operations/`. It also restates the
  discussion rule that individual answers are not whole-Charter adoption
  ([direction of 2026-12-03](./architect-direction-2026-12-03-charter-proposal.md),
  section 5).
- **Section 4 names failures the trial recorded:** synthetic answers, skipped
  questions, assumed technical choices and implementation anchoring. The
  evidence is in the
  [trial record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/wayfinder-charter-proposal-trial.md).
- **Section 5 is consistent with the strategic direction** that Charter
  matures before composition ([strategic direction](../plans/strategic-direction.md)),
  and with ADR-0004 (Core adapts to the intended contracts). It does not
  change the roadmap.
- **Names:** "[The Architect's delegate]" replaces two designations: an adviser, and an
  advisory agent instance that assists the Architect with assessing and
  evolving the existing Spec Kitty ecosystem. Neither is a Wayfinder role,
  domain concept, responsibility or component, and the phrase is kept here only for
  provenance ([clarification](./architect-interview-2026-12-04-wayfinder-charter.md#clarification-on-the-architects-delegate-2026-12-05)).
  Other documentation refers to ecosystem stewardship responsibilities, not to
  the agent instance.

## The destination is deliberate. The route is negotiable.

5 December 2026 | Architect-endorsed direction | Engineering source record

This record consolidates the Architect's spoken direction and subsequent explicit endorsement of [the Architect's delegate]'s interpretation. It is a direction record for the current undertaking, not an accepted ADR, completed Charter, implementation specification or release decision.

### 1. Finish establishing Wayfinder's ways of working

The immediate objective is a coherent, explicitly agreed Wayfinder Charter, expressed in terms of how we actually want to work. Completing this undertaking does not depend on wiring in the CLI, using Spec Kitty, or designing a new interview mechanism.

- Reuse existing Charter guidance wherever appropriate.
- Adapt, extend and selectively adopt guidance where necessary, preserving applicable obligations and provenance.
- Preserve the intent behind decisions, independently of the mechanism through which guidance is consumed.
- Expose missing guidance, templates and capabilities without compromising the desired practices to accommodate them.
- Review the resulting written guidance as a coherent whole with the Architect. Individual interview answers are inputs, not whole-Charter adoption.

### 2. Respect the existing compositional design

Charter is deliberately modular, extensible and composable. Its artefacts, components, reference graph and relationships should support local adaptation. Built-in, shipped and organisational guidance may be refined, extended, adapted or overridden at more local levels, subject to applicable governance and integrity constraints.

Do not equate local adaptation with forking an upstream pack. Investigate existing composition and resolution semantics before claiming a capability gap. Distinguish model expressiveness, implemented behaviour and the granularity of the shipped offering.

### 3. Separate the experiment from the response

- Establish desired ways of working through the actual human interview.
- Compose and use the written Charter, drawing on existing guidance and local adaptations.
- Assess the experience: what worked, what was missing, what was unnecessarily difficult, and why.
- Share evidence with both architectural direction ([the Architect's delegate]) and existing ecosystem stewardship ([the Architect's delegate]). Avoid independently inventing competing solutions.

### 4. Diagnose friction before prescribing remediation

The interview has already exposed synthetic answers, skipped questions, assumed technical choices and implementation anchoring. A more deterministic interview approach is an established research direction, not a prerequisite for completing this interview. Do not reproduce the observed failures in the current undertaking.

| Step | Question |
|---|---|
| 1. Intent | What were we actually trying to accomplish? |
| 2. Decision | What was explicitly agreed, and what remains undecided? |
| 3. Interpretation | Does the proposed approach faithfully reflect that decision? |
| 4. Existing capabilities | Can the intended outcome already be achieved through composition or adaptation? |
| 5. Implementation | Does the actual mechanism behave as intended? |
| 6. Remediation | What, if anything, genuinely needs to change? |

Implementation friction may result from a misinterpretation of an earlier decision. Establish that the interpretation is faithful before treating friction as evidence of a model or implementation deficiency.

### 5. Evolve towards the architectural destination

Wayfinder serves as the architectural compass. [The Architect's delegate] and the existing ecosystem stack should progressively move towards that direction, preserving valuable capabilities rather than assuming a wholesale redesign is necessary.

Incremental evolution, module extraction, selective replacement and alternative experiments remain legitimate paths. If evidence demonstrates that the CLI is fundamentally flawed, a fresh design after extracting what remains valuable is also available. Neither current implementation nor assumptions about its expressive maturity should constrain the intended architecture.

The destination is deliberate. The route is negotiable. Existing release commitments are not automatically changed by this direction; reconcile any implications with [the Architect's delegate].

### 6. Immediate continuation

1. Review the running stack's findings and adjustments.
2. Resume the actual Charter interview.
3. Resolve outstanding ways-of-working choices with the Architect.
4. Compose and review the complete written Wayfinder Charter.
5. Debrief [the Architect's delegate] on demonstrated gaps, limitations and opportunities, including missing authoring resources; update the as-is Charter direction accordingly.
6. Resume architectural elaboration and subsequent implementation work.

### 7. Instructions for the receiving stack

Transcribe this record into the appropriate documentation source-record location, preserving its date, provenance and status. Reconcile it with the existing interview record and architectural direction; link rather than duplicate authoritative material. Do not convert it into new invariants, accepted ADRs, implementation tasks or an activation decision without explicit authority. Retain open questions without allowing them to derail the current Charter undertaking.

Source: Architect's spoken clarification and explicit endorsement, 5 December 2026; [The Architect's delegate]'s consolidated interpretation. No repository changes or further squad dispatch are implied by this record.
