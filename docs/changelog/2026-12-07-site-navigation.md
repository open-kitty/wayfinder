---
title: Grouped site navigation
description: The site's sidebar is grouped by kind of page, with a check that every published page is in it; no page moves and no address changes.
doc_status: active
updated: 2026-12-07T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [navigation, documentation, site]
related:
  - context/architect-direction-2026-12-07-navigation
  - context/founding-sources
  - operations/repository-governance
  - context/audience
---

# 2026-12-07 — Grouped site navigation

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. No file is moved or renamed, no published address changes, no
> source record is edited and no page's status changes. Grouping and order in
> the sidebar are for reading. They do not say that any page is ratified,
> current or superseded.

The Architect's
[direction of 7 December 2026](../context/architect-direction-2026-12-07-navigation.md)
accepted a review of the site's navigation and commissioned this change.

## Added

- **Source record: the
  [navigation review response and implementation commission](../context/architect-direction-2026-12-07-navigation.md)**,
  listed in the [Context hub](../context/README.md) and in
  [source records](../context/founding-sources.md).
- **A grouped sidebar**, written by hand in
  [`site/src/navigation.mjs`](https://github.com/open-kitty/wayfinder/blob/main/site/src/navigation.mjs).
  The direction accepts it as an interim realisation, until the Doc Kitty
  toolkit can group pages independently of folders.
  - **Context** shows the orientation pages first. The source records follow
    in one group, by the three kinds that
    [source records](../context/founding-sources.md) defines. The Architect's
    dated directions are newest first.
  - **Architecture** shows the three views of
    [ADR-0003](../adr/0003-wayfinder-scope-authority-and-views.md) as three
    groups, then Assurance and Evidence.
  - **Plans** keeps direction, open questions, the Charter composition
    material and the records of how pages were made apart.
  - **Changelog** is newest first.
  - Labels are short. They are presentation only: every page keeps its title.
- **One external link to the research evidence** on GitHub, in the Evidence
  group of Architecture. No research page is published on the site.
- **"Start here, by reader"** on the [home page](../README.md#start-here-by-reader):
  a starting point for each of the four
  [reader personas](../context/audience/README.md).
- **A navigation check**, run by the `docs-build` job after the build
  ([repository governance](../operations/repository-governance.md#publication)).
  It reads the sidebar of the built site and fails when a published page is
  missing from it, is listed twice, or is listed but does not exist, and
  when the top-level groups differ from the section registry.

## Changed

- **Hub pages** use the same headings and order as the sidebar:
  [Context](../context/README.md), [Architecture](../architecture/README.md),
  [Plans](../plans/README.md) and [Changelog](./README.md).
- **Previous and next links** follow the new sidebar order and show the
  sidebar's short labels. They no longer lead off the site.
- **Templates are no longer in the sidebar.** The ADR template is linked from
  the [Decision Records hub](../adr/README.md), and the canvas template from
  the [Bounded contexts hub](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/contexts/README.md).
- **`CONTRIBUTING.md`** says how to add a page to the navigation and how to
  run the check.

## Not changed

- No address. Every page of the site is where it was.
- The section registry, `docs/_meta/sections.yaml`. The sidebar's top-level
  groups follow it, and the check compares the two.
- The pages of the domain architecture of 7 December 2026 are not part of this
  change. The navigation module says where they go when they arrive, and the
  check fails until they are listed.

## Landing

- The navigation record cites the Architect's confirmation of the neutral
  phrase that replaces the adviser's designation
  ([pull request #9](https://github.com/open-kitty/wayfinder/pull/9#issuecomment-7490675457)).
- An adversarial review found no fault in the navigation check: it fails on
  an omitted page, a missing page, an empty build and a wrong base path.
