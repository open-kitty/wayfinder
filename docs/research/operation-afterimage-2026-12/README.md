---
okf_version: "0.2"
title: Operation Afterimage, December 2026
description: "What of incumbent governance and Charter provisioning remains in Core at f4038660, what is legitimate, and an ordered retirement proposal. Evidence and advice."
doc_status: draft
updated: 2026-12-23T00:00:00Z
type: Context
kind: Hub
tags: [research, afterimage, core, governance, provisioning, mission-type, retirement]
related:
  - research
  - research/operation-afterimage-2026-12/debrief
  - research/operation-afterimage-2026-12/commission
  - research/operation-afterimage-2026-12/evidence
  - plans/open-decisions
  - adr/0007-core-executes-work-and-consumes-established-governance
  - research/operation-ancestral-debt-2026-12
  - research/operation-crossroads-2026-12
audience:
  - profile: architect
    guidance_text: Whether the displaced responsibilities have actually left Core, what remains and why, and ten questions put to you in the worklist.
  - profile: kitty-maintainer
    guidance_text: An inventory with locations and reachability, and five ordered retirement slices with the behaviour each must keep. It authorises no implementation.
---

# Operation Afterimage, December 2026

*Research evidence and advice, 23 December 2026. Not architecture, not
guidance and not a decision. One research session, working as a governed Op
on the released Spec Kitty 4.0.0rc9, commissioned by the Operator as relayed
by the Root Dispatcher, with six delegates it started, one of them opposed.
They were not independent of it. Core was read and run at
[`f40386603b26`](https://github.com/open-kitty/spec-kitty/tree/f40386603b26ee389f828eeb54391cec5fbcff89);
nothing in Core was changed.*

## The question

"Which responsibilities, mechanisms and artefacts associated with incumbent
governance or Charter-owned provisioning remain in Core, and which of them
still serve a legitimate architectural purpose?"
([the commission, as relayed](./commission.md))

## The answer, in brief

The large liability the commission feared does not exist at the baseline.
Core ships no catalogue of Mission Types, profiles or doctrine, `init` seeds
no Mission Type, creation with nothing supplied refuses, and the provider seam
keeps absence, an answer and unavailability apart. What remains is small:

1. Core still selects a Mission Type itself (`software-dev` at creation), and
   records it wrongly on every Decision Moment event.
2. Local definition surfaces stay reachable in governed projects:
   `design-context`, and the `mission-type` commands, one of which recorded a
   local definition with the provider unreachable.
3. `init`, `doctor` and `verify-setup` still depend on rc9's catalogue layout.
4. Core ships text that presents incumbent governance, or this repository's
   own, as live in user projects.
5. Dead mechanisms with no reader.

The debrief proposes five ordered retirement slices, R1 to R5, each with the
guarantees it must keep and a behavioural check, and leaves ten questions and
Core #8470 to the Architect and the Operator.

## Pages

| Page | What it holds |
|---|---|
| [Debrief](./debrief.md) | Baseline and scope; the remaining mechanisms with consumers, reachability and ownership; retain, transfer or retire for each; what is legitimate and why; R1 to R5 with dependencies, consequences, guarantees and checks; contrary findings, uncertainties and assumptions |
| [The commission, as relayed](./commission.md) | The commission and the Operator's decision on concluding, as relayed |
| [Evidence](./evidence/README.md) | The squad brief, the six lenses' reports as returned, the coordinator's verification |

## Questions for the Architect and the Operator

Recorded in the worklist:
[questions left by Operation Afterimage](../../plans/open-decisions.md#questions-left-by-operation-afterimage).
Q1 asks whether Core may hold a default Mission Type at creation, keeping four
cases apart; Q6 asks how the explicit-supply commands behave in a governed
project. R1 and R2 wait on them.

## Reported to Core

The research found two defects in retained migration behaviour, which are not
questions: the upgrade's in-flight stop misses a default Mission with an issued
step when the upgrade runs from `main`, and `upgrade --dry-run --json` omits
the incumbent-paths notice. They are reported to Core in one issue,
[open-kitty/spec-kitty#8486](https://github.com/open-kitty/spec-kitty/issues/8486).

## What it does not do

It decides nothing and authorises nothing. It starts no retirement work, adds
no release prerequisite, practice or check, and does not interrupt Charter's
S2, lifecycle or consumer qualification work. Test-gate retirement in Core is
Operation Shattered Glass's (Core #8399); the test residue found here is
offered to it in the evidence, not proposed.
