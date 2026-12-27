---
title: "Kitty Variation: glossary"
description: "The terms of the Kitty Variation documentation convention, defined once and cited by the convention and its procedures."
doc_status: draft
updated: 2026-12-27T00:00:00Z
type: Architecture
kind: Glossary
tags: [kitty-variation, doctrine, glossary]
related:
  - architecture/kitty-variation/convention
---

# Kitty Variation: glossary

*View: ecosystem doctrine, the documentation convention.*

> [!NOTE]
> **Proposed, not approved.** This page is a draft for the Architect's
> approval ([ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
> Its content is taken from Doc Kitty's generated doctrine at
> [`802de40`](https://github.com/open-kitty/doc-kitty/blob/802de407b2de0dd4f17e22ae5d1e50bcc3f1f4cc/doctrine/kitty-variation/) (evidence, not intended architecture),
> and the machine-readable form is in [`doctrine/kitty-variation/`](https://github.com/open-kitty/wayfinder/tree/main/doctrine/kitty-variation) at the repository root.

The vocabulary of the Kitty Variation documentation convention, minted once here and cited by the styleguide and the procedures.

- **doc_status**: The one lifecycle field of every page: draft, active, deprecated, superseded, durable. A project may add values but not remove these. A draft page is not authoritative and is left out of feeds, the sitemap and the agent index; a site may still render it.
- **generated page**: A page a producer writes from a source file, marked with a `generated` stamp. Its source is the place to edit; the page is regenerated.
- **Hub**: The `kind` of a page whose job is to index other pages: a section index or a link list. Every section index is a Hub.
- **kind**: The frontmatter field that says what kind of page it is and how to read it: a Divio quadrant (Tutorial, How-To, Reference, Explanation) or a structural kind such as Hub or ADR. Required on every page.
- **Kitty Variation**: The documentation convention Doc Kitty implements: the Common Docs convention (an OKF bundle) with a small set of deliberate twists, chief among them README-as-index with frontmatter and an authored section registry.
- **README-as-index**: The rule that a directory's index page is `README.md`, not a frontmatter-free `index.md`, and that it carries frontmatter like any page, so one file serves a code host and the rendered site.
- **section registry**: The authored data file `docs/_meta/sections.yaml` that declares each section's id, label, order, type, purpose, feeds and sub-path types. Navigation and type derivation read it.
- **type**: The frontmatter field that says where a page lives: its section. Optional in the Kitty Variation, because it is derived from the section registry when omitted.
