---
title: "Repository references moved to the open-kitty organisation"
description: "GitHub links and owner/repo references repointed from the spec-kitty organisation to open-kitty after the repositories moved; the site now publishes to open-kitty.github.io."
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [publication, references]
related:
  - operations/repository-governance
---

# 2026-12-16 — Repository references moved to the open-kitty organisation

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every page touched keeps its status.

## What changed

The repositories this knowledge base cites moved from the `spec-kitty`
GitHub organisation to `open-kitty`. Links, owner/repo references and issue
references were repointed:

| Was | Now |
|---|---|
| `spec-kitty/wayfinder` | `open-kitty/wayfinder` |
| `spec-kitty/spec-kitty` | `open-kitty/spec-kitty` |
| `spec-kitty/spec-kitty-charter` | `open-kitty/spec-kitty-charter` |
| `spec-kitty/spec-kitty-events` | `open-kitty/spec-kitty-events` |
| `spec-kitty/doc-kitty` | `open-kitty/doc-kitty` |
| `spec-kitty/spec-kitty-open-packs` | `open-kitty/open-packs` |

The published site moved with the repository, from
`spec-kitty.github.io/wayfinder` to `open-kitty.github.io/wayfinder`; the
site configuration and the built-link check follow it.

Commit-pinned links keep their commits, which exist in the moved
repositories. In source records only link targets and bare URLs changed;
no quoted wording did. Repositories that did not move, package names such
as `@spec-kitty/doc-toolkit`, and the product name are unchanged.

## Correction, 28 December 2026

The sentence "In source records only link targets and bare URLs changed; no
quoted wording did" is not accurate. In seven source records, owner/repo
references and addresses *inside the quoted text* were changed too, for
example `Repository: spec-kitty/wayfinder` to `Repository: open-kitty/wayfinder`.
Each of those records now says so in a note:
[inception brief](../context/inception-brief.md),
[inception dossier](../context/inception-dossier.md),
[Operation Cartography commission](../context/architect-direction-2026-12-07-operation-cartography.md),
[Clear Deck commission](../context/architect-direction-2026-12-11-clear-deck.md),
[Hidden Treasure disposition](../context/architect-disposition-2026-12-11-hidden-treasure.md),
[capability-before-integration debrief](../context/design-debrief-2026-12-12-capability-before-integration.md)
and [Cartographer's Compass commission](../context/architect-direction-2026-12-14-cartographers-compass.md).
The earlier text is in the history of commit `73e3063`.
