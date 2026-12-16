---
title: Reconciliation with the intended Charter model
description: What the intended Charter model and the aligned packs already support, partly support, lack or leave open for preference-driven composition.
doc_status: draft
updated: 2026-12-03T00:00:00Z
type: Plan
kind: Reference
tags: [charter, composition, reconciliation, candidate]
related:
  - plans/charter-composition
  - context/charter-composition-proposal
---

# Reconciliation with the intended Charter model

*Plan.* Design-session material: [index](./README.md).

This page sets the proposal against what the intended Charter model already
has: the Charter service design (`spec-kitty-charter@5999af1`) and the aligned
packs (`spec-kitty-open-packs@88c38e6`). Charter paths below are in
`spec-kitty-charter` unless marked *packs*. Everything cited is **evidence of
Charter's design**, not Wayfinder architecture. The status words are defined in
the [index](./README.md#how-to-read-the-status-words). The aim, as the brief
asks, is to extend coherent existing concepts rather than introduce parallel
mechanisms.

## Summary

| Area | Status | In one line |
|---|---|---|
| Creeds, values and value impacts | Partly supported | Concepts and rulings exist. No schema or API, and the interview form is numeric. |
| Paradigms and applicability | Partly supported | Paradigms explain why guidance belongs together. Applicability is prose or a language filter. |
| Glossary contexts ("lexicons") | Supported | Pack-scoped contexts with stable term ids. `applies_to` is advisory. |
| Charter Reference Graph | Supported | Typed relations, including conditional `suggests` and `tension`. There is no pack-level conflict. |
| Pack metadata | Partly supported | Identity and lineage only. The description is README prose. |
| Presets | Supported for activation | They activate artifacts. They hold no settings or preferences. |
| Composition and compatibility checking | Supported | Closure, levels, overrides and refusal codes. |
| Active Charter semantics | Partly supported, unresolved | One active charter per project. There is no candidate state, and adoption is not distinct from activation. |
| Organisational requirements and integrity | Supported | Required presets, integrity levels, guards and refusal codes. |
| Interview and preference capture | Absent in the service | "The service has no interview model". The interview is Core's prompt prose. |
| Recommendation and rationale | Partly supported | Suggestions carry `when` and `reason`, and tension findings offer options. There is no candidate-level rationale. |
| Offering discovery | Partly supported | The offering lists packs by id, name and version. A catalog is planned. |
| Contextual guidance resolution | Partly supported | Effective action context, with states and reasons. Context-scoped selection is left out. |

## Creeds, foundational values and value impacts

**Status: partly supported.**

- **Concepts exist.** *Value (charter)*: "Values make trade-offs visible; the
  agent surfaces them and never decides them silently. The numeric layer
  (interaction matrix, ranking) is not part of the model yet"
  (`docs/glossary/charter/README.md`, "Value (charter)"). *Value impact* is an
  artifact's `impacts` list, `{value, strength, rationale}`. *Creed (project)*:
  "prose telling agents the intent, plus value weights with rationales"
  (`docs/glossary/governance/README.md`). *Ethos* is a profile's own.
- **Rulings exist.** Charter ADR-0014 decides which kinds carry values (D-1) and how
  the creed is captured (D-4). ADR-0028 says `tension` is "authored, never
  derived from the value impacts", and leaves representation undecided; Charter ADR-0045 later settled it for
  `tension`, and the `impacts` list remains unrepresented.
- **Representation is absent.** The pack and charter contracts have no
  `impacts`, value-set or creed field. The edge field `impacts` was retired
  (`contracts/packs/CHANGELOG.md`), and `docs/plans/triage-2026-11-02.md`
  records "Value-set kind not built" and "Creed section still unbuilt".
  *packs*: there is no creed or value artifact. The nearest thing is
  `principles` on paradigms and styleguides.
- **A tension with the proposal.** Charter ADR-0014 D-4 specifies the creed interview
  as "a plain budget form: … 100 points to distribute, a rationale per value,
  and the provenance of each weight (`operator`,
  `model-suggested-operator-confirmed` or `default`)". The proposal asks that
  values not be reduced "to a simplistic numerical ranking". A weighted budget
  with rationale is not necessarily a ranking, but the two need reconciling
  ([question CQ-3](./questions-and-approaches.md#questions)). Charter ADR-0014 notes
  that D-6 (the asymmetric matrix pair) stays open in core's design.
- **Something to reuse.** D-4's per-weight provenance is the only existing
  model of **answer provenance**, and it already separates operator,
  model-suggested-then-confirmed and default. It is the obvious seed for the
  [answer kinds](./discovery-and-elicitation.md#kinds-of-answer).
- **Earlier research agrees.** Operation Rosetta R8: "values make trade-offs
  visible but never decide them"; creed and value impact were concepts only
  ([R8](https://github.com/open-kitty/wayfinder/blob/b5638e8/docs/research/operation-rosetta/r8-creeds-values-judgement.md)).

## Paradigms and applicability

**Status: partly supported.**

- A *Paradigm* "has no rules of its own … it is adopted, neither followed nor
  used" (glossary, "Paradigm"; the *paradigm test* follows it). Its schema is
  `id, name, summary, principles`, besides its schema version
  (`contracts/charter/schemas/Paradigm.yaml`;
  ADR-0067), with no applicability field. *packs*: all 12 paradigms use exactly
  these fields, and applicability appears only in summary prose.
- **Applicability today:**
  - `applies_to_languages` on tactic, styleguide, toolguide, procedure and
    agent profile, applied "at read only"
    (`docs/architecture/resolution-model.md`). A required artifact is in force
    "whatever the language filter says".
  - A free-string `scope` on directives and styleguides.
  - Glossary `applies_to {paths, languages, stacks}`, "advisory: no read filters
    by it" (`contracts/charter/schemas/GlossaryAppliesTo.yaml`).
  - Step preconditions on mission types.
- **Open in Charter:** "Paradigm misfits" and "Paradigms with no references:
  whether … valid as pure orientation"
  (`docs/context/conceptual-model.md`, open questions).
- **Relevance.** Of the existing kinds, paradigms come closest to the
  proposal's "ways of working that support intentions". Each already explains
  *why* a set of guidance belongs together. What is missing is any statement of
  when it fits, what it assumes and what it trades away.

## Glossary contexts and contextual terminology

**Status: supported.** Charter does not use the word "lexicon". Its terms are
*Glossary context* and *Term (glossary)*.

- A glossary context is "a ubiquitous-language bounded context authored as a
  pack artifact of kind `glossary`", with terms addressed as
  `term:<context>/<term>` (glossary; ADR-0049). Terms carry `status`,
  `aliases`, `avoid` and `see_also`.
- Scope comes from the pack level, and the same name in two contexts "is two
  terms, and is no conflict" (ADR-0049). A context overrides across levels
  whole (ADR-0076). The pack glossary is "the only authored source of
  vocabulary" (ADR-0049).
- Vocabulary is read per activation (`/activations/{id}/vocabulary/…`,
  ADR-0076).
- *packs*: four glossary contexts. The core one has about 302 terms, and the QA
  glossary notes that it is "not delivered into any dispatched agent's context
  today".
- **Relevance.** Stable term ids are a natural candidate for the proposal's
  "stable semantic identifiers for questions and answers"
  ([discovery and elicitation](./discovery-and-elicitation.md#composable-interview-fragments)).
  Rosetta R7 inferred that no decided statement says of how a definition reaches an agent's prompt.
  That gap is still unresolved.

## Charter Reference Graph relationships

**Status: supported. Pack-level conflict is absent.**

- Relations: `requires, suggests, applies, scope, vocabulary, instantiates,
  refines, specializes_from, enhances, overrides, reconciles_tension, rejects,
  tension` (`contracts/charter/schemas/Relation.yaml`). `impacts`, `replaces`
  and `delegates_to` are retired. `supports` is "candidate, undecided as a
  relation name" (`docs/architecture/logical-model.md`).
- `suggests` edges carry `when` and `reason`. *packs*: 475 edges carry a
  condition and 711 a reason. A suggestion reaches the reader as
  `EffectiveArtifact.suggestion {when, reason}`, "so the agent decides when it
  applies" (`contracts/charter/schemas/EffectiveArtifactSuggestion.yaml`).
- `tension` is authored, "no walk, cascade or reach follows it"
  (`contracts/charter/schemas/Relation.yaml`), and its findings offer `reconcile` or `deactivate_one_side` but "never refuse"
  (ADR-0045).
- **Absent:** "complements" and "conflicts" between packs. Same-id collisions
  are settled by level order or by `overrides`, and siblings are refused with
  `pack_sibling_conflict`.
- **Unresolved:**
  - The definitions of `applies` disagree between the glossary and the
    logical model.
  - *packs*: the foundation glossary marks `in_tension_with` deprecated in
    favour of `impacts`. The contract lists `tension`, and the packs author
    `relation: tension`.
- **Relevance.** The proposal's "required, complementary or conflicting
  guidance" maps onto `requires`, `suggests` (with its condition) and
  `tension`/`rejects` at artifact level. It does not map at pack level.

## Pack metadata, presets and composition

**Status: partly supported.**

- **Pack descriptor.** Its fields are `schema_version, pack_id, pack_version,
  parent_pack, name, pack_level, depends_on, overrides, requires_core,
  pack_drg, mutability_policy, fallback_profile`, and the schema is closed
  (`contracts/packs/schemas/pack-descriptor.schema.json`). The offering serves
  only `packId, descriptorPackId, level, name, version, dependsOn`
  (`OfferingPack.yaml`).
- *packs*: "The README preamble holds only the description, because the
  generated pack page takes its Purpose from it" (*packs* ADR 2026-11-19-1).
  README sections such as "Who opts in", "Not covered" and "Known limitations"
  are free-form, and they differ between packs. "Who opts in" for Python reads
  "Python teams."
- **None of the proposal's dimensions exist as data:** purpose, supported
  values, applicability, assumptions, technical considerations, trade-offs,
  composition, configurable preferences. Some exist as README prose.
- **Presets.** A preset is `id, description, activated_<kind>` with optional
  `must_have`. It is "a governor … and a convenience" (glossary, "Activation
  preset"). *packs*: eight presets. None is for documentation or other
  non-software work, and none carries a setting. The roadmap plans compound
  stacks as presets (*packs* `docs/plans/roadmap.md`).
- **Composition.** `depends_on` closure, `parent_pack` lineage, levels
  `built-in < org < project` ("the level that applies wins … replaces the
  others whole", `docs/architecture/resolution-model.md`), and sibling conflicts refused unless an `overrides` entry
  settles them (ADR-0048, ADR-0053). The composition rules carry eleven
  "⚠ Unclear" markers (`docs/architecture/composition-and-activation-rules.md`).
- **Relevance.** Self-description could extend the descriptor, or live as
  authored content with a schema of its own. The descriptor is deliberately
  closed and prose-free, which is a design choice the session should respect or
  revisit explicitly ([CQ-1](./questions-and-approaches.md#questions)).

## Active Charter semantics

**Status: partly supported, with unresolved points.**

- *Active charter*: "One active charter per project … local `activation.yaml`
  is the source of truth, written through to the service" (glossary; ADR-0033).
  "The hosted side never changes a project's charter on its own: an admin
  proposes, and the project's update is the acknowledgement" (ADR-0033,
  decision 3).
- **No candidate state.** No persisted proposed, staged or draft activation
  exists, and there is no dry-run. Each write "computes the whole new document
  … judges it, and stores it by one compare-and-set"
  (`docs/architecture/resolution-model.md`). "Admin proposes a change" is listed
  as missing (`docs/context/user-journeys/10-host-centrally.md`).
- **Adoption is not a distinct operation.** A paradigm is "adopted", an
  upgrade is adopted by re-registering, and "activating the mission type is the
  consent" (`docs/context/conceptual-model.md`). Adoption and activation are
  one write.
- **Provenance.** Per-entry provenance and `appliedPresets` are left out
  (ADR-0020). Rosetta R9 found that activation "records what was chosen,
  never who chose it". `revision` is a hash of the configuration.
  `governanceFingerprint` is "experimental … not the final semantics"
  (`docs/plans/first-light.md`).
- **Unresolved:**
  - Open-questions row 35 asks whether a pack update should change the
    guidance in force without explicit adoption (`docs/plans/open-questions.md`).
  - ADR-0033 makes the local file the source of truth with write-through. The
    Architect's direction says "The Charter service is authoritative"
    ([direction](../../context/architect-direction-2026-12-01-wayfinder-and-charter.md),
    section 2). This reconciliation item is already raised
    ([D-13](../open-decisions.md)) and is not settled here.
- **Relevance.** This is the main gap for the proposal. A candidate Charter
  "must be inspectable without becoming operationally active" (brief, C), and
  today composing *is* activating. The trial showed the consequence
  ([research correlation](./research-correlation.md)).

## Organisational requirements and integrity constraints

**Status: supported.**

- *Requirement*: "authored as a preset … A prohibition is a requirement phrased
  inversely" (glossary; ADR-0031). *Integrity level*: `open`, `extendable` or
  `locked`; "anyone below may tighten it, never loosen it". `policy.yaml`
  holds `kind_defaults` and `artifacts` (ADR-0063), and later `role_pins`
  (`contracts/packs/schemas/policy.schema.json`; ADR-0078).
- Refusals include `artifact_required`, `artifact_locked`,
  `governance_policy_violation`, `override_not_permitted` and
  `pack_sibling_conflict` (`contracts/charter/schemas/CharterRefusalCode.yaml`).
  "Guards fail closed" (ADR-0054).
- The retired `org-charter.yaml` carried `interview_defaults`, which was
  dropped because "the service has no interview model"
  (`docs/guides/enforce-org-presets.md`).
- **Relevance.** The proposal's "applicable organisational constraints" are
  already a coherent concept. An interview can show them as constraints, but
  it cannot answer them away.

## Interview and preference capture

**Status: absent in the service.**

- ADR-0020: "Core owns the interview." The service has no interview model, and
  no model of unanswered or default answers.
- *packs*: the interview is prompt prose in the software-dev charter step
  (`packs/foundation/missions/software-dev/steps/charter.prompt.md`). Glossary
  entries exist for *decision-moment* ("a choice point in an interview flow")
  and *charter-interview*, and anti-patterns exist for `over-interviewing` and
  `batch-questioning`. No question-definition kind exists.
- ADR-0014 D-4 rules out an authored question bank for the creed: "No authored
  question bank". This bears directly on pack-contributed interview fragments
  ([CQ-2](./questions-and-approaches.md#questions)).

## Recommendation and rationale

**Status: partly supported.** Artifact-level suggestions with `when` and
`reason`, tension findings with options, and model routing (ADR-0080) exist.
Nothing explains a *candidate Charter* as a whole: why this composition, which
alternatives were set aside, and which choices remain open.

## Offering discovery

**Status: partly supported.** The offering lists packs by identity. *packs*:
the vision is that "every pack is discoverable", with "the single place to
find, compare, and pull a pack"; a catalog proposal and its shape are on the
"Next" horizon. "Charter authoring that selects packs" is rated "Partially
exists" (*packs* `docs/research/blockers-and-core-dependencies.md`).

## Contextual guidance resolution

**Status: partly supported.** The *Activation context* covers project, mission
type, step and work context. The effective action context reports states and
reasons (`appliesThrough` `action`, `mission_type` or `project`). Context-scoped
selection was left out (ADR-0020). The resolve payload shape is open.
Contextual resolution happens after adoption and activation, so it is outside
the composition question, except that it must never read a candidate.

## What this suggests

These are options for the session, not conclusions:

- **Reuse the existing concepts.**
  - Paradigms are the closest existing carrier of "ways of working".
  - Values and creed are the place for "supported values". Their
    representation is still open in Charter.
  - Glossary term ids could serve as stable semantic ids.
  - Requirements and integrity levels already model organisational
    constraints.
  - Conditional `suggests` with a reason is the seed of explained
    recommendations.
  - ADR-0014 D-4's provenance values are the seed of answer provenance.
- **New concepts would be needed** for:
  - self-description beyond a README;
  - an interview definition;
  - answers with explicit unanswered states;
  - a candidate Charter that is not in force;
  - adoption as an act distinct from activation, and recorded as one.
