---
title: Design discussions and page comments
description: "Where Wayfinder's discussions live, where routing is configured, how a design article opens and pins its discussion, and why a draft shows a link, not comments."
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Operations
kind: How-To
tags: [discussion, giscus, design-studio, site, feedback]
related:
  - design
  - operations/repository-governance
  - changelog/2026-12-28-doc-kitty-0-10-0-page-comments
---

# Design discussions and page comments

*Operations.*

Wayfinder's public conversation happens in GitHub Discussions, in the hub
every Open Kitty site shares: the Discussions of
`open-kitty/open-kitty.github.io`, shown as the
[Open Kitty organisation's discussions](https://github.com/orgs/open-kitty/discussions).
Wayfinder keeps no copy of a conversation and runs nothing that
synchronises one. A discussion is a participatory surface: it decides
nothing about the architecture
([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).

## Two routes

| What | Category | How a page reaches it |
|---|---|---|
| Ordinary feedback on a page | **Page comments** | The site default. Doc Kitty's page comments (Doc Kitty ADR-0094) put a giscus thread after each published, non-draft page, found by the term `wayfinder:<slug>`. |
| Deliberation on a candidate design | **Ideas** | One discussion per [design article](../design/README.md), opened by a maintainer and pinned in the article by number. |

Architectural *questions* that ask for consideration, and actionable
work, stay issues in this repository ([contributing](https://github.com/open-kitty/wayfinder/blob/main/CONTRIBUTING.md)).
Nothing requires a discussion to become an issue or an ADR.

## Where the routing is configured

- **The site default** is in `site/astro.config.mjs`, under
  `feedback.comments`: the hub repository and its node id, the Page
  comments category and its node id, and the term prefix `wayfinder:`.
  Keep the prefix as it is, even if the repository is renamed, so that
  existing threads still match.
- **A page's own route** is in its frontmatter, under `feedback.comments`.
  It can pin a discussion by `number`, keep an old `term`, or point the
  page at another `category` (with its `categoryId`). It can never turn
  comments on for a page the site leaves without them.

## Open and pin a design discussion

For a new design article, a maintainer:

1. Opens a discussion in the **Ideas** category. The Operator chose Ideas
   over a category of its own on 28 December 2026. Its title is the
   article's title. Its body starts with the article's address on the
   site and its file on GitHub, then the candidate notice: *A candidate
   design, not accepted architecture. Discussion here decides nothing;
   decisions are recorded in Wayfinder's ADRs.*
2. Notes the discussion's number, from its address
   (`https://github.com/orgs/open-kitty/discussions/<number>`).
3. In the article, replaces the "Discuss this design" sentence with a link
   to that discussion, and adds the pin to the frontmatter:

   ```yaml
   feedback:
     comments:
       number: 123 # the Ideas discussion of this article
   ```

The link in the text is what a reader on any page, draft or not, and on
GitHub, follows. The pin is what Doc Kitty uses to embed the same thread
once the page can carry comments (see [drafts](#drafts) below).

## When an article is renamed or moved

The discussion stays the article's: the `number` pin survives any rename or
move, and so does the link in the text. After the move, edit the first line
of the discussion's body to the article's new address, so that the way
back from the discussion still works. Do not open a new discussion.

An ordinary page that is renamed or moved, without a pin, would get a new
empty thread under its new slug. Before moving a page that already has a
Page comments thread, pin it by its number in the same way, or keep its
old term:

```yaml
feedback:
  comments:
    term: wayfinder:architecture/old-name
```

Changing a page's `category` after its thread exists has the same effect
as a move: pin the thread's number first.

## Drafts

Doc Kitty never shows comments on a draft page, even on a site that
publishes drafts, as this one does (Doc Kitty ADR-0094, decision 4). Every
new design article starts as a draft, so:

- a draft page carries no embedded thread; a design article carries its
  authored link to its discussion, which works the same on
  the site and on GitHub;
- an approved page carries the embedded thread: Page comments for an
  ordinary page, and its pinned discussion for a design
  article, with no further change.

A design article can be approved while it stays a candidate. The
Architect's ruling of 28 December 2026 allows a page to be `active` while it
explicitly marks its own statements *Candidate*: approval then covers the
statement that the design is a candidate, not the design, and every later
edit needs re-approval (D-12 point 1, curation pass, wayfinder#181). No
status of its own is added for candidates (D-12 point 4). So a design
article that is to carry embedded comments marks every design statement
**Candidate** and is put to the Architect for approval like any other page.
Whether to do so for a given article, given that each revision of an
evolving design then needs re-approval, is the Architect's call.
