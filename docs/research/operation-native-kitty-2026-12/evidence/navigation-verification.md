---
okf_version: "0.2"
title: "Operation Native Kitty: verification of the site navigation"
description: "What was built, what was driven in a browser and what each of 28 checks showed for the section navigation of the Wayfinder site, with the limits of the evidence."
doc_status: draft
updated: 2026-12-16T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, navigation, site, doc-kitty, native-kitty]
related:
  - research/operation-native-kitty-2026-12
  - operations/repository-governance
---

# Operation Native Kitty: verification of the site navigation

*Evidence, 16 December 2026. It shows what a local build did in one browser.
It approves nothing.*

## What was built

| | Before | After |
|---|---|---|
| Pages | `docs/` of this branch | The same |
| Navigation | `site/src/navigation.mjs` of `main` at `5464449` | The module of this branch at `f0fb943`. Pages and navigation lines added to the branch later were not part of this run |
| Toolkit | A tarball packed from `open-kitty/doc-kitty` branch `claude/consumer-sidebar-group-index` (the released 0.8.1 at `b570498` plus the one commit of doc-kitty pull request 493) | The same |
| Build | `DK_PUBLISH_DRAFTS=on DK_DIAGRAM_BUILD_RENDER=client npm run build`, 188 pages | The same |

The released toolkit 0.8.0, which `site/package.json` pins, could not be
installed in the session: GitHub Packages answered 401 with no token. The
"before" site is therefore the unmarked navigation built with the patched
toolkit. That toolkit hands an unmarked sidebar to Starlight unchanged; its
own control test requires it (doc-kitty
`src/tests/consumer-sidebar-group-index.test.ts`, on that branch).

On the "after" build, `npm run check:built-links` and
`npm run check:navigation` both passed, and the navigation self-test
passed with 26 cases.

## What was driven

Chromium through Playwright, against both builds served under `/wayfinder`:
a 1280 by 900 window, and a 390 by 844 touch viewport. The script is
[`verify-navigation.cjs`](verify-navigation.cjs),
beside this page. Its paths are those of the session that ran it.

| | Check | Result | Observed |
|---|---|---|---|
| 1 | before: a redundant "Overview" child is listed under sections | pass | 8 "Overview" links |
| 2 | before: the section title "Context" is not a link | pass |  |
| 3 | after: no "Overview" entry anywhere in the sidebar | pass |  |
| 4 | after: selecting "Context" opens its overview, marks it current and opens the section | pass | /context/; h1 "Context" |
| 5 | after: selecting "Design handbook" opens its overview, marks it current and opens the section | pass | /handbook/; h1 "Design handbook" |
| 6 | after: selecting "Architecture" opens its overview, marks it current and opens the section | pass | /architecture/; h1 "Architecture" |
| 7 | after: selecting "Decision Records" opens its overview, marks it current and opens the section | pass | /adr/; h1 "Decision Records" |
| 8 | after: selecting "Plans" opens its overview, marks it current and opens the section | pass | /plans/; h1 "Plans" |
| 9 | after: selecting "Operations" opens its overview, marks it current and opens the section | pass | /operations/; h1 "Operations" |
| 10 | after: selecting "Changelog" opens its overview, marks it current and opens the section | pass | /changelog/; h1 "Changelog" |
| 11 | after: nested section "Audiences" opens its overview | pass | /context/audience/ |
| 12 | after: nested section "Source records" opens its overview | pass | /context/founding-sources/ |
| 13 | after: nested section "Problem space: domain architecture" opens the domain architecture page | pass | /architecture/domain/ |
| 14 | after: nested section "Charter composition" opens its overview | pass | /plans/charter-composition/ |
| 15 | after: a nested page is individually navigable and is the one current entry | pass |  |
| 16 | after: the chevron is a separate button with an accessible name and state | pass | aria-label "Expand Plans" |
| 17 | after: the chevron expands the section without leaving the page | pass |  |
| 18 | after: an expanded section shows its nested pages | pass |  |
| 19 | after: the chevron collapses it again | pass |  |
| 20 | after: the chevron works from the keyboard | pass |  |
| 21 | after: a group with no overview page stays a plain toggle and opens on click | pass |  |
| 22 | after: every overview is reachable by its direct address, with exactly one current entry (11 addresses) | pass |  |
| 23 | after: "previous" from the first page of a section goes to the overview, named after the section | pass | Previous Context |
| 24 | after: sections with an overview are titled links; the others are plain toggles | pass | 11 titled, 11 plain |
| 25 | after: no page errors in the browser | pass |  |
| 26 | after, phone: the chevron expands a section in the menu | pass |  |
| 27 | after, phone: the title and the chevron do not overlap | pass | label ends 338, chevron starts 338, chevron 36x36 |
| 28 | after, phone: selecting the section title opens its overview | pass |  |

28 of 28 passed.

## Screenshots

Before: each section lists "Overview" as its first child, and the section
title only opens and closes the group.

![The sidebar before: Context is open and lists Overview above Vision.](./before-desktop.png)

After: the title "Charter composition", a section nested in Plans, is the
current page. Its pages follow it, and no "Overview" entry is listed.

![The sidebar after: Charter composition is highlighted as the current page, with its nested pages below it.](./after-nested-desktop.png)

After, at phone width, with the menu open:

![The menu at phone width: each section title has its own chevron to the right.](./after-phone.png)

## What this does not show

- The published site. Nothing was deployed, and the site changes only when
  a toolkit release that reads the mark is pinned here.
- The released toolkit 0.8.0 with the new navigation module. By reading,
  it renders the mark as an inert attribute and lists the overview as the
  first child, as today. The `docs-build` job of the pull request is the
  check for that.
- Other browsers, a screen reader, or a reader's judgement of whether the
  result is intuitive. The chevron's accessible name and state were read
  from the page; no assistive technology was used.
- The four reader journeys of the direction of 7 December 2026 were not
  walked again.
