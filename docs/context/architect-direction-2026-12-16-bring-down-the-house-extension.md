---
title: "Operation Bring Down the House: experimental extension"
description: "The operator's extension of 2026-12-16: a Charter-enabled experiment, three agreed decisions (D-1, D-3, D-10) and a prospective direction for release 4.0.0."
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [direction, source-record, core, charter, release, bring-down-the-house]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
  - context/architect-correction-2026-12-16-bring-down-the-house-d1
---

# Operation Bring Down the House: experimental extension

> [!NOTE]
> **Source record.** An extension the operator gave to the dispatching
> session of the lab of [the Architect's delegate] on 16 December 2026, relayed to the session
> running Operation Bring Down the House between the markers "EXTENSION
> (operator, verbatim)" and "END EXTENSION". The session that prepared this
> page copied it from that relay. The text is unchanged apart from
> designations and a person's name, replaced by neutral phrases in square brackets as on
> earlier records. The dispatching
> session's notes that followed it are not part of it and are not recorded
> here.
>
> **Provenance, stated plainly.** The session did not receive this from the
> operator directly. The relay names its author "the operator (the
> [the Architect])" and gives "Authorisation: [the Architect]"; the original commission
> names the operator as the Architect. The attribution is the dispatcher's.
> **It has not been confirmed by the Architect in a pull request or other
> public record.** Until it is, the decisions in section 3 are recorded
> here as *agreed in the relay*, and nothing in Wayfinder is marked
> Accepted or Decided on their strength.
>
> **What it refers to.** The initial findings are
> [Operation Bring Down the House](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-bring-down-the-house/README.md).
> "D-1", "D-3" and "D-10" are the decisions of that name in section 7 of
> the findings as first written. "#8257" is Core pull request 8257
> (First Contact). This page ratifies nothing, changes no status and is not
> edited to track later decisions.

> [!NOTE]
> **Superseded in part** (pointer added on 28 December 2026). A correction
> given the same day says: "D-1 is not accepted as currently formulated."
> and "Mission Types are not intrinsically Core's responsibility." See
> [Operation Bring Down the House: architectural correction to
> D-1](./architect-correction-2026-12-16-bring-down-the-house-d1.md). This
> note is a pointer; the record above is unchanged.

Operation Bring Down the House — Experimental extension

Authorisation: [the Architect]
Engineering direction: [the Architect] and [the Architect's delegate]
Scope: Research, local experimentation and architectural preparation.

## 1. Commander's intent

The initial removal experiment has produced sufficiently encouraging results to warrant investigating the complete Charter-enabled alternative.

[The Architect] is considering making the replacement of Core's internal governance machinery with Charter integration a defining architectural change of release 4.0.0.

This is a prospective release direction, contingent upon acceptable experimental results, a credible transition approach and subsequent explicit implementation authorisation.

## 2. Charter-enabled experiment

- Install the latest available Charter release. Record the version and installation method.
- Identify and register the Packs you deem necessary to reproduce the relevant agent capabilities.
- Establish an appropriate Charter and investigate the availability, selection, applicability and delivery of agent profiles.
- Compare the results against the 50 projected profiles absent from the reduced Core experiment.
- Where practical, exercise the Charter-enabled Mission journey using reduced Core and minimal integration, reusing relevant work from #8257.

Distinguish between intellectual material available through registered Packs, established and applicable profiles, material actually consumable by actors or harnesses, and differences in representation.

Determine whether the missing projections represent lost capabilities, redundant material or an unresolved delivery responsibility.

Do not introduce compensatory infrastructure merely to reproduce the incumbent file layout or profile count.

## 3. Agreed architectural decisions

### D-1 — Process definition ownership

Core owns the operational semantics necessary to execute and coordinate its workflows.

This does not imply ownership of all authored process definitions distributed with or consumed by Core.

Distinguish:

- Executable operational workflows and their coordination semantics.
- Independently distributable intellectual offerings.
- Established ways of working applicable within an organisational or operational context.

Allocate responsibilities according to these distinctions rather than incumbent module placement.

### D-3 — Governance provider availability

Three situations must remain distinguishable:

| Situation | Intended behaviour |
|---|---|
| No provider established | Core operates normally without external governance. |
| Established provider responds | Core delivers applicable guidance through native mechanisms. |
| Established provider unavailable | Core explicitly reports unavailability. Continuation depends on the applicable obligation and operation. |

Provider unavailability must not silently become absence of established governance.

Conversely, an unavailable provider should not unnecessarily prevent unrelated operations.

No shadow resolver, internal fallback governance engine, compulsory external governance or unnecessary central mediation.

Investigate the practical implications of this decision, including how relevant obligations and failure conditions can be represented without duplicating Charter's responsibilities.

### D-10 — Evolutionary and release strategy

Retain one evolving product line, ordinary topic branches and coherent capability replacement.

[The Architect]'s preferred prospective direction is:

- Use RC9 as the remediation baseline and catfooding instrument.
- Undertake the governance capability replacement on the evolving product line.
- Qualify the resulting architecture against meaningful governed and ungoverned consumer journeys.
- Include Charter integration in the stable 4.0.0 release if the experimental evidence and transition assessment support that decision.

Charter must retain its independent utility. Inclusion in the product composition does not imply compulsory use or central mediation.

No long-lived successor branch.

The final release decision remains with [the Architect].

## 4. Outstanding research

Address or explicitly account for:

- Actual operation with Charter.
- Availability and delivery of agent profiles.
- Transition of existing governed projects.
- Verification of reduced Core and retirement of obsolete implementation-specific tests.
- The four proposed departures from #8257.
- Remaining decisions from section 7 of the initial findings.
- Implications for installation, distribution, release qualification and existing users.

Record actual observations, commands, versions, configuration, failures and limitations.

Distinguish demonstrated behaviour, inferred consequences and proposed implementation.

Do not treat deletion volume as a success criterion.

## 5. Deliverables

### A. Wayfinder research record

Complete the existing Operation Bring Down the House findings and incorporate the experimental extension.

Preserve the evidence, architectural reasoning, agreed decisions, unresolved questions, proposed evolutionary sequence and recommendation.

Publish the findings through the ordinary Wayfinder contribution process. Reconcile relevant architectural decision records, clearly distinguishing agreed direction from prospective implementation and release decisions.

### B. WTF debrief

Produce a separate, candid engineering retrospective for [the Architect] and [a named colleague].

Deliver both Markdown and PDF versions as unversioned session artefacts. Do not commit them to Wayfinder or another product repository.

The debrief should cover:

- What we thought we were dealing with.
- What actually happened when we removed the governance machinery.
- What survived, what broke and what genuinely mattered.
- Whether Charter and Packs recover the meaningful capabilities.
- The most surprising discoveries and architectural absurdities.
- What the experiments reveal about accumulated complexity and earlier architectural assumptions.
- Quantitative findings, with appropriate denominators and qualifications.
- Remaining risks and unknowns.
- Whether you recommend proceeding with the capability replacement for 4.0.0, and why.

Use the established WTF retrospective style: technically rigorous, visually engaging, irreverent and willing to call absurdity by its proper name.

Humour is encouraged. Manufacturing evidence for a better punchline is not.

## 6. Authorisation boundaries

Local destructive experimentation remains authorised.

Publication of research findings to Wayfinder is authorised, subject to normal contribution practices.

Production demolition, implementation landing and release publication are not authorised by this commission.

Events and I/O redesign remain outside scope, except for identifying incidental dependencies and consequences.

Return the completed findings, Wayfinder PR reference, Markdown and PDF debriefs, and an explicit recommendation for [the Architect]'s decision.

Prepare the firing solution. Do not fire until ordered.
