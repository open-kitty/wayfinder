---
okf_version: "0.2"
title: Operation Clear Deck
description: Executive debrief and record of the reconciliation of the Wayfinder reference - what changed and why, what moved where, and what still needs the Architect.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Context
kind: Hub
tags: [research, clear-deck, reconciliation, executive-debrief, historical-record]
related:
  - research
  - context/architect-direction-2026-12-11-clear-deck
  - context/architect-disposition-2026-12-11-hidden-treasure
  - context/architect-answers-2026-12-11-clear-deck
  - adr/0005-problem-space-direction-and-authority-over-meanings
  - plans/open-decisions
---

# Operation Clear Deck

> [!WARNING]
> **An undertaking record. Not an architectural reference, not guidance,
> not a decision.** This page reports what a reconciliation of the Wayfinder
> reference did. The architecture is described on the
> [architecture pages](../../architecture/README.md), decisions are in the
> [decision records](../../adr/README.md), and open matters are on the
> [worklist](../../plans/open-decisions.md). Where this page and those
> differ, those are right. Every page it mentions is a draft, except the
> accepted decision records.

This is the executive debrief (deliverable D of the
[commission](../../context/architect-direction-2026-12-11-clear-deck.md))
and the index of the record. The Architect commissioned the reconciliation
on 11 December 2026, with the
[disposition of Operation Hidden Treasure](../../context/architect-disposition-2026-12-11-hidden-treasure.md).
It worked from Wayfinder `main` at revision `173498b`. The commission asked
for a better reference, not a larger one.

## The resulting direction

The reference now describes one direction, the one the disposition
approves and
[ADR-0005](../../adr/0005-problem-space-direction-and-authority-over-meanings.md)
records.

- Work is pursued as an **Undertaking**, independent of how it is
  coordinated. A Mission and a Governed Operation are two arrangements
  among others; a Mission Type is a recipe, never a prerequisite.
- Under every arrangement the **Work Package**, the **Execution attempt**
  and the **Contribution with its disposition** are kept apart.
- Destinations are logical roles. Custody, retirement and recovery have a
  stated place. Authority over a meaning follows domain responsibility.
- State machines, event mediation, version control and particular storage
  are candidate mechanisms.

The [domain hub](../../architecture/domain/README.md#the-architecture-in-one-screen)
states this in one screen, each line with its one home.

## Material changes and why

| Change | Why |
|---|---|
| ADR-0005 is recorded as accepted; ADR-0002, never accepted, is withdrawn; ADR-0004 carries a dated pointer and is otherwise unchanged. | The disposition approves four decisions; the Architect [instructed](../../context/architect-answers-2026-12-11-clear-deck.md) how to record them. |
| The domain pages were rewritten to describe the architecture and no longer narrate how it was reached. | Commission, section 8. Provenance is a short Sources section at the foot of each page. |
| Three standing marks replace the earlier tags: Decided, Candidate, and open matters linked to the worklist. | One way to tell current direction from proposal, used sparingly. |
| A page on [qualities, invariants and guarantees](../../architecture/domain/guarantees.md) is the one home of D-01 to D-27, I-01 to I-08 and the four guarantees. | They were stated in several places with different wording. |
| The lifecycle interpreter, event-mediated execution and event-derived progression moved to one page as a [candidate realisation](../../architecture/candidate-realisations.md). | Decision 1: candidate mechanisms, not foundations. |
| The logical architecture names ten responsibilities derived from the capability view, with custody and "who may decide" among them. | Disposition 3.1 and 3.3: these had no place. |
| The capability view gained rows for custody, retirement, recovery and assurance claims (to UCap-27); the collaboration catalogue gained two interactions, making ten. | Same. |
| One worklist replaces the UK, DA and D registers. | Commission, section 10. |

## Contradictions resolved

- **Two layers judging the same features.** The pages of 29 November to
  1 December made an engine, events and event-derived state the foundation
  of all work; the pages of 7 to 11 December made them possible
  mechanisms. Decision 1 and ADR-0005 give the problem-space direction
  precedence. The earlier design is kept as a candidate.
- **INV-03.** "Progression is authoritative in the event model" becomes
  "derived representations do not compete with authoritative information".
  INV-01, INV-02, INV-08 and INV-11 are restated likewise, and each says
  which wording it replaces.
- **ADR-0004 and an undescribed contract.** Core need not conform to an
  Events contract that is not sufficiently described. The Architect
  answered "Events only": the Charter obligation stands as written.
- **Guarantees that implied knowledge no mechanism has.** The four are
  stated once, with enabling conditions, who is responsible and limits. A
  history is not said to detect its own truncation; only *established*
  dependencies are preserved.
- **Three registers.** 133 entries were triaged. The 14 found
  consequential and unresolved consolidate into eleven open decisions; a
  twelfth holds what ADR-0005 leaves open
  ([question triage](./question-triage.md)).
- **The combined reconciliation page** is retired as a current reference.
  Its current content is on the domain pages, its open decisions are on
  the worklist, and the page is kept as written.

## What was consolidated, moved or retired

The architecture section went from 44 pages and about 20,000 lines to 25
pages and about 7,200. Nothing was deleted from the repository's history,
and every retired page is kept as written.

| What | Where it is now |
|---|---|
| Untangled Kitty reconciliation, critical review, capability and collaboration views, coordination scenarios | [`research/untangled-kitty`](../untangled-kitty/untangled-kitty-reconciliation.md). Current content: the domain pages, the [capability view](../../architecture/domain/capabilities-and-realisations.md), the [catalogue](../../architecture/domain/collaboration-catalogue.md) and the [scenarios](../../architecture/domain/scenarios.md). |
| Domain pages of 7 to 9 December: interaction semantics, Charter collaboration, Charter scenarios, behavioural influence, Chain of Accountability, perspectives, the earlier reconciliation, generic capabilities | [`research/cartography`](../cartography/questions.md). Current content merged into the catalogue, [contextual governance](../../architecture/domain/contextual-governance.md), the [organisational domain](../../architecture/domain/organisational-domain.md), the [Charter domain](../../architecture/domain/charter-domain.md) and the domain hub. |
| Domain questions DA-01 to DA-33 | [`research/cartography/questions.md`](../cartography/questions.md); open ones on the worklist. |
| Coordination semantics, the Mission Coordination canvas, domain decomposition, domain language, domain-to-responsibility mapping, the Charter overview | [`research/founding-solution-architecture`](../founding-solution-architecture/coordination-semantics.md). What still holds is on the candidate realisation page and the domain pages. |
| Logical architecture, invariants, assurance and the capability page as at `173498b` | Copies in the same research folders, beside the rewritten current pages. |
| Glossary as at `173498b` | [Kept here](./glossary-as-at-173498b.md), for its examples and earlier wordings. The [glossary](../../context/glossary.md) was rewritten. |
| Bounded context canvas template | [Handbook](../../handbook/bounded-context-canvas-template.md). No bounded context is established. |
| Guardrail ideas and the named erosion patterns from the assurance page | [Handbook, failure patterns](../../handbook/failure-patterns.md#erosion-while-structure-changes). |
| Operator's answers Q-01 to Q-14; the triage of every register entry; old-anchor maps | [Question triage](./question-triage.md). |

## Decisions still requiring the Architect

The Architect ruled on what this section first listed in the
[disposition of Operation Clear Deck](../../context/architect-disposition-2026-12-11-clear-deck.md); the
[Disposition](#disposition) section below gives each ruling in a line.
What remains:

- **Review of ADR-0006's text.**
  [ADR-0006](../../adr/0006-component-contracts-and-semantic-authority.md)
  records the disposition's section 3 and reconciles ADR-0001, ADR-0004
  and ADR-0005 with it. It is recorded as accepted on the Architect's
  instruction, given before the Architect had read its text.
- **The residue of each ruling.** Each decided matter leaves a narrower
  question for solution design, carried on the
  [worklist](../../plans/open-decisions.md) with the eight that
  [can wait for the design they belong to](../../plans/open-decisions.md#can-wait-for-solution-design).

No further supersession is proposed. ADR-0001, ADR-0003 and ADR-0004 are
unchanged apart from link repair and pointer notes. None of the
rewritten pages is approved by this work.

## Limitations and uncertainties

- **How it was written.** Parallel agent writers rewrote the pages from
  plans, briefed by one coordinating session. They share a model, the
  plans and that session's reading of the sources. Agreement between pages
  is not independent corroboration.
- **The standing marks rest on the writers' reading** of the source
  records. A later check found both of the hub's Decided marks from
  7 December in the commission of that day (strategic coordination is
  distinct from operational coordination; the organisational domain is
  orthogonal to Charter and coordination), and found quotations and marks
  on the Charter domain, assurance, invariants and quality-attribute pages
  that the records do not carry; those were corrected. Some confirmations
  of 29 November exist in no committed source record and are carried only
  by the founding solution pages. Two sentences have no source: on
  contextual governance, reconciling "a rule nothing enforces is a guide"
  with "a bypassed mechanism leaves the obligation standing"; and on
  placement, that Undertakings sharing a coordination destination can tell
  whose records are whose.
- **Size.** Most pages exceed the size their plan aimed for; the Charter
  domain, scenarios, the catalogue and Work Packages are each over 450
  lines. The worklist grew from 308 to about 560 lines because it now
  carries decision support.
- **Coverage.** UJ-05, UJ-06 and UJ-16 are told by no scenario. Hidden
  Treasure assessed UCap-01 to UCap-19; the readings for the new rows
  UCap-20 to UCap-27 are inferred and weaker.
- **Not placed in the current reference.** These are kept only in the
  historical record:

  | Item | Kept in |
  |---|---|
  | Per-entry reasoning for UK-01 to UK-70; the first-pass discrepancy register; "what the acceptance material adds"; the marks legend | [Reconciliation record](../untangled-kitty/untangled-kitty-reconciliation.md) |
  | Scenarios N2, N3, N4 and N9 | [Coordination scenarios](../untangled-kitty/coordination-scenarios.md) |
  | Per-criterion readings of UJ-10 | [Decisions and operational history at `173498b`](https://github.com/open-kitty/wayfinder/blob/173498b/docs/architecture/domain/decisions-and-operational-history.md) |
  | Charter scenarios 1 to 4, 6 to 9, 11 and 12; strictness counterexamples | [Charter scenarios](../cartography/charter-scenarios.md) |
  | The Charter and Harness adaptation boundary | [Charter overview](../founding-solution-architecture/charter.md) |
  | Chain of Accountability's seven components and vocabulary table | [Chain of Accountability](../cartography/chain-of-accountability.md) |
  | Guard compared with the earlier glossary | [Behavioural influence](../cartography/behavioural-influence.md) |
  | The four participation dimensions of 5 December | [Participation and authority](../../plans/charter-composition/participation-and-authority.md) |
  | The Mission-worded recursion diagram | [Coordination semantics](../founding-solution-architecture/coordination-semantics.md) |
  | Witness-account examples, the unsigned-commits case, the recorded position of 8 December on continuity of authorisation | [Glossary as at `173498b`](./glossary-as-at-173498b.md) |
  | Methodology questions UK-40 to UK-51 | [Question triage](./question-triage.md#the-methodology-questions-uk-40-to-uk-51) |

- **Not done here.** No implementation, remediation or release change.
- **Referral of the operational integrity findings** (disposition,
  section 4; commission, section 15). Made on 11 December 2026, through
  the dispatcher, to the existing triage channel for Core, with
  reproduction detail or evidence references: undetected shortening of
  status history; recovery that needs an internal lock removed by hand;
  the F7 overwrite and what the retained completion state means; weaker
  rollback through the automation interface; and the outstanding
  destructive-operation protection. The first three were executed
  probes; the last two were read from code and decision records and not
  executed. Their classification is the triage channel's.

### Review

Two reviewer agents read the rewritten reference before the pull request.
The coordinating session started both, each with a fresh brief and one
lens. They share a model and a commissioning context with the writers and
are not independent of them or of each other.

- **Fidelity to approved direction and the standing of statements.** It
  found overstatements: the qualification of ADR-0004 worded so that it
  reached beyond the Events contract; statements marked Decided that no
  source record decides, among them restated invariants and "the record
  prevails"; decision text abridged in ADR-0005; and ten contradictions
  between pages. It found no change to the decision text of an accepted
  record.
- **Coherence, usefulness and lost knowledge**, read as a newcomer
  engineer, a coordinator of non-software work and an archivist. It found
  entry pages still stating the earlier architecture, mismatches between
  the capability, logical and collaboration views, statements repeated in
  several places, two pieces of knowledge left in no current page, and
  pages still too long for what they say.

The findings were applied before the pull request was opened. A further
check compared the Decided marks that cite the source records of
29 November to 9 December with those records, read at the passages cited
and not cover to cover. It found twelve marks or quotations that the cited
record does not support. All twelve are corrected: three had already been
corrected when the findings above were applied, and nine were corrected
afterwards, by marking the statement Candidate or wording it as the record
does. Decided marks that cite only the records of 11 December were not
part of this check.

Neither reviewer looked at rendered pages, and neither read most of the
research or handbook pages. The repository's own validator could not be
installed locally, so links and frontmatter were checked with a
stand-in script until the pull request's checks ran.

## Readiness for solution design

The reference is fit to start from. A designer can read the direction in
one screen, find each responsibility with what it does not own, and see
which statements are decided. The
[capability view](../../architecture/domain/capabilities-and-realisations.md#relation-to-existing-realisations)
sorts Hidden Treasure's
[capability assessment](../hidden-treasure/capability-assessment.md) into
five readings; the alternatives remain retain, adapt, compose, extract,
replace, introduce or retire.

A design should not assume three things: an answer to the residue each
ruling leaves on the worklist; a written semantic collaboration contract, the Events contract
among them; or a drawn bounded context. None exists yet.

## Disposition

The Architect's [disposition](../../context/architect-disposition-2026-12-11-clear-deck.md) of 11 December 2026 finds that Clear
Deck fulfilled its objective, and accepts the distinction that the
reference is a compass for direction and not yet a guide to a solution.
Each ruling is marked **Decided** where the reference states it.

- **2.1** ADR-0005 is confirmed.
- **2.2** Who answers for an Undertaking and who accepts its result are
  decided in direction
  ([organisational domain](../../architecture/domain/organisational-domain.md#decision-authority)).
- **2.3** Custody of results stays seated in work context, distinct from
  recording and preserving operational facts.
- **2.4** An established dependency carries four attributes; no universal
  registry, ceremony or indefinite retention follows.
- **2.5** Combining contextual expectations belongs within the Charter
  problem space; neither "most restrictive wins" nor "most specific wins"
  holds universally.
- **2.6** The ten logical responsibilities are retained as candidates;
  neither seven nor ten is required.
- **Section 3** A component owns its technical contract; a domain
  responsibility owns the semantic meaning the contract expresses. Event
  mediation stays a candidate. Intended architectural authority is
  distinguished from current operational authority.
  [ADR-0006](../../adr/0006-component-contracts-and-semantic-authority.md)
  reconciles the accepted records.
- **Section 4** Existing guarantees are not ratified wholesale; the four
  guarantees are to be specified for representative arrangements, with
  partial success discoverable without the performing actor.

After the pull request opened, eight review lenses read the reference:
seven found it a guide with named gaps, one found it not yet a guide.
The Architect accepts those findings as input, not as ratified
conclusions. The reviewers were agents of one session, not independent
readers.

The constructive solution architecture is the next undertaking,
Operation First Assembly, and is outside this pull request.

## The record

[Question triage](./question-triage.md) holds every UK, DA, D and Q entry
with its disposition, the operator's answers of 29 November 2026 verbatim,
and the old anchors with their new targets. The
[changelog entry](../../changelog/2026-12-11-operation-clear-deck.md) lists
what changed.

Revision used: Wayfinder `main` at `173498b`, after pull request #27. Any
page as it stood is at
`https://github.com/open-kitty/wayfinder/blob/173498b/<path>`.
