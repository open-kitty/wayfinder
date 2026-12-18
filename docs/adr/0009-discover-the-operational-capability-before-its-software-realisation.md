---
title: "ADR-0009: Discover the operational capability before its software realisation"
description: "Proposed - Open Kitty recommends realising a capability first with an agent, guidance and existing tools, and deciding any durable or software realisation from that experience."
doc_status: draft
updated: 2026-12-18T00:00:00Z
type: ADR
kind: ADR
tags: [pattern, agentic-learning-scaffold, capabilities, realisation, coordination, evolution, recommended-practice]
related:
  - ref: context/architect-approval-2026-12-18-living-blueprint
    note: The commission of 18 December 2026, relayed, with the principle and the direction; and how its approval is recorded.
  - handbook/discover-before-building
  - handbook/evolutionary-assessment
  - handbook/delegating-to-specialists
  - architecture/domain/capabilities-and-realisations
  - adr/0001-architectural-authority-and-knowledge-lifecycle
  - adr/0008-operational-coordination-decides-transitions-and-events-records-them
---

# ADR-0009: Discover the operational capability before its software realisation

## Status

Proposed.

Drafted on 18 December 2026 by the agent session preparing Operation
Living Blueprint, under the commission recorded on the
[source record](../context/architect-approval-2026-12-18-living-blueprint.md).
The commission records that [the Architect] approves the pattern as
recommended architectural practice. It reached the drafting session by
relay. The approval is therefore not entered here until the Architect
confirms it to this session, as the source record describes. Acceptance
is the Architect's act under
[ADR-0001](./0001-architectural-authority-and-knowledge-lifecycle.md) §2.

Sentences in quotation marks are from the commission. The arrangement,
the consequences, the risks and the alternatives are the drafting
session's.

## Context

The architecture states capabilities and responsibilities, not
components. A capability "may be realised by a human practice, by
configuration, by an existing tool or by software"
([capability view](../architecture/domain/capabilities-and-realisations.md#how-to-read-the-view)).
A required capability does not by itself call for new software
([evolutionary assessment](../handbook/evolutionary-assessment.md#a-capability-need-not-mean-new-software)).
These say *what* may realise a capability. They do not say *when* a
realisation should be committed to.

In Cloud Kitty, a Root Dispatcher session and per-repository Lander
sessions carry out several higher-level coordination responsibilities.
They do so through existing harness tools, guidance and the operator, with
no orchestration service. The commission names those responsibilities:
decomposition and delegation; coordination of concurrent work; progress
monitoring and handover; dependency and sequencing management; requests
for operator decisions; and review, integration and landing coordination.
The arrangement relies on direct communication and operator-mediated
relays. It does not demonstrate event-mediated coordination
([evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-living-blueprint-2026-12/README.md)).

## Decision

1. **The principle.** "Discover the operational capability before
   committing to its software realisation."
2. **Responsibilities need no dedicated component.** "A domain
   responsibility does not intrinsically require a dedicated application,
   service or software component."
3. **Native realisations are accommodated.** "The architecture should
   accommodate these native realisations without presupposing compulsory
   mediation by a dedicated orchestration service."
4. **The pattern is recommended.** Open Kitty recommends the evolutionary
   approach set out on
   [discover the capability before building it](../handbook/discover-before-building.md).
   In outline: identify the capability, provide lightweight guidance,
   exercise it on actual work, capture what was consequential, refine,
   distil, and extract into a durable realisation where justified.
   "Building software is not a mandatory conclusion." The final
   realisation "may remain an authored skill, use a dedicated specialist
   agent, consist of deterministic tools, or combine several independently
   useful capabilities."
5. **Learning means kept knowledge.** It "refers to the accumulation and
   preservation of operational knowledge, not an assumption of persistent
   learning within the model itself."
6. **Recommended, not mandatory.** This decision adds no directive, no
   enforcement mechanism and no mandatory lifecycle phase. It does not
   presume that every operational failure warrants additional guidance.
   It commissions no service and no implementation.

## Consequences

### Positive

- A coordination capability can be in use before its realisation is
  decided. The experience of using it then informs that decision.
- A proposal to build an orchestrator has to say which operations are
  understood and repeatable, and why software preserves their guarantees
  better than what realises them now.
- Operational knowledge is kept in the artefact kinds that already exist,
  not in a new subsystem.

### Negative

- People carry load that software might carry. In Cloud Kitty the
  operator is the single point of relay and consent.
- Conduct varies between agent sessions. Some slips will recur until a
  rule takes them over.

### Risks

- **Improvising past existing instruments.** "Available tools" could be
  read as leave to bypass Missions, Ops or landing guidance. The pattern's
  first step is to recover what exists.
- **Guidance accretion.** Each failure could attract a rule. The decision
  presumes the opposite.
- **Provisional becoming permanent by default.** An operation that needs
  no judgement could stay in agent hands long after a check would serve.
- **Thin evidence.** The arrangement has been observed in one environment
  for about two days.

## Alternatives considered

### Option A: Build an orchestration service for the coordination capabilities

Not chosen. The commission excludes it. The operations are not yet
understood well enough to fix in software. The ecosystem's recent
dispositions warn against new services and machinery whose necessity is
not established
([Event Horizon](../context/architect-disposition-2026-12-17-event-horizon.md),
D-6 and D-7).

### Option B: Make the pattern mandatory governance

Not chosen. The commission excludes directives, enforcement and
mandatory phases. Making the pattern a gate would turn a judgement about
understanding into a proxy.

### Option C: Record nothing, and leave the practice implicit

Not chosen. What is learned would stay in session transcripts, which are
compacted and lost. Contributors proposing software would also have no
shared reference for when to build.

## References

- [Source record: the commission of 18 December 2026](../context/architect-approval-2026-12-18-living-blueprint.md)
- [Discover the capability before building it](../handbook/discover-before-building.md)
- [Operation Living Blueprint](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-living-blueprint-2026-12/README.md) (evidence)
- [Capability view](../architecture/domain/capabilities-and-realisations.md); [evolutionary assessment](../handbook/evolutionary-assessment.md)
- [ADR-0001](./0001-architectural-authority-and-knowledge-lifecycle.md)
