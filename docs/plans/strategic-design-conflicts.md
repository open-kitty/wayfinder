---
title: Strategic design rulings and remaining uncertainties
description: The Architect's fourteen rulings on the strategic design conflicts and where each was applied, and a concise account of the substantive uncertainties that remain.
doc_status: deprecated
updated: 2026-12-07T00:00:00Z
type: Plan
kind: Planning
tags: [strategic-design, rulings, uncertainties, candidate]
sidebar:
  order: 4
related:
  - ref: context/architect-response-2026-11-29-strategic-design
    note: Section 3 holds the rulings quoted on this page.
  - ref: context/strategic-domain-proposal
    note: The proposal the conflicts were found against.
  - context/founding-sources
  - context/glossary
  - plans/design-sessions
  - plans/architectural-elaboration
  - plans/strategic-design-validation
  - plans/open-decisions
---

# Strategic design rulings and remaining uncertainties

*Plan.*

> [!NOTE]
> **A record from before the reconciliation of 11 December 2026.** This page
> was written for earlier design sessions and is kept as it was. Identifiers
> such as `D-nn` and `DA-nn`, and phrases such as "seven logical
> responsibilities", refer to the reference as it stood then. The current
> reference starts at the [architecture overview](../architecture/README.md);
> what is undecided is on the one [worklist](./open-decisions.md). This page
> decides nothing.

This page lists the Architect's fourteen rulings of 2026-11-29 on conflicts
found between the Architect and their adviser's
[proposal](../context/strategic-domain-proposal.md) and the earlier pages,
and says where each ruling was applied. It then lists the nine conflicts that
remain open because they "expose meaningful semantic choices". Those stay
design questions: "Do not independently resolve them by selecting whichever
existing document appears more authoritative or complete." The Architect
asked for this account
([response](../context/architect-response-2026-11-29-strategic-design.md),
section 8).

The references here are written C-01 to C-25, with a hyphen. They are not the
conversations C1 to C8 of the [discussion agenda](./discussion-agenda.md).

## The rulings

The ruling text is quoted from section 3 of the
[response](../context/architect-response-2026-11-29-strategic-design.md#3-resolution-of-strategic-design-conflicts).

| Ref | Ruling | Applied in |
|---|---|---|
| C-01 | "Use architectural views for domain decomposition, bounded contexts, and logical architecture. Retain the existing governance meaning of perspective pending any formal revision of ADR-0001." | [Domain decomposition](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/domain-decomposition.md), [domain language](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/domain-language.md), [glossary](https://github.com/open-kitty/wayfinder/blob/main/docs/research/clear-deck/glossary-as-at-173498b.md#strategic-design-proposed), the indexes, the canvas pages |
| C-02 | "The revised seven-step architectural elaboration model supersedes the earlier five-step model. Principles, quality attributes, and established invariants remain cross-cutting guidance, regardless of whether they are explicitly drawn." | [Architectural elaboration](./architectural-elaboration.md) |
| C-03 | "Begin with domain decomposition and the meaning of a Mission, leading into coordination semantics. These are design priorities and dependencies, not mandatory sequential gates." | [Architectural elaboration](./architectural-elaboration.md#priorities), [companion](./design-sessions.md#the-first-session) |
| C-04 | "Pin historical founding source records to specific revisions. The living README may evolve without retroactively altering the historical source record." | [Source records](../context/founding-sources.md#founding-source-records) |
| C-05 | "Keep subsequent architectural design proposals separately identifiable from founding source records. Record provenance and authorship consistently. A proposal does not acquire authority merely through inclusion in the repository." | [Source records](../context/founding-sources.md#architectural-design-proposals) |
| C-06 | "Use domain-to-responsibility mapping for the relationship between problem-space concerns and logical responsibilities. Reserve allocation for assigning architectural expectations to responsible solution elements." | [Mapping](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/domain-responsibility-mapping.md), [glossary](https://github.com/open-kitty/wayfinder/blob/main/docs/research/clear-deck/glossary-as-at-173498b.md#strategic-design-proposed), [D-05](./open-decisions.md#left-to-solution-design) |
| C-07 | "Distinguish semantic ownership, logical responsibility, and concrete component allocation. Do not treat bounded contexts and logical responsibilities as interchangeable. Detailed verification bindings remain open under D-05." | [Bounded contexts](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/contexts/README.md), [canvas](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/contexts/mission-coordination.md), [mapping](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/domain-responsibility-mapping.md), [ADR-0002](../adr/0002-founding-logical-architecture.md), [D-05](./open-decisions.md#left-to-solution-design) |
| C-13 | "Explicitly state in the proposed ADR-0002 that the seven logical responsibilities do not automatically correspond to seven bounded contexts." | [ADR-0002](../adr/0002-founding-logical-architecture.md), decision 1 |
| C-15 | "Mapping the generic capabilities is unnecessary at this stage. Do not elaborate it merely for completeness." | [Mapping](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/domain-responsibility-mapping.md#what-the-mapping-does-not-show) |
| C-17 | "Retain strategic domain decomposition under architecture." | The page stays at [`architecture/domain-decomposition.md`](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/domain-decomposition.md) |
| C-18 | "Align the active architectural elaboration guidance with the revised model. Preserve historical review material and avoid unnecessarily breaking existing references." | [Architectural elaboration](./architectural-elaboration.md); [elaboration inputs](./elaboration-inputs.md) kept as grouped, with a note |
| C-19 | "Use domain concerns when describing the problem space, distinguishing them from logical solution responsibilities." | [Domain decomposition](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/domain-decomposition.md#candidate-subdomains-and-their-domain-concerns), [glossary](https://github.com/open-kitty/wayfinder/blob/main/docs/research/clear-deck/glossary-as-at-173498b.md#strategic-design-proposed) |
| C-22 | "Use subdomain consistently for the subdivisions of collaborative work coordination. Qualify application domain where necessary to distinguish the domain of the work being coordinated." | The strategic design pages outside the source records; "application domain" qualified in [INV-01](../architecture/invariants.md#inv-01-coordination-holds-no-application-domain-knowledge) and the Mission Engine row of [logical architecture](../architecture/logical-architecture.md) |
| C-25 | "Declared lifecycle states and their meanings belong to work definition. The current state of a running Mission belongs semantically to coordination. This does not establish physical data ownership or persistence arrangements." | [Canvas](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/contexts/mission-coordination.md#owned-concepts-and-ubiquitous-language), [glossary](../context/glossary.md#coordination), [domain language](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/domain-language.md), [companion](./design-sessions.md#session-2-lifecycle-definitions) question 2.3 |

The same response answers [D-03](./open-decisions.md#settled-earlier),
Wayfinder's scope; where that changes the meaning of accepted ADR-0001, the
superseding decision is the accepted
[ADR-0003](../adr/0003-wayfinder-scope-authority-and-views.md).

## Remaining uncertainties

Each is a semantic choice the rulings leave open. The Architect retained all
nine as open design questions, with no independent resolution requested
([closeout](../context/architect-response-2026-11-29-closeout.md), section 2).
They are not merge blockers for draft documentation. The question itself lives
in the [discussion companion](./design-sessions.md).

For the discussion the closeout asks to distinguish four things: **semantic
ownership**, **decision authority**, **information stewardship** and **physical
persistence**. They are "candidate conceptual distinctions, not newly ratified
architectural invariants", and are not defined here. They bear most directly on
C-08 and C-09.

### C-08 Governance and work definition both mapped to Charter

What "may legitimately share a coherent model in Charter" means as a boundary,
and whether "Authority" is human authority, governance authority or both.
Companion [P.2 and 5.5](./design-sessions.md#questions-the-proposal-raises).

### C-09 What the canvas owns, against the Mission Engine row

Whether Mission Coordination owns fulfilment, which the Mission Engine row
evaluates, and how its "progression" relates to the authoritative record INV-03
places in the event model; also which candidate subdomain the context addresses
(C-16, consolidated here and still open). Ruling C-25 settles lifecycle state:
declared states belong to work definition, the current state of a running
Mission to coordination. C-07 distinguishes semantic ownership, logical
responsibility and component allocation; which of these a canvas's "owned
concepts" denotes remains open. Companion [7.3 and P.4](./design-sessions.md#session-7-context-boundaries).

### C-10 Candidate guarantees and the registers

How a canvas's candidate guarantee relates to the invariant register, and
whether "guarantee" is a term to define; who ratifies stays with
[D-04](./open-decisions.md#which-existing-guarantees-are-supported). Companion
[P.4](./design-sessions.md#questions-the-proposal-raises).

### C-11 Concept names against the glossary

How task and activity relate to work package, and which sense of "participant"
and "deliverable" is the domain's. Companion
[2.6](./design-sessions.md#session-2-lifecycle-definitions),
[7.4](./design-sessions.md#session-7-context-boundaries) and
[P.3](./design-sessions.md#questions-the-proposal-raises).

### C-12 The glossary defines a Mission through the system

The glossary's "Mission" names Charter and the engine; the first session asks
what a Mission is without them. Companion
[session 1](./design-sessions.md#session-1-what-a-mission-is).

### C-20 "Mission outcomes" and "Outcome"

Whether a "Mission outcome" is an execution report, a fulfilment verdict or a
deliverable. Companion [7.2](./design-sessions.md#session-7-context-boundaries).

### C-21 "Mission instance" and "Mission"

Whether "Mission instance" is a term of its own, or "Mission" is already the
running thing. Companion [7.1](./design-sessions.md#session-7-context-boundaries).

### C-23 One concept, several names for a pending transition

Whether "pending transition execution", "pending transition" and "pending
execution" are one concept, and which name it keeps. Companion
[3.4](./design-sessions.md#session-3-coordination-semantics).

### C-24 The proposal's two tables list different concepts

Whether each subdomain's membership is the union of its section 2 concern and
section 3 concepts, one of them, or still to be decided; "delegation" sits in
two subdomains. Companion [6.1](./design-sessions.md#session-6-recursion) and
[P.2](./design-sessions.md#questions-the-proposal-raises).

**Treated as closed under section 7's guidance.** C-14 (decision entries for
the new steps): section 7 names no conflict and this is not an explicit ruling.
No decision entries are added, in line with the response's "Avoid creating
additional administrative registers or decision gates"; open questions stay on
their pages and in the companion.

**Consolidated.** C-16 (three names for the coordination concern):
consolidated into C-09, still open.

---

## Recorded facts: how the material was placed

Choices the coordinator of the squad made that no ruling covers. The Architect
found the placement choices reported to him (the pinned revisions, the page
names and the README navigation line) "provisionally acceptable"
([closeout](../context/architect-response-2026-11-29-closeout.md), section 3);
the pins are checked on the [source records](../context/founding-sources.md#founding-source-records)
page. Placement now governed by a ruling
(the source categories, C-04 and C-05; the name of the mapping page, C-06; the
README diagram, C-02 and C-04) is no longer listed here.

1. **Verbatim source records.** The proposal, the assignment and the
   Architect's response are committed verbatim as source records; only heading
   levels, code fences and table rules differ, and each page says so. No PDF is
   committed.
2. **The canvas template's name.** The proposal's `_canvas-template.md` is
   `contexts/template.md`, because a leading underscore hides nothing in Doc
   Kitty 0.7.1.
3. **A domain-language page without definitions.** Created as the assignment
   asks; it holds no definitions, which live only in the glossary.
