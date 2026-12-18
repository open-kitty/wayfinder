---
title: "ADR-0009: Discover the operational capability before its software realisation"
description: "Accepted - Open Kitty recommends realising a capability first with an agent, guidance and existing tools, and deciding any durable or software realisation from that experience."
doc_status: active
updated: 2026-12-18T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-18T06:14:00Z
type: ADR
kind: ADR
tags: [pattern, agentic-learning-scaffold, agentic-reasoning-scaffold, capabilities, realisation, coordination, evolution, recommended-practice]
related:
  - ref: context/architect-commission-2026-12-18-living-blueprint
    note: The commission of 18 December 2026, relayed, with the principle, the direction and the seven steps; and how its approval would be recorded.
  - adr/0005-problem-space-direction-and-authority-over-meanings
  - handbook/discover-before-building
  - handbook/evolutionary-assessment
  - architecture/domain/capabilities-and-realisations
  - architecture/domain/undertakings-and-coordination
  - adr/0001-architectural-authority-and-knowledge-lifecycle
---

# ADR-0009: Discover the operational capability before its software realisation

## Status

Accepted on 2026-12-18 by the Architect, `@stijn-dejongh`
(`human:stijn-dejongh`), holder of the role per
[`.github/CODEOWNERS`](https://github.com/open-kitty/wayfinder/blob/main/.github/CODEOWNERS).

Drafted on 18 December 2026 by the agent session preparing Operation
Living Blueprint, under the commission on the
[source record](../context/architect-commission-2026-12-18-living-blueprint.md).
The commission reached that session by relay, so the session did not act
on it as approval. The Architect then answered in that session, in two
steps. First: "yes, architectural approval of using the pattern". With
that answer came direction from [the Architect's delegate] to reconcile
the lineage and the criteria for a durable realisation, "then return
ADR-0009 for final confirmation". After the reconciliation the session
asked: "Shall I push the three commits to PR #78 and mark ADR-0009
Accepted?" The Architect answered, unchanged: "yes, push and accept
ADR-0009" ([confirmation](../context/architect-commission-2026-12-18-living-blueprint.md#confirmation)).
The agent session entered the marker on that instruction.

[ADR-0001](./0001-architectural-authority-and-knowledge-lifecycle.md) §2
asks the Architect to confirm such a marker in the pull request that
introduces it,
[open-kitty/wayfinder#78](https://github.com/open-kitty/wayfinder/pull/78).
The session offered to ask for that confirmation by a comment on the
pull request. The Architect answered in the session, unchanged: "yes. no
need to comment. I confirm". The confirmation is therefore recorded here,
in the change pull request 78 carries, and not as a comment on it.

Sentences in quotation marks are from the commission unless another
source is named. Those from the Architect's answer and the delegate's
direction are on the same source record, under Confirmation. The arrangement, the consequences, the risks and the
alternatives are the drafting session's.

## Context

[ADR-0005](./0005-problem-space-direction-and-authority-over-meanings.md),
Accepted, already decides that "domain responsibilities and semantic
collaboration contracts precede decisions about their technical
realisation", that "Undertakings are independent of their coordination
arrangements" and that "event-mediated execution is a candidate
interaction mechanism, not a mandatory characteristic of collaboration".
The [capability view](../architecture/domain/capabilities-and-realisations.md#how-to-read-the-view)
says a capability may be realised "by a human practice, by configuration,
by an existing tool or by software". UCap-18 covers reflecting on
practice and codifying it "where useful", with "no mandatory loop". The
[recipe loop](../architecture/domain/undertakings-and-coordination.md#mission-types)
is the same idea for Mission Types: "no recipe-authoring lifecycle or
learning service is implied".

**Lineage.** The pattern is not new to Open Kitty. According to an
account relayed from [the Architect's delegate], it extends the *Agentic
Reasoning Scaffold*, which [the Architect] formulated in a discussion of
24 February 2026, with an artefact named `agentic-reasoning-scaffold.md`.
As relayed, that pattern is "a temporary, instrumented reasoning layer that executes
ambiguous logic under Human-in-Charge oversight, captures structured
traces, extracts sufficiently understood behaviour into deterministic
implementations, progressively routes stable cases away from the
scaffold, and eventually retires it". The account is relayed. Where the artefact
is kept is unverified, and [the Architect] judged that not worth
pursuing. The commission names the original the "Agentic Learning
Scaffold" and describes it differently; the
[handbook page](../handbook/discover-before-building.md#two-forms-and-where-the-pattern-comes-from)
sets out the difference. The Architect has since named the pattern:
"agentic proxy or agentic reasoning scaffold. The name itself is less
important than the pattern itself". This record uses *Agentic Reasoning
Scaffold*. This decision concerns the operational variation.
It carries the same reasoning from ambiguous logic to operational
capabilities, and its durable realisation need not be deterministic
software.

The existing Wayfinder material says what may realise a capability, and
that experience may be codified. They do not say *when* to commit to a durable realisation, or
that an agent may itself be the provisional realisation while that is
learned.

In Cloud Kitty, the operator's cloud environment, a Root Dispatcher
session and a Lander session per repository carry out several
higher-level coordination responsibilities, with no orchestration
service. They use existing harness tools, guidance and the operator. The
arrangement relies on direct messages and operator-mediated relays. It
does not demonstrate event-mediated coordination
([evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-living-blueprint-2026-12/README.md)).

## Decision

**Open Kitty recommends the following evolutionary approach, the
operational variation of the Agentic Reasoning Scaffold, as architectural
practice**, under the principle "Discover the operational
capability before committing to its software realisation."

> 1. Identify the capability, its purpose, expected outcomes, authority and constraints.
> 2. Provide an agent with a lightweight skill or other appropriate guidance, allowing it to perform the capability using available tools.
> 3. Exercise the capability through actual work.
> 4. Capture consequential observations, difficulties, interventions, failure modes and incorrect assumptions.
> 5. Refine the working arrangement, guidance and tools in response to that experience.
> 6. Distil useful operational knowledge into procedures, collaboration contracts, toolguides and decision boundaries.
> 7. Where justified, extract sufficiently understood and repeatable operations into deterministic software or establish another durable realisation.

With it:

- **Step 7 is a contextual architectural decision**, "not a mandatory
  transition to software or a numerical maturity threshold". It
  considers "understanding of the responsibility, recurring behaviour
  versus contextual judgement, observed variations and failures, required
  guarantees, expected benefits and lifecycle costs". "Retaining the
  agentic realisation is legitimate. Understanding permits automation; it
  does not oblige it." ([The Architect's delegate], direction 2, passed
  on by the Architect with the approval.)

- "Building software is not a mandatory conclusion." The final
  realisation "may remain an authored skill, use a dedicated specialist
  agent, consist of deterministic tools, or combine several independently
  useful capabilities."
- "Learning in this context refers to the accumulation and preservation
  of operational knowledge, not an assumption of persistent learning
  within the model itself."
- Agent-performed realisations of coordination responsibilities are
  accommodated "without presupposing compulsory mediation by a dedicated
  orchestration service". This follows from ADR-0005's precedence of
  responsibilities over their realisation. In the commission's words, "a
  domain responsibility does not intrinsically require a dedicated
  application, service or software component." These realisations are carried out by agents
  through existing harness capabilities. They are not "native" in the
  harness-adaptation sense of UCap-29.
- **Recommended practice, not a mandatory development lifecycle.** This
  decision adds no directive, no enforcement mechanism and no mandatory
  lifecycle phase. It does not
  presume that every operational failure warrants additional guidance.
  It commissions no service and no implementation.

The handbook page
[discover the capability before building it](../handbook/discover-before-building.md)
explains the approach, with examples and counterexamples. It is
explanation. This decision does not approve it, and the page keeps its
own **Candidate** standing.

## Consequences

### Positive

- A coordination capability can be in use before its realisation is
  decided. The experience of using it then informs that decision.
- A proposal to build an orchestrator is better argued when it addresses
  the considerations of step 7, including the lifecycle costs, and what
  the new realisation would do better than the present one.
- Operational knowledge is kept in the artefact kinds that already exist,
  not in a new subsystem.

### Negative

- People carry load that software might carry. In Cloud Kitty, the
  operator is the single point of relay and consent.
- Some slips will recur in agent hands until a rule takes them over.

### Risks

The handbook page's
[counterexamples](../handbook/discover-before-building.md#counterexamples)
give the ways the approach can be misapplied. These include improvising
past existing instruments, adding guidance for every slip, and staying
provisional where a rule would do. The evidence comes from one
environment over about two days.

## Alternatives considered

### Option A: Build an orchestration service for the coordination capabilities

Not chosen. The commission excludes it. The operations are not yet
understood well enough to fix in software. The ecosystem's dispositions
warn against new services whose necessity has not been established
([Event Horizon](../context/architect-disposition-2026-12-17-event-horizon.md),
D-6).

### Option B: Make the pattern mandatory governance

Not chosen. The commission excludes directives, enforcement and
mandatory phases. As a gate, a judgement about understanding would become
a proxy for it.

### Option C: Leave it to UCap-18 and the recipe loop, and record nothing new

Not chosen. Those cover codifying experience. They do not cover when to
commit to a durable realisation, or an agent acting as the provisional
realisation in the meantime. Without a record, contributors proposing
software would have no shared reference for that question.

## References

- [Source record: the commission of 18 December 2026](../context/architect-commission-2026-12-18-living-blueprint.md)
- [ADR-0005](./0005-problem-space-direction-and-authority-over-meanings.md), decision 1
- [Discover the capability before building it](../handbook/discover-before-building.md) (Candidate explanation)
- [Operation Living Blueprint](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-living-blueprint-2026-12/README.md) (evidence)
- [Capability view](../architecture/domain/capabilities-and-realisations.md), UCap-18 and UCap-29; [Mission Types](../architecture/domain/undertakings-and-coordination.md#mission-types); [evolutionary assessment](../handbook/evolutionary-assessment.md)
- [ADR-0001](./0001-architectural-authority-and-knowledge-lifecycle.md)
