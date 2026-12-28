---
title: Doc Kitty 0.9.1 and the Open Kitty theme
description: The docs site and validation run on @open-kitty/doc-toolkit 0.9.1, the site wears the Open Kitty theme from @open-kitty/design 0.1.1, and the README shows the current banner.
doc_status: active
updated: 2026-12-26T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [site, ci, tooling]
related:
  - operations/repository-governance
---

# 2026-12-26 — Doc Kitty 0.9.1 and the Open Kitty theme

On the Operator's instruction of 26 December that every Open Kitty repository
use the latest released docsite and the theme from Open Kitty Design.

## Changed

- **Toolkit version.** `site/package.json`, `site/package-lock.json` and
  `DOC_TOOLKIT_VERSION` in the `docs-validate` workflow move from 0.9.0 to
  [0.9.1](https://github.com/open-kitty/doc-kitty/releases/tag/v0.9.1).
- **Playwright is listed by the site.** Doc Kitty 0.9.1 no longer brings
  Playwright in as a peer. The `docs-build` job draws diagrams in build mode,
  which needs it, so the site now lists `playwright` at 1.62.1, the version
  the toolkit pins. The site sets no `openapi`, so it takes neither
  `starlight-openapi` nor `@astrojs/markdown-satteri`.
- **The Open Kitty theme.** The site's theme extends `openKittyTheme` from
  [`@open-kitty/design`](https://github.com/open-kitty/open-kitty-design)
  0.1.1 in place of the toolkit's built-in Spec Kitty theme. Pages show the
  Open Kitty shield as logo and favicon and use the Open Kitty typefaces,
  self-hosted. The bounded context canvas styles are layered on the theme,
  unchanged.
- **README banner.** The README shows the current Wayfinder banner from the
  organisation's reference set (`open-kitty/.github`,
  `assets/repositories/wayfinder/wayfinder-readme-banner.png`), kept at
  `.github/assets/readme-banner.png` as the other repositories keep theirs.
  The earlier `assets/wayfinder-banner.png` is removed.

## Not changed

- No page changes status, and nothing is ratified.
- The convention stays cited at Doc Kitty's release commit `e5181b8`
  (v0.9.0); 0.9.1 does not change it.
