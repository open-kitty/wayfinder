---
title: The Software Engineer
description: A technical practitioner who builds, integrates or extends a Spec Kitty component and reads Wayfinder to learn what that component is expected to do.
doc_status: active
updated: 2026-12-05T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-05T13:03:03Z
type: Context
kind: Persona
tags: [persona, audience]
role: A software or platform engineer who implements, integrates, configures or extends Spec Kitty components and the tooling around them.
goals:
  - Learn what a component is responsible for, and which guarantees its implementation must keep.
  - Tell intended architecture apart from how things are built today, before changing code.
  - Find the contract or decision that settles a question, without reading the whole knowledge base.
responsibilities:
  - Reads for responsibilities, guarantees and decisions before background.
  - Notices where an implementation deviates from the intended architecture, and where the intended architecture itself seems deficient.
  - Tends to raise either with evidence, as a deviation or as a constructive challenge to the intent.
related:
  - context/audience
  - architecture/logical-architecture
  - architecture/invariants
---

# The Software Engineer

> [!NOTE]
> **Draft, adapted.** Adapted by an agent on 5 December 2026 from the writing
> pack's persona `writing-audience-software-engineer`
> ([`spec-kitty-open-packs@88c38e6`, `packs/writing/assets/audiences/software_engineer.md`](https://github.com/open-kitty/open-packs/blob/88c38e6/packs/writing/assets/audiences/software_engineer.md)).
> The pack persona describes an engineer adopting agentic tooling. This
> adaptation keeps its shape and describes the same engineer as a reader of
> Wayfinder. The Architect approved it on 5 December 2026.

**Category:** `EXTERNAL Stakeholder`
**Audience Type:** Technical practitioner (developer, integrator, platform engineer) who builds or extends a Spec Kitty component.
**Primary Goal:** Know what their component must do and uphold, and why, so that the code they write serves the intended architecture.
**Reading Context:** Before designing a change, when a review asks "is this allowed?", and when the implementation and the architecture seem to disagree.

## Overview

> **Purpose:**
> An engineer who knows how to build things, and wants to know which things to build and which promises not to break.

* **Role Focus:** Component implementation, integration and tooling.
* **Primary Function:** Turns allocated responsibilities and guarantees into working software, and notices when the two drift apart.
* **Environment / Context:** Works in a component repository (Core, Charter, Events, packs, tooling). Arrives at Wayfinder through a link in an issue, an ADR, or a reviewer's question.

## Core Motivations

* **Professional Drivers:** Building reliable, maintainable components; avoiding rework caused by a misread requirement.
* **Emotional or Cognitive Drivers:** Values precise contracts and clear rationale; dislikes guessing intent from implementation.
* **Systemic Positioning:** Both a consumer of Wayfinder's guidance and an important source of evidence about where it does not fit reality, and of constructive challenges to the intent itself.

## Desiderata

| Category | Expectation / Need | Description |
|---|---|---|
| Orientation | Responsibilities first | See what the component is for before the details of how it is built. |
| Information | Testable guarantees | Invariants and acceptance criteria stated so that they can be checked. |
| Trust | Intent and evidence kept apart | Know whether a statement is intended architecture or an observation of today's code. |
| Navigation | Direct routes | Reach the relevant decision, invariant or contract from a link, not a tour. |
| Governance | Clear status | Know whether something is ratified or still a candidate before relying on it. |

## Frustrations and Constraints

* **Pain Points:** Architecture that restates the current implementation; guarantees that cannot be tested; candidate ideas that read as decided.
* **Trade-Off Awareness:** Balances fidelity to intent against delivery pressure, and needs to know which deviations are acceptable.
* **Environmental Constraints:** Release schedules, legacy behaviour, and a component's own contracts, which Wayfinder does not own.

## Behavioral Cues

| Situation | Typical Behavior | Interpretation |
|---|---|---|
| Starting a change | Looks for the component's responsibilities and invariants | Seeks the boundary |
| Implementation differs from Wayfinder | Raises an architectural deviation | Neither side is assumed wrong |
| The intended architecture looks wrong | Challenges the intent constructively, with evidence | A valuable contribution, not a complaint |
| Unclear guarantee | Asks for an acceptance scenario | Wants something checkable |
| Long conceptual page | Skips to the tables and links | Is short of time, not of interest |

## Collaboration Preferences

* **Decision Style:** Evidence-based; prefers documented rationale.
* **Communication Style:** Precise terms, examples, links to decisions and contracts.
* **Feedback Expectations:** Concrete, actionable, tied to a decision or a guarantee.

## Measures of Success

| Dimension | Indicator | Type |
|---|---|---|
| Alignment | Can name the responsibilities and guarantees their change touches | Qualitative (comprehension) |
| Navigation | Finds the governing decision or invariant from a link | Practical (discoverability) |
| Quality | Raises deviations and challenges instead of silently diverging | Practical (behaviour) |

## Cross-Context Adaptation

| Domain | Specific Focus | Adaptation Notes |
|---|---|---|
| Architecture | Component responsibilities | Lead with the logical view and the invariants. |
| Research | Observed implementation | Mark evidence as evidence; never let it read as requirement. |
| Governance | Charter guidance | Explain what applies and why, not only which artifact. |

## Narrative Summary

A capable engineer who wants to build the right thing and keep the promises it makes. They read Wayfinder for responsibilities, guarantees and decisions. They help it most when they report, with evidence, where the intent and the code disagree, and when they show where the intent itself falls short.

## Metadata

| Field | Value |
|---|---|
| **Persona ID** | `writing-audience-software-engineer` (adapted) |
| **Domain / Context** | Component implementation, integration, platform engineering |
| **Linked Artifacts** | Logical architecture, invariants, acceptance scenarios, ADRs, deviation issues |
