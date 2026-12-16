---
okf_version: "0.2"
title: The founding solution architecture
description: Historical record of the solution-space description of 29 November to 1 December 2026, kept as written. Its normative force now depends on ADR-0005.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Context
kind: Hub
tags: [research, historical-record, founding-architecture, mission-engine, events]
related:
  - research
  - architecture
  - architecture/candidate-realisations
  - adr/0005-problem-space-direction-and-authority-over-meanings
  - context/architect-direction-2026-12-11-clear-deck
---

# The founding solution architecture

This folder holds the solution-space description of 29 November to
1 December 2026: an engine that interprets lifecycles, execution mediated by
events, and the decomposition and language that went with it. The pages were
part of the architectural reference until 11 December 2026. They are history,
not current architecture.

It is the only committed record of the Architect's confirmations of
29 November to 1 December 2026 as they were written into those pages. Its
normative force now depends on
[ADR-0005](../../adr/0005-problem-space-direction-and-authority-over-meanings.md)
and the
[disposition of 11 December 2026](../../context/architect-disposition-2026-12-11-hidden-treasure.md):
an earlier statement holds where it is compatible with the current
direction. The current account is the
[architecture overview](../../architecture/README.md). The design itself is
kept as a [candidate realisation](../../architecture/candidate-realisations.md).
[Operation Clear Deck](../clear-deck/README.md) moved the pages here.

## The pages

| Page | What it holds | What replaced it |
|---|---|---|
| [Coordination semantics](./coordination-semantics.md) | The lifecycle interpreter, event-mediated execution, recursion by child Mission | The [candidate realisation](../../architecture/candidate-realisations.md) |
| [Logical architecture](./logical-architecture.md) | Copy as at revision `173498b`: the seven responsibilities and the engine with five neighbours | The rewritten [logical architecture](../../architecture/logical-architecture.md) |
| [Invariants](./invariants.md) | Copy as at `173498b`: INV-01 to INV-13 in their earlier wording | The rewritten [guarantees and invariants](../../architecture/invariants.md) |
| [Assurance](./assurance.md) | Copy as at `173498b`, with the guardrails and named failure patterns | The rewritten [assurance](../../architecture/assurance.md) page |
| [Charter](./charter.md) | The overview of the Charter responsibility | The [Charter domain](../../architecture/domain/charter-domain.md) |
| [Domain-to-responsibility mapping](./domain-responsibility-mapping.md) | The illustrative mapping of subdomains to responsibilities | The [logical architecture](../../architecture/logical-architecture.md#the-responsibilities) |
| [Strategic domain decomposition](./domain-decomposition.md) | The ten candidate subdomains of 29 November | The [domain architecture](../../architecture/domain/README.md) |
| [Domain language](./domain-language.md) | The terms of the decomposition of 29 November | The [glossary](../../context/glossary.md) |
| [Bounded contexts](./contexts/README.md) | What a canvas records, and why there was no context map | [Semantic boundaries](../../architecture/logical-architecture.md#semantic-boundaries); the template is in the [handbook](../../handbook/bounded-context-canvas-template.md) |
| [Mission Coordination canvas](./contexts/mission-coordination.md) | The one candidate canvas | The [boundary of the candidate realisation](../../architecture/candidate-realisations.md#its-boundary) |

The quality attributes and the acceptance scenarios were rewritten in place
and are not copied. Their earlier text is at revision `173498b`:
[quality attributes](https://github.com/open-kitty/wayfinder/blob/173498bd30d69848b4d85212b89c3be2acd74178/docs/architecture/quality-attributes.md),
[acceptance scenarios](https://github.com/open-kitty/wayfinder/blob/173498bd30d69848b4d85212b89c3be2acd74178/docs/architecture/acceptance-scenarios.md).

## How the pages are kept

The text is as written. Three things changed: a note under each title,
the frontmatter, and link targets, which were re-based so that they
resolve. A link to a page that moved follows it. A link to a page that was
rewritten goes to the current page, whose content has changed since; where
the cited heading no longer exists there, the link goes to the copy kept
here.
