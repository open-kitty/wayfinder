---
okf_version: "0.2"
title: Audiences
description: The reader personas Wayfinder writes for - who they are, what they want from the knowledge base, and what they are accountable for.
doc_status: active
updated: 2026-12-05T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Hub
related:
  - context
  - context/architect-interview-2026-12-04-wayfinder-charter
---

# Audiences

The personas below describe who Wayfinder is written for. A page can name its
intended readers in its `audience` metadata, by persona id, with a line of
guidance for that reader. The Architect chose this mechanism on 5 December 2026
([answer 10](../architect-interview-2026-12-04-wayfinder-charter.md)): "The
purpose of audience metadata is to make knowledge more accessible and useful.
Its presence alone is not evidence that a document serves its intended
audience."

The personas describe different information needs and reading contexts, not
mutually exclusive kinds of people. One person may read Wayfinder from several
of these perspectives. The collection stays small, and is not expanded
speculatively. The Architect approved them on 5 December 2026
([approval](../architect-confirmation-2026-12-05-markers-and-personas.md)).

| Persona | Who | Status |
|---|---|---|
| [The Innocent Bystander](./innocent-bystander.md) | A curious newcomer or prospective adopter, unfamiliar with Spec Kitty | Supplied by the Architect; approved |
| [The Software Engineer](./software-engineer.md) | An engineer who builds or extends a Spec Kitty component | Adapted from the writing pack; approved |
| [The Architect (reader)](./architect.md) | A reader reasoning about structure, boundaries and trade-offs | Agent-written; approved |
| [The Kitty Maintainer](./kitty-maintainer.md) | A maintainer of a Spec Kitty component or pack | Agent-written; approved |

## Personas are not profiles or roles

- **An audience persona** describes a *reader*: what they know, what they need
  and how they read.
- **A contributor or agent profile**, such as Charter's agent profiles, describes
  a *participant* doing work: their capabilities, scope and boundaries.
- **A role** describes what a participant does in an undertaking. **Decision
  rights**, such as the Architect's authority to ratify, are explicitly
  allocated ([ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).

The same person may be a reader of several kinds, a contributor and a role
holder. None of these follows from the others: reading as an architect confers
no authority, and fulfilling a role does not by itself confer decision
rights.

## Personas confer nothing

A reader persona confers no responsibilities, obligations or authority. The
documentation toolkit requires a persona page to carry `role`, `goals` and
`responsibilities` fields. In Wayfinder's personas, `responsibilities` lists
**anticipated reading behaviour**: what this reader typically does while
reading. It does not list duties the reader owes. The field name is the
toolkit's; the interpretation is Wayfinder's.
