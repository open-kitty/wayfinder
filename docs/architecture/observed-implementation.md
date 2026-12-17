---
title: Historical implementation evidence
description: Pointers to evidence about existing implementations, kept for provenance and rationale. Wayfinder does not describe the existing implementation.
doc_status: draft
updated: 2026-12-17T00:00:00Z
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

| | What it is | Standing |
|---|---|---|
| **Intended** | Operational coordination interprets the definition and decides legitimacy; the record's keeper records | **Decided**, 17 December 2026 |
| **Incumbent** | One software-development Work Package lifecycle, written down six times across four repositories and kept agreed by a pinned revision, a parity corpus and a test. The coordinating software decides from a hard-coded machine that takes no Mission Type, and takes its state vocabulary from the event package; the event package and its two services each hold a copy of the machine. A custom state name is refused by the coordinating software first, and one such row in a status log makes the Mission unreadable | *Observed* by [Operation Event Horizon](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-event-horizon/findings.md) at its pinned revisions and with its limits: Charter and Java were not executed. "Its current implementation of transition legality is a remnant of the former SaaS architecture and is intended for retirement" ([cover note](../context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md#1-cover-note)) |
| **Interim** | The bounded correction of the incumbent transition machinery in the Events repository (its issue 331) proceeds. "The interim Events transition corrections are not evidence that Events owns transition legality in the intended architecture." "Do not extend its duplicated semantics into Java." Its duplication "ends when the operational responsibility is correctly realised" | **Decided** as an interim arrangement by the same record. The correction itself was not assessed by the research |

Worth keeping from the incumbent, by the
[research disposition](../context/architect-disposition-2026-12-17-event-horizon.md):
"configurable Mission step sequences, definition freezing and hashing,
and generic event integrity capabilities".

[ADR-0008](../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md)
(proposed, not accepted) gathers the intended direction into one decision
record.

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
