---
title: "Operation Clockwork: the working files kept"
description: "The research session's working material for Operation Clockwork, kept beside its pages as files, not pages: the delegates' reports and the texts relayed to the session."
doc_status: active
updated: 2026-12-21T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [research, clockwork, working-files]
related:
  - architecture/domain/operational-coordination
  - adr/0009-discover-the-operational-capability-before-its-software-realisation
---

# 2026-12-21 — Operation Clockwork: the working files kept

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing and decides no question. No page of the reference is changed.
> Done at the Operator's request, as the Custodian Lab dispatcher relayed
> it, when the research session was closed.

## Working material added

A folder of working files is added beside the pages of
[Operation Clockwork](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-clockwork-2026-12/README.md),
at
[`docs/research/operation-clockwork-2026-12/working-files/`](https://github.com/open-kitty/wayfinder/tree/main/docs/research/operation-clockwork-2026-12/working-files).
Until now it existed only in the research session's container. It
holds:

- the delegates' reports behind the first record and its follow-up,
  with both reviews of them;
- the delegates' reports behind the implementation archaeology, with
  its opposed review and its verification;
- the texts the session received by relay.

These are files, not pages. They have no frontmatter, are excluded
from the frontmatter and link checks in the way the probe files of
Operation Rosetta are, and are not published. A README in the folder
says what each file is and which page cites it.

They are kept as written and were not corrected. Where a file and a
page differ, the page holds. Names and identifiers are replaced by
roles, as the pages do: one designation, one account name and a search
pattern that held the Operator's name, the name and home-directory
path of an external repository's maintainer, four session identifiers,
and two gendered references to the Operator. Each report carries a
dated note saying it is a working file. The folder's README lists
every replacement and the file it is in.

The two debrief PDFs, with the scripts and intermediate files that
built them, were first proposed here and then left out at the
Operator's instruction. Their text is on the
[debrief](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-clockwork-2026-12/debrief.md)
and the
[debrief of the implementation archaeology](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-clockwork-2026-12/archaeology-debrief.md)
pages. The follow-up reviewer's scratch files were left out too.

## Research added to

- **[Operation Clockwork](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-clockwork-2026-12/README.md)**
  and its
  [implementation archaeology](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-clockwork-2026-12/implementation-archaeology.md):
  four passages that said a report was a working file and not
  committed now say it is kept, as written and not corrected, and
  link it. The record's table of pages lists the folder, and its
  limitation on working files now says they are not reference.

## Checks changed

- The frontmatter and link checks, in the workflow and in the site's
  `validate` script, take one more excluded folder.
