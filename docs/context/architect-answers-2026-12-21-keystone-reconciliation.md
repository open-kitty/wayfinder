---
title: "Operation Keystone reconciliation: the Architect's answers of 21 December 2026"
description: "Eight answers given first-hand to the reconciliation session: explicit overrides, ADR pointer notes, #826 a target, D8's completion, two settlers, Q5 and E7-D4, notice."
doc_status: active
updated: 2026-12-21T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, answers, keystone, charter, packs, precedence, core, execution]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-handover-2026-12-21-keystone-consolidated
  - context/architect-rulings-2026-12-21-keystone-gaps
  - plans/open-decisions
---

# Operation Keystone reconciliation: the Architect's answers of 21 December 2026

> [!NOTE]
> **Source record.** Eight questions, in two rounds, put by the session reconciling
> Wayfinder with the
> [consolidated handover of 21 December](./architect-handover-2026-12-21-keystone-consolidated.md)
> (`session_019C2Tk2zc9E9hRBappP5tyM`, Spec Kitty Op
> `01MABKV5KSV0HN5CQ20FEBENE7`), and the answers the Operator, who also
> holds the Architect role, gave there first-hand on 21 December 2026
> through the session's question tool. Each question is given as asked,
> shortened only where marked; each answer is the option chosen, quoted
> as labelled, with the option's description as shown to the Operator.
> In a label, "(Rec.)" marks the option the session recommended.
>
> **Standing.** The Architect's direction, which applies from the moment
> it is given
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
> §2). It accepts no decision record and ratifies no page. Not edited to
> track later decisions.

## 1. A bare same-id redefinition is not an override

**Asked.** "Q8 asks for an 'explicit semantic override' that names the
source pack and version. Ruling A makes the winner 'the holder that builds
on every other holder'. When a dependent pack simply redefines an artefact
with the same id and has no `overrides` relationship, is that a permitted
whole replacement? (This is research §24 item 4, read as yes but left
open; Charter has both mechanisms today.)"

**Answered:** "No: overrides explicit (Rec.)". As offered: "A whole replacement
must be an explicit override naming its target and authored-against
version (Q8). A bare same-id redefinition in a dependent is refused or
surfaced, not silently winning."

This answers
[Keystone research §24 item 4](https://github.com/open-kitty/wayfinder/blob/main/docs/research/keystone-dispositions-2026-12/README.md#24-remaining-consequential-design-questions)
against the research's reading of ruling A. Which of two settling
`overrides` entries prevails was not asked in this round; it is answered
in section 5.

## 2. Pointer notes on ADR-0005, ADR-0007, ADR-0008 and ADR-0011

**Asked.** "Which accepted ADRs may I add dated pointer notes to (text
unchanged, as Q6 did for 0004/0006)? Proposed ADR-0008 and ADR-0011 stay
Proposed either way."

**Answered**, all three options:
- "ADR-0007 (D1, D7, D8, D9)": "§3/D-3a read with D7; §1 read with D8;
  condition 1 read with D1 (a qualified released RC suffices); condition
  4 read with D9 (ordinary registration, once qualified, meets it in
  direction)."
- "ADR-0005 (D8)": "Decision 1 'state machines are candidate mechanisms'
  read with D8: for Core's executor a non-preconfigured definition-driven
  FSM is the direction; elsewhere coordination stays mechanism-neutral."
- "ADR-0008/0011 notes": "Dated notes on the Proposed records: D8 confirms
  ADR-0008's substance (sequence after Saving Grace, no 4.0.0 gate); §1
  and D1/D7 refine ADR-0011. Standing unchanged."

## 3. Charter #826 is a target, not a release condition

**Asked.** "The handover says Charter #826 (requirement kinds; closed by
#831, ADR-0092 on main, no release yet) 'is not deferred beyond 4.0.0',
and also 'no new 4.0.0 prerequisite'. How should Wayfinder record it?"

**Answered:** "Target, not a condition (Rec.)". As offered: "Planning intent
that Charter's contract carries it for 4.0.0; not added to ADR-0007's
release conditions; pack authoring and Core adoption are separate."

## 4. D8: the executor judges the definition's conditions

**Asked** (shortened). "D8 has the executor determine whether declared
fulfilment conditions hold, and speaks of an 'undertaking definition'.
Wayfinder keeps an Undertaking independent of its arrangement, and
fulfilment of the Objective with the accountable party. How should the
reference read D8?"

**Answered:** "Definition's conditions (Rec.)". As offered: "The executor judges
only the definition's declared completion conditions; Objective
fulfilment stays with the accountable party. 'Undertaking definition' =
the executable definition an arrangement runs (a Mission Type in
executable form); a Governed Operation may need none."

## 5. Two settling overrides: ruling A applied recursively

Asked later the same day, after the reconciliation's review, as residual
questions.

**Asked.** "Residual 1 (Keystone ruling A): when two `overrides` entries
would each settle the same contest (e.g. two dependents both override the
same item), which prevails? Charter's ADR-0048 today refuses entries from
two settlers."

**Answered:** "Apply A recursively (Rec.)". As offered: "The settlers are
themselves a contest: the one that builds on the other wins; if
unordered, the composition is refused and surfaced until a common
dependent settles it. No new rule."

## 6. Keystone ruling Q5 bounds E7-D4

**Asked.** "Residual 2: does Keystone ruling Q5 (no workarounds; a narrow
temporary adaptation only by demonstrated necessity, retired with the
corrected release) also bound the 12 Dec ruling E7-D4 that retiring
proxy/shadow 'does not prohibit justified temporary transition
mechanisms'? The branch records this only as Wayfinder's reading."

**Answered:** "Yes, Q5 bounds it (Rec.)". As offered: "Any temporary
transition mechanism around Charter is held to Q5's conditions; recorded
as Decided."

## 7. "The 4.0 line keeps its own track" and "Capability before integration" are superseded

**Asked.** "Residual 3: the strategic direction still says 'The 4.0 line
keeps its own track' and the roadmap 'Capability before integration,
while Charter is unwired'. ADR-0007 (one product line) and the 19 Dec
answer A2 (Charter integration gates 4.0.0) appear to overtake both. The
branch only calls this Wayfinder's reading. Are they superseded?"

**Answered:** "Both superseded (Rec.)". As offered: "Marked superseded by
ADR-0007 §4 and the 19 Dec answers A2, text kept with a dated note."

## 8. Notice of an upstream revision is Charter's to decide

**Asked.** "Residual 4 (Keystone ruling Q8): who gives notice when an
upstream revision affects an artefact authored against an earlier
version? The handover mandates notice but no notification service."

**Answered:** "Charter's to decide". As offered: "Wayfinder records only
the guarantee; the mechanism is wholly Charter's."

## 9. The R-1 heading of 14 December is superseded

> [!NOTE]
> Given in a different session: the session landing pull request 123
> (`session_019C2Tk53DTh9D7u6SzgbjoQ`), on 21 December 2026, through its
> question tool, after review at landing found that the roadmap marked a
> third statement superseded on the strength of answer 7.

**Asked.** "Your answer 7 superseded two sentences. #123 also marks the
roadmap R-1 heading of 14 Dec ('The Legacy release and the successor
integration are distinct undertakings') as superseded 'for Core', citing
answer 7, and narrows 'capability before integration' to 'for Core'. Is
the R-1 heading superseded too?"

**Answered:** "Yes, superseded". As offered: "Record it as your ruling
now, in this landing session."
