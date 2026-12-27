---
title: "Kitty Variation: anti-patterns"
description: "Four ways a docs tree breaks the Kitty Variation, each with its severity and a bad and a good example."
doc_status: draft
updated: 2026-12-27T00:00:00Z
type: Architecture
kind: Reference
tags: [kitty-variation, doctrine, anti-pattern]
related:
  - architecture/kitty-variation/convention
---

# Kitty Variation: anti-patterns

*View: ecosystem doctrine, the documentation convention.*

> [!NOTE]
> **Proposed, not approved.** This page is a draft for the Architect's
> approval ([ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
> Its content is taken from Doc Kitty's generated doctrine at
> [`802de40`](https://github.com/open-kitty/doc-kitty/blob/802de407b2de0dd4f17e22ae5d1e50bcc3f1f4cc/doctrine/kitty-variation/) (evidence, not intended architecture),
> and the machine-readable form is in [`doctrine/kitty-variation/`](https://github.com/open-kitty/wayfinder/tree/main/doctrine/kitty-variation) at the repository root.

## Editing generated output

A fix made in a generated page is lost at the next regeneration and is reported as drift. Fix the source. It is `writing`'s `hand-patching-a-generated-page-to-look-current`, narrowed to a Kitty page, which a `generated` stamp marks as generated.

- Severity: severe.
- Bad: Correcting a typo in a page whose frontmatter carries a `generated` stamp.
- Good: Correcting the typo in the source the `generated` stamp names, then regenerating the page.

## A frontmatter-free index

An `index.md` with no frontmatter, as in base Common Docs, drops the section from navigation and the agent index.

- Severity: severe.
- Bad: `docs/guides/index.md` with a bare `# Guides` heading.
- Good: `docs/guides/README.md` with `title`, `description`, `doc_status`, `updated`, `type: Guide` and `kind: Hub`.

## Status in the wrong field

Recording an ADR decision (`Accepted`) in `doc_status`, or a document lifecycle in the ADR body. `doc_status` is the document; `## Status` is the decision.

- Severity: smell.
- Bad: An ADR with `doc_status: Accepted` in its frontmatter.
- Good: An ADR with `doc_status: active` in its frontmatter and `Accepted` under `## Status`.

## Two index files in one folder

`README.md` and `index.md` side by side serve two files at one address. Keep one.

- Severity: severe.
- Bad: `docs/guides/README.md` and `docs/guides/index.md` in the same folder.
- Good: `docs/guides/README.md` alone.
