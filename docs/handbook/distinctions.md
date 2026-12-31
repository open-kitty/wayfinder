---
title: Distinctions to preserve
description: Conceptual distinctions to keep during architectural elaboration, and a diagram relating Objective, Undertaking, coordination, governance and fulfilment.
doc_status: active
updated: 2026-12-31T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Guide
kind: Explanation
tags: [design-guidance, distinctions, undertaking, mission, charter, candidate]
sidebar:
  order: 3
related:
  - handbook
  - handbook/design-sessions
  - context/glossary
  - plans/strategic-design-conflicts
  - ref: context/architect-brief-2026-12-01-design-handbook
    note: Section 3.3 holds the eight distinctions and diagram as first supplied.
  - architecture/domain/undertakings-and-coordination
  - handbook/failure-patterns
  - handbook/design-from-the-problem
---

# Distinctions to preserve

Pairs of ideas that are easy to confuse and must be kept apart while the
architecture is elaborated, and a diagram that relates Objective,
Undertaking, coordination, applicable governance and fulfilment.

The eight distinctions are the Architect's, from the
[brief of 2026-12-01](../context/architect-brief-2026-12-01-design-handbook.md),
section 3.3: "These are distinctions to preserve during architectural
elaboration. Their detailed semantics and responsibility allocation remain
subject to design." The first two are stated here as the Architect's
direction of 11 December 2026 refines them. The further distinctions come
from that direction. This page defines no term; definitions are in the
[glossary](../context/glossary.md).

A distinction to preserve is a meaning to keep apart. It is not by itself a
reason for a software abstraction, a record or a lifecycle
([modelling restraint](./design-from-the-problem.md#modelling-restraint)).

*How this changed.* The brief related Objective directly to Mission. The
direction of 11 December 2026 names the pursuit an Undertaking and treats
Mission as one name for a coordination arrangement, so the first two rows
and the diagram are restated. The Architect's decision of the same day
states the Undertaking as the pursuit of an objective within an established
scope
([baseline instruction](../context/architect-direction-2026-12-11-untangled-kitty-baseline.md#1-architectural-decision-undertaking)). The brief's own wording and diagram are
kept in the [source record](../context/architect-brief-2026-12-01-design-handbook.md#33-conceptual-distinctions-to-preserve)
(UKR-02 in the
[reconciliation record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#mission-undertaking-and-coordination)).
The terms are now stated on
[undertakings and coordination](../architecture/domain/undertakings-and-coordination.md#objective-and-undertaking).

## The eight distinctions

| Distinction | Design guidance |
|---|---|
| Objective and Undertaking | An Objective describes an intended outcome. An Undertaking is the pursuit of an Objective within an established scope. An Objective does not intrinsically determine how many Undertakings pursue it, or how each is coordinated. |
| Mission Type and Undertaking | A Mission Type is reusable coordination knowledge. An Undertaking is a particular pursuit, not the reusable knowledge, and it does not need a Mission Type to exist. |
| Work definition and coordination | Defining how work may be conducted is distinct from coordinating a particular Undertaking. |
| Governance applicability and compliance | Establishing that governance applies does not establish that the work complies with it. |
| Guidance and judgement | Guidance and values inform judgement without silently assuming decision-making authority. |
| Competency and authority | Suitability to perform work does not intrinsically confer authority to make decisions. |
| Vocabulary availability and contextual meaning | Access to vocabulary does not establish which meaning applies in a particular context. |
| Lifecycle termination and fulfilment | Reaching a terminal lifecycle state does not establish that the Undertaking fulfilled its Objective. |

## Further distinctions, from the direction of 11 December 2026

Stated in brief; each linked page holds the account and what is still open.

| Distinction | Design guidance |
|---|---|
| Undertaking and coordination arrangement | An Undertaking keeps its identity whatever arrangement coordinates it. Adding coordination structure need not change it. Its Objective, scope and arrangements may evolve through legitimate operations, and authorised actors determine whether to amend it or establish another. Mission and Governed Operation are names for recognisable arrangements, not an exhaustive or necessarily mutually exclusive partition ([undertakings and coordination](../architecture/domain/undertakings-and-coordination.md)). |
| Work Package and execution attempt | A Work Package is a coherent unit of intended work. An attempt is one occurrence of performing it. Retry, interruption and reassignment need not create a new package ([Work Packages and execution](../architecture/domain/work-packages-and-execution.md)). |
| Responsibility, accountability, allocation, participation, decision authority and attempt | Who answers for work, who is given it, who takes part, who may decide and who actually tried are separate questions. One responsible individual is not assumed. |
| Guidance, obligation, decision authority, delegated discretion, technical permission and mechanical enforcement | Six different ways in which conduct is shaped or allowed ([contextual governance](../architecture/domain/contextual-governance.md)). |
| Semantic information and prescribed record | What must be knowable about intent, responsibility, decisions, work, results and outstanding obligations is distinct from any document structure that holds it ([decisions and operational history](../architecture/domain/decisions-and-operational-history.md)). |
| Event distribution, durable history, current state and reconstruction | Distributing an event does not keep it, keeping it does not make it complete, and a current state is not the history it came from ([decisions and operational history](../architecture/domain/decisions-and-operational-history.md)). |
| Completion, acceptance, incorporation, persistence, publication and retirement | None follows from another alone ([placement and lifetimes](../architecture/domain/placement-and-lifetimes.md)). |
| Historical evidence and current authority | An earlier formulation is evidence of what was understood. It does not stay authoritative because it was kept ([Historical Calcification](./failure-patterns.md#historical-calcification)). |

## How the concepts relate

```mermaid
flowchart TD
    O["Objective<br/>Intended outcome"] -->|motivates| U["Undertaking<br/>Pursuit within an established scope"]
    U -->|organised by| A["Coordination arrangement<br/>for example direct, human-led,<br/>autonomous or recipe-informed"]
    T["Mission Type<br/>Reusable coordination knowledge"] -.->|may inform| A
    G["Applicable governance<br/>Charter and other contexts"] -->|governs| U
    U -->|assessed for| F["Fulfilment<br/>Relative to the Objective"]
```

The diagram expresses conceptual relationships. It does **not** prescribe:

- **cardinality** (how many Undertakings pursue one Objective, or the
  reverse);
- **persistence** (what is stored, or where);
- **runtime dependencies** (which component calls which);
- **a mandatory execution sequence** (that one box happens before another).

The dashed arrow marks that a Mission Type is optional. Governance applies to
the arrangement and to the work as well as to the Undertaking; one arrow
stands for all of them.

## What the Architect has since clarified

The Architect has clarified these terms twice since the brief: on 2026-11-30,
as recorded in the advisers' collection handed over on 2026-12-01
([reconciliation direction](../context/architect-direction-2026-12-01-reconciliation.md)),
and on 2026-12-07
([response](../context/architect-response-2026-12-07-cartography-and-independent-lives.md)),
before the direction of 11 December. The current understanding:

- **Objective, Mission Type, Undertaking.** An Objective is an intended
  outcome. A Mission Type is reusable coordination knowledge, which Charter
  may hold as a *recipe*. An Undertaking is a particular pursuit of an
  Objective within an established scope.
- **A goal is not yet an Undertaking.** "Write a book about architectural
  decision-making" is a goal, a statement of desired direction. It may be
  pursued through one Undertaking or several, depending on the granularity
  chosen. It need not be allocated to a Mission Type first. No fixed depth
  and no mapping of one goal to one Undertaking is implied.

*How this changed.* On 2026-11-30 the Mission was the particular undertaking,
and a goal was "pending allocation to a Mission type". Those wordings stay in
the source records; the
[reconciliation record of 7 December](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/reconciliation.md#terms-whose-meaning-changed)
lists each with its date.

Open: who may establish an Undertaking and who assesses fulfilment
([who answers for an Undertaking](../plans/open-decisions.md#who-answers-for-an-undertaking-and-who-accepts-a-result));
and what a revision of a recipe or of the applicable Charter means for work
under way, decided in part
([whether work in flight keeps its definition](../plans/open-decisions.md#whether-work-in-flight-keeps-its-definition);
[recipes and binding governance](../plans/open-decisions.md#recipes-and-binding-governance-in-charter)).
Goal and Project are defined in the
[glossary](../context/glossary.md).

*What Charter's own documents say.* This is reported from Charter, not decided
here. Charter's [conceptual model](https://github.com/open-kitty/spec-kitty-charter/blob/main/docs/context/conceptual-model.md) and [glossary](https://github.com/open-kitty/spec-kitty-charter/blob/main/docs/glossary/charter/README.md) describe Mission
types as activated recipes whose steps request roles, not fixed specialist
profiles. The glossary records one Active Charter per project, not an
independently activated Charter per Mission; the Mission type contributes
recipe ingredients in context during execution.

*A difference in provenance.* The advisers' collection keeps the brief's
diagram as a "candidate conceptual relationship" retained from a design
conversation with an adviser; the brief gives it as the Architect's. Both
descriptions are recorded in the source records.

How a Work Package may be fulfilled through a further pursuit is on
[Work Packages, attempts and contributions](../architecture/domain/work-packages-and-execution.md#delegation-to-specialists).
What the Architect confirmed about recursion by child Mission is kept with
the
[candidate realisation](../architecture/candidate-realisations.md#recursion-by-child-mission).

## Each distinction in an everyday case

The cases below only show what each distinction separates. They are
illustrations, not definitions and not requirements.

| Distinction | A case where the two come apart |
|---|---|
| Objective and Undertaking | "Publish this memoir" is what a publisher seeks. Whether that is one Undertaking, or one for editing and another for the launch, is not settled by the Objective. |
| Mission Type and Undertaking | "How we take a book from manuscript to print" is reusable. The work on one particular memoir this spring is not, and a first memoir can be published with no such recipe at all. |
| Work definition and coordination | Writing down that a legal read comes before printing is one activity. Noticing that this memoir's legal read is still outstanding is another. |
| Governance applicability and compliance | The libel policy applies to every memoir. That says nothing yet about whether this memoir was actually cleared. |
| Guidance and judgement | "Preserve the author's voice" and "follow house style" both guide a copy editor. Neither decides the case where they pull apart; whoever holds that decision does. |
| Competency and authority | An experienced copy editor is well placed to spot a libel risk. That does not make the clearance theirs to give. |
| Vocabulary availability and contextual meaning | Both the editorial and the legal glossary define "release". Having both to hand does not say which one a given sentence means. |
| Lifecycle termination and fulfilment | The book's production schedule reached its last step. Whether the publisher got what it sought is a separate question. |

## Where these came from, and how far that goes

The Architect records these as emerging from the Architect's discussions with an adviser and
the Operation Rosetta research. That research is evidence about what exists;
it is not the source of authority for this page. See
[research evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/README.md) for what it is and how far it
can be trusted.

## What is not settled here

The detailed semantics of every term in the table, and which responsibility
holds what, remain subject to design. Related open questions are on the
[worklist](../plans/open-decisions.md), the list of record, and earlier in three pages
since retired and kept as history: the
[design session companion](../plans/design-sessions.md), the
[discussion agenda](../plans/discussion-agenda.md) and the
[remaining uncertainties](../plans/strategic-design-conflicts.md#remaining-uncertainties).
