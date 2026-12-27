---
title: "Kitty Variation: procedures"
description: "The four procedures of the Kitty Variation: scaffold a tree, write a page, find a page, and convert an existing tree."
doc_status: draft
updated: 2026-12-27T00:00:00Z
type: Architecture
kind: Reference
tags: [kitty-variation, doctrine, procedure]
related:
  - architecture/kitty-variation/convention
---

# Kitty Variation: procedures

*View: ecosystem doctrine, the documentation convention.*

> [!NOTE]
> **Proposed, not approved.** This page is a draft for the Architect's
> approval ([ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
> Its content is taken from Doc Kitty's generated doctrine at
> [`802de40`](https://github.com/open-kitty/doc-kitty/blob/802de407b2de0dd4f17e22ae5d1e50bcc3f1f4cc/doctrine/kitty-variation/) (evidence, not intended architecture),
> and the machine-readable form is in [`doctrine/kitty-variation/`](https://github.com/open-kitty/wayfinder/tree/main/doctrine/kitty-variation) at the repository root.

They state the convention as steps, with no tool named. How to run them with a particular toolkit is that toolkit's user guidance.

## Scaffold a Kitty Variation docs tree

Create the canonical `docs/` structure: the section directories, each with a frontmatter-carrying `README.md` index, and the bundle root. Recast from the `doc-kitty-scaffold` skill.

- Starts when: A project has no `docs/` tree, or is missing canonical sections.
- Done when: Every chosen section has an index page with valid frontmatter, the bundle root is an OKF bundle root, and the frontmatter validator passes.

1. **Check what exists.** List the project root and any existing `docs/`. Never overwrite an existing file.
2. **Pick the sections.** Default to every canonical section (`context`, `architecture`, `adr`, `plans`, `api`, `configuration`, `integrations`, `security`, `guides`, `operations`, `migrations`, `changelog`, `presentations`), or the sections the project's registry declares. Ask only when the user wants a subset.
3. **Write each section index.** Create `<section>/README.md` with the required frontmatter (`title`, `description`, `doc_status`, `updated`, `kind`), `doc_status: draft`, the section's `type` and `kind: Hub`. Use the toolkit's scaffold command when the project has one.
4. **Write the bundle root.** Create `docs/README.md` with `okf_version: "0.2"` and `kind: Hub`, and no `type`.
5. **Point agents at the docs.** Make the repository's `AGENTS.md` or `CLAUDE.md` name `docs/README.md` as the starting point.
6. **Validate.** Run the frontmatter validator over the tree and fix what it reports.

Do not fabricate `tags`, `related`, `sources` or `stale_after` at scaffold time: there is no content to infer them from.

## Write a Kitty Variation page

Write the substantive content and frontmatter of one page so it meets the convention. Recast from the `doc-kitty-write` skill.

- Starts when: The page to write is identified, and its section is known.
- Done when: The page has complete content, valid required frontmatter, only genuine optional metadata, and the section index links to it.

1. **Identify the page and its section.** Find the target with the find procedure when unsure. The section decides the `type`; the content decides the `kind`.
2. **Gather from the code first.** Read the README, AGENTS.md, existing docs, configuration and source layout. Ask only what cannot be found, in one batch.
3. **Write complete content.** Never leave a TODO. Where something is genuinely unknown, say so and name what would settle it. Present tense for architecture and reference; imperative for guides and runbooks.
4. **Write the frontmatter.** Write `title`, `description`, `doc_status`, `updated`, `kind` and the section `type`. `doc_status` is `draft` unless told otherwise. Add optional fields only when a real value exists.
5. **Link it from the section index.** Add the page to its section's `README.md` link list, unless that index is generated.
6. **Validate.** Run the frontmatter validator and the link check.

For an ADR: take the next free number, never edit an accepted ADR (supersede it), and keep the decision status in the body `## Status` section.

## Find a Kitty Variation page

Locate the page that answers a question, or the place where it should exist. Prefer metadata over full-text scanning. Recast from the `doc-kitty-find` skill.

- Starts when: A question about the project, or a page to edit, whose location is not known.
- Done when: The matching page is named by path and route, or the missing page is named by section and file name and handed to the write procedure.

1. **Map the question to a section.** Use the section registry: context and vocabulary, architecture for the present design, adr for decisions, plans for future work, guides for how-tos.
2. **Read the section index.** The section's `README.md` is its index and lists its pages.
3. **Query the metadata.** On a built site, use the agent index (`/api/index.json`, `/api/pages/<id>.json`) and filter on `type`, `kind`, `tags`, `doc_status` and `agent.keywords`. Otherwise search frontmatter `title`, `description` and `tags`.
4. **Report.** Name the page, or the section and file name where it should be created.

A `draft` page is left out of the agent index, `llms.txt`, the feeds and the sitemap: check the source tree when a page seems missing. A generated page names its source in `sources`; edit that.

## Convert a docs tree to the Kitty Variation

Bring an existing documentation set into the Kitty Variation without losing content: a base Common Docs tree, or ad-hoc docs. Recast from the `doc-kitty-convert` skill.

- Starts when: A project has documentation that does not follow the Kitty Variation.
- Done when: Every page sits in a section with valid frontmatter, every index is a frontmatter-carrying index page, and the frontmatter validator passes.

1. **Inventory and classify.** List the existing files and assign each to a section by subject. Keep plans (future), ADRs (past) and architecture (present) apart.
2. **Rename the indexes.** Move each `index.md` to `README.md` in the same directory, with version control so history follows, or configure `index.md` as the index basename.
3. **Add frontmatter.** Give every page `title`, `description`, `doc_status`, `updated`, `kind`, and every index `kind: Hub`. Keep `log.md` frontmatter-free.
4. **Split and move.** Scaffold missing sections, move content in, and split files past about 300 lines. Keep authorship in `authors`.
5. **Validate and report.** Run the frontmatter validator and the link check, then report what moved, what was split and what needs a human decision.
