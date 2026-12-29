---
title: Historical implementation evidence
description: Pointers to evidence about existing implementations, kept for provenance and rationale. Wayfinder does not describe the existing implementation.
doc_status: draft
updated: 2026-12-29T00:00:00Z
type: Architecture
kind: Reference
tags: [evidence, provenance, observed-implementation]
related:
  - architecture/acceptance-scenarios
  - architecture/invariants
  - architecture/domain/capabilities-and-realisations
  - plans/open-decisions
  - ref: context/architect-response-2026-11-29-strategic-design
    note: Section 4 rules that implementation descriptions belong outside Wayfinder.
  - adr/0003-wayfinder-scope-authority-and-views
  - context/architect-direction-2026-12-18-event-horizon-reconciliation
  - context/architect-handover-2026-12-21-keystone-consolidated
  - context/architect-disposition-2026-12-22-crossroads
sources:
  - resource: https://github.com/open-kitty/spec-kitty/blob/b77416b899be7699080ea99ea8eb425dc3bd036d/docs/reports/architecture-recovery-assessment/2026-11-28/21-consolidated-writeup.md
    title: Consolidated writeup of the architecture recovery investigation
  - resource: https://github.com/open-kitty/spec-kitty/blob/b77416b899be7699080ea99ea8eb425dc3bd036d/docs/reports/architecture-recovery-assessment/2026-11-28/11-test-suite-recovery-strategy.md
    title: Test suite recovery strategy (the 41 inferred guarantees)
  - resource: https://github.com/open-kitty/wayfinder/blob/main/docs/research/hidden-treasure/capability-assessment.md
    title: Hidden Treasure capability assessment
sidebar:
  order: 9
---

# Historical implementation evidence

*Evidence pointers, not a view of the intended architecture.*

This page points to evidence about existing implementations. It is a
reference page with links only: Wayfinder does not describe existing
implementations, and nothing referenced here is intended architecture
([ADR-0003](../adr/0003-wayfinder-scope-authority-and-views.md), decision 2).
Other research evidence is kept under
[research](https://github.com/open-kitty/wayfinder/blob/main/docs/research/README.md).

## Where the evidence lives

The architecture-recovery investigation is in `open-kitty/spec-kitty` at commit
[`b77416b`](https://github.com/open-kitty/spec-kitty/tree/b77416b899be7699080ea99ea8eb425dc3bd036d/docs/reports/architecture-recovery-assessment/2026-11-28),
under `docs/reports/architecture-recovery-assessment/2026-11-28/`. Its
consolidated writeup is `21-consolidated-writeup.md`; the release naming rulings
it refers to are in its `direction/` folder. Cite a finding there by file and
section, for example `21 §2.6`. Nothing is moved into this repository.

## Existing capabilities against the intended ones

Operation Hidden Treasure set the capabilities this architecture asks for
against what the existing ecosystem does at pinned revisions. Its synthesis
is the
[capability assessment](https://github.com/open-kitty/wayfinder/blob/main/docs/research/hidden-treasure/capability-assessment.md);
the pins, the method and the limits are in its
[debrief](https://github.com/open-kitty/wayfinder/blob/main/docs/research/hidden-treasure/README.md).
A classification there is a finding to weigh. It is not a defect list or a
ratified position. The
[capability view](./domain/capabilities-and-realisations.md#relation-to-existing-realisations)
says how the intended capabilities relate to it. The assessment is also
where existing supported guarantees were inventoried; which of them are
supported is on the
[worklist](../plans/open-decisions.md#which-existing-guarantees-are-supported).

## Transition authority: incumbent and interim

*Observation and a temporary arrangement. Neither is the intended
architecture, which is on
[operational coordination](./domain/operational-coordination.md#transition-authority).*

*Since 26 December 2026:* the Architect ruled that Events 13.0.0 is a full
architectural cut: Java services become the sole Events implementation, and
the Python package is retired
([ruling](../context/architect-ruling-2026-12-26-events-full-cut.md)). The
rows and evidence below describe the arrangement before that ruling.

| | What it is | Standing |
|---|---|---|
| **Intended** | Operational coordination interprets the definition and decides legitimacy; the record's keeper records | **Decided**, 17 December 2026 |
| **Incumbent** | One software-development Work Package lifecycle, written down six times across four repositories and kept agreed by a pinned revision, a parity corpus and a test. The coordinating software decides from a hard-coded machine that takes no Mission Type, and takes its state vocabulary from the event package; the event package and its two services each hold a copy of the machine. A custom state name is refused by the coordinating software first, and one such row in a status log makes the Mission unreadable | *Observed* by [Operation Event Horizon](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-event-horizon/findings.md) at its pinned revisions and with its limits: Charter and Java were not executed. "Its current implementation of transition legality is a remnant of the former SaaS architecture and is intended for retirement" ([cover note](../context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md#1-cover-note)) |
| **Interim** | The bounded correction of the incumbent transition machinery in the Events repository (its pull request 331) proceeds. "The interim Events transition corrections are not evidence that Events owns transition legality in the intended architecture." "Do not extend its duplicated semantics into Java." Its duplication "ends when the operational responsibility is correctly realised" | **Decided** as an interim arrangement by the same record. The correction itself was not assessed by the research |
| **Interim, reshaped on 18 December 2026** | The correction, [pull request 331](https://github.com/open-kitty/spec-kitty-events/pull/331) of the Events repository, is reshaped "around the removal of the rollback exemption rather than introducing additional lifecycle-specific rules". Its D3 (the fold adjudicates terminal-lane admissibility) and D4 (the fold's rollback predicate reads `force` for `for_review → planned`), *as the recording session identified them from the pull request's description*, "are withdrawn"; "Option A remains an interim reduction of legality checking"; "both Java folds are to receive the equivalent removal". "Historical forced repairs and migration seeds remain provisionally supported. The affected replay case requires investigation of its intended guarantee" | **Decided** as the interim implementation direction ([direction of 18 December 2026](../context/architect-direction-2026-12-18-event-horizon-reconciliation.md), part 3, as relayed and confirmed), "not as the completed realisation of Event Horizon" |

A *fold* is the code that reduces a status history to a current state;
the *rollback exemption* is the exemption of review rollbacks from the
check that a move continues the state the history last established.
*This page's reading, not a decision:* removing the exemption subjects
rollbacks to the record's consistency check like any other move, with
forced repairs and migration seeds still excepted for now; that check
is the record's own concern
([legality and the consistency of the record](./domain/decisions-and-operational-history.md#legality-and-the-consistency-of-the-record));
D3 and D4 were rules about what states mean. Giving the Java folds the
same removal takes duplicated semantics out of Java rather than
extending them into it, and is read as consistent with "Do not extend
its duplicated semantics into Java".

*Reported evidence, not verified here.* The latest findings of the lab
of [the Architect's delegate], as the direction of 18 December 2026
relays them: "Both Java folds and the Python implementation contain
overlapping transition semantics." "Removing the rollback exemption,
while retaining forced-repair and migration-seed handling, changed none
of 4,268 work packages across 874 Core logs." "One of eleven package
replay tests changed, involving three work packages in a migration-seed
authority case." "Fully strict continuity changed 50 work packages and
requires additional design decisions." The pull request, read on 18
December 2026 at head `603bc08f`, reports a replay of the same 874 logs
and 4,268 Work Packages for its earlier fold, and says that "Up to
12.0.0, rollbacks were exempt from continuity whatever their `force`";
the four findings above are not in it as read. Their method and pins are
the lab's.

*Since merged; checked at source on 19 December 2026.* Pull request 331
was merged on 18 December 2026, as `298158e4` on the Events `main`. The
Events compatibility notes on `main`, read at `aa456cae`, now record:
that Core keeps forcing rejections for now, as an interim arrangement
([line 146](https://github.com/open-kitty/spec-kitty-events/blob/aa456cae875405855e3443edafc97f8f4d172d99/COMPATIBILITY.md#L146)); that recovery needs no `force`
([line 94](https://github.com/open-kitty/spec-kitty-events/blob/aa456cae875405855e3443edafc97f8f4d172d99/COMPATIBILITY.md#L94)); that only Core's merge-driver path checks for
forks, while the stale-lane auto-rebase (`lanes/auto_rebase.py:386`) and
the bookkeeping projection (`consolidation/bookkeeping_projection.py`)
merge logs without that check ([lines 103-107](https://github.com/open-kitty/spec-kitty-events/blob/aa456cae875405855e3443edafc97f8f4d172d99/COMPATIBILITY.md#L103-L107)); and that
both Java folds drop a row that does not continue the lane with no log
([lines 218-219](https://github.com/open-kitty/spec-kitty-events/blob/aa456cae875405855e3443edafc97f8f4d172d99/COMPATIBILITY.md#L218-L219)). A replay against Core `09c76ee6` with
none of 4,268 Work Packages differing is *reported* in the pull request's
[review 6406797738](https://github.com/open-kitty/spec-kitty-events/pull/331#pullrequestreview-6406797738);
the landing session did not read that review verbatim. The four findings
quoted above remain as relayed.

*Divergence, as the pull request reports it (read at head `603bc08f`,
not verified); not legitimised.* The same pull request describes three
folds of one status history: the Python package's, the Events read
service's and the Events write service's, the last two in Java. On some
logs they reduce one Work Package to different states, and "Nothing in
CI flags the divergence". The read service is the one "whose intended
consumers are user- and community-built UIs". That several readers each
carry transition rules, and disagree, is the duplication the intended
architecture retires; it is not a model for an interface that reads the
record
([an interface built on the record and Charter](./logical-architecture.md#an-interface-built-on-the-record-and-charter)).

*Note, 27 December 2026.* The three folds described above are gone in Events
13.0.0. One fold in `service/domain-model` serves both services, and the
Python package is retired
(`open-kitty/spec-kitty-events` [`COMPATIBILITY.md`](https://github.com/open-kitty/spec-kitty-events/blob/f141778e/COMPATIBILITY.md)
at `f141778e`, section `13.0.0`; evidence). The paragraph above is kept as the
record of the divergence.

*Evidence, 27 December 2026: CloudEvents as a convention of the contract*
(`open-kitty/spec-kitty-events` at `f141778e`:
[`docs/adr/0001-cloudevents-envelope.md`](https://github.com/open-kitty/spec-kitty-events/blob/f141778e/docs/adr/0001-cloudevents-envelope.md),
amended 2026-12-27, and `contracts/cloudevents/`, read first-hand; evidence,
not intent).
- **The convention stays, its machinery goes.** Events keeps CloudEvents 1.0
  as a convention of its contract. No route of the services speaks
  CloudEvents. The Python and Java upcasters, the Java binding and the
  upcast corpus are deleted.
- **One definition per row.** The envelope schema and a hand-written
  registry, one entry per stored row form, live in `contracts/cloudevents/`.
  Each entry refers to the OpenAPI stored-row schema, so a row has one
  definition.
- **Ordering attributes dropped.** `lamportclock` and `nodeid` go with the
  total order they served. Record order is the minted `event_id` ("Drop
  them", the Operator's ruling Q-17 of 27 December 2026, relayed).
- **No known consumer.** Core emits no CloudEvents, and no consumer of the
  convention is known.

[ADR-0006](../adr/0006-component-contracts-and-semantic-authority.md) is not
edited.

Worth keeping from the incumbent, by the
[research disposition](../context/architect-disposition-2026-12-17-event-horizon.md):
"configurable Mission step sequences, definition freezing and hashing,
and generic event integrity capabilities". *Since 21 December 2026* this
is read as guarantees to assess, not mechanisms to keep: "Do not presume
restoration of RC9's partial definition-driven layers or preservation of
current Core" (Keystone D8,
[consolidated handover](../context/architect-handover-2026-12-21-keystone-consolidated.md);
[definition-driven execution](./domain/operational-coordination.md#definition-driven-execution)).

[ADR-0008](../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md)
(proposed, not accepted) gathers the intended direction into one decision
record.

## Definition-driven execution: incumbent

*Evidence, not direction. The intended architecture is on
[definition-driven execution](./domain/operational-coordination.md#definition-driven-execution).*

[Operation Clockwork](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-clockwork-2026-12/implementation-archaeology.md)
read these revisions, as the consolidated handover of 21 December 2026
also reports them:

| What | Revision |
|---|---|
| Core, released RC9 (tag `v4.0.0rc9`) | `5876f31f` |
| Core, `main` | `0a610f50` |
| Core, the Saving Grace lane at the time of reading | `059b20c3` |
| The Orchestrator, 0.1.3 | `55df93b1` |

What it reports, each an observation at those revisions:

- The Work Package lifecycle is fixed in code, identical at the three
  Core revisions; no supplied definition decides its moves or guards,
  and the Events package holds a second copy of its edge table.
- RC9 had partial definition-driven layers: an authored step graph with
  dependencies, step contracts, a selectable and overridable workflow, a
  gate bound by pack data, and a frozen run template.
- The sampled Saving Grace lane removes most of those layers with the
  governance package. It keeps a strict step sequence and a gate
  constant as interim choices, and makes the definition recorded in the
  Mission its only source. A lane in flight is not characterised by one
  pin.
- Core orders and prompts unfamiliar steps, but obtains work packages,
  worktrees and gates by a step being named `implement`. This is not a
  general claim of behavioural configurability.
- The Orchestrator drives the work-package loop of one
  software-development Mission. Absence of a dedicated software
  foundation for higher-level coordination is not absence of capability.
  *Note, 25 December 2026:* the Operator has decided that the Orchestrator
  is archived and that Core withdraws the machine interface it drives
  ([source record](../context/operator-decisions-2026-12-25-orchestrator-api-withdrawal.md), approved by the Architect on 26 December 2026).
  The observation above stands as made at its revision.
- Two one-off reproductions on RC9: a dependency refusal bypassed by
  moving through `blocked` to `in_progress` (a later review refusal
  still held; reported filed as Core issue 8382), and stale-claim advice
  from `doctor` that conflicts with the state machine.

**Limits**, as the handover states them: mainly source reading, two
one-off RC9 observations, no full suite and no Orchestrator run. The
opposed reviewer challenged the yardsticks and untested reuse. The
findings are not evidence of a current defect without checking current
code.

## Definition supply and consumption after Saving Grace

*Evidence, not direction. The intended chain is on
[supply, consumption and recording](./domain/operational-coordination.md#supply-consumption-and-recording).*

[Operation Crossroads](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-crossroads-2026-12/README.md)
read and ran Core at `e7ad884e`, the merge of Saving Grace, and Charter's
contract at `e36af03`. Its record came in with
[pull request 136](https://github.com/open-kitty/wayfinder/pull/136),
merged on 22 December 2026. A
curated reading is the
[synthesis for implementors](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crossroads-synthesis-2026-12.md).
The rows marked *rechecked* were read again on 22 December at Core
`9d9cb7f1` and Charter `203b78a`. The behaviour had not changed; Core's
definition reader has since gained the `requirement_kinds` field.

| Observation | Evidence |
|---|---|
| A lifecycle and its guards are validated by Charter and consumed by nothing: a Mission Type cannot reference one, and no Charter read serves either. Charter's ADR-0089 records the same gap as its L-1 and L-6. *Rechecked* | [Supplying side](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-crossroads-2026-12/supplying-side.md#where-a-lifecycle-definition-stops-today) [Run, Read] |
| Core executes the supplied step list, prompts and file checks. It executes no supplied lifecycle, guard or completion condition, and refuses a definition that names a lifecycle. *Rechecked* | [Surviving implementation](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-crossroads-2026-12/surviving-implementation.md) [Run] |
| Behaviour is selected by step name: 19 names carry built-in checks, `implement` turns on the work-package mode, and acceptance without work packages needs a step named `review` as well as a declared blocking output and every step complete; no such Mission has been shown accepted. Some checks cannot be met by a legitimate definition. *Rechecked* | [The loop](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-crossroads-2026-12/surviving-implementation.md#the-loop) [Run, Read] |
| The recorded definition's digest is written and never compared, so an edit to the recorded copy takes effect silently. *Rechecked* | [Two guarantees](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-crossroads-2026-12/surviving-implementation.md#two-guarantees-behind-these-observations) [Run, Read] |
| Step position without work packages lives in one clone and returns to the first step on a fresh clone; no committed work was lost in the run | The same [Run] |
| Events' published transition contract would not accept 7,458 of 32,107 moves in Core's own 863 logs, mostly for one missing key; all 863 fold. Core uses Events' legality answer only to mark a move `force`, and never refuses on it | [Experiments, X-C](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-crossroads-2026-12/experiments.md#x-c-the-core-side) [Run, Read] |
| Of 90 sampled tests, one reader classified 11 as transferable with fixture changes, 37 as worth rewriting and 42 as not transferable; indicative, and inconclusive by its own criterion | [X-D](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-crossroads-2026-12/experiments.md#x-d-verification-assets) [Read] |

*Since 25 December 2026* the first four rows are wholly or partly history. Charter serves a
Mission Type's lifecycle and guards, and Core's `main` records a supplied
work-package lifecycle and decides moves, guards and step completion from
that copy (evidence: Core pull requests
[8565](https://github.com/open-kitty/spec-kitty/pull/8565) and
[8626](https://github.com/open-kitty/spec-kitty/pull/8626), merged on 25 and
28 December; `docs/architecture/definition-driven-execution.md` at `2afc26e3`,
read on 29 December, not run). A Mission recorded without a lifecycle keeps
the built-in one, and that page still names lifecycles it refuses and lists
transition actions as still to come. Where a lifecycle is recorded,
no step name selects work-package behaviour; the planning steps `analyze`,
`tasks` and `accept` are still keyed by name. Every work-package move refuses
a recorded definition that no longer matches its digest, though some readers
still fall back. The other rows were not rechecked.

The observations in the table correct one earlier finding. Operation Clockwork's "a lifecycle
file that nothing reads" (above) stands in substance and is better worded
*validated by Charter, consumed by nothing*.

**Limits.** One undertaking, one day, agents of one harness, single runs,
editable builds and no Charter service. The experiments were scratch
spikes and do not show production suitability or comparative effort. The
findings describe the incumbent, not what is to be built.

## Obstacles by scenario

The investigation's observations of obstacles to the behaviours the candidate
[acceptance scenarios](./acceptance-scenarios.md) describe are in
[`21-consolidated-writeup.md`](https://github.com/open-kitty/spec-kitty/blob/b77416b899be7699080ea99ea8eb425dc3bd036d/docs/reports/architecture-recovery-assessment/2026-11-28/21-consolidated-writeup.md)
§2.3 to §2.9. They were recorded against the scenarios as first worded.

## The 41 inferred guarantees

The 41 guarantees GP-01 to GP-41, inferred from existing tests in that repository, are
listed in
[`11-test-suite-recovery-strategy.md`](https://github.com/open-kitty/spec-kitty/blob/b77416b899be7699080ea99ea8eb425dc3bd036d/docs/reports/architecture-recovery-assessment/2026-11-28/11-test-suite-recovery-strategy.md)
§2. None is imported into the [invariants](./invariants.md);
what becomes of them is on the
[worklist](../plans/open-decisions.md#which-existing-guarantees-are-supported).

## Sources

- [ADR-0003](../adr/0003-wayfinder-scope-authority-and-views.md), decision 2:
  implementation descriptions are kept outside the intended architecture.
- The architecture-recovery investigation, `open-kitty/spec-kitty` at
  `b77416b`, cited above as evidence.
- [Operation Hidden Treasure](https://github.com/open-kitty/wayfinder/blob/main/docs/research/hidden-treasure/README.md),
  research evidence.
- [Operation Crossroads](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-crossroads-2026-12/README.md),
  research evidence, cited at the head of Wayfinder pull request 136.
