---
title: "Engineering handover reconciled"
description: "Three first-hand clarifications recorded and carried to the pages that own them; statements about Core and Charter that had gone out of date corrected."
doc_status: active
updated: 2026-12-29T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Changelog
kind: Changelog
tags: [retirement, compatibility, deployment, charter, core, events]
related:
  - context/architect-clarifications-2026-12-29-retirement-compatibility-reachability
  - context/principles
  - plans/roadmap
  - plans/open-decisions
---

# 2026-12-29 — Engineering handover reconciled

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Two approved hubs, Context and Changelog, gain one row each, and
> six pages become active, all with the Architect's approval. The other pages
> changed stay drafts.

- **Source record:** the Architect's
  [clarifications](../context/architect-clarifications-2026-12-29-retirement-compatibility-reachability.md)
  on retirement order, compatibility and reachability.
- **Principles and the roadmap's integration obligations** say when a competing
  mechanism is retired; the principles also say that compatibility follows
  actual consumers, and the guarantees page links there.
- **Logical architecture:** deployable is not reachable. The
  [worklist](../plans/open-decisions.md#reaching-charter-and-keeping-events-records-from-a-short-lived-environment)
  gains the two questions that follow for Charter and Events.
- **System context:** agents may also consult Charter directly, as the logical
  architecture already said.
- **Operational coordination:** a transition's actions run before the
  progression is recorded, from the Operator's rulings of 28 December.
- **Corrected against the components, as evidence:** Core consumes Charter and
  executes supplied work-package lifecycles on its `main`, within the limits its
  own page names; Charter's ADR-0088 is accepted;
  Charter explains why an item is listed; three inherited repositories are
  archived.
- **Six pages are now active.** The Architect approved them in their
  [review of pull request 193](https://github.com/open-kitty/wayfinder/pull/193#pullrequestreview-6546620843)
  on 29 December, with the words "content is good":
  [logical architecture](../architecture/logical-architecture.md),
  [ecosystem portfolio](../architecture/ecosystem-portfolio.md),
  [candidate realisation](../architecture/candidate-realisations.md),
  [Charter domain](../architecture/domain/charter-domain.md),
  [operational coordination](../architecture/domain/operational-coordination.md) and
  [guarantees](../architecture/domain/guarantees.md). Statements marked
  Candidate on them stay candidates.
- **Not changed:** no invariant, quality attribute or decision record.
