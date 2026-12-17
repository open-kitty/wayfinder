---
okf_version: "0.2"
title: "Operation Front Door: further consumer evidence from Undertaking I"
description: "A failed open-packs upgrade, a governed Op journey in doc-kitty and a Lander session that missed existing guidance, relayed on the Operator's request. Evidence."
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, front-door, consumer-journey, core]
related:
  - research/operation-front-door-2026-12
  - research/operation-front-door-2026-12/design
---

# Operation Front Door: further consumer evidence from Undertaking I

*Research evidence, 17 December 2026. Relayed by the Cloud Kitty Root
Dispatcher at the Operator's request, after this body of research was first
proposed, from Cloud Kitty's Undertaking I qualification work. Everything
below is **relayed**: the session that prepared this page did not reproduce
it. The Operator asked that the open-packs upgrade and distribution
remediation stay **outside** the Front Door design: they are recorded as
referred findings, not design scope, and no compatibility mechanism is
proposed. Where an item bears on the design, its disposition is on the
[findings page](../README.md#5-disposition-of-the-squads-findings).*

## A. The failed open-packs upgrade

Three separate findings, kept separate as relayed.

**A.a Incomplete release-index dependency availability.** The GitHub
release index carries `spec-kitty-cli`, `spec-kitty-services` and
`spec-kitty-events` 12.0.0 only. It has no `spec-kitty-events` 6.x, which
3.2.7 needs; no 11.x, which RC9 needs (`>=11.5.0,<12`); and no
`spec-kitty-tracker` at all, which RC9 uses at 0.5.2. Index-only installs of
both 3.2.7 and RC9 are unsatisfiable (a `uv` dry run). Core's README `uv`
install fails as written today.

**A.b Inconsistent historical project metadata and tool surfaces in
open-packs.** Its skills manifest has an `origin` field that 3.2.7 cannot
read, so a newer CLI wrote it despite the project's 3.2.5 stamp. Command
skills have drifted; a merge command is missing and a consolidate command is
unowned. `SNAPSHOT_DRIFT` is reported on 15 Missions.

**A.c Version advancement despite unsuccessful migration.** 3.2.7's
`upgrade --yes` exited 1, yet stamped the project 3.2.7 and recorded 12
migrations, after which RC9 accepted the project.

## B. The governed Op journey in doc-kitty

From a qualification session running a full Op on the released RC9 in
doc-kitty, profile `reviewer-renata`.

- **Charter context.** It gave `scope_filtered` catalogue-miss warnings for
  Python and Java artefacts in a TypeScript project, and showed only 8 of 16
  policy bullets ("INCOMPLETE … Policy Summary").
- **Model routing.** Dispatch's advisory model routing named an older model
  identifier.
- **Closing the Op.** RC9 committed the Op record automatically, without
  asking and without the session's commit trailers. It copied the evidence
  into `.kittify/evidence/<id>/` but left it untracked. The record stores
  `evidence_ref` as an absolute scratchpad path that resolves nowhere else.

## C. A Lander session that did not find the guidance for its task

The Operator's observation, 17 December 2026, about 21:35 UTC, relayed by
the Dispatcher as evidence.

- A fresh Wayfinder Lander session, on the corrected environment, did not
  use the available landing skill or guidance, or the instrument's squad
  procedure, until the Operator told it to.
- It hand-rolled a landing script that claimed pull requests before checking
  they could be merged (#67, #68), and read the procedure's pack YAML
  directly although the instrument was available.
- A contributing factor, from the Dispatcher's side: its commission listed
  the rules inline and named no skill or guidance to load. A retyped list of
  rules stood in for a pointer, the pattern the Lab's handover warned
  against.
- The Dispatcher's reading: the standing orientation plus a commission did
  not lead the session to discover the existing operational guidance for its
  task. Reach again, not content.
- The corrective on the commissioning side, as relayed: commissions name the
  skill, procedure or guidance to load, with the command that loads it,
  rather than restating its rules.

## How this sits with this research

- The incomplete charter policy summary is the same observation all four
  squad delegates reported in the same repository (they are not independent
  of one another; the qualification session is a separate session).
- C is the behaviour the [qualification approach](../design.md#7-qualification)
  looks for, observed failing in a session that had the incumbent standing
  orientation: it is one data point for that arm, from a session this
  research did not run.
- The Op journey itself is the Operator's condition for Undertaking II to
  proceed, and is now reported as demonstrated. This research was not done
  inside a governed Op; see the [practical experience](../catfooding.md).
