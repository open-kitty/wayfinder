---
title: Strategic design validation
description: What was transcribed verbatim, what was adapted for the documentation convention, what remains unresolved, and what was and was not checked for the strategic design pages.
doc_status: deprecated
updated: 2026-11-29T00:00:00Z
type: Plan
kind: Planning
tags: [strategic-design, validation, candidate]
sidebar:
  order: 6
related:
  - ref: context/strategic-domain-design-brief
    note: Deliverable 8 and "Validation and delivery" ask for this report.
  - context/strategic-domain-proposal
  - plans/strategic-design-conflicts
  - plans/design-sessions
  - plans/architectural-elaboration
  - plans/open-decisions
---

# Strategic design validation

*Plan.*

> [!NOTE]
> **A record from before the reconciliation of 11 December 2026.** This page
> was written for earlier design sessions and is kept as it was. Identifiers
> such as `D-nn` and `DA-nn`, and phrases such as "seven logical
> responsibilities", refer to the reference as it stood then. The current
> reference starts at the [architecture overview](../architecture/README.md);
> what is undecided is on the one [worklist](./open-decisions.md). This page
> decides nothing.

This page records how the strategic design pages were made from their
sources and how they were checked: what was copied word for word, what was
adapted, what is unresolved and what was not checked. It is the validation
report that item 8 of the
[assignment](../context/strategic-domain-design-brief.md) asks for. Read it
to verify a transcription; it holds no design.

## Transcribed verbatim

| Source | Where it is | How it was checked |
|---|---|---|
| The [proposal](../context/strategic-domain-proposal.md), whole | Source record | Every non-blank line of the supplied proposal, with heading markers removed, was found in order in the page: 134 of 134. The page adds only its frontmatter, title and opening note. |
| The [assignment](../context/strategic-domain-design-brief.md), whole | Source record | The same check: 111 of 111 lines found in order. |
| The Architect's [response](../context/architect-response-2026-11-29-strategic-design.md), whole | Source record | The same check: 109 of 109 lines found in order, the rulings table compared after its cell separators were normalised. |
| Proposal section 7, the elaboration diagram | [README](https://github.com/open-kitty/wayfinder/blob/main/README.md) (first diagram) and [architectural elaboration](./architectural-elaboration.md) | The Mermaid source was compared byte for byte with the proposal's: identical in both places. |
| Proposal section 4, the mapping diagram | [Domain-to-responsibility mapping](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/domain-responsibility-mapping.md) | Byte for byte: identical. |
| Proposal sections 1 to 3 | [Strategic domain decomposition](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/domain-decomposition.md) | Quoted as block quotes, word for word; the prose around them is the page's own. |
| Proposal section 5, the Mission Coordination example | [Mission Coordination canvas](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/contexts/mission-coordination.md) | Field by field against the proposal. Wording kept; the exclusions are split into a list with "Does not" repeated; every field the proposal leaves empty says "Not yet stated in the proposal." |

## Adapted for the documentation convention

| Adaptation | Why |
|---|---|
| Heading levels and code fences of the two source records | Doc Kitty pages carry one title; the records' own opening notes say so. |
| `responsibility-allocation.md` named `domain-responsibility-mapping.md` | Ruling C-06 reserves "allocation" for assigning expectations to responsible solution elements. The name is the proposal's section 4 heading. |
| `_canvas-template.md` named `contexts/template.md` | A leading underscore hides nothing in Doc Kitty 0.7.1. |
| A domain-language page that holds no definitions | The assignment asks for domain language; definitions stay only in the [glossary](../context/glossary.md), so there is no competing glossary. |
| The proposal's "perspectives" called "architectural views", and its "domains" called "subdomains" | Rulings C-01 and C-22. Quotations keep the proposal's words, and each page notes the difference once. |
| The canvas sections in the order of assignment item 3, with "Purpose and strategic classification" split in two | So that a canvas reads in the order the Architect listed. On wide screens the panels are placed as in the DDD Crew canvas; see [presentation and its limits](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/contexts/README.md#presentation-and-its-limits). |
| The proposal's single inbound and outbound table split into two tables | So that each can be one panel. The proposal names no counterpart; each table says so in its last row. |
| The canvas laid out as panels by a stylesheet | The proposal asks that "visual canvases should derive from the same source rather than introduce parallel authority". The Markdown is the only copy. |
| The seven-step model drawn in place of the five-step model in the README | Assignment item 4; ruling C-02 says it supersedes the earlier model, and C-04 lets the living README evolve while founding record 1 stays pinned. |
| The proposal listed as an architectural design proposal, the assignment beside it, and the response as a later ruling; the founding set itself is unchanged, record 4 being the rulings of 2026-11-29 and the answers Q-09 to Q-13 | Ruling C-05 ([source records](../context/founding-sources.md)); C-04 for the pins. |
| The observed implementation page reduced to pointers | The Architect's scope ruling (response, section 4). Its path and its two linked headings are kept so that references resolve. |

## Reconciled, and what remains

The Architect ruled on 14 of the 25 conflicts on 2026-11-29
([response](../context/architect-response-2026-11-29-strategic-design.md),
section 3) and on Wayfinder's scope (D-03). Every ruling is applied; the
[rulings page](./strategic-design-conflicts.md) says where. Of the other 11,
nine are retained as open design questions (C-08 to C-12, C-20, C-21, C-23,
C-24; closeout, section 2), C-16 is consolidated into C-09, and C-14 is treated
as closed under the guidance of the response's section 7. None of the nine is
answered here.

The [discussion companion](./design-sessions.md) keeps the 45 questions, without
option lists, grouped by the conceptual decisions they bear on; question 2.3 is
marked as ruled (C-25).

## Validated

Run on a local copy of this tree with the Doc Kitty 0.7.1 toolkit, drafts
published, diagrams rendered in the browser, after the independent review of the
reconciliation was folded in.

| Check | Result |
|---|---|
| Frontmatter (`dockitty-validate-frontmatter`) | 43 files valid; one warning that the template's `type: Template` is not what its path suggests, which is intended. |
| Internal references and related refs (`dockitty-check-links`) | 807 references resolve across 43 files. |
| Anchors | Every link with a fragment in the built pages, page content and navigation alike, was matched against the ids of its target page: 522 links, none broken (188 of them in page content). Re-run after the review was folded in. |
| ADR index | Regeneration-clean. |
| Site build (`astro build`) | Complete, no errors. |
| Links in the built site (`dockitty-assert-no-broken-links`) | OK. |
| Mermaid in a browser (Playwright, Chromium) | All 11 Mermaid diagrams on the site's 8 pages that carry one render as SVG, with no syntax error and no console or page error: architectural elaboration 1, ADR-0001 1, logical architecture 1, coordination semantics 2, architecture index 1, domain-to-responsibility mapping 1, domain language 2, proposal source record 2. Run after the review was folded in. |
| Canvas, template and contexts hub at 1440 px and 390 px, light and dark | Screenshots inspected, again after the reconciliation. At 1440 px the canvas and the template show panels in three columns; at 390 px the panels stack in page order. No horizontal overflow at either width. Both themes are legible. |

## Not validated

- **The two README diagrams as GitHub renders them.** The README is not part of
  the site. Its first diagram's source is identical to the proposal's and to the
  one on [architectural elaboration](./architectural-elaboration.md), which
  renders here; GitHub's own renderer was not opened for either.
- **Pages other than the canvas, the template and the contexts hub at phone
  width.**
- **The 14 rulings against every sentence of every page.** Terminology was
  applied by search and by reading the pages this change touched; a sentence
  elsewhere may still use an older word.
- **The published site.** The GitHub Pages deploy was not run; only a local
  build was checked.
- **Screen readers and keyboard use** of the canvas panels.
