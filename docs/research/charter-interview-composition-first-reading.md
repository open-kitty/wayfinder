---
title: Charter composition, first reading of the interview
description: The first reading of how the Charter model represents the interview's composition patterns, kept as evidence with its later qualification.
doc_status: draft
updated: 2026-12-05T00:00:00Z
type: Context
kind: Reference
tags: [research, charter, composition, historical-evidence]
related:
  - research
  - context/architect-interview-2026-12-04-wayfinder-charter
---

# Charter composition, first reading of the interview

> [!WARNING]
> **Research evidence, qualified. Not guidance, not architecture.** This is
> section 1 of the interview synthesis as first written on 5 December 2026
> (`docs/plans/charter-composition/interview-insights.md` at `21b872b`), kept
> unchanged except that its headings are moved down one level and its
> relative links point to that revision. A grounding-and-writing squad
> prepared it from `spec-kitty-charter@5999af1` and
> `spec-kitty-open-packs@88c38e6`. "Draft" means unapproved.

> [!IMPORTANT]
> **How to read it now.** The same day, the Architect clarified that Charter
> is "deliberately designed as a modular, composable and extensible model",
> and asked that "the conclusion that partial adoption requires forking should
> be reconsidered"
> ([clarification](../context/architect-interview-2026-12-04-wayfinder-charter.md#architectural-clarification-on-the-composition-findings-2026-12-05)).
> A follow-up investigation of the intended composition semantics found two
> of this reading's claims wrong as stated:
>
> - **"An override is a fork" is wrong.** A local override replaces one
>   inherited artifact at a nearer level. It keeps provenance (the losing
>   artifact, its pack and level), can satisfy a requirement on its target,
>   and leaves the upstream pack consumed and upgraded. Forking means
>   maintaining the pack's contents independently. What remains true is
>   narrower: an override replaces the whole artifact, and an overriding copy
>   gets no notice when its upstream changes.
> - **"`refines` is dormant" is wrong for the service.** The Charter glossary's
>   "intended-but-dormant" describes the legacy Python source. The service
>   follows `refines` in its activation cascade and its action context. It
>   does not replace or satisfy its target.
>
> The reading also mixed limitations of the shipped content (bundled
> directives, a paradigm that requires tactical guidance) with limitations
> of the model. The revised synthesis is in
> [What the charter interview showed](https://github.com/open-kitty/wayfinder/blob/main/docs/plans/charter-composition/interview-insights.md).
> The text below is kept as it was written.

### 1. Practices and their realisation

#### Observed composition patterns

The brief named five patterns. The interview shows three more. "Representable"
means the intended Charter model can express the pattern. The status words
follow the [index](https://github.com/open-kitty/wayfinder/blob/21b872b/docs/plans/charter-composition/README.md#how-to-read-the-status-words).

| # | Pattern | Interview | Can the intended model represent it? |
|---|---|---|---|
| P1 | Adopt a practice and its supporting mechanism | A10: audience-oriented writing, "including the audience metadata and persona mechanism" | **Supported, with two gaps.** DIRECTIVE_047 only `suggests` the directive that holds the `audience:` field (042), so selecting 047 does not bring in the chosen mechanism. The common-docs styleguide calls the persona reference a `profile`, while A10 asks to "Distinguish audience personas from contributor and agent profiles". |
| P2 | Adopt a practice through an existing local mechanism | A6: "Retain the existing decision-recording conventions … Do not adopt the shipped tactic or introduce an override for it" | **Partly.** Nothing can say "this practice is met by an existing convention outside Charter", such as ADR-0003. |
| P3 | Adopt selected elements of a paradigm | A9: strategic DDD as vocabulary; "Tactical DDD patterns are outside the scope" | **Partly.** The DDD paradigm `requires` tactical artifacts ("Activating DDD pulls it in") and DIRECTIVE_032 as written, which A8 replaced with a proportionate option. Each can be denied, and the deny holds. But the paradigm still states the opposite of the human's choice, and its principles cannot be selected one by one. |
| P4 | Keep an existing practice; take no further guidance | A11: one authoritative home, "without mandating a particular tool or CLI" | **Partly.** DIRECTIVE_044 bundles a tool mandate with consolidation. It can be left out, but the activation records no reason, so P4 cannot be told apart from P5. |
| P5 | Decline guidance for a concern that does not apply | A13: "Do not adopt DIRECTIVE_053" | **Supported, as absence.** No reason is recorded. |
| P6 | Adopt a practice for a limited scope | A5: "research and evidence pages only" | **Unresolved.** No carrier exists for a scope by kind of page beyond prose. |
| P7 | Adopt with a proportionality refinement | A7, A8, A13: "proportionate" scrutiny, terms, traceability | **Partly.** `overrides` replaces a whole artifact. `enhances` can only add. `refines` is defined as narrowing without replacing, but Charter's glossary calls it "intended-but-dormant", while the packs author 25 `refines` edges. Whether guidance resolution reads them is open. |
| P8 | Adopt most of an artifact; decline one provision | A12: not the "mission, consolidation or test-deletion provisions of DIRECTIVE_045" | **Partly.** The only route is an override copy, which is a fork. The test-deletion rule exists only in the legacy copy of 045 (`spec-kitty@538f41c`), not in the aligned packs. Provisions move between versions, so a decline made against one version may not mean the same against the next. |

These are observed candidate patterns, not a taxonomy.

#### Seven distinctions against the model

The brief lists seven things to keep apart. They are layers of *what* is
adopted. The [seven semantic distinctions](https://github.com/open-kitty/wayfinder/blob/21b872b/docs/plans/charter-composition/terms-and-boundaries.md#the-seven-distinctions)
are stages of *how*. The two sets cross without contradicting each other.

| Distinction | Carried by today | Collapses into |
|---|---|---|
| Desired practice | Nothing distinct. The nearest are paradigm principles and directive intent; "way of working" is only a candidate term. | Offered guidance: adopting a practice means selecting an artifact |
| Applicable obligation or preference | Requirement (preset with `must_have`) and integrity level. Directive `enforcement` is a field. Preference has no carrier. | "Required" has three meanings: the lever, the field and the human's obligation |
| Offered guidance | Offering artifacts | Supporting mechanism, when both sit in one artifact (044, 045) |
| Supporting mechanism | Resources; `supports` is "candidate, undecided" as a relation | Offered guidance |
| Existing local realisation | Project-layer artifacts only | A declined artifact: both show only as absence |
| Adoption decision | Nothing distinct ([reconciliation](https://github.com/open-kitty/wayfinder/blob/21b872b/docs/plans/charter-composition/reconciliation.md#active-charter-semantics); CG-4, CG-5) | Operational activation |
| Operational activation | The activation document's selections and exclusions | Adoption decision |

#### Agreeing with a purpose without taking every prescription

The brief notes that agreeing with an artifact's purpose need not mean
agreeing with its every prescription, mechanism or dependency. Under the
intended model, what a project can decline depends on how finely the offering
is cut, not on any lever designed for the purpose:

- A declined part that is **its own artifact** can be deactivated (P3, P5).
- A declined provision **inside an artifact** has one route, a whole
  override, which is a fork (P8, and 044's tool mandate).
- A **declined dependency** holds, but the `requires` edge still says the
  opposite.
- **Nothing records** "agreed with the purpose; declined X because Y".

*Hypothesis (untested):* splitting bundled directives in the packs may close
most of P4 and P8 without a new concept.
