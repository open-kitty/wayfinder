---
title: Doc Kitty 0.10.0 and page comments
description: The docs site runs on @open-kitty/doc-toolkit 0.10.0, its validate script passes --root .., and published pages offer comments through the org Discussions hub.
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [site, ci, tooling]
related:
  - operations/repository-governance
---

# 2026-12-28 — Doc Kitty 0.10.0 and page comments

On the Operator's commission of 27 December that every Open Kitty docs site
move to Doc Kitty 0.10.0 and offer page comments through the organisation's
hub, and his confirmation of 28 December to land it.

## Changed

- **Toolkit version.** `site/package.json`, `site/package-lock.json` and
  `DOC_TOOLKIT_VERSION` in the `docs-validate` workflow move from 0.9.1 to
  [0.10.0](https://github.com/open-kitty/doc-kitty/releases/tag/v0.10.0).
- **Paths stay inside the project.** Doc Kitty 0.10.0 refuses a command path
  outside the project root. The site's `validate` script runs from `site/` on
  `../docs`, so both of its commands now pass `--root ..`.
- **Page comments.** `site/astro.config.mjs` turns on giscus comments (Doc
  Kitty ADR-0094). Threads are stored in the Discussions of
  `open-kitty/open-kitty.github.io`, the hub every Open Kitty site shares,
  under terms prefixed `wayfinder:`. Giscus loads only when a reader asks for
  the comments.
- **Pinned citations.** The Doc Kitty convention and MCP quickstart links in
  `docs/README.md` and `CONTRIBUTING.md` move to the v0.10.0 commit
  `349610b`, as the `docs-validate` workflow asks. ADR-0001 keeps the commit
  it was decided against.

## Not changed

- Draft pages take no comments. Most of Wayfinder is draft until the
  Architect approves it, so comments appear on the approved pages only and
  arrive on others as they are approved.
