---
title: "Kitty Variation: structural-lint policy"
description: "The policy a structural lint applies to a Kitty Variation tree: sanctioned sections, required fields, exclusions and index rules."
doc_status: draft
updated: 2026-12-27T00:00:00Z
type: Architecture
kind: Reference
tags: [kitty-variation, doctrine, lint]
related:
  - architecture/kitty-variation/convention
---

# Kitty Variation: structural-lint policy

*View: ecosystem doctrine, the documentation convention.*

> [!NOTE]
> **Proposed, not approved.** This page is a draft for the Architect's
> approval ([ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
> Its content is taken from Doc Kitty's generated doctrine at
> [`802de40`](https://github.com/open-kitty/doc-kitty/blob/802de407b2de0dd4f17e22ae5d1e50bcc3f1f4cc/doctrine/kitty-variation/) (evidence, not intended architecture),
> and the machine-readable form is in [`doctrine/kitty-variation/`](https://github.com/open-kitty/wayfinder/tree/main/doctrine/kitty-variation) at the repository root.

A Common Docs structural lint fails a conforming Kitty tree under its default policy: it does not sanction `presentations/` and does not exempt `log.md`. This policy is the Kitty one. A project that renames or adds sections in its section registry keeps its own copy.

- Sanctioned content sections: `index`, `context`, `architecture`, `adr`, `plans`, `api`, `configuration`, `integrations`, `security`, `guides`, `operations`, `migrations`, `changelog`, `presentations`.
- Required frontmatter on every page in scope: `title`, `description`, `doc_status`, `updated`, `kind`.
- Out of frontmatter scope: `**/log.md`, `_meta/**`, `changelog/unreleased/**`.
- Non-content directories: `_meta/`.
- The section index is `README.md`, one index per directory.
- Files allowed at the repository root: `README.md`, `LICENSE`, `CHANGELOG.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `AGENTS.md`.
- Point-in-time content (date-named files) belongs under `adr/**`, `plans/**`, `changelog/**`, `presentations/**`.
- `docs/guides/` is the canonical home for how-to content of either audience.
