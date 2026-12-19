---
title: Charter
description: One overview of the Charter responsibility - what it is for, what it holds, who uses it, where the selected governance lives, what research found and what is open.
doc_status: draft
updated: 2026-12-08T00:00:00Z
type: Context
kind: Explanation
tags: [research, historical-record, charter, governance, guidance]
related:
  - research
  - architecture/logical-architecture
  - research/founding-solution-architecture/coordination-semantics
  - context/architect-interview-2026-12-01
  - plans/roadmap
  - plans/charter-integration-dependencies
  - plans/strategic-direction
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
  - architecture/domain/charter-domain
  - architecture/domain/capabilities-and-realisations
---

# Charter

> [!NOTE]
> **Historical record.** This page was part of the architectural reference
> until 11 December 2026 and is kept as written. It is not current
> architecture. The current reference is the [architecture
> overview](../../architecture/README.md); what replaced this page: the
> [Charter domain](../../architecture/domain/charter-domain.md). Only this
> note, the frontmatter and link targets have changed, and the pages it links
> to have been rewritten since.

Charter determines what guidance and governance apply to a piece of work. It
is one of the seven
[logical responsibilities](../../architecture/logical-architecture.md#the-responsibilities).

*View: logical architecture.*

**Direction** marks what the Architect has stated; it applies now.
**Candidate** is proposed, **Open** is unanswered, **Evidence** is research.
Numbered answers are from the
[interview of 2026-12-01](../../context/architect-interview-2026-12-01.md).

> [!NOTE]
> **Updated 2026-12-08.** This page otherwise reflects 2026-12-01. Notes
> marked *Updated 2026-12-08* correct statements that later direction or
> evidence made wrong. The evidence is reported from another repository,
> `spec-kitty-charter` at `main` `80f820fa` (release rc.3), by the First
> Light reconnaissance of 2026-12-06, through the transfer archive that came
> with the [commission of 2026-12-08](../../context/architect-direction-2026-12-08-charter-cartography.md).
> It is evidence, not intended architecture, and was not re-run for this
> page. The [existing Charter correlation](../cartography/capabilities-and-realisations.md#existing-charter-correlation)
> sets it out in full.

## What Charter is for

Charter provides applicable know-how: the practices, constraints and guidance
that apply to this work. Wayfinder gives knowledge about the architecture;
Charter gives know-how for doing work (Direction;
[strategic direction](../../plans/strategic-direction.md#knowing-and-knowing-how)).

## What it holds

- Governance, doctrine, guards and executable assets (Candidate; the
  [founding table](../../architecture/logical-architecture.md#the-responsibilities)).
  *Updated 2026-12-08 (Evidence):* in the existing service, guards are
  declared in packs and checked at load; the client executes them. Charter
  enforces only its own write integrity; enforcing practices on work falls to
  consumers ("agents, reviewers, CI, repository governance") (transfer archive, `sources/supporting/operation-first-light-reconnaissance.md` § 5,
  Appendix D § 4; Operation Rosetta at `acb4b140b`).
- Mission types and their definitions, including lifecycle definitions
  (Direction, 2026-11-29;
  [coordination semantics](./coordination-semantics.md#a-generic-interpreter)).
- Guidance and profiles (named in the
  [second picture](../../architecture/candidate-realisations.md#the-design-in-brief)).
- Policy on hierarchy: restrictions on how work may be composed may be
  policy, and the Architect permitted naming Charter as their home
  (Candidate;
  [recursive composition](./coordination-semantics.md#recursive-composition)).

An **Active Charter** is the governance in force for one project. A hierarchy
of packs expresses tiered governance, practices and constraints (the
Architect's clarification of 2026-12-01).

*Updated 2026-12-08:* "one per project" is qualified. The Architect's
direction of 2026-12-08 says that the "Active Charter and contextual
activations determine applicable ways of working, expected adherence and
enforcement within a context", and asks not to assume that "project
cardinality" settles the domain model
([commission](../../context/architect-direction-2026-12-08-charter-cartography.md#6-work-package-d--charter-domain-elaboration),
section 6). Whether there is one Active Charter per project or several
contextual activations is **Open**
([Charter domain](../../architecture/domain/charter-domain.md#offering-selection-and-activation)).

## What it does not do

It does not interpret lifecycles at run time; the Mission Engine does. It does
not execute work. It does not model the organisation: who does what, and why,
is outside Charter and its packs (Direction, 2026-12-01).

## Who uses it and how

```mermaid
flowchart LR
    CH["Charter<br/>what applies"]
    CH -- "applicable definitions" --> ME["Mission Engine"]
    CH -- "applicable guidance" --> HA["Harness Adaptation"]
    CH -- "guidance, read directly" --> CL["Any client<br/>agent or human"]
```

The diagram is conceptual: who reads from Charter and what passes. The Mission
Engine takes definitions and interprets them. Harness Adaptation takes
guidance and turns it into a tool's native form. Any client, agent or human,
may read Charter directly (Direction, answer 3). Whether guidance reaches
Harness Adaptation directly, as drawn, or through the Mission Engine is open
([logical architecture](../../architecture/logical-architecture.md)).

Where Charter's serving stops and Harness Adaptation starts is not drawn yet
(Open). Answer 6 is "Let the experiment show": the
[composition experiment](../../plans/composition-experiment.md) records where a
read tool needed knowledge of a specific tool.

## What "usable on its own" means

Asked who the first standalone user is, the Architect answered (answer 3):

> Any client, agent or human. Usability is determined by the scenario or "can
> this be used to achieve my goal/describe how to do it?"

The test is a scenario, not a list of features. The five parts of the route
are in the [roadmap as it stood then](https://github.com/open-kitty/wayfinder/blob/0f5bf19cb2dba95d075cbb58490bec5041624452/docs/plans/roadmap.md#now-charter-usable-on-its-own).

## Authority and local copies

"The Charter service is authoritative." A local copy "may serve discrepancy
detection, recovery, comparison, or offline availability. It does not
constitute a competing source of authority" (Direction;
[the Architect, 2026-12-01](../../context/architect-direction-2026-12-01-wayfinder-and-charter.md)).

The Architect keeps four things apart:

| | |
|---|---|
| Authority over the applicable Charter | The Charter service |
| Responsibility for maintaining local copies | Not allocated |
| Responsibility for detecting and communicating discrepancies | Not allocated |
| Authority to decide how to respond to a discrepancy | The operator |

Deciding how to respond is not choosing which copy is authoritative: "The
operator deciding how to respond to a discrepancy does not imply that the
operator arbitrarily selects which copy is authoritative." Possible responses
"include investigating the discrepancy, accepting an intentional change,
restoring an earlier configuration through an authorised operation, or
suspending affected work".

Not every client has to keep a local copy. Standalone use and the composition
experiment are to show who should carry the two unallocated responsibilities,
and by what means.

Charter's own record, ADR-0033, is worded differently: the local file is "the
source of truth" and the service holds a "written-through copy"
(evidence: Charter ADR-0033 at `acb4b140b`, via the [activation authority records](https://github.com/open-kitty/wayfinder/blob/main/docs/research/activation-authority-records.md)). The
Architect has asked the Charter team to examine that difference and others
like it, to tell genuine contradictions from differences of terminology or
implementation assumption, and to propose explicit supersession where it is
needed ([direction](../../context/architect-direction-2026-12-01-wayfinder-and-charter.md), section 4). Accepted decisions are not silently reinterpreted. The passages are in
[the activation authority records](https://github.com/open-kitty/wayfinder/blob/main/docs/research/activation-authority-records.md).

*Updated 2026-12-08 (Evidence):* Charter's ADR-0084, reported by the transfer archive as accepted
2026-12-05 (not verified in this repository), makes the service-stored activation the authoritative record. Charter's own
glossary entry "Active charter", which still names the local file as source
of truth, and two of its user journeys now contradict ADR-0084 and ADR-0085
(transfer archive, `sources/supporting/operation-first-light-reconnaissance.md` §§ 0 and 5). ADR-0084 itself was not read for this page.

## Live governance and historical provenance

Governance is live: a pack update takes effect at once for every project that
uses the pack, and work in flight sees the change (Direction). Being able to
say what applied to earlier work is a second capability beside it, not an
alternative to it: "Historical reproducibility and live governance are
complementary capabilities, not mutually exclusive alternatives."

```mermaid
flowchart TD
    G["Live governance<br/>Applicable guidance now"]
    D["Decision or action<br/>At a particular moment"]
    E["Work evidence<br/>What happened"]
    P["Governance provenance<br/>What applied then"]

    G --> D
    D --> E
    D --> P

    classDef governance fill:#7953b0,color:#fff,stroke:#9971d0
    classDef work fill:#16877d,color:#fff,stroke:#12665f
    classDef provenance fill:#c18a32,color:#fff,stroke:#986c26

    class G governance
    class D,E work
    class P provenance
```

The Architect's diagram. It shows conceptual information relationships. "It
does not prescribe a persistence model, responsibility allocation, or
execution sequence."

Four things are distinct:

- the governance that applies now;
- the governance that applied when an earlier decision or action occurred;
- the evidence of that decision or action itself;
- the definition of the Mission being undertaken.

"We should be able to reconstruct the relevant governance that applied to
historical work without requiring that governance remain frozen throughout an
undertaking." A fingerprint is not enough for that: it "does not provide
reproducibility unless the referenced information remains retrievable". No
mechanism for reconstruction is chosen.

Open: whether, and under what circumstances, a running Mission's definition
can change. "Changing applicable governance is not necessarily equivalent to
changing the lifecycle of an undertaking already in progress"
([D-07](../../plans/open-decisions.md#recipes-and-binding-governance-in-charter)).

Charter's own records point both ways, as Operation Rosetta read them on
2026-11-30 (Evidence). ADR-0033, decisions 6 (superseded in part) and 7,
decide version pins at project level and upgrades that a project opts into.
ADR-0011 makes service reads live by design. These are among the records the
Charter team has been asked to examine.

*Updated 2026-12-08:* two things qualify "governance is live".

- **Evidence.** Charter's ADR-0085, reported by the transfer archive as accepted
  2026-12-05 (not verified in this repository), makes inheritance
  live unless the active charter pins a version. At release rc.3, pins were
  reported not honoured: "A pinned activation reads new content, and its next
  write silently drops the pin" (transfer archive, `sources/supporting/operation-first-light-reconnaissance.md` § 1).
- **Direction, 2026-12-08.** "Revision selection is a governance concern, not
  merely a version-management operation. Do not assume universal revision
  pinning or universal immediate adoption"
  ([commission](../../context/architect-direction-2026-12-08-charter-cartography.md#6-work-package-d--charter-domain-elaboration),
  section 6).

Whether work in flight sees a change is therefore not settled by the
statement above. The disagreement and a proposed reconciliation are under
[evolution and applicability](../../architecture/domain/charter-domain.md#evolution-and-applicability)
on the Charter domain page, and
[scenario 10](../cartography/charter-scenarios.md#10-a-governance-revision-published-during-an-ongoing-undertaking)
tests it.

## The direction of adaptation

Charter publishes an intended, governed contract, and its consumers adapt to
it by default (Direction; recorded in ADR-0004, accepted 2026-12-01). Adaptation is not blind compliance: a consumer may show that
the contract has a real defect
([ADR-0004](../../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md)).

## What research found

Evidence, not guidance. The first two lines are from
[Operation Rosetta](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-rosetta/00-synthesis.md#1-the-picture-in-one-page)
(2026-11-30), which did not run the service. The last two are from Operation
First Light (2026-12-01), one assessment in one session, as reported in the
[dependencies account](../../plans/charter-integration-dependencies.md#1-a-stable-independently-usable-charter).

- The design documents describe a model, the published contract carries part
  of it, and the running consumer uses almost none of it.
- A Mission type is decided as a state machine and contracted as a linear
  list. Pack level is a closed class of three values, not a model of
  organisations.
- The service builds, starts and serves without the existing implementation.
  Each item of guidance names its pack, level and reason. No read tool exists
  (as of 2026-12-01).
- Current Open Packs content does not load until its directive codes are
  rewritten. Of eleven checks, seven were demonstrated, three met friction
  and one found a gap.

*Updated 2026-12-08 (Evidence):* "No read tool exists" is out of date. By
2026-12-06 a generated client built from source but was not published, and
the REST service was usable directly; four kinds of consumer used it without
Core (transfer archive, `sources/supporting/operation-first-light-reconnaissance.md` §§ 0 and 4). The
[existing Charter correlation](../cartography/capabilities-and-realisations.md#existing-charter-correlation)
sets this and the rest of the 2026-12-06 evidence beside the Charter domain
model.

## What is still open

- **Reproducing past work**: whether a Mission can be tied to the definition
  it used ([D-07](../../plans/open-decisions.md#recipes-and-binding-governance-in-charter)).
- **Where the intended contract is written.** Wayfinder does not hold or
  restate Charter's contract
  ([authority over contracts](../../architecture/logical-architecture.md#authority-over-meanings-and-contracts)),
  and no Wayfinder page links to it yet.
- **What work records cite**, and **which consumer integrates first**
  ([dependencies account](../../plans/charter-integration-dependencies.md#3-what-obstructs-and-what-does-not)).
- **The line to Harness Adaptation**, and the component records on the
  selected governance: both above.
