---
title: "Roadmap corrections after the RC9 debrief: the 4.0.0 gate and Charter's service releases"
description: "Superseded release statements marked in three planning pages, and Charter's service releases since rc.3 recorded, after the RC9 debrief."
doc_status: active
updated: 2026-12-20T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [roadmap, release, charter, core, corrections]
related:
  - plans/roadmap
  - plans/strategic-direction
  - plans/charter-integration-dependencies
  - context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers
  - adr/0007-core-executes-work-and-consumes-established-governance
---

# 2026-12-20 — Roadmap corrections after the RC9 debrief

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every page touched is a draft, and no direction is added: each
> correction points to an accepted ADR or to the Architect's answers of 19
> December 2026, which the pages already cite elsewhere.

## Why

A debrief of the ecosystem since the `v4.0.0rc9` tag, and a read-only
review squad on the roadmap (planner, architect and an opposed reviewer),
found statements that would lead a reader into the wrong action. The
Operator commissioned the corrections the three reviewers agreed on, and
no more. The debrief itself is not kept in this repository.

## Changed

- **[Roadmap](../plans/roadmap.md)**
  - Section 1: the bullet "The Legacy release line is a separate
    undertaking" is struck through and marked superseded, citing ADR-0007
    section 4 and answer A2.
  - Section 2: the Charter "Release" cell is dated as observed on 14
    December, with the service tags rc.4 to rc.6 (16 to 19 December) and
    rc.6's jar-only form added.
  - Section 4: "A next release candidate of the service" is marked done;
    "The remaining work of Core's release line … Independent" is marked
    superseded, citing A2 and A3.
  - The six rulings: R-1 keeps its words and gains a pointer to A2. Whether
    A2 replaces R-1 outright is left to the Architect.
- **[Strategic direction](../plans/strategic-direction.md)**: a
  supersession note on "The Legacy release" and on the "Release planning
  unchanged" bullet, citing ADR-0007 section 4 and answers A1 to A3. The
  text of 12 December is kept as history.
- **[Integration dependencies](../plans/charter-integration-dependencies.md)**:
  the rc.3 distribution row gains the later tags and rc.6's jar-only form
  (Charter retired native builds; ADR-0010 makes them optional).

## Not changed

ADR-0008 and ADR-0011 are Proposed and are not written in as direction. No
new section on what gates Core 4.0.0, and no additions to sections 5, 6
or 8: those wait on the Architect's answers.

Outside the commissioned list, and left for the Operator to decide, these
statements still read as before 19 December:

- [Roadmap](../plans/roadmap.md), section 1: "The Legacy release and the
  successor integration are distinct undertakings" (marked under R-1).
- [Strategic direction](../plans/strategic-direction.md): "The Legacy
  release. The 4.0 line keeps its own track".
- [Integration dependencies](../plans/charter-integration-dependencies.md):
  the rows "A next release candidate" and "Core's release line".
- The roadmap's `description`: "reconciled twice on 14 December 2026".

## Evidence

Charter's service tags `service-v0.1.0-rc.4` (commit `b5801cc`,
2026-12-16T20:03Z), `service-v0.1.0-rc.5` (`8a4e635`, 2026-12-17T16:10Z)
and `service-v0.1.0-rc.6` (`956ec71`, 2026-12-19T06:49Z), read from
open-kitty/spec-kitty-charter with `git ls-remote` and a shallow tag fetch
on 20 December 2026. The tags are lightweight, so the times are the tagged
commits' dates. The jar-only form: spec-kitty-charter
`docs/adr/0090-the-service-is-distributed-as-a-jar-native-image-retired.md`
and `.github/workflows/service-release.yml` at `956ec71`.

## Review before landing

An editorial review by a separate read-only session (reviewer profile) on
20 December 2026 checked the quotations against their sources, the links
and anchors, the tag dates and the scope. Its fixes are folded in: Charter's
ADR-0090 cited by path and commit, the dependencies row labelled with that
page's own labels, ADR-0007 section 4 cited as intended direction, and the
statements outside the commissioned list named above.

At landing, on 20 December 2026, the landing session checked every
quotation from the Architect's answers of 19 December 2026 (A1 to A3) and
from ADR-0007 section 4 against its source, and each answer's attribution;
all hold. The Operator confirmed the landing in that session. Nothing was
changed, and the statements named under "Not changed" are untouched. This
section approves nothing.
