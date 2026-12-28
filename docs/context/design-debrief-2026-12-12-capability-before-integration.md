---
title: "Capability before integration (architectural debrief)"
description: "An adviser's architectural debrief of 2026-12-12 relaying the Architect's clarification: purpose, the library analogy, technical direction, evolution and integration."
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, debrief, enlightened-kitty, charter, integration, library-analogy]
authors:
  - "An adviser (the Architect's delegate)"
related:
  - context/founding-sources
  - context/architect-direction-2026-12-12-operation-enlightened-kitty
  - context/operational-debrief-2026-12-12-recover-the-purpose
  - context/architect-authorisation-2026-12-12-enlightened-kitty-i1
  - context/architect-answers-2026-12-21-keystone-reconciliation
---

# Capability before integration (architectural debrief)

> [!NOTE]
> **Source record. Written by an adviser, not by the Architect.** An
> architectural debrief by [the Architect's delegate], dated 12 December
> 2026, translating the Architect's clarification given at 14:22 CET that
> day. The Architect's own words are not in it: where it states direction,
> it is direction as relayed, and a page that relies on it says so. It was
> recorded verbatim by [the dispatching session] on its working branch
> (wayfinder `claude/confident-sagan-5q30br` at `c9e2bda`,
> `dispatch/2026-12-12-[designation]-wayfinder-capability-before-integration.md`) and
> copied from there by the curator session. The text is unchanged, with
> these exceptions: its title is a heading one level lower; designations
> of agents and advisers are replaced by neutral phrases in square
> brackets, including in cited file names, as for earlier records ([pull request
> #8](https://github.com/open-kitty/wayfinder/pull/8#issuecomment-7492597079));
> in the second diagram the two node identifiers that carried designations
> are renamed and their labels quoted, so that it still renders; and one
> link to a system outside this repository is replaced by a neutral
> phrase. This page ratifies nothing and is not edited to track later
> decisions.
>
> **What it holds.** Purpose and destination; the problem domain of
> intellectual knowledge and governance; the Architect's library analogy
> (packs are the books, Charter the library); the technical direction,
> with a diagram of logical responsibilities; evolution and integration;
> current decisions; and evidence of success. Read it with the [direction
> of 12 December
> 2026](./architect-direction-2026-12-12-sense-making-and-charter-boundary.md)
> and the rulings it summarises.

> [!NOTE]
> **Repointed on 16 December 2026** (this note added on 28 December 2026).
> When the repositories moved to the `open-kitty` organisation, references to
> the `spec-kitty` organisation inside the quoted text were changed to
> `open-kitty`, in commit `73e3063`
> ([changelog](../changelog/2026-12-16-open-kitty-org-move.md)). Where the text
> now reads `open-kitty` in a repository reference or address, it read
> `spec-kitty` before. That commit changed nothing else in the quoted text.

> [!NOTE]
> **Related later record** (pointer added on 28 December 2026). Answer 7 of
> the Keystone reconciliation answers of 21 December 2026 marks the
> roadmap's wording "Capability before integration, while Charter is
> unwired" superseded; it does not name this debrief. See [Operation
> Keystone reconciliation: the Architect's answers of 21 December
> 2026](./architect-answers-2026-12-21-keystone-reconciliation.md). This
> note is a pointer; the record above is unchanged.

## Wayfinder — Capability before integration

**Architectural debrief | 12 December 2026 | [the Architect's delegate]**

Audience: Wayfinder architectural collaborators and curator. Basis: Architect's clarification at 14:22 CET, preceding approved D1–D10 and I-1 rulings, and the day's productivity-stack debrief. This is a direction clarification, not a new service allocation or publication authorisation.

## 1. Purpose and destination

Our objective is to solve actual problems in agent-enabled and human collaborative development, and to provide a sensible way of distributing organisational knowledge, ways of working and governance to heterogeneous actors. We are investing in capabilities, not pledging allegiance to their current implementations.

Spec Kitty CLI is presently the principal distribution point and a significant prospective consumer. Its continued existence is not an architectural invariant. If other tools eventually discharge its responsibilities better, we may compose with them or retire our implementation. The same test applies to every component. Preserve valuable capabilities and guarantees, not code for its own sake.

Wayfinder is both map and compass: the map describes problem domains, responsibilities, capabilities, relationships and existing or candidate realisations; the compass establishes intended guarantees and guides evolutionary choices. It is not a retrospective justification of the repositories we happen to own. A problem domain does not automatically imply a dedicated service.

## 2. Problem domain: intellectual knowledge and governance

Organisations need to capture and distribute useful intellectual material, establish which material they adopt, and make relevant guidance and expectations available to actors undertaking work. Humans, agents, repositories, organisations and consuming systems have different needs and authorities. Knowledge must remain useful beyond software engineering and beyond Spec Kitty.

Distinguish authorial recommendations and rationale, established normative force, operational applicability, actor discretion, and verification/enforcement. An applicable recommendation is not necessarily binding; an inapplicable obligation is not an exemption. Undetermined applicability must remain visible. Contradiction is not evidence of deliberate circumvention. Actors assess suitability and exercise judgement within their authority; deterministic mechanisms support rather than replace them.

Environmental forces enable or resist the usefulness of approaches. Preserve benefits, disadvantages, rationale, qualifications and alternatives, even where they cannot be machine-evaluated. Values and Creeds should inform selection and establishment; their concrete design remains open. Do not equate adoption with universal applicability.

## 3. The Architect's library example

Packs are the books: independently authored collections of recommendations, recipes, ways of working and suggested governance. Charter is the library offering those books. A client chooses which books to rent and decides to live according to their teachings: this is the essence of establishing and activating a Charter. The client can then consult the relevant teachings as activities change. The librarian does not decide how the patron lives, and borrowing a book does not make every sentence a binding obligation.

The analogy distinguishes publishing, offering, selection, establishment/activation and operational consultation. Actual authority determines who can establish obligations or grant exceptions; the analogy does not grant every consumer such authority.

## 4. Technical direction

Charter is an independently deployable, deterministic service, not an AI decision-maker or workflow engine. Packs are heterogeneous intellectual offerings, not executable infrastructure by default. Existing machinery includes pack registration, offering catalogue, persistent activation identity, graph composition and relationship traversal, and operational guidance resolution. A request identifies an activation and supplies relevant operational information. The service resolves relevant artefacts and explicit conditions, retaining provenance and established expectations. Consumers interpret and act. Values/Creeds are prospective; I-1 is under construction, not delivered.

```mermaid
flowchart LR
 P[Pack authors and publishers] --> O[Charter offering]
 O --> S[Authorised selection and establishment]
 S --> A[Activation registry]
 A --> R[Deterministic guidance resolution]
 E[Operational environment information] --> R
 R --> C[Human, agent or system consumer]
 C --> J[Actor judgement and action]
```

The diagram depicts logical responsibilities, not a mandatory deployment topology. Spec Kitty CLI is a prominent consumer; other clients must be able to use Charter independently. Doc Kitty is a general-purpose documentation toolkit. Organisational mapping is a prospective capability, not a committed service allocation.

Representative journey: a book project adopts Foundation, COBOL, Java and writing material. A COBOL specialist analyses existing behaviour and rationale; a Java specialist implements and verifies equivalent behaviour; the Architect reviews; an editorial specialist prepares the chapter. The same activation supports different activities. Relevant guidance changes without requiring adoption to change. Demonstrate useful information and legitimate discretion, not merely successful storage and retrieval.

## 5. Evolution and integration

[the Legacy coordinator]'s independent objective is to deliver a sensible working CLI to existing users who have waited three months for an update. [the Architect's delegate] and the Architect establish the to-be architecture and evolve Charter/Open-Packs towards it. Neither undertaking should wait unnecessarily for the other.

Charter is currently unwired and pre-stabilisation. Use this opportunity to evolve contracts, schemas and internal mechanisms towards the intended design. Backwards compatibility with earlier RCs is not a present architectural requirement; keep actual cooperating components coherent and preserve meaningful security, data integrity, intellectual fidelity and verification. Avoid aliases, dual mechanisms and migration infrastructure without an identifiable need. Reassess the benefit of staging B on actual effort; its existing approval is not automatically revoked.

When Charter is independently useful and qualified, establish the integration contract and compatibility commitment. Then commission [the Legacy coordinator] for a coherent integration undertaking (which may be executed in increments): transfer governance responsibilities out of Core, adapt the consumer, remove redundant legacy mechanisms and preserve required guarantees. Do not permanently run duplicate governance authorities. The Architect strongly suspects legacy governance entanglement is impeding Core evolution; this is a working hypothesis, not established causation.

```mermaid
flowchart TD
 LC["[the Legacy coordinator]: useful existing CLI release"] --> I[Later integration undertaking]
 AD["[the Architect's delegate]: intended architecture"] --> C[Independent Charter evolution and qualification]
 C --> T[Stable integration contract and guarantees]
 T --> I
 I --> R[Transfer responsibilities and remove redundant governance]
```

## 6. Current decisions and next work

D1–D10 and I-1 construction are approved. Preferred rc.4 inclusion with qualified-release fallback remains; no arbitrary deadline or publication authorisation is established. Language staging B and inapplicable override limitation are accepted transitional compromises, not intended final semantics. Track convergence (#712) and investigate replacement versus conditional specialisation. D-C normative character, values/Creeds, authority and security design remain substantive work. Continue Doc Kitty qualification and generated-client preparation without premature Core cutover.

Reconcile Wayfinder's current problem-domain and solution-domain descriptions, semantic collaboration contracts, diagrams and open-decision worklist. Preserve historical source records, including the original Enlightened Kitty commission and subsequent rulings, without retrospectively rewriting them. Do not turn this into another approval layer. Assess existing realisations against intended capabilities and guarantees; retain, adapt, compose, extract, replace or retire as justified.

## 7. Evidence of success

- Independent Charter consumer can establish and consult useful governance without Core.
- Real packs preserve intellectual reasoning and contextual variation.
- Humans and agents receive relevant guidance and exercise legitimate discretion.
- Integration contract is sufficiently coherent to support a real compatibility commitment.
- Later Core integration removes redundant responsibilities and improves extensibility rather than adding another layer.
- Capabilities remain useful if particular consumers or tools are replaced.

Sources: Architect's 12 December clarification and approved rulings; Wayfinder reference (https://open-kitty.github.io/wayfinder/); Central Databank Wayfinder page ([a link to a system outside this repository]); WTF debrief, 12:49 UTC, and later E2/E8 messages. Implementation status is reported, not independently reproduced. No repository changes or dispatch by [the Architect's delegate].
