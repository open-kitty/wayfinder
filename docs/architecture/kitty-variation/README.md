---
title: Kitty Variation doctrine
description: "The ecosystem-level Kitty Variation documentation convention, held in Wayfinder: its rules, glossary, anti-patterns, procedures and lint policy."
doc_status: draft
updated: 2026-12-27T00:00:00Z
type: Architecture
kind: Hub
tags: [kitty-variation, doctrine, convention]
related:
  - context/operator-ruling-2026-12-27-kitty-variation-home
---

# Kitty Variation doctrine

*View: ecosystem doctrine, the documentation convention.*

> [!NOTE]
> **Proposed, not approved.** These pages and the files under
> [`doctrine/kitty-variation/`](https://github.com/open-kitty/wayfinder/tree/main/doctrine/kitty-variation)
> are drafts for the Architect's approval
> ([ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
> Until then they are not authoritative.

The Kitty Variation is the documentation convention the Open Kitty components
write their docs in: Common Docs (an OKF bundle) with README-as-index, an
authored section registry and a small set of other twists. The Operator ruled
on 27 December 2026 that Wayfinder is the authoritative home of this
ecosystem-level doctrine
([source record](../../context/operator-ruling-2026-12-27-kitty-variation-home.md)).

## What is held here

- [The convention](./convention.md): the principles, the `type`, `kind` and
  `doc_status` vocabularies, the canonical sections and the quality test.
- [Glossary](./glossary.md): the terms, defined once.
- [Anti-patterns](./anti-patterns.md): four ways a tree breaks the convention.
- [Procedures](./procedures.md): scaffold, write, find and convert, with no tool
  named.
- [Structural-lint policy](./structural-lint-policy.md): what a structural lint
  checks on a Kitty tree.

The same content is held in machine-readable form, in the kinds of Charter's
packs contract, under `doctrine/kitty-variation/` at the repository root. The
pages and the files say the same thing. A change to the doctrine changes both,
in one pull request.

## Who holds what

| Holder | What it holds |
|---|---|
| Wayfinder (here) | The ecosystem-level doctrine: what the convention says. |
| Doc Kitty | Its application, implementation and user guidance: the toolkit that renders and validates the convention, the vocabulary its validator enforces, its guides and skills, and the doctrine files it generates from that vocabulary. It references this doctrine rather than maintaining an independent one. |
| Open Packs | A copy in its `writing` pack, taken from Doc Kitty. What becomes of it is not decided. |

The pages were first taken from Doc Kitty's generated doctrine at
[`802de40`](https://github.com/open-kitty/doc-kitty/blob/802de407b2de0dd4f17e22ae5d1e50bcc3f1f4cc/doctrine/kitty-variation/)
(evidence). Doc Kitty generates those files from its validator's vocabulary
(`src/lib/vocabulary-core.mjs`), so the toolkit and its statement of the
convention cannot drift apart inside Doc Kitty. Whether Doc Kitty also checks
its files against this doctrine is for Doc Kitty to decide
(open-kitty/doc-kitty#507).

## Known differences between the copies

On 27 December 2026 the Open Packs `writing` copy (open-kitty/open-packs at
`2216606`) matched Doc Kitty's files in content, apart from formatting, with
one exception. Doc Kitty's structural-lint policy also leaves
`changelog/unreleased/**` out of frontmatter scope; the Open Packs copy does
not. This doctrine follows Doc Kitty's.
