---
title: "Repository references moved to the open-kitty organisation"
description: "GitHub links and owner/repo references repointed from the spec-kitty organisation to open-kitty after the repositories moved; the site now publishes to open-kitty.github.io."
doc_status: draft
updated: 2026-12-16T00:00:00Z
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
