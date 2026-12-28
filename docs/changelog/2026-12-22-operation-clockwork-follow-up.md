---
title: "Operation Clockwork, follow-up: the surviving execution machinery and its boundaries"
description: "Research added: what Core's executor does after Saving Grace, its readiness for Charter's lifecycle contract and its coupling with Events. Evidence, not decisions."
doc_status: active
updated: 2026-12-22T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [research, clockwork, core, events, charter, orchestrator, definition-driven]
related:
  - plans/open-decisions
  - architecture/domain/operational-coordination
  - architecture/observed-implementation
---

# 2026-12-22 — Operation Clockwork, follow-up: the surviving execution machinery and its boundaries

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every page added is a draft, and no reference page was changed.

## Research added

- **[Operation Clockwork, follow-up, December 2026](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-clockwork-follow-up-2026-12/README.md)**:
  kept with the research evidence and not published on the site. It bears on
  the investigation of Core's receiving side, which the dispositions of 22
  December, as relayed, place after Charter's lifecycle provision, and
  covers the parts its commission says may proceed at once. It first
  recovers what Operation Clockwork and Operation Crossroads established. It
  holds, as research evidence:
  - [a responsibility and dependency map](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-clockwork-follow-up-2026-12/responsibility-map.md)
    of Core at `fc3e5231`: per capability, who decides, from what, and what
    is recorded; the inventory of generic, transitional, duplicated and
    hard-coded semantics; the state of Crossroads' findings at the current
    revision;
  - [the receiving seam](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-clockwork-follow-up-2026-12/receiving-seam.md):
    Charter's lifecycle contract, as it stands on a pull request and an
    unmerged branch, against Core's intake, record, revision identity and
    guards;
  - [the coupling with Events](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-clockwork-follow-up-2026-12/events-coupling.md),
    tested against its opposite reading with probes on Events 12.0.0 and
    unreleased 13.0.0: which step toward definition-driven execution needs
    which change there, what the record holds for each kind of history, and
    the compatibility and release-allocation evidence;
  - [representative journeys](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-clockwork-follow-up-2026-12/journeys.md)
    run governed through an unreleased build of Core `main`, the released
    Charter service `service-v0.1.0-rc.7`, Open Packs `v0.3.0` and Events
    12.0.0. They are not qualification evidence for Core issue 8410;
  - [the separate Orchestrator repository](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-clockwork-follow-up-2026-12/orchestrator.md)
    as it is at `55df93b1`;
  - [options, dependencies, open points and corrections of fact](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-clockwork-follow-up-2026-12/options-and-sequencing.md),
    with what an opposed review removed from the draft;
  - the records of seven delegates, of the opposed reviewer and of the
    claims verifier as returned, notes on the reviews, and the scripts,
    transcripts and census.

  It decides nothing and authorises nothing. It designs no state machine,
  record kind or contract, proposes no release prerequisite, and chooses
  neither retention nor reconstruction. An opposed review withdrew a staged
  sequence the draft had proposed; its dissent is kept with the record.

## Source record

- [The commission, as relayed](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-clockwork-follow-up-2026-12/commission.md):
  the Operator's instructions of 22 December 2026 and the commission
  "Surviving execution machinery and its boundaries", as the dispatcher of
  the lab of [the Architect's delegate] relayed them. Kept with the research, as Crossroads' commission
  is; it is not entered among the source records.

## Indexed

- [Research evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/README.md): one row.

## Not changed

No page of the reference, no decision record and no worklist entry. The
research offers two corrections of fact to
[observed implementation](../architecture/observed-implementation.md), one
new open point, and evidence against entries the worklist already holds;
they are on its options page for whoever reconciles the reference.
