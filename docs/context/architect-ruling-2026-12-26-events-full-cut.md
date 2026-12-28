---
title: "Events 13.0.0 as a full architectural cut: the Architect's ruling of 26 December 2026"
description: "Java services become the sole Events implementation behind authoritative OpenAPI contracts; the Python package is retired; Events serves factual projections."
doc_status: active
updated: 2026-12-26T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, ruling, events, openapi, java, projections]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-answers-2026-12-24-events-13
  - context/architect-rulings-2026-12-25-events-ledger-and-write-route
  - plans/open-decisions
  - architecture/logical-architecture
  - architecture/domain/decisions-and-operational-history
---

# Events 13.0.0 as a full architectural cut: the Architect's ruling of 26 December 2026

> [!NOTE]
> **Source record.** On 26 December 2026 the Operator, who also holds the
> Architect role, chose the plan for Events 13.0.0 first-hand in the session
> implementing Events (`session_019C2Tk5r51pcGV4wfDCWWnD`). The Operator
> asked that it be reflected in Wayfinder. The implementer relayed the
> ruling's essentials to the Wayfinder session that wrote this record
> (`session_019C2Tk2cpxGRZRmyxXTGNoq`). That session put them to the
> Operator, who confirmed them first-hand, "Yes, as relayed". The
> confirmation, quoted below, is this record's source.
>
> **What the confirmation covers.** The Operator confirmed a one-paragraph
> summary, quoted below. It covers:
> - the Java services as Events' sole implementation;
> - authoritative OpenAPI contracts;
> - generated clients, with custom clients permitted;
> - the Python Events domain package retired, with no transitional wheel;
> - the status fold's relocation into Core rejected;
> - Events serving factual projections;
> - compatibility not being an objective, with the closing quotation.
>
> The other items below reached the recording session only through the
> implementer's relay, restructured into five sections. They are
> attributed to the Operator by the implementer. *Later the same day*, the
> Operator confirmed them through Events' ADR-0011
> ([below](#later-the-same-day-a-faithful-statement-confirmed)).
>
> On the Events side,
> the ruling is logged in Events' ADR-0011 (`spec-kitty-events` pull request
> 437) and issue 436.
>
> **Standing.** The Architect's direction
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
> §2). It accepts no decision record and approves no page. Not edited to
> track later decisions.
>
> **How it reads with the "simple ledger" ruling of 25 December.** Asked how
> serving "the recorded current state" reads with "no state logic or
> calculated state", the Architect answered: "Projections, not judgement".
> Events may fold its own records into factual projections. It never decides
> legality or what should happen next.

## The ruling, as relayed

**Events 13.0.0 is a full architectural cut (Option C).**

1. **Target.** Follow Charter's approach.
   - Java services are the sole Events implementation.
   - The published OpenAPI contracts are authoritative.
   - Clients are generated, and consumers use those interfaces.
   - The Python Events domain package is retired: its models, reducers, schema generation, and the obsolete assurance and release machinery. There is no transitional wheel and no deferral to 14.0.0.
   - Generated Python clients and incidental Python dev tooling remain acceptable.
2. **Responsibilities.**
   - "The proposed relocation of the status fold into Core is rejected."
   - Charter supplies definitions, governance and authorisation semantics.
   - Core executes undertakings, evaluates guards, interprets facts and determines legitimate progression.
   - Events records, persists and retrieves operational facts, "including useful factual projections": the recorded current state, claims, recorded reviews, annotations and relevant progression history.
   - Events does not determine methodology, whether a review is required, or whether evidence satisfies requirements.
   - "Do not replace the existing Python reducer with another consumer-owned implementation."
3. **Contracts.**
   - They are derived from demonstrated consumer needs.
   - Wire semantics are language-neutral.
   - Historical quirks, refusal messages, event types and parity assertions are not preserved automatically.
   - Generated clients are the default, and custom clients are permitted.
   - Process launching stays separate from ledger communication.
   - Dossier rows are retired unless a legitimate consumer exists.
4. **Compatibility is not an objective.**
   - There are no transitional packages, adapters, duplicate reducers or writers, fallbacks, or migration machinery, and superseded contracts are not maintained.
   - Breaking changes are documented honestly.
   - History is preserved without its authority.
5. **Execution.**
   - Reconcile the Events charter, ADR-0011 and Wayfinder.
   - Coordinate through the existing owners, with coherent mainline changes and no circular release dependencies.
   - The end state is real service consumption.
   - "Reduce unnecessary scope, not engineering quality… We are prepared to accept breaking changes. We are not prepared to accept broken software."

## The confirmation, first-hand

```text
Question: The Events implementer relays your plan ruling of 26 Dec: Events 13.0.0 is a full architectural cut (Option C). Java services are the sole Events implementation, published OpenAPI contracts are authoritative, and clients are generated (custom ones permitted). The Python Events domain package is retired with no transitional wheel. Relocating the status fold into Core is rejected. Events serves useful factual projections: recorded current state, claims, recorded reviews, annotations, progression history. Compatibility is not an objective: 'We are prepared to accept breaking changes. We are not prepared to accept broken software.' Is this yours, as relayed, for Wayfinder to record?
Answer: Yes, as relayed

Question: Your 25 Dec ruling said Events is 'a simple ledger: ledger checks only; no state logic or calculated state'. The plan has Events serve 'the recorded current state' and claims as factual projections, which disposition E4 already allows ('useful factual projections, including the latest unambiguous recorded position'). How do the two read together?
Answer: Projections, not judgement
Option as offered: Events may fold its own records into factual projections (latest recorded state, claims, reviews); it never decides legality or what should happen. 'No calculated state' means no lifecycle judgement.
```

## Later the same day: a faithful statement confirmed

Events' ADR-0011 states the ruling, quoting it in excerpts; the full text is
kept outside its repository. The ADR is at open-kitty/spec-kitty-events,
[`docs/adr/0011-events-becomes-java-only.md`](https://github.com/open-kitty/spec-kitty-events/blob/ba656773/docs/adr/0011-events-becomes-java-only.md) at `ba656773`, read
first-hand. It includes every item this record first marked as known only by
relay. The history clause there reads: preserved "without preserving its
authority over the contemporary implementation". Asked in the recording
session, the Operator confirmed first-hand that ADR-0011 states the ruling
faithfully:

```text
Question: Wayfinder's full-cut record marks some items as known only by relay: dossier rows, process launching kept separate, contracts from demonstrated consumer needs, language-neutral wire semantics, no deferral to 14.0.0, not replacing the Python reducer with a consumer-owned one, no adapters or migration machinery, and history preserved without its authority. Events ADR-0011 (docs/adr/0011-events-becomes-java-only.md, on Events main at ba656773) quotes them all. Does ADR-0011 state your ruling faithfully, so Wayfinder can cite it and drop the 'relayed' marking?
Answer: Yes, cite ADR-0011
```

So those items stand as the Architect's confirmed direction, with ADR-0011
as the confirmed statement of them. The note "What the confirmation covers" above is kept as
history.

