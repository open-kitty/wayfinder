---
title: "Delivery and preservation: the Architect's guidance of 26 December 2026"
description: "Reduce scope, not engineering quality; historical availability is not a maintenance obligation; breaking changes are acceptable, broken software is not."
doc_status: active
updated: 2026-12-26T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, guidance, principles, delivery, compatibility]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/principles
  - context/architect-ruling-2026-12-26-events-full-cut
---

# Delivery and preservation: the Architect's guidance of 26 December 2026

> [!NOTE]
> **Source record.** The Root Dispatcher (`session_019C2Tk4FVcpEaNNTZmcgAVV`)
> relayed a commission naming three principles. The recording session
> (`session_019C2Tk2cpxGRZRmyxXTGNoq`) put them to the Operator, who also
> holds the Architect role, and the Operator confirmed them first-hand, "Yes,
> as worded". The working references named in the commission were private
> pages the session could not reach. In their place, the Operator pasted the
> text below first-hand in that session, as their own answer. It is kept as
> received. It hashes to SHA-256
> `eae22a5642ec7041f25758cf3695cd4de279013a40528226752620c7ceb91a41`
> (UTF-8, one trailing newline).
>
> **Standing.** The Architect's guidance
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
> §2). It accepts no decision record and approves no page. Not edited to
> track later decisions.
>
> **Where it is incorporated.** [Principles](./principles.md#delivery-and-preservation),
> reconciled there with the principles already stated.

## The guidance, as given

```text
Wayfinder — Confirmed architectural guidance, 26 December 2026

The referenced ChatGPT pages are private working records. Access is unnecessary. The following contains the relevant confirmed principles and their qualifications.

1. Reduce scope, not engineering quality

Prioritisation determines what we work on; it does not lower the standard of the work.

Critical-path prioritisation concentrates effort on the capabilities necessary to realise an objective and their dependencies.

It does not authorise:

- Compromising architectural integrity.
- Deferring necessary implementation behind transitional machinery.
- Accepting known defects that defeat the intended capability.
- Substituting declarations of capability for working functionality.
- Introducing avoidable technical debt to accelerate publication.

Defer optional capabilities, unrelated improvements and speculative machinery instead.

Engineering quality means fitness for the agreed purpose, not perfectionism, exhaustive assurance or maximal feature scope. Genuine trade-offs and changes to agreed requirements should be explicit.

2. Historical availability is not a maintenance obligation

Historical versions, archived repositories, Git history and published artefacts preserve lineage and enable continued use of historical implementations.

Their existence does not oblige contemporary implementations to preserve superseded architecture, interfaces, methodologies or incidental behaviour.

Distinguish:

- Historical preservation from continued maintenance.
- Attribution from operational dependency.
- Historical availability from backwards compatibility.
- Legitimate consumer requirements from inherited implementation details.

Compatibility must be justified by an actual requirement, not presumed.

3. Breaking changes are acceptable; broken software is not

Deliberate withdrawal of an obsolete capability is fundamentally different from failing to provide a capability that the system claims to support.

Document breaking changes honestly. Provide a coherent implementation of the newly established architecture.

Do not introduce compatibility layers, duplicate implementations or transitional machinery without demonstrated need.

4. Concrete illustration — Events 13

During the Events reconstruction, the research squad identified competing Java and Python implementations and semantic drift between them.

Its initial recommendation was to preserve the Python domain package for another release, accelerating immediate publication while deferring actual client migration.

The Operator rejected this recommendation and confirmed the full architectural cut:

- Java-based Events services only.
- Authoritative OpenAPI contracts.
- Generated clients, following Charter's approach.
- Events-owned factual projections and persistence.
- Core consuming the service rather than reconstructing ledger semantics locally.
- Retirement of the redundant Python domain distribution before 13.0.0.

Events 13 remains the immediate delivery objective. That priority does not justify compromising the architecture required to achieve it.

This illustrates a rejected engineering proposal, not an observed production failure.

Consult the repository's Events ADR-0011, issue #436 and associated PR #437 for public architectural provenance, verifying their current status before citing them.

5. Requested disposition

Incorporate these principles into the appropriate existing Wayfinder guidance, reconciling overlapping material rather than creating a parallel body of doctrine.

No new compliance tests, release gates, approval mechanisms or supervisory machinery.

Prepare the focused PR through the ordinary landing process.

The supplied text is sufficient for the commission. No further investigation into the inaccessible ChatGPT pages is required.
```

## The confirmation, first-hand

```text
Question: The Root Dispatcher relays three architectural principles of yours (26 Dec): (1) Reduce scope, not engineering quality: critical-path prioritisation concentrates effort on necessary capabilities and does not authorise compromising their integrity. (2) Historical availability is not a maintenance obligation: Git history, archives and published historical versions preserve lineage without requiring continued compatibility or support. (3) Breaking changes are acceptable; broken software is not: deliberately withdrawing obsolete capabilities differs from failing to provide what we claim to support. Qualified by fitness for purpose, proportionate assurance, explicit trade-offs and demonstrable consumer utility; no perfectionism, gates or supervisory machinery. Are these yours, as worded, for Wayfinder to record?
Answer: Yes, as worded
```
