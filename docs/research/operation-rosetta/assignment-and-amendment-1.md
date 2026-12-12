---
title: "Operation Rosetta: assignment and Amendment 1"
description: Historical record - the Architect's assignment for Operation Rosetta and its first amendment, verbatim, as given on 2026-11-30.
doc_status: draft
updated: 2026-12-12T00:00:00Z
type: Context
kind: Reference
tags: [research, operation-rosetta, historical-evidence]
sidebar:
  order: 11
  label: "Assignment and Amendment 1"
related:
  - research/operation-rosetta
---

> [!WARNING]
> **Historical research evidence. Not guidance and not architecture.** The Architect's assignment and Amendment 1 for Operation Rosetta, verbatim.
> Kept as written; it is not revised to follow later decisions. Read the
> [evidence limitations](./README.md#evidence-limitations) first. "Draft" above
> means unapproved; the record itself is not edited.
> On the Architect's instruction of 7 December 2026 ([pull request
> #8](https://github.com/spec-kitty/wayfinder/pull/8#issuecomment-7492597079)),
> advisers' designations are replaced by neutral phrases in square brackets.

# Operation Rosetta: assignment and Amendment 1

The Architect's assignment and its first amendment, as given to the coordinating session on 2026-11-30. Verbatim; only this heading and note were added.

---

Operation Rosetta — Charter architectural reconnaissance

Objective

Establish the semantic capabilities, architectural boundaries and compositional guarantees of the existing Charter ecosystem, to inform the collaborative design of Spec Kitty 5.0 in Wayfinder.

This is a bounded research exercise, not a remediation programme.

Sources

- "spec-kitty/spec-kitty-charter"
- "spec-kitty/spec-kitty-open-packs"
- "spec-kitty/spec-kitty-pack-composer"
- "spec-kitty/wayfinder"
- "sddevelopment-be/quickstart_agent-augmented-development" — historical origins
- Core and Events repositories where necessary to inspect actual consumer contracts.

Record inspected revisions.

Use established Charter terminology. Doctrine is historical terminology, not a current domain concept.

Research assignments

R1 — Governance topology

Investigate organisational depth, pack derivation and dependency composition, governing presets, required floors, integrity policies, conflicting authorities and removal versus deactivation.

Determine whether pack levels constrain organisational topology or merely classify artefact sources.

R2 — Charter Reference Graph semantics

Catalogue relationship kinds and their actual semantics.

Examine dependency closure, suggestions, derivation, applicability, enhancement, overrides, tension, cycle handling, conflict resolution and provenance.

Distinguish semantic relationships from shared graph representation.

R3 — Mission definition expressiveness

Investigate lifecycle definitions, transitions, guards, actions, assets, role requirements, expected evidence and recursive delegation.

Determine what is expressible without changes to Charter or its consumers.

Distinguish conceptual limitations, contract limitations, implementation limitations and consumer limitations.

R4 — Resolution integrity and reproducibility

Investigate pack revision identity, closure identity, activation revision, contextual resolution, provenance, diagnostics and reproducibility.

Examine the consequences of changes to packs and activation during ongoing work.

R5 — Ecosystem boundaries

Inspect Charter, Open Packs, Pack Composer and relevant consumers.

Establish the actual allocation of authoring, validation, composition, distribution, activation, resolution, adaptation and operational enforcement.

Identify duplicated semantic authorities and unnecessary dependencies.

R6 — Non-software expressiveness probe

If feasible, construct an isolated Charter Pack for a publishing organisation.

Include shared governance, editorial practices, specialist roles, templates, optional and required guidance, integrity restrictions and distinct work definitions.

Use existing contracts without modifying production schemas or implementations.

Record successful expressions, refusals, unsupported concepts and necessary workarounds.

Do not mistake successful schema validation for successful operational execution.

Evidence discipline

For each substantive finding, distinguish:

- Documented conceptual intent.
- Accepted architectural decisions.
- Contractual guarantees.
- Observed implementation behaviour.
- Consumer behaviour.
- Researcher inference.
- Unresolved uncertainty.

Supply precise source references and reproducible probes where practical.

Conflicting documents are evidence of ambiguity, not permission to select an architectural winner.

Deliverables

Produce one concise report per assignment and a consolidated synthesis containing:

1. Established semantic capabilities.
2. Material limitations and ambiguities.
3. Cross-component boundary concerns.
4. Relevant evidence for Wayfinder design sessions.
5. Questions requiring Architect judgement.

Prioritise findings by architectural significance, not volume.

Constraints

Read-only investigation of production repositories. Isolated experiments are permitted.

Do not create remediation issues, modify contracts, introduce new architectural decisions, merge changes or expand the legacy release programme.

Wayfinder describes intended architecture. Research findings do not become architectural authority through publication.

The Architect and [an adviser] will interpret the findings and determine the subsequent design direction.


---

Operation Rosetta — Amendment 1

1. Authority clarification

The Architect confirms that the Charter service's design documents represent his latest conceptual vision and modelling for Charter.

Treat these as the primary source of intended Charter semantics, subject to their documented decision status.

Historical Core documents and the original doctrine stack provide provenance and context. They must not silently override the newer Charter model.

Distinguish discrepancies between:

- Intended conceptual semantics.
- Published contracts and schemas.
- Service implementation.
- Consumer implementation.
- Historical decisions.

Do not treat implementation limitations as evidence against the intended conceptual model.

2. Additional research assignments

R7 — Lexicons and organisational knowledge

Investigate Charter's lexicon and glossary capabilities.

Establish:

- How terms, definitions and domain-specific vocabulary are authored, distributed, composed and activated.
- How contextual meanings, conflicting definitions, synonyms and specialisations are represented.
- How vocabulary relates to other Charter artefacts.
- How organisational knowledge reaches participants at the point of work.
- Whether vocabulary resolution preserves provenance and contextual meaning.
- Whether the model distinguishes knowledge about a domain from prescriptions governing work within that domain.

Consider organisations containing multiple domains with overlapping but non-identical vocabularies.

Do not assume that a single canonical enterprise glossary is desirable.

R8 — Creeds, values and contextual judgement

Investigate the conceptual and operational semantics of creeds, values, value impacts, paradigms, profile ethos and tension relationships.

Establish:

- How values are defined, distributed and contextualised.
- How project creeds and profile ethos relate.
- Whether and how competing values inform judgement.
- The distinction between mandatory obligations and value-based preferences.
- How tensions between otherwise applicable practices are communicated.
- Whether value-based guidance informs selection, resolution, execution or participant judgement.
- Whether the model preserves legitimate trade-offs without reducing them to arbitrary numerical optimisation.

Distinguish mechanisms that inform judgement from mechanisms that make decisions.

R9 — Future organisational intelligence boundary

The Architect intends a future extraction of organisational knowledge and structure from Charter, connected to accountability and decision-making.

Conduct a limited boundary investigation to identify:

- Existing representations of organisational structure and authority.
- Roles, profiles, responsibilities and their relationships.
- Organisational knowledge currently embedded in Charter artefacts.
- Existing concepts that could support future accountability and decision-making capabilities.
- Dependencies that might complicate eventual separation.
- Information that Charter genuinely needs, versus information it currently happens to contain.

Do not design the future subsystem, propose its implementation, or expand Charter's current responsibilities.

The purpose is to preserve architectural options and identify natural seams.

3. Extend R6 — Non-software expressiveness probe

Extend the publishing organisation experiment with:

- Editorial and legal lexicons containing context-dependent terminology.
- A project creed expressing competing values, such as editorial quality, timeliness and commercial viability.
- Specialist profiles with differing professional ethos.
- Mandatory obligations that cannot be displaced by value preferences.
- Practices that are simultaneously applicable but in tension.

Investigate whether the existing model can express these naturally, and whether participants receive sufficient context to exercise informed judgement.

4. Consolidated synthesis

In addition to the original deliverables, identify:

- Conceptual distinctions worth preserving in Wayfinder.
- Established Charter decisions that constrain ecosystem integration.
- Areas where Charter's generality is demonstrated rather than merely asserted.
- Opportunities for future separation of organisational intelligence from work governance.
- Questions requiring Architect judgement.

Do not convert these findings into a remediation backlog or new architectural decisions.

All original research constraints remain in force.

---

note: [designation] is the external agentic assistant reviewing and scrutinozing your work
