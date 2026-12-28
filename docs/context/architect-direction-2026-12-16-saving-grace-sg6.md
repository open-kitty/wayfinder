---
title: "Operation Saving Grace SG-6: architectural reconciliation, as relayed"
description: "The relayed commission of 2026-12-16 for Wayfinder's reconciliation, with the statements of D-1, D-1a, D-2, D-3 and D-10 as the dispatching session passed them on."
doc_status: active
updated: 2026-12-16T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [direction, source-record, core, charter, release, saving-grace]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-closeout-2026-12-16-bring-down-the-house
  - context/architect-direction-2026-12-16-bring-down-the-house-extension
  - context/architect-correction-2026-12-16-bring-down-the-house-d1
  - adr/0007-core-executes-work-and-consumes-established-governance
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
---

# Operation Saving Grace SG-6: architectural reconciliation, as relayed

> [!NOTE]
> **Source record, second hand.** Three messages sent on 16 December 2026 by
> the dispatching session of the lab of [the Architect's delegate] to the session that had run
> Operation Bring Down the House. They pass on a commission and statements
> the dispatcher attributes to [the Architect]. **The recording session did not
> receive any of this text from the operator directly.** It showed the
> operator the substance in its own session and asked whether to take the
> work using that wording; the operator answered, verbatim: "Yes, take SG-6
> as a follow-up PR stacked on #62 Inform the dispatcher". That answer is
> the only part of this page the operator typed to the recording session.
>
> The dispatcher's texts are copied between the markers, unchanged apart
> from designations, which are replaced by neutral phrases in square
> brackets as on earlier records. Its
> lists of sibling sessions and working rules are left out and marked.
> Where a passage is the dispatcher's summary and where it is offered as
> [the Architect]'s own words is stated before each.
>
> **Nothing here is confirmed in a public record.** This page ratifies
> nothing, changes no status and is not edited to track later decisions.
> "#62" is Wayfinder pull request 62; "SG-3" is a sibling part of Operation
> Saving Grace, run by another session.

## 1. The commission (the dispatcher's summary of [the Architect]'s direction)

> New commission from [the Architect]: Operation Saving Grace (capability replacement), which builds on your research. Your part is SG-6, Wayfinder architectural reconciliation, in open-kitty/wayfinder:
>
> - Record the agreed decisions D-1, D-1a, D-3 and D-10 as [the Architect] now states them: Mission Types are not intrinsically Core's; Core owns operational interpretation, execution and coordination; a governed Core obtains definitions through Charter, an ungoverned Core executes explicitly supplied definitions without Charter; the same executor serves both. D-3: no provider / responding / unavailable; absence is ordinary; unavailability is intelligible, never silently absence; continue or refuse by obligation and operation, no blanket gates. D-10: one evolving product line, RC9 baseline, intended direction is for stable 4.0.0 to embody the replacement, subject to implementation, integration and qualification.
> - Reconcile ADR-0004 A4 and your proposed ADR-0007 with this direction.
> - Distinguish clearly: accepted architectural direction / implementation decisions / experimental findings / outstanding release conditions.
> - Make sure the historical Legacy restriction against new service integration does not accidentally constrain the successor direction on the single product line.
>
> Decide with [the Architect]'s PR review whether this extends #62 or is a follow-up PR; default to a follow-up PR stacked on #62 so #62 stays reviewable. Nothing marked Accepted unless [the Architect] accepts it.

*(The dispatcher's list of sibling sessions and its working rules followed
and are not recorded.)*

## 2. Two further items the dispatcher named

From its second message, the dispatcher's words:

> Remaining SG-6 items not in your list: reconcile ADR-0004 A4 with the direction, and record that the historical Legacy restriction against new service integration does not constrain the successor direction on the single product line (the commission states this).

## 3. D-1a, offered as [the Architect]'s own words

From the dispatcher's third message. It says [the Architect] "has since stated
D-1a in their own words (decision on SG-3's design, ~21:55Z)", and quotes:

> An ungoverned project can explicitly supply executable Mission Type definitions. A definition that is present and valid is available. Duplicate identifiers must produce an intelligible refusal rather than implicit precedence. No organisational layering, project-over-installation overrides, or embedded offering-resolution machinery. A governed project obtains its applicable definition through Charter. It must not silently fall back to local definitions.

## 4. Two further statements, in the dispatcher's summary

From the same message, the dispatcher's words:

> Also: the executable MissionDefinition is persisted at Mission creation as a recorded input (not a cache of Charter's answer; current guidance and applicability remain separate), and D-2: the intended 4.0.0 arrangement is that Core no longer bundles the incumbent governance pack.
