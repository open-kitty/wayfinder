---
title: "Architectural affordances and bidirectional Conway feedback: the Architect's direction of 25 December 2026"
description: "An endorsed heuristic: make the right thing easy, then the wrong thing hard. A candidate mechanism, Accessible Boundary Bypass, and Conway feedback both stay hypotheses."
doc_status: active
updated: 2026-12-25T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, direction, principles, affordances, conway, boundaries]
authors:
  - The Architect, in conversation with the Navigator
related:
  - context/founding-sources
  - context/principles
  - context/methodology
---

# Architectural affordances and bidirectional Conway feedback: the Architect's direction of 25 December 2026

> [!NOTE]
> **Source record.** A document given to the Root Dispatcher
> (`session_019C2Tk4FVcpEaNNTZmcgAVV`) and relayed verbatim by it to the
> Wayfinder session that wrote this record (`session_019C2Tk2cpxGRZRmyxXTGNoq`)
> on 25 December 2026. The recording session put it to the Operator, who also
> holds the Architect role, through its question tool, and the Operator
> confirmed it there first-hand, "Yes, as relayed". The text inside the first
> block below is the document as received. It hashes to SHA-256
> `7dd98a8400a179e876732f289e4ff3a660a48d74a3ce610324e680cd8717da0a` (UTF-8, one trailing newline). No hash of the original exists.
>
> **Standing.** As the document states it: an "Endorsed design heuristic;
> explanatory hypothesis remains uncorroborated". Three kinds of statement are
> kept apart:
> - the heuristic, which is the Architect's endorsed direction;
> - a retrospective observation;
> - the candidate mechanism and the Conway feedback, which are hypotheses and
>   "not established empirical outcomes".
>
> It accepts no decision record and approves no page. It commissions "No new
> ADR, investigation, implementation obligation or release prerequisite". Not
> edited to track later decisions.
>
> **Where it is incorporated.** [Principles](./principles.md#architectural-affordances-for-agentic-engineering-candidate-guidance),
> reconciled there with independent evolution, operator experience,
> deliberate friction and [OCDD](./methodology.md).
>
> **The earlier guidance.** The document asks that "the earlier
> architectural-affordances guidance" be incorporated if it has not landed.
> It had not. The Operator then sent it first-hand in the recording session,
> as a patch to the principles page (SHA-256
> `04320e024987552e84ba01e184f790387ee31313ad98b3c502c4a57ba813558b`). Its
> section, "Architectural affordances for agentic engineering (candidate
> guidance)", is applied there as given, and this direction follows it as a
> later addition.

## The direction, as relayed

```text
Wayfinder — Architectural affordances and bidirectional Conway feedback

Date: 25 December 2026
Authority: Architect, in conversation with K4::Navigator
Disposition: Endorsed design heuristic; explanatory hypothesis remains uncorroborated.

Architectural principle

«Make it easy to do the right thing, then make it hard to do the wrong thing.»

Design architectural boundaries such that collaborating through the intended contracts is easier than circumventing them.

This applies to human and agentic performers alike.

Candidate mechanism: Accessible Boundary Bypass

The Architect retrospectively observed agents circumventing intended domain boundaries within the former monorepository through direct imports, internal implementation access and shared persistence files.

The hypothesis is that practical affordances can override nominal architectural expectations when pursuing local objectives.

This may contribute to duplicated behaviour, competing authorities and compensatory complexity.

Repository topology is a potential contributing factor, not an established cause.

Bidirectional Conway feedback

The relationship between organisational structure and software architecture is potentially reciprocal:

- Organisational communication and responsibility structures shape architecture.
- Architectural boundaries, dependencies and capabilities shape how work is organised.
- The resulting organisational arrangements influence subsequent architectural evolution.

This feedback is particularly relevant when the organisation is dynamically constituted through agent selection, commissioning and delegation.

Entangled architecture may encourage entangled collaboration, whilst independently useful components may encourage responsibility-aligned collaboration through published contracts.

Both are hypotheses, not established empirical outcomes.

Design implications

- Expose usable, discoverable capabilities through explicit contracts.
- Make responsibility-aligned delegation straightforward.
- Reduce unnecessary access to foreign implementation and persistence details.
- Preserve independent component utility and meaningful local feedback.
- Remove unnecessary friction before introducing enforcement.
- Permit legitimate cross-component collaboration without encouraging competing implementation paths.

No universal monorepository prohibition, mandatory service decomposition or additional enforcement machinery follows from this guidance.

Requested Wayfinder disposition

Reconcile this material with "docs/context/principles.md", particularly Independent evolution, Operator experience matters, Deliberate friction and OCDD.

Incorporate the earlier architectural-affordances guidance if it has not already landed.

Preserve the distinction between the Architect's endorsed heuristic, retrospective observations and the candidate explanatory mechanism. Assess the hypothesis opportunistically through existing consumer journeys and research evidence.

Submit through the normal Wayfinder review and landing process. No new ADR, investigation, implementation obligation or release prerequisite is commissioned.
```

## The confirmation, first-hand

```text
Question: The Root Dispatcher relays 'Architectural affordances and bidirectional Conway feedback' (25 Dec; Authority: Architect, with K4::Navigator; disposition 'Endorsed design heuristic; explanatory hypothesis remains uncorroborated'): the principle 'Make it easy to do the right thing, then make it hard to do the wrong thing', the candidate mechanism 'Accessible Boundary Bypass', bidirectional Conway feedback as hypothesis, six design implications, and no monorepo prohibition, mandatory decomposition or enforcement machinery. Is it yours, as relayed, for Wayfinder to record?
Answer: Yes, as relayed
```
