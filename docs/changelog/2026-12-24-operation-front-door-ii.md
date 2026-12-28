---
title: "Operation Front Door II: administering Charter, Pack Composer and Kitty Studio"
description: "Research added: Charter administration for people and agents, Pack Composer against Charter's API, a frontend architecture proposal and eleven worklist questions."
doc_status: active
updated: 2026-12-24T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [research, front-door-ii, charter, pack-composer, kitty-studio]
related:
  - plans/open-decisions
  - architecture/logical-architecture
---

# 2026-12-24 — Operation Front Door II: administering Charter, Pack Composer and Kitty Studio

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every page added is a draft. The reference page changed gains a
> subsection that records a relayed disposition.

## Research added

- **[Operation Front Door II, December 2026](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-front-door-ii-2026-12/README.md)**:
  kept with the research evidence and not published on the site. The
  Operator commissioned it on 24 December 2026, as relayed, in three
  dispatches read as one. It asks how people and agents can administer
  Charter, whether Pack Composer can be revived as a consumer of Charter's
  API, and which frontend foundations would permit a later Kitty Studio. It
  holds the debrief, a proposed frontend architecture, the commission as
  relayed, and evidence: a walk of a disposable pre-release Charter, repeated on the
  released rc.10 jar once it was tagged that day, a
  proof of concept, an unguided agent trial, and four lenses' reports, one
  of them opposed.

  Its headline: Charter's contract already covers the administration
  journey. Pack Composer's server is a second governance system and retires;
  part of its web UI survives. Charter refuses every browser request by an
  accepted decision, so a web frontend needs a stateless host of its
  builder's, or a native shell, or a change that would be Charter's.

## Reference changed

- [Logical architecture](../architecture/logical-architecture.md#administering-charter-through-an-interface):
  a subsection, "Administering Charter through an interface", with a
  diagram. Points marked **Decided** come from the relayed disposition; the
  rest is *Candidate*. Kitty Studio stays the Operator's direction, relayed.

## Worklist

- [Questions left by Operation Front Door II](../plans/open-decisions.md#questions-left-by-operation-front-door-ii):
  Q-1 to Q-11, resolved the same day by the Operator, acting as Architect,
  with [the Architect's delegate], as relayed. Their source record is
  [Operation Front Door II: dispositions Q-1 to Q-11, as relayed](../context/architect-disposition-2026-12-24-front-door-ii.md);
  the logical architecture's subsection cites it.

## Review at landing

Checked by the lander at `bf912c9`: the four MAJOR findings of the
independent review are fixed, the disposition record's hash verifies, and
nothing is marked active or Accepted. In the landing session the Operator,
as Architect, confirmed Q-1 to Q-11 first-hand; the record, the worklist
and the logical architecture say so. "K4::Navigator" and "the Navigator"
in Wayfinder's own prose read "[the Architect's delegate]"; quotations and
the relayed message are unchanged.
Four research descriptions were shortened to the 180-character limit,
which CI's validation of the research section enforces.
