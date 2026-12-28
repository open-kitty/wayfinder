---
title: Preference-driven Charter composition brief
description: The Architect's assignment of 2026-12-03 to study the preference-driven Charter composition proposal and prepare design-session material, kept as a source record.
doc_status: active
updated: 2026-12-07T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, charter, composition, design-proposal]
related:
  - context/founding-sources
  - context/charter-composition-proposal
  - ref: plans/charter-composition
    note: The material prepared in answer to this assignment.
---

# Preference-driven Charter composition brief

> [!NOTE]
> **Source record.** The assignment "Preference-driven Charter composition —
> design exploration", given by the Architect on 3 December 2026 to the agent
> session that prepared the [material](../plans/charter-composition/README.md)
> it asks for, together with the [design proposal](./charter-composition-proposal.md)
> it calls "attached". The text is the Architect's, unchanged, except that the
> lines that stand alone as titles are headings. This page is not edited to
> track later decisions. The proposal it came with is an architectural design
> proposal and "does not acquire authority merely through inclusion in the
> repository" (ruling C-05).
> On the Architect's instruction of 7 December 2026 ([pull request
> #8](https://github.com/open-kitty/wayfinder/pull/8#issuecomment-7492597079)),
> advisers' designations are replaced by neutral phrases in square brackets.

## Preference-driven Charter composition — design exploration

The attached design proposal was developed jointly by the Architect and [an adviser] ([the Architect's delegate]), following the Wayfinder Charter proposal trial.

The Architect endorses the design direction. The detailed semantic model, metadata schema, interaction design and responsibility allocation remain subject to design and review.

### Design principle

The human expresses intent and preferences. The system proposes coherent governance. The human retains authority over its adoption.

### Assignment

Study the attached proposal alongside:

- The Wayfinder Charter proposal trial and its subsequent findings.
- The current Charter service design documentation.
- The current Open Packs model and content.
- Existing Wayfinder architectural principles, domain language and research.

Use the current Charter service and aligned packs as the intended direction. Do not treat Legacy CLI behaviour as a compatibility requirement.

#### A. Reconcile with existing capabilities

Determine which aspects of the proposal are already supported, partially supported, absent, or unresolved in the intended Charter model.

Pay particular attention to:

- Creeds, foundational values and value impacts.
- Paradigms and applicability.
- Lexicons and contextual terminology.
- Charter Reference Graph relationships.
- Pack metadata, presets and composition.
- Active Charter semantics.
- Organisational requirements and integrity constraints.

Prefer extending coherent existing concepts over introducing parallel mechanisms.

#### B. Explore preference-driven discovery and composition

Explore how self-describing packs could support the discovery of appropriate ways of working through their purpose, supported values, applicability, assumptions, technical considerations and trade-offs.

Consider composable interview definitions contributed by packs.

The interview capability should support deterministic question selection, conditional questions, explicit unanswered states, answer provenance and reproducible interpretation.

Distinguish:

- Human-expressed preferences.
- Detected contextual facts.
- Inferred preferences.
- Suggested defaults.
- Applicable organisational constraints.
- Explicit adoption decisions.

An agent may facilitate the interaction, explain alternatives and recommend approaches. It must not substitute its own answers for human preferences.

Explore textual questionnaires, interactive forms and conversational presentation as alternative interfaces to the same underlying interview semantics.

Do not assume that an LLM must conduct the interview.

#### C. Establish the semantic boundaries

Explore the distinctions between:

- Offering discovery.
- Preference elicitation.
- Recommendation.
- Candidate Charter composition.
- Human adoption.
- Operational activation.
- Contextual guidance resolution.

These are semantic distinctions, not necessarily mandatory workflow stages, separate services or bounded contexts.

A candidate Charter must be inspectable without becoming operationally active.

Explore how recommendations can explain their rationale, alternatives, conflicts and unresolved choices without reducing values to simplistic numerical scores.

#### D. Correlate the research findings

Relate the Wayfinder trial to existing research concerning:

- The Airlock Problem.
- Authority substitution and delegation scope.
- Proceduralisation.
- Contextual governance.
- Operator experience and adoptability.
- Recognition versus behavioural adaptation.
- Procedural completion versus intended effectiveness.

Preserve the distinction between observations, interpretations and causal hypotheses.

The unsolicited global installation of skills and commands is also relevant to environmental integrity and governance isolation. Legacy release implications are being considered separately.

#### E. Produce design material

Prepare:

- A reconciliation of the proposal with existing Charter capabilities.
- Candidate domain terminology and semantic distinctions.
- Illustrative interaction scenarios.
- Candidate architectural guarantees and acceptance scenarios.
- Meaningful unresolved design questions.
- A small number of alternative design approaches, with trade-offs.

Retain the illustrations supplied with the proposal. Adapt them where necessary, preserving their conceptual meaning.

Wayfinder should retain the architectural knowledge and rationale. Charter should own the applicable ways of working and its component-specific design.

### Boundaries

This is design exploration, not implementation or remediation.

Do not activate a Charter, synthesise human interview answers, establish additional governance, modify unrelated repositories, or ratify architectural decisions.

Do not open an Op merely to satisfy an inferred procedural obligation.

The Architect has not adopted the Charter proposed in Wayfinder PR #7. That proposal remains research evidence and a candidate configuration.

Where actual human preferences are necessary, ask the human. Otherwise, preserve uncertainty.

Prepare material for the next joint design session with the Architect and [an adviser] llm review system ( external model run env).
