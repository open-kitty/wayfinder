---
title: "Remaining live references to the spec-kitty organisation repointed"
description: "Six links in two live pages repointed from the spec-kitty GitHub organisation to open-kitty; the original copyright notice added beside the current holder."
doc_status: active
updated: 2026-12-26T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [publication, references]
related:
  - changelog/2026-12-16-open-kitty-org-move
  - operations/repository-governance
---

# 2026-12-26 — Remaining live references to the spec-kitty organisation repointed

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every page touched keeps its status.

On the Operator's commission of 26 December 2026 to remove the Open Kitty
repositories' dependencies on the `spec-kitty` GitHub organisation, as
relayed by a coordinating session.

## What changed

- **Links in live pages.** Six links that the
  [move of 16 December](./2026-12-16-open-kitty-org-move.md) left on the
  `spec-kitty` organisation now point at `open-kitty`:
  - [Charter domain](../architecture/domain/charter-domain.md): three links
    to Wayfinder's own research records.
  - [Glossary](../context/glossary.md): two links to Wayfinder's own research
    records and one to Charter's glossary in `open-kitty/spec-kitty-charter`.

  No wording changed.
- **Licence.** The original notice, "Copyright (c) 2026 Spec Kitty, Inc.",
  is added, for historical attribution, above the current holder, Open
  Kitty Community.
  The Operator approved this line on 26 December 2026.

## What was left as written

- **Research** (`docs/research/`): evidence, kept as it was recorded,
  including the inventory of
  [Operation Clean Sweep](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-clean-sweep-2026-12/inventory.md).
- **Source records** in `docs/context/`, where a mention of
  `spec-kitty/wayfinder` is part of what was said.
- **Earlier changelog entries**, including their mentions of the toolkit
  package under its former `spec-kitty` npm scope. The site no longer uses
  it: it builds with `@open-kitty/doc-toolkit`.
