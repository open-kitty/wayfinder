---
okf_version: "0.2"
title: System Design
description: "The design studio: candidate system designs with their alternatives, hypotheses and diagrams, each linked to its public discussion. Nothing here is accepted architecture."
doc_status: active
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T09:27:36Z
updated: 2026-12-30T00:00:00Z
type: Architecture
kind: Hub
tags: [design-studio, candidate, discussion]
related:
  - architecture
  - adr
  - operations/design-discussions
  - adr/0001-architectural-authority-and-knowledge-lifecycle
  - adr/0003-wayfinder-scope-authority-and-views
  - context/architect-approval-2026-12-28-design-studio
  - context/architect-reapproval-2026-12-28-design-article-refinement
---

# System Design

*Architecture: design studio.*

The design studio is where designs are worked out in the open before
anything is decided about them. A design article presents one candidate
design: the question it answers, the design itself, the alternatives, the
hypotheses that would show it right or wrong, and the questions that are
still open. Each article has a public discussion, where anyone can
question, challenge or improve it.

> [!IMPORTANT]
> **Everything in this section is a candidate.** A design article is not
> accepted architecture and decides nothing. The accepted architecture is
> in [Architecture](../architecture/README.md), with its authority shown
> on each page, and decisions are recorded in the
> [Decision Records](../adr/README.md). A design becomes architecture only
> when the Architect approves a page or an ADR that takes it up
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
> A discussion, however long or well supported, does not do that.

## What each part of the work owns

| Part | Owns | Does not own |
|---|---|---|
| A GitHub Discussion in the **Ideas** category of the [community discussions](https://github.com/orgs/open-kitty/discussions) | The conversation: questions, objections, alternatives, who said what. | A decision. |
| A design article here | The synthesis: the design as it now stands, with what the discussion and the research contributed. | Approval. |
| [Research evidence](https://github.com/open-kitty/wayfinder/tree/main/docs/research/) | What was observed in existing implementations. | Intent. |
| An issue | Actionable work, including a request to consider a design. | The design itself. |
| An ADR | A decision, once one is made. | The discussion that led to it. |

None of these has to lead to another. A discussion may end with no issue,
a design may never reach an ADR, and an ADR may be written without a
design article.

## Designs

- [Execution domain decomposition and undertaking custody](./execution-domain-and-undertaking-custody.md):
  a candidate split of how work is executed, in which undertaking custody,
  within the work-context concern, indexes an Undertaking's authored working
  material and lets consumers read it. Since 30 December 2026 it follows the
  direction of a persistent execution service with Core's CLI as a consumer.
  Refined by the research of
  [Operation Left Luggage](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-left-luggage-2026-12/README.md). From
  [wayfinder#180](https://github.com/open-kitty/wayfinder/issues/180);
  [discussion #20](https://github.com/orgs/open-kitty/discussions/20).

## How a design is discussed

Each article links its discussion near the top, and the discussion links
back to the article. The discussion keeps its identity when the article is
renamed or moved: the article pins it by number. How the routing is
configured, how to open and pin a discussion, and what a reader sees on a
draft page are on
[design discussions](../operations/design-discussions.md).

## Writing a design article

- Say what the article is in its opening note, as every Wayfinder page
  does, and keep the *candidate* notice above.
- Mark each claim **Decided**, **Candidate** or *Alternative* as the
  architecture pages do, and cite the decision for anything Decided.
- Reference the research, issues and ADRs the design draws on, by link.
  Cite evidence from other repositories by path and commit, as evidence.
- Name the hypotheses, and what would refute each of them.
- Keep one home per item. Where the accepted architecture already says
  something, link to it rather than restate it.
