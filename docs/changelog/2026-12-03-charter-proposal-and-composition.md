---
title: Charter proposal trial and Charter composition material
description: A candidate charter, not adopted; the trial as research; Charter composition design material; the ways of working ratified and the reader personas approved (5 December 2026).
doc_status: active
updated: 2026-12-07T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [charter, composition, research, design-sessions]
related:
  - plans/charter-composition
  - context/charter-composition-proposal
  - context/charter-composition-brief
  - context/architect-direction-2026-12-03-charter-proposal
  - operations/ways-of-working
  - context/audience
  - context/architect-ratification-2026-12-05-ways-of-working
  - context/architect-confirmation-2026-12-05-markers-and-personas
---

# 2026-12-03 — Charter proposal trial and Charter composition material, with the ways of working ratified and the reader personas approved

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing itself. Every new page is `draft` except the ways of working and the
> four personas, which the Architect approved. No accepted ADR is changed. No architectural question
> is resolved and no semantics are decided.

## Added

- **The agent-proposed charter configuration, as research evidence**
  ([configuration](https://github.com/open-kitty/wayfinder/blob/main/docs/research/wayfinder-charter-proposal-trial-configuration/README.md)).
  An agent composed a Spec Kitty charter for Wayfinder from Wayfinder's records
  with the legacy CLI. No interview took place, and the Architect has stated
  that it "has not been adopted" and that "Neither your synthesised interview
  answers nor your local activation constitutes a human decision." On the
  Architect's decision of 4 December 2026, the exact files are kept with their
  provenance, versions and checksums, outside any operational configuration
  path. No `.kittify/` configuration is added to the repository.
- **Research record: the Wayfinder charter proposal trial**
  ([record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/wayfinder-charter-proposal-trial.md)).
  It covers:
  - reusable Charter components, project-specific additions, gaps in the
    offering and adoption friction;
  - the Architect's explanation that the legacy CLI used is incompatible with
    the Charter-service-aligned packs, kept apart from independent concerns
    (authority, preference elicitation, composition, activation, operational
    side effects);
  - why the agent opened governed Ops;
  - the agent's own errors.

  It is listed in the [research index](https://github.com/open-kitty/wayfinder/blob/main/docs/research/README.md).
- **Research record: Charter composition, first reading of the interview**
  ([record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/charter-interview-composition-first-reading.md)).
  The synthesis's first reading of how Charter represents the interview's
  composition patterns, kept unchanged with a qualifying note: a local
  override is not a fork, and `refines` is live in the service.
- **Source records: the Architect's
  [direction on the Wayfinder charter proposal](../context/architect-direction-2026-12-03-charter-proposal.md)**,
  the statements of 3 December 2026 that the record quotes, and the Architect's
  [answers in the charter discussion](../context/architect-interview-2026-12-04-wayfinder-charter.md),
  extended as the discussion proceeds. No answer adopts a charter.
- **Source record: the Architect's
  [direction on the Charter undertaking](../context/architect-direction-2026-12-05-charter-undertaking.md)**
  of 5 December 2026, which sets the immediate priorities. It is a direction
  record, not an ADR, and authorises no implementation or ratification.
- **Source records.** The Architect and their adviser's
  [preference-driven Charter composition proposal](../context/charter-composition-proposal.md),
  verbatim with its three illustrations, and the Architect's
  [assignment](../context/charter-composition-brief.md) that came with it. Both
  are listed among the [source records](../context/founding-sources.md). The
  proposal's direction is endorsed by the Architect; its detailed semantics,
  schema and allocation remain candidates.
- **Design-session material:**
  [preference-driven Charter composition](../plans/charter-composition/README.md).
  It contains:
  - a reconciliation with the intended Charter model;
  - candidate terms and seven semantic distinctions;
  - discovery and elicitation semantics;
  - scenarios;
  - candidate guarantees and acceptance scenarios, numbered CG and CAS and
    kept out of the registers;
  - a research correlation;
  - questions CQ-1 to CQ-26 and three alternative approaches;
  - a synthesis of what the charter interview showed: composition patterns,
    independent utility and three traceability concerns, with proposed
    documentation changes for review (none applied). Its first reading of
    composition (partial adoption needs a fork; `refines` is dormant) was
    revised on the Architect's clarification of 5 December 2026, and is kept
    as research evidence with its qualification.

  It is material for the Architect and an adviser, and it decides nothing.

- **Audiences.** A new folder,
  [`docs/context/audience/`](../context/audience/README.md), with reader
  personas: the Innocent Bystander (supplied by the Architect), and drafts for
  the Software Engineer (adapted from the writing pack), the Architect (as a
  reader, not the role) and the Kitty Maintainer. The Architect approved all
  four on 5 December 2026; their approval markers are presented in the pull
  request for confirmation. Pages can name their intended readers through
  `audience` metadata.

- **Ways of working, ratified.**
  [`docs/operations/ways-of-working.md`](../operations/ways-of-working.md)
  sets out how contributors work in Wayfinder, composed from the Architect's
  interview answers. The Architect ratified it on 5 December 2026 at revision
  `9408114`
  ([decision](../context/architect-ratification-2026-12-05-ways-of-working.md)).
  It carries the ADR-0001 approval marker, which the Architect confirmed in
  the pull request
  ([confirmation](../context/architect-confirmation-2026-12-05-markers-and-personas.md)). This ratifies practices. It does not adopt or activate any
  technical Charter configuration.
- **Source record:** the Architect's
  [ratification decision](../context/architect-ratification-2026-12-05-ways-of-working.md).
- **Source record:** the Architect's
  [follow-up brief](../context/charter-composition-follow-up-brief.md) of
  5 December 2026, with the participation images it came with
  ([`docs/context/assets/participation/`](https://github.com/open-kitty/wayfinder/tree/main/docs/context/assets/participation)).
- **Source record:** the Architect's
  [confirmation of the markers and approval of the personas](../context/architect-confirmation-2026-12-05-markers-and-personas.md)
  of 5 December 2026.
- **Landing.** The Architect confirmed the persona markers in the landing pass
  on 2026-12-06
  ([comment](https://github.com/open-kitty/wayfinder/pull/7#issuecomment-7452418963)).
  The branch history was cleaned up and rebased, and the confirmed revisions
  are preserved as the tags
  [`confirmed/ways-of-working-c89f718`](https://github.com/open-kitty/wayfinder/tree/confirmed/ways-of-working-c89f718)
  and
  [`confirmed/personas-69f1aa2`](https://github.com/open-kitty/wayfinder/tree/confirmed/personas-69f1aa2).
- **Design material:**
  [participation and delegated authority](../plans/charter-composition/participation-and-authority.md),
  kept for later consideration.

## Changed

- [Context index](../context/README.md): lists the audiences.
- [`AGENTS.md`](https://github.com/open-kitty/wayfinder/blob/main/AGENTS.md):
  points to the ways of working, and labels its two guardrails as summaries
  of applicable governance.
- [`CONTRIBUTING.md`](https://github.com/open-kitty/wayfinder/blob/main/CONTRIBUTING.md):
  references the ways of working, and keeps the mechanics; steps 5 to 7 link
  there.
- [Repository governance](../operations/repository-governance.md): a draft
  section on authority to instruct merges. It records the observed technical
  permissions, and that no authorised maintainers are named yet.
- [Operations index](../operations/README.md): lists the ways of working.
- [Plans index](../plans/README.md): lists the charter composition questions
  among the pages that hold questions.
- [Source records](../context/founding-sources.md) and the
  [context index](../context/README.md): list the direction, the composition
  proposal and its assignment.
- [Research index](https://github.com/open-kitty/wayfinder/blob/main/docs/research/README.md):
  lists the trial record.
