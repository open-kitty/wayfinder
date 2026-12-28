---
title: Architect's direction on where research evidence is kept
description: The Architect's direction of 2026-12-01 that historical evidence lives in the Wayfinder repository under docs/research, clearly separated from guidance.
doc_status: active
updated: 2026-12-01T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, research-evidence]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-brief-2026-12-01-design-handbook
  - adr/0003-wayfinder-scope-authority-and-views
---

# Architect's direction on where research evidence is kept

> [!NOTE]
> **Source record.** The Architect's direction of 1 December 2026, given to the
> coordinating agent session in reply to its report of three possible
> placements for the Operation Rosetta evidence (a private planning repository;
> a top-level folder of this repository outside `docs/`; the Spec Kitty core
> repository). The text is the Architect's, unchanged. It follows the
> [brief of the same day](./architect-brief-2026-12-01-design-handbook.md),
> whose section 2 asked that the proposed placement be reported before
> publication. This page is not edited to track later decisions. It is a later
> direction of the Architect, not a founding source
> ([source records](./founding-sources.md)).

Historical evidence to live in the wayfinder repository, under `docs/research`  ( these historical records and investigation findings are pertinent. They just need to be clearly separated from actual guidance. ).

## What the direction does not say

Recorded by the coordinating session, not by the Architect:

- It does not mention the public documentation site. `docs/` is what the site
  renders, so the records under `docs/research` appear on the site once the
  pull request that adds them is merged. The brief's section 2 says "Do not
  publish the raw investigation reports to the public docsite without explicit
  approval." The coordinating session read the direction as that approval and
  said so in the pull request; if it is not, the section can be kept in the
  repository and left out of the site with one line of site configuration.
- It does not mention accepted
  [ADR-0003](../adr/0003-wayfinder-scope-authority-and-views.md), decision 2,
  under which evidence is "kept in investigation records or the relevant
  component repositories". See
  [how this sits with ADR-0003](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-rosetta/README.md#how-this-sits-with-adr-0003).

## Decided later

On 2026-12-01, in the landing of
[open-kitty/wayfinder#5](https://github.com/open-kitty/wayfinder/pull/5), the
Architect answered the first point above: the research evidence is kept in the
repository and **not** published on the documentation site. The site
configuration excludes `docs/research`, and site pages link to it on GitHub.

