---
title: "ADR-0003: Wayfinder's scope, authority and architectural views"
description: "Accepted: replaces the three perspectives of ADR-0001 §4 with a separate scope, authority and view; the rest of ADR-0001 stands as decided."
doc_status: active
updated: 2026-11-29T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-11-29T00:00:00Z
type: ADR
kind: ADR
tags: [scope, authority, architectural-views, knowledge-lifecycle]
related:
  - adr/0001-architectural-authority-and-knowledge-lifecycle
  - context/architect-response-2026-11-29-strategic-design
  - context/architect-response-2026-11-29-closeout
  - context/vision
  - plans/open-decisions
  - architecture/observed-implementation
---

# ADR-0003: Wayfinder's scope, authority and architectural views

## Status

Accepted on 2026-11-29 by the Architect, `@stijn-dejongh` (`human:stijn-dejongh`),
holder of the role per [`.github/CODEOWNERS`](https://github.com/open-kitty/wayfinder/blob/main/.github/CODEOWNERS). The
Architect gave the acceptance explicitly, as
[ADR-0001](./0001-architectural-authority-and-knowledge-lifecycle.md) §2
requires, in the maintainer landing pass of
[open-kitty/wayfinder#3](https://github.com/open-kitty/wayfinder/pull/3), in
these words, given to the coordinating agent session: "approve 0003, update,
run review squad, merge". The session recorded them on that pull request
([comment](https://github.com/open-kitty/wayfinder/pull/3#issuecomment-7263134269)).

**Editorial corrections.** Recorded as the Architect's
[rulings](../context/architect-rulings-2026-11-29.md) of 2026-11-29,
section 1, require. No decision text changed.

| Date | Correction | Where |
|---|---|---|
| 2026-12-11 | The target of the D-03 link in References changed to `#settled-earlier`, because the open-decisions page was reorganised into one worklist. Link text and wording unchanged. | Operation Clear Deck ([commission](../context/architect-direction-2026-12-11-clear-deck.md)) |
| 2026-12-13 | A `verified` stamp added to the frontmatter (`human:stijn-dejongh`, 2026-11-29), recording the acceptance stated under Status, so that the check that every `active` page carries `verified` passes. The acceptance time was not recorded; the stamp reads midnight UTC of the acceptance date. No decision text changed. | The Architect's instruction in the dispatching session ([recorded on the pull request](https://github.com/open-kitty/wayfinder/pull/43#issuecomment-7671475589)), 2026-12-13: "enforce verified on active pages through that follow-up PR"; [open-kitty/wayfinder#43](https://github.com/open-kitty/wayfinder/pull/43) |

## Context

Accepted [ADR-0001](./0001-architectural-authority-and-knowledge-lifecycle.md)
§4 lets a page state in its opening note which of three perspectives it takes:
approved current architecture, intended architecture, or observed
implementation, the last "maintained as evidence, never approved as design".

On 2026-11-29 the Architect ruled on Wayfinder's scope
([response](../context/architect-response-2026-11-29-strategic-design.md),
section 4): "Wayfinder describes the intended architecture, its quality
attributes, invariants, guarantees, and design direction. It is not a repository
for comprehensive descriptions of existing implementations." The same ruling
asks, where accepted ADR-0001 "requires a semantic amendment", for "an
appropriate superseding decision rather than silently editing its meaning".

The perspectives conflict with that scope. "Observed implementation" is a kind
of page the scope excludes. The other two mix two different things: what
Wayfinder describes (the intended architecture) and whether a description is
approved.

The Architect's [closeout response](../context/architect-response-2026-11-29-closeout.md),
section 1, gives the direction this record follows:

> Preferred direction: replace the architectural perspectives in ADR-0001 §4
> that conflict with the established scope of Wayfinder.
>
> Do not merely append a scope statement that requires readers to reconcile
> contradictory provisions.
>
> Preserve ADR-0001 as a historical decision and explicitly identify the
> provisions superseded by ADR-0003.

## Decision

### 1. Scope, authority and view are separate

Three things are distinguished. They replace the three perspectives of
ADR-0001 §4.

| | Answers | Values |
|---|---|---|
| **Architectural scope** | What does Wayfinder describe? | The intended architecture: its quality attributes, invariants, guarantees and design direction. One scope; it is not chosen per page. |
| **Architectural authority** | Does this description bind? | Candidate intent, or ratified intent. This is the approval state of ADR-0001 §4, which is unchanged: Proposed is candidate, Approved is ratified. |
| **Architectural view** | How is the intended architecture represented? | Domain decomposition, bounded contexts, logical architecture, and other appropriate representations. |

A view carries no authority of its own. Any view may be candidate or ratified.

### 2. Historical observations and implementation evidence

Wayfinder is not a repository for comprehensive descriptions of existing
implementations. Historical observations and implementation evidence may be
referenced as sources and rationale. They are not architectural descriptions
that Wayfinder is responsible for maintaining. They are kept in investigation
records or the relevant component repositories.

### 3. What a page states

A page of architectural knowledge states its **view** in its opening note. Its
metadata states its **authority**, by the approval states and markers of
ADR-0001 §2 and §4. It does not state a scope: the scope is the same for every
page.

### 4. Provisions of ADR-0001 superseded

ADR-0001 is preserved as decided. Its text is not edited. The following
provisions, and no others, are superseded by this record:

| Where in ADR-0001 | Provision superseded | Replaced by |
|---|---|---|
| §4, heading | "Perspective and approval state are separate" | Decision 1: scope, authority and view are separate |
| §4, first paragraph | "A page states **what it describes** in its opening note, and its metadata states **whether it is approved**. The two combine: a page can describe intended architecture and still be a proposal." | Decision 3 |
| §4, first table | The table "Perspective (opening note) / Describes", with its rows "Approved current architecture", "Intended architecture" and "Observed implementation" | Decision 1. "Intended architecture" is the scope; "approved current architecture" is ratified intent; "observed implementation" is not a kind of Wayfinder page (decision 2) |
| §4, closing paragraph | The item "observed implementation" in the list of "pages that hold no architectural knowledge" | Decision 2. The rest of the paragraph, and its open question under D-12, stand |
| Context | "three perspectives stay distinct (approved current architecture, intended architecture and observed implementation)" | Decision 1 |
| Consequences | "The three perspectives, and the approval state, are distinguishable on every page (§4)." | Decisions 1 and 3: view and authority are distinguishable on every page |

### 5. What stands in ADR-0001

Everything else: the Architect role (§1), the single recorded approval act
(§2), what never confers authority (§3), the table of approval states in §4
(Proposed, Approved, Withdrawn, Retired), the lifecycle (§5), identifiers and
provenance (§6), issues and proposals (§7), deviations (§8), and the open
points handed to D-12.

In §8, "observed implementation" stays as written. There it names what a
deviation is measured against, not a kind of Wayfinder page, so it does not
conflict with the scope. Evidence of a deviation is referenced under
decision 2.

### 6. How the supersession is recorded

The acceptance of this record is entered in the same pull request, as follows:

- ADR-0001's Status gains one sentence: "The perspectives of §4 are superseded
  by ADR-0003; the provisions are listed there." It is entered in ADR-0001's
  table of editorial corrections. No decision text of ADR-0001 changes.
- ADR-0001 stays *Accepted*. It is superseded in part, not retired.

## Consequences

### Positive

- One accepted place states what Wayfinder describes, and readers do not have
  to reconcile a scope statement with a contradicting list of perspectives.
- "Is it approved?" has one answer per page, in one place: the approval state.
- Domain decomposition, bounded contexts and logical architecture have a name
  (views) that claims no authority.
- Implementation evidence is cited where it lives and is not duplicated here.

### Negative

- Opening notes that say "Perspective: intended architecture" need revising to
  name a view. That is editorial work after acceptance. Until then the notes
  keep ADR-0001's words.
- The page that described the existing implementation is reduced to
  [pointers](../architecture/observed-implementation.md).

### Risks

- A reader of ADR-0001 alone could miss the supersession. Decision 6 puts the
  pointer in ADR-0001's Status to prevent that.

## Alternatives considered

### Leave §4 and add a scope statement

Rejected by the Architect's direction: it would require "readers to reconcile
contradictory provisions".

### Remove only "observed implementation" from the perspectives

Not proposed. The two remaining perspectives would still mix scope with
authority: "approved current architecture" restates the Approved state, and
"intended architecture" restates the scope.

### Edit ADR-0001 §4 in place

Not proposed. ADR-0001 is accepted, and the ruling asks for a superseding
decision "rather than silently editing its meaning".

## References

- The Architect's [closeout response](../context/architect-response-2026-11-29-closeout.md)
  of 2026-11-29, section 1.
- The Architect's
  [response](../context/architect-response-2026-11-29-strategic-design.md) of
  2026-11-29, section 4 (scope) and section 3, ruling C-01.
- [ADR-0001](./0001-architectural-authority-and-knowledge-lifecycle.md) §4.
- [D-03](../plans/open-decisions.md#settled-earlier).
- [Historical implementation evidence](../architecture/observed-implementation.md).
