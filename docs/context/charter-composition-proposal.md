---
title: Preference-driven Charter composition proposal
description: The Architect and [an adviser]'s design proposal of 2026-12-03 for preference-driven Charter composition, direction endorsed, kept as a source record.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Context
kind: Reference
tags: [source-record, charter, composition, design-proposal]
related:
  - context/founding-sources
  - context/charter-composition-brief
  - ref: plans/charter-composition
    note: Design-session preparation material that studies this proposal.
---

# Preference-driven Charter composition proposal

> [!NOTE]
> **Source record.** The design proposal "Preference-driven Charter
> composition", supplied by the Architect on 3 December 2026 with the
> [assignment](./charter-composition-brief.md) that studies it. The document
> names its authors as "[the Architect] and [the Architect's delegate]" (the Architect's informal designation is replaced by "[the Architect]", at the Architect's instruction ([pull request #35](https://github.com/open-kitty/wayfinder/pull/35#issuecomment-7654392671))); the Architect states that it
> "was developed jointly by the Architect and [an adviser] ([the Architect's delegate]), following
> the Wayfinder Charter proposal trial". The Architect "endorses the design
> direction. The detailed semantic model, metadata schema, interaction design
> and responsibility allocation remain subject to design and review." The text
> is unchanged, except that headings are moved down one level so that they fit
> under this page's title, and the three illustrations are linked from
> `./assets/charter-composition/`. The illustrations are the supplied images,
> unchanged. The PDF that accompanied the proposal is not committed. The
> transcribed text is not edited to track later decisions. It is listed among
> the [source records](./founding-sources.md#architectural-design-proposals) as a
> design proposal, and "A proposal does not acquire authority merely through
> inclusion in the repository" (ruling C-05).
> On the Architect's instruction of 7 December 2026 ([pull request
> #8](https://github.com/open-kitty/wayfinder/pull/8#issuecomment-7492597079)),
> advisers' designations are replaced by neutral phrases in square brackets.

## Preference-driven Charter composition

**Design proposal · 3 December 2026 · [the Architect] and [the Architect's delegate]**

Direction endorsed; detailed semantics, schema and allocation remain candidates.

### Motivation

The Wayfinder Charter proposal trial (PR #7) exposed an important distinction: the agent synthesised interview answers and activated its proposed selection locally without a human adoption decision. The trial exercised an older CLI and incompatible pack pairing, not the standalone Charter service. Causal attribution remains unverified.

Separate preference elicitation from recommendation, and recommendation from adoption. Agents may facilitate the interview, explain questions and assist judgement, but must not own its authoritative answers or adoption decisions.

### 1. Self-describing Charter packs

Explore existing creeds, foundational values, paradigms and artefact relationships as foundations for discoverability according to the intentions packs support.

| Dimension | Example |
|---|---|
| Purpose | Maintain coherent architectural knowledge |
| Supported values | Intellectual honesty, clarity, traceability |
| Applicability | Architecture, research, knowledge management |
| Assumptions | Collaborative authorship, versioned documents |
| Technical considerations | Markdown, Git, documentation tooling |
| Trade-offs | Traceability at the cost of administrative effort |
| Composition | Required, complementary or conflicting guidance |
| Configurable preferences | Review depth, formality, decision recording |

These are candidate metadata dimensions, not a final schema. Ask people what matters and what they intend to accomplish, not which directives they want to activate.

### 2. Deterministic interview capability

![Composition and adoption flow](./assets/charter-composition/composition.png)

The interview is assembled from the available offering, project characteristics and applicable organisational constraints. A deterministic capability owns question selection, conditional follow-ups, permitted answers, defaults and unanswered states; provenance of answers and inferred facts; candidate selection, compatibility checking and recommendation rationale. Agents may assist interpretation and recommendations without becoming the source of human preferences. Activation is separate from recommendation.

### 3. Illustrative questionnaire

![Illustrative questionnaire and recommendation](./assets/charter-composition/questionnaire.png)

This is a static illustration, not a resolved Charter offering or an adopted configuration. Technology may be detected and presented for confirmation. Unanswered questions remain unresolved. The recommendation should explain appropriate guidance and trade-offs, not expose a catalogue of raw artefact identifiers.

### 4. Values inform judgement

Two packs may support quality while emphasising different approaches, such as rigorous verification or rapid experimentation. Neither is necessarily superior. Avoid reducing values to a simplistic numerical ranking.

| Kind | Example |
|---|---|
| Constraint | Customer information must remain confidential. |
| Obligation | Accepted architectural decisions must be recorded. |
| Preference | Prefer concise documentation. |
| Value | Intellectual honesty. |
| Contextual fact | This repository contains architectural knowledge. |

Deterministic eligibility and compatibility checking can coexist with judgement-based recommendations.

### 5. Composable interview fragments

Packs could contribute meaningful questions in their areas of expertise: architecture (decision authority and documentation), testing (verification strategies), publishing (audience, editorial authority and citations). Assemble relevant questions, reconcile overlapping concepts and avoid irrelevant questions. Stable semantic identifiers for questions and answers may help; investigate existing lexicons and the Charter Reference Graph. New packs should not require modifications to a central hard-coded interview script.

### 6. Logical capabilities

![Complementary Charter capabilities](./assets/charter-composition/capabilities.png)

These are logical capabilities, not prescribed services or bounded contexts. Examine what the current Charter service and pack model already support before commissioning implementation. Exact allocation, metadata schema and recommendation mechanism remain open.

### 7. Design principle

**The human expresses intent and preferences. The system proposes coherent governance. The human retains authority over its adoption.**

A buffet is useful when you know what every dish contains. A menu explaining ingredients, flavours, dietary considerations and complementary dishes is more useful than 125 unlabelled bowls. The waiter should not decide what you are eating, sign your order and start feeding you whilst you are still reading the menu.
