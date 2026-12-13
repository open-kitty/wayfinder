---
title: "ADR-0001: Architectural authority and the knowledge lifecycle"
description: "Accepted: how Wayfinder knowledge moves from proposal to approval, the single act that confers authority, and what never does."
doc_status: active
updated: 2026-11-29T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-11-29T00:00:00Z
type: ADR
kind: ADR
tags: [authority, approval, knowledge-lifecycle]
related:
  - adr/0002-founding-logical-architecture
  - plans/open-decisions
  - architecture/invariants
---

# ADR-0001: Architectural authority and the knowledge lifecycle

## Status

Accepted on 2026-11-29 by the Architect, `@stijn-dejongh` (`human:stijn-dejongh`),
holder of the role per [`.github/CODEOWNERS`](https://github.com/spec-kitty/wayfinder/blob/main/.github/CODEOWNERS). The
Architect gave the acceptance explicitly in the inception pull request,
[spec-kitty/wayfinder#1](https://github.com/spec-kitty/wayfinder/pull/1), as §2
requires.

**Reconfirmed on 2026-11-29.** The last commit of the inception pull request
changed §1, §2 and §4 after the acceptance above was recorded. The Architect
reconfirmed acceptance of the record as it stands in
[spec-kitty/wayfinder#2](https://github.com/spec-kitty/wayfinder/pull/2), in
these words: "#2 : accept & approved. this counts as confirmation". The
Architect gave them to the coordinating agent session and ruled that they count
as the confirmation §2 asks for; the session recorded them on that pull request
on his instruction
([comment](https://github.com/spec-kitty/wayfinder/pull/2#issuecomment-7261749547)).

This record is now immutable: change it only by superseding it.

> Note, 11 December 2026: §7 (work in a component repository is authoritative
> "Over that component's contracts only") is read with
> [ADR-0005](./0005-problem-space-direction-and-authority-over-meanings.md)
> and the proposed
> [ADR-0006](./0006-component-contracts-and-semantic-authority.md): a
> component owns its technical contract; a domain responsibility owns the
> semantic meaning it expresses. This note is a pointer; the record's text
> is unchanged.

> Note, 13 December 2026: Consequences says that Doc Kitty does not check
> that an `active` page carries a human `verified` entry. That check now
> exists for presence: the docs charter
> ([`docs/_meta/charter.yaml`](https://github.com/spec-kitty/wayfinder/blob/main/docs/_meta/charter.yaml))
> requires `verified` on every `active` page, and the docs checks fail
> without it. It does not check that the entry names the Architect; that
> still relies on review. This note is a pointer; the record's text is
> unchanged.

The perspectives of §4 are superseded by
[ADR-0003](./0003-wayfinder-scope-authority-and-views.md); the provisions are listed there.

**Editorial corrections.** The Architect ruled on 2026-11-29 that editorial
corrections which preserve the meaning of an accepted decision are permitted,
and that each is recorded
([rulings](../context/architect-rulings-2026-11-29.md), section 1). Such a
correction changes how the record is maintained, never what was decided.

| Date | Correction | Where |
|---|---|---|
| 2026-11-29 | Three links to files outside `docs/` (`.github/CODEOWNERS` twice, `CONTRIBUTING.md` once) changed from relative paths to full repository URLs, so that they resolve on the published site. No wording changed. | [spec-kitty/wayfinder#2](https://github.com/spec-kitty/wayfinder/pull/2) |
| 2026-11-29 | This paragraph and table added, to record corrections. | [spec-kitty/wayfinder#2](https://github.com/spec-kitty/wayfinder/pull/2) |
| 2026-11-29 | The reconfirmation of acceptance recorded under Status. It records an act of the Architect; no decision text changed. | [spec-kitty/wayfinder#2](https://github.com/spec-kitty/wayfinder/pull/2) |
| 2026-11-29 | Context and Consequences said "four perspectives", counting proposals as a perspective; §4 defines three perspectives and a separate approval state. Both now follow §4. The Architect ruled this an editorial correction (answer Q-10). §4, the decision, is unchanged. | [spec-kitty/wayfinder#2](https://github.com/spec-kitty/wayfinder/pull/2) |
| 2026-11-29 | The sentence on the supersession of the perspectives of §4 added to Status, as [ADR-0003](./0003-wayfinder-scope-authority-and-views.md) §6 requires. No decision text changed. | [spec-kitty/wayfinder#3](https://github.com/spec-kitty/wayfinder/pull/3) |
| 2026-12-11 | Five link targets on the open-decisions page changed, because that page was reorganised into one worklist: the D-01 link (Context) now points to `#settled-earlier`; the four D-12 links (§2, §4, Risks, Alternatives) now point to `#approval-in-wayfinder-beyond-adr-0001`. Link text and wording unchanged. | Operation Clear Deck ([commission](../context/architect-direction-2026-12-11-clear-deck.md)) |
| 2026-12-11 | A pointer note added to Status: §7 is read with ADR-0005 and ADR-0006, as the Architect's disposition of Operation Clear Deck, section 3, asks. No decision text changed. | Operation Clear Deck ([disposition](../context/architect-disposition-2026-12-11-clear-deck.md)) |
| 2026-12-13 | A `verified` stamp added to the frontmatter (`human:stijn-dejongh`, 2026-11-29), recording the acceptance stated under Status, so that the check that every `active` page carries `verified` passes. The acceptance time was not recorded; the stamp reads midnight UTC of the acceptance date. No decision text changed. | The Architect's instruction in the dispatching session ([recorded on the pull request](https://github.com/spec-kitty/wayfinder/pull/43#issuecomment-7671475589)), 2026-12-13: "enforce verified on active pages through that follow-up PR"; [spec-kitty/wayfinder#43](https://github.com/spec-kitty/wayfinder/pull/43) |
| 2026-12-13 | The pointer note on the `verified` check added to Status. No decision text changed. | The Architect's instruction in the dispatching session ([recorded on the pull request](https://github.com/spec-kitty/wayfinder/pull/43#issuecomment-7671475589)), 2026-12-13: "enforce verified on active pages through that follow-up PR"; [spec-kitty/wayfinder#43](https://github.com/spec-kitty/wayfinder/pull/43) |

## Context

Wayfinder is to be the authoritative ecosystem-level architectural knowledge
repository. The inception brief and the founding direction require that:

- explicit human architectural approval confers authority, and distribution does
  not;
- a merged pull request, a closed issue or a label is not sufficient by itself;
- three perspectives stay distinct (approved current architecture, intended
  architecture and observed implementation), and whether an item is a proposal
  or approved is stated separately (§4);
- component repositories keep authority over their own contracts and design;
- no separate approval mechanism is created outside Wayfinder's own knowledge
  lifecycle, and no workflow engine or mandatory issue-state machine is added.

Doc Kitty, the convention Wayfinder follows, already provides a document
lifecycle (`doc_status`: `draft`, `active`, `deprecated`, `superseded`,
`durable`), a `verified` field holding `{by, at}` stamps with an actor, and, for
ADRs, a decision status in the body's `## Status` section, kept apart from the
document lifecycle. Accepted ADRs are immutable; they are superseded, never
edited.

The founding direction asks for the approval act and the accountable role to be
defined at inception, without defining them itself
([D-01](../plans/open-decisions.md#settled-earlier)).
On 2026-11-29 the operator chose a role rather than a person, called Architect,
with its holder recorded in CODEOWNERS.

## Decision

### 1. Authority sits with a role: the Architect

Architectural decision authority for Wayfinder belongs to the **Architect** role,
not to a named person. The current holder is whoever
[`.github/CODEOWNERS`](https://github.com/spec-kitty/wayfinder/blob/main/.github/CODEOWNERS) lists at the commit in
question; changing the holder is a change to that file, made through a pull
request like any other. Human in Charge applies: the role is held by a human.

### 2. Authority is conferred by one recorded act

An item of Wayfinder knowledge is **approved** when the Architect records the
approval in the item itself, and that change is on `main`:

- **An ADR**: its `## Status` reads `Accepted`, with the date, and names the
  Architect who accepted it.
- **A knowledge page** (context, architecture, plans): its `doc_status` is
  `active`, and its frontmatter carries a `verified` entry whose `by` is the
  Architect's actor id (`human:<github-login>`) and whose `at` is the approval
  instant.

Approval applies to a whole page or ADR. Approving single entries of a register
page, and delegating or handing over approval, are open
([D-12](../plans/open-decisions.md#approval-in-wayfinder-beyond-adr-0001)).

The stamp names the person so the act stays attributable; the authority comes
from the role, which CODEOWNERS shows that person held at that commit. Both
markers must be authored or explicitly confirmed by the Architect in the pull
request that introduces them. The merge carries the act; the merge alone is not
the act.

### 3. What never confers authority

The existence, repetition or distribution of a document; a merged pull request
that carries no approval marker; a closed issue; any label; a CI result; a
review by anyone other than the Architect; an agent's statement; being listed
in CODEOWNERS without recording the act.

### 4. Perspective and approval state are separate

A page states **what it describes** in its opening note, and its metadata states
**whether it is approved**. The two combine: a page can describe intended
architecture and still be a proposal.

| Perspective (opening note) | Describes |
|---|---|
| Approved current architecture | The authorised present baseline |
| Intended architecture | The desired structure and its evolution |
| Observed implementation | Evidence of how the system is built and behaves; maintained as evidence, never approved as design |

| Approval state | Marked by |
|---|---|
| Proposed | A page with `doc_status: draft`; an ADR with `## Status` *Proposed* |
| Approved | The marker of §2 |
| Withdrawn | An ADR with `## Status` *Withdrawn*; a page removed in the pull request that withdraws it |
| Retired | `doc_status: deprecated` or `superseded`, with the replacement in `related`; a superseded ADR names its successor |

Which pages that hold no architectural knowledge (observed implementation,
operations, changelog, source records) may be `active`, and on what act, is open
([D-12](../plans/open-decisions.md#approval-in-wayfinder-beyond-adr-0001)).

### 5. Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Proposed
    Proposed --> Approved : Architect records approval
    Proposed --> Withdrawn : withdrawn or declined
    Approved --> Superseded : replaced by an approved successor
    Approved --> Deprecated : no longer applies
    Superseded --> [*]
    Deprecated --> [*]
    Withdrawn --> [*]
```

Distribution is not a state. An approved expectation may be distributed at any
time; distributing it changes nothing about its status.

### 6. Identifiers and provenance

Register entries carry stable identifiers (`QA-nn`, `INV-nn`, `AS-nn`), never
reused. A component that receives an expectation cites the identifier and the
Wayfinder commit it was taken from (for example `INV-03@<sha>`). The component
decides how to verify it, in its own repository.

### 7. Issues, proposals, approval and delegated work

| Thing | What it is | Confers authority? |
|---|---|---|
| An issue | A request for architectural consideration: a conversation | No |
| A pull request with `draft` pages or *Proposed* ADRs | A proposed knowledge artefact | No |
| A page or ADR carrying the approval marker of §2 | An approved knowledge artefact | Yes, within Wayfinder's scope |
| Work in a component repository | Implementation delegated to that component, under its own governance | Over that component's contracts only |

### 8. Deviations

A difference between an approved expectation and observed implementation is a
**deviation**. It is not automatically a defect. Its disposition is one of: change
the implementation (delegated to the component), revise the architecture (a new
proposal here), or accept the deviation explicitly (recorded on the expectation's
page and approved like any other change).

## Consequences

### Positive

- Approval is visible in the item itself and in its history, with no registry or
  tool outside the convention.
- Authority survives a change of person: the role stays, CODEOWNERS changes.
- The three perspectives, and the approval state, are distinguishable on every
  page (§4).
- Contributors can propose freely: proposing never accidentally approves.

### Negative

- Every approval is a deliberate edit by one person, which is slower than
  approval by merge.
- Doc Kitty does not check that an `active` page carries a human `verified`
  entry; until a check exists, the rule relies on review.

### Risks

- `verified` normally means "checked as accurate"; reusing it as the approval
  stamp needs to be stated wherever it is read.
- A single Architect is a bottleneck; delegation of approval is open
  ([D-12](../plans/open-decisions.md#approval-in-wayfinder-beyond-adr-0001)).
- The repository ruleset does not require code-owner review, so CODEOWNERS
  identifies the holder without enforcing anything
  ([repository governance](../operations/repository-governance.md)).

## Alternatives considered

### Approval by merge

Every merge to `main` approves what it carries. Not chosen: the founding
direction says a merged pull request is not sufficient by itself, and it would
make every proposal approved on landing.

### A separate approval register

A file or service listing approved items. Not chosen: it would be a second
approval mechanism beside the knowledge lifecycle, which the brief rules out,
and it would separate the approval from the item.

### Approval by label or issue state

Not chosen: labels and issue states are mutable, live outside the
repository's history, and the founding direction excludes them as authority.

### A custom `approved` document status

Doc Kitty allows a consumer to add statuses. Not chosen for now: `active` with
an approval stamp says the same within the canonical set. It remains an option
under [D-12](../plans/open-decisions.md#approval-in-wayfinder-beyond-adr-0001).

## References

- Doc Kitty convention, frontmatter and ADR status reconciliation:
  [`docs/context/convention.md`](https://github.com/spec-kitty/doc-kitty/blob/1acc49fbe209436d3c1666a86e8b3960ee19e5ac/docs/context/convention.md)
  at `1acc49f`; the `verified` field in
  [`docs/architecture/metadata-model.md`](https://github.com/spec-kitty/doc-kitty/blob/1acc49fbe209436d3c1666a86e8b3960ee19e5ac/docs/architecture/metadata-model.md).
- [CONTRIBUTING.md](https://github.com/spec-kitty/wayfinder/blob/main/CONTRIBUTING.md) applies this record to issues and
  pull requests.
- [INV-13](../architecture/invariants.md#inv-13-distribution-confers-no-authority).
