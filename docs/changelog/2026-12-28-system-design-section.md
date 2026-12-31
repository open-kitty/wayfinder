---
title: A System Design section and design discussions
description: "A System Design section, the design studio, holds candidate designs with their discussions. Its first article presents the candidate of wayfinder#180."
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Changelog
kind: Changelog
tags: [design-studio, discussion, site]
related:
  - design
  - operations/design-discussions
---

# 2026-12-28 — A System Design section and design discussions

On the Operator's commission of 28 December (Operation Open Forum): make
the published documentation a surface for architectural deliberation.

## Added

- **[System Design](../design/README.md)**, a new section registered in
  `docs/_meta/sections.yaml` and the site's navigation. It holds candidate
  designs only, each linked to its discussion in the **Ideas** category of
  the Open Kitty community discussions (the Operator's choice of 28 December,
  instead of a category of its own). It says, on the hub and
  on every article, that a design is not accepted architecture and that a
  discussion decides nothing.
- **[Execution domain decomposition and undertaking custody](../design/execution-domain-and-undertaking-custody.md)**,
  the first design article: the candidate direction of
  [wayfinder#180](https://github.com/open-kitty/wayfinder/issues/180), with
  the consumer evidence of spec-kitty-events#455, a reading against the ten
  candidate responsibilities, hypotheses and open questions. The research
  commissioned on wayfinder#180 is separate; the article links it when it
  is proposed. Its discussion is
  [#20](https://github.com/orgs/open-kitty/discussions/20), pinned by number.
- **[Design discussions and page comments](../operations/design-discussions.md)**:
  where the discussions live, where routing is configured, how to open and
  pin a design discussion, and how a renamed or moved page keeps its thread.

## Not changed

- The site's page comments configuration. Ordinary pages keep the Page
  comments category; a design article pins its own discussion by number.
- Every new page is a draft, so Doc Kitty embeds no comments on it. A
  design article links its discussion in its text instead. Under the
  Architect's ruling of 28 December that a page may be `active` with explicit
  Candidate marks (wayfinder#181), an approved design article carries its
  pinned thread embedded.

## Approved

- The Architect approved the System Design hub and the first design article
  as `active` under that ruling, on 28 December
  ([source record](../context/architect-approval-2026-12-28-design-studio.md)).
  The design itself stays Candidate. The operations page and this entry stay
  drafts.
