---
okf_version: "0.2"
title: "Keystone dispositions D1 to D4: domain architecture lens"
description: "Whether D1 to D4 cohere with the intended architecture: aggregate roots, classifications, ownership and dependencies between domains. Evidence."
doc_status: draft
updated: 2026-12-20T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, keystone]
related:
  - research
  - research/keystone-dispositions-2026-12
---

# Domain architecture lens — Keystone dispositions D1–D4

*Research evidence, 20 December 2026. The report of one delegate of the
Keystone D1 to D4 squad (Domain architecture lens, profile architect-alphonso), kept as it was returned,
except for the front matter and this note. The delegate was started by the coordinating session with a written
brief and is not independent of it (same session, same model family). Paths
under `/home/user` and `/tmp` are in the research container. The
coordinating session's reading of it, which claims it checked for itself, and
the disposition of each finding are on the
[findings page](../README.md).*

Lens: domain. Profile: `architect-alphonso`. Pins: Wayfinder `27dbf98`, Charter `888043014` (Keystone pinned `2a2fba2`/`64f2002`), Open Packs `7965ea64`. I did everything read-only. I wrote only this file.

Numbering: the commission's D1–D4 are written **D1–D4**. Keystone's own open-decision table (§9) is written **KD1–KD13**. The two sets overlap: D1≈KD1, D2⊂KD2, D3≈KD3, D4≈KD4. KD5–KD13 are still being decided, and that includes **KD12 (combination rule)**, which bears directly on D3 (see F6).

## 1. Profile loaded and what I applied

- **Loaded:** `spec-kitty agent profile show architect-alphonso` (rc9) and `spec-kitty charter context --action research --profile architect-alphonso`, both run inside `/home/user/wayfinder`.
- **Initialisation applied:** design and evaluate architecture, write no code. Primary focus: component boundaries.
- **Avoidance boundary kept:** no implementation and no project management.
- **Directives applied:**
  - 001 architectural integrity
  - 003 decision documentation
  - 031 context-aware design
  - 032 conceptual alignment
  - 044 canonical sources and unification
  - 056 purpose before proxy, which takes precedence under Wayfinder's AGENTS.md
  - 053, the choice of unit of work: this is a squad lens inside a commissioned research op, so no Op of my own was opened
- **Directives not applicable to a read-only review:** 041, 043, 051.
- **Tactic used:** `dependency-hygiene`, read here as the dependencies between domains.
- **Charter context diagnostics:** none configured, so the catalogue defaults applied.
- **Evidence rules:**
  - Core is used as evidence only.
  - Research pages are used as evidence, not guidance.
  - Every claim below is marked **Fact** (I read it myself) or **Interp.** (my reading).

## 2. Findings

**F1 [HIGH] — D3 retires the only thing that decides cross-pack precedence today. It removes it and does not replace it, and the decided guarantee survives on a different carrier.**
- Charter evidence:
  - `charter@888043014:docs/adr/0053-operator-rulings-on-the-pack-ecosystem-open-questions.md:120`: "Across levels the layer merge applies (project over org over built-in)".
  - ADR-0059 D3: the whole artifact is overridden.
  - The contract reports provenance as "packId and level" and names a "winning pack" (`contracts/charter/paths/activations_activationId_artifacts.yaml:10,30`). **Fact.**
- This is a classification that "intrinsically determines precedence", which D3 forbids.
- The decided guarantee that levels help to realise: "A project-level preference cannot silently relax an applicable organisational obligation" (`wayfinder@27dbf98:docs/architecture/domain/contextual-governance.md`, "Establishing what applies", Clear Deck §2.5). **Fact.**
- Mutability locks do **not** depend on level. `charter:docs/adr/0063-pack-mutability-policy-file.md` D3: "the highest level any pack along the closure declares … whatever the closure's order". **Fact.** ADR-0012/0063 "levels" are *mutability* levels (open/extendable/locked). They are not pack levels. Keystone K19 runs the two together. **Interp.**
- **If levels stop deciding precedence, what decides it?** Wayfinder already answers. "Force is a property of the item and of the authority behind it, not of where it sits among the contexts" (`contextual-governance.md:260`, "Rules of combination"). "Whoever adopted an expectation in a context answers for its force there" (`guarantees.md:315`). The answer-on-what-applies row gives "Force: whoever adopted the item" (`information-ownership.md:74`). **Fact.**
- So, inside one established arrangement, precedence comes from:
  1. what the establisher adopted;
  2. explicit authored relations (`overrides`, `depends_on`);
  3. each item's force and its order-independent lock;
  4. combination rule 5: two binding items that collide with no `overrides` settling them are "not established" and are referred. Charter's `pack_sibling_conflict` refusal already does this inside one level. **Interp.**
- **Recommendation:** under D3, do not invent a replacement ordering. Retire the implicit cross-level layer merge. Extend the existing within-level rule ("unique except where an explicit `overrides` replaces it") to every pack in the closure. This is removal, not replacement. Record in Wayfinder that the Clear Deck §2.5 guarantee is carried by declared locks plus authority over the arrangement (ADR-0087 A2/A3), not by pack origin.

**F2 [HIGH] — D2 together with D3 narrows where the "organisational obligation" guarantee holds. This should be stated, not left for readers to discover.**
- D2 gives Charter no organisational hierarchy and makes propagation "future organisational capabilities … not prerequisites". **Fact.**
- With no levels and no hierarchy, Charter can guarantee non-relaxation only **within one activation**: a lock in an adopted pack cannot be overridden or deactivated.
- **Across activations** (organisation to project), the guarantee is carried only by who holds the A2 token. A project establisher with A2 can leave out the organisation's pack. That act is authorised and appears in revision history, so it is not *silent*. But Charter cannot know an organisational obligation existed. **Interp.**
- This is consistent with "Charter establishes *which* expectations apply; the authority behind an expectation stays with whoever adopted it" (`contextual-governance.md`, "Three responsibilities"). It is consistent with "must not become a universal organisational authority service" (`charter-domain.md`, "What Charter answers for"). It is also consistent with Keystone K1's warning against a publisher floor.
- **Recommendation:** have the Architect confirm that Clear Deck §2.5 is satisfied for now by:
  - (a) within-arrangement locks;
  - (b) organisational authority exercised outside Charter over who may establish.

  If confirmed, record it as a qualification on `contextual-governance.md`, "Establishing what applies". This is a question for judgement, not a defect.

**F3 [HIGH] — D1 answers the Charter half of the "Decision required" in "The contracts Core adapts to". It picks a refined form of the alternative Wayfinder did *not* recommend. The Events half stays open.**
- `wayfinder:docs/plans/open-decisions.md`, "The contracts Core adapts to", asks: "Whether the Charter service's design is the intended Charter contract that Core adapts to, and where that contract is described". It recommends the *second* alternative: decide, before the first integration relies on it, whether the contract is sufficiently described. **Fact.**
- D1 chooses the *first* alternative: the published contract, held in Charter's repository, with no central schema repository. **Interp.**
- D1 removes that alternative's stated downside ("Differences are then all Core's to close, whether or not that was meant") by adding "remediate Charter rather than introduce compensatory machinery in Core". **Interp.**
- D1 is consistent with ADR-0006 §1, "A component owns its technical contract. A domain responsibility owns the semantic meaning". It is consistent with ADR-0004's existing line "Adapting is not blind compliance" (`charter-domain.md`, "Authority and local copies"). **Fact.**
- It qualifies ADR-0004's title word "*intended*". Reading after D1: Core adapts to the *supported published* contract. The intended architecture steers Charter's remediation of that contract. It does not steer a second contract that Core targets. **Interp.**
- **Recommendation:**
  - Record D1 as closing the Charter half of that entry. Keep the Events half, which is untouched by D1.
  - Add a pointer note to ADR-0004 and ADR-0006. Per ADR-0001 the note needs the Architect's instruction; do not add it on own initiative.
  - Update the glossary's "Charter service" row and `charter-domain.md:703` ("The standing of the existing service as that contract is an open decision").

**F4 [MEDIUM] — D1 needs a boundary between "compensatory machinery" and the responsibilities Wayfinder gives to consumers.**
- Wayfinder gives consumers these responsibilities: adherence, application, verification, enforcement "for now"; presentation and progressive disclosure; optional local copies for discrepancy detection; and the I-1 recorded consumed definition (`charter-domain.md`, "What Charter answers for"; ADR-0007 I-1). **Fact.**
- Forward Bearings §1: Core owns "the safety of its own filesystem operations. This does not confer responsibility for validating Charter's domain model" (`docs/context/architect-disposition-2026-12-20-forward-bearings.md`). **Fact.**
- **Recommendation:** define compensatory machinery as **a consumer re-deriving, validating or substituting a meaning Charter owns** (for example resolution, standing, combination, or pack validity). Allocated consumer duties are excluded. Without this definition D1 could be read as forbidding Core's legitimate fail-closed handling. **Interp.**

**F5 [MEDIUM] — D2 settles DA-22 in part and moves the "unambiguous authoritative provider" guarantee onto the consumer. That leans on KD7, which is still open.**
- Wayfinder evidence:
  - DA-22 (`docs/research/cartography/questions.md`, "DA-22 Selection, activation and their cardinality") asks whether activation is per project or narrower.
  - `charter-domain.md:644` leaves "Whether a context narrower than a project has an activation of its own" to solution design.
  - Q4 requires "each project must have an unambiguous authoritative governance provider" (`charter-domain.md:674`). **Fact.**
- D2 settles part of this. An activation identifies an arrangement. Projects map to activations many-to-one or one-to-one, at the consumer's choice. Charter does not model projects. **Interp.**
- Charter's glossary claim "One active charter per project" (`charter:docs/glossary/charter/README.md:60`) is therefore a claim Charter cannot check. It should be retired or restated as a consumer convention. **Interp.**
- The Q4 guarantee then lives in the consumer's binding of project to activation id, which ADR-0007 §3 already calls the "established provider". That binding is Keystone KD7 ("Who owns the workspace pointer schema"), which is still being decided. **Fact.**
- **Recommendation:** state in Wayfinder that, under D2, Q4 is a consumer-side guarantee carried by the project's binding to one activation. Do not decide KD7. Do flag that D2 makes KD7 the place where Q4 is honoured.

**F6 [MEDIUM] — D3 overlaps KD12, which is still being decided.**
- KD12 asks whether "whole-artifact override, highest level wins" is accepted as the first realisation of Wayfinder's candidate rules (keystone §9). **Fact.**
- D3 already forbids "highest *pack* level wins". **Interp.**
- **Recommendation:** the squad should say plainly that D3 removes the *pack-level* half of KD12. Whole-artifact override (ADR-0059 D3) and the correspondence to Wayfinder's six candidate rules remain open under KD12. This avoids assuming how KD12 comes out while still not preserving what D3 retires.

**F7 [MEDIUM] — D2's rationale ("availability is not adoption") is in tension with live governance when a pack is replaced (journey 6).**
- Charter's live-governance rule: "a pack update applies at once, unless the active charter pins a version" (`charter:docs/adr/0085-*.md`). **Fact.**
- Wayfinder's reading:
  - "Live adoption is the default. Which revision is in force … is a governance decision" (`charter-domain.md`, "Evolution and applicability", **Candidate**).
  - "Live governance remains the intended direction" (Decided, 1 Dec). **Fact.**
- Under that default, an A1 replacement implicitly adopts the new revision for every unpinned activation. Avoiding implicit adoption requires a pin, and a pin requires the earlier revision to stay held. Charter reports `pinNotHeld` when it is not. **Interp.**
- **Recommendation:** do not read D2's rationale as overturning live governance. Record that "without implicitly adopting" is achieved by the establisher's revision choice (a pin). Ask the provisioning lens whether whole-pack replacement (ADR-0065) keeps the pinned revision retrievable.

**F8 [MEDIUM] — D2 fits the realised consultation well. Its usefulness depends on Open Packs authoring applicability conditions.**
- `charter:docs/adr/0088-*.md` D1 already does this:
  - `GET /activations/{activationId}/context`, with every dimension optional;
  - `env` facets "the closure declares", so the vocabulary comes from the material and there is no universal schema;
  - an unknown facet is refused (`contracts/charter/parameters/EnvQuery.yaml:10`, `environment_facet_unknown`).

  This keeps "could not ask is never nothing applies". **Fact.**
- Open Door evidence, cited by Wayfinder (`open-decisions.md`, "Whether activities qualify scope through authored relationships"): the activity facet is "declared and rarely written". Directives in the minimal preset are scoped to recipe steps. **Fact.**
- **Recommendation:** the consequence falls on Open Packs, not Charter. Journey 3 needs authored conditions on items. Keep the "conditions only" recommendation.

**F9 [MEDIUM] — D2 gives a basis for not adding aggregate roots. Use it on Keystone K8.**
- D2 rationale: distinctions "do not necessarily warrant separate … persistence stages or aggregate roots". **Fact.**
- Wayfinder's five standings are "not lifecycle states" and prescribe no storage model (`charter-domain.md`, "Offering, selection and activation"). **Fact.**
- Consequences:
  - The "proposal" state Keystone K8 calls homeless does not need a Charter aggregate. It may be a client-held candidate (CQ-4 options).
  - An A3 `select` is an establishing act by an authorised holder. That is acceptable, provided A3's scope is recorded as establishment authority. **Interp.**
- **Recommendation:**
  - Close K8's "no proposal state" as *not a defect* under D2.
  - Keep K8's glossary mapping. Charter's glossary has no "Established" entry.
  - Answer "context binding" through F5.

**F10 [MEDIUM] — D4: keep aggregate roots to the authority boundaries.**
- ADR-0087 separates A1 publication (packs) from A2/A3 establishment (activations) and A4 consultation. **Fact.**
- Domain-coherent roots are therefore **Pack** (A1) and **Activation** (A2/A3). Everything else falls into one of three groups:
  - contained, authored artefacts: `/packs/{id}/…`;
  - effective projections scoped to an activation: `/activations/{id}/…`, including mission types and the consultation answer;
  - not Charter's at all: project, context, organisation. **Interp.**
- **Recommendation:**
  - Do not add `/charters`, `/selections`, `/contexts` or `/offering/{x}` as roots that duplicate these.
  - Treat a consultation as a query on an activation, not a stored resource.
  - D4's "authored vs effective" distinction is exactly pack-scoped vs activation-scoped.
  - Pack paths must carry no level segment. None do today (**Fact**, `contracts/charter/paths/`).

**F11 [MEDIUM] — D3 also removes level-gated dependency eligibility and storage. Wayfinder already decided the substance.**
- Pack level currently gates three things. **Fact.**
  - Dependency: `charter:docs/architecture/descriptors.md:86`, "A pack may depend only on packs at its own level or one nearer built-in".
  - Lineage: `parent_pack`.
  - Writability: ADR-0065 D3, "built-in is read-only (409)".
- Open Packs labels pack level for compose mechanics, not ownership. Packs `java`, `go` and `internal` are labelled `org` though none belongs to an adopter organisation. `foundation` is `built-in`, and ADR-0065 D3 refuses to register a built-in pack through the API: the #773 crux (`open-packs@7965ea64:packs/*/pack.yaml`). **Fact.**
- Wayfinder already decided "Project-local intellectual collections use the same Pack concept" (`docs/context/architect-direction-2026-12-14-cartographers-compass.md`, Supplement §2). The glossary "Pack" row (`glossary.md:204`) records this. **Fact.**
- A1 already carries authority over publication independently of level. **Fact.**
- **Recommendation:**
  - Writability comes from A1 scope.
  - Dependency eligibility comes from the declared `depends_on` plus acyclicity.
  - Retire the level-based rules. Do not replace them.
  - `pack_level` may stay as an optional descriptive label, or be dropped.

**F12 [LOW] — D4's `/activations/{id}/mission-types/{slug}` example is consistent with Wayfinder, provided it is an effective representation.**
- Wayfinder: a Mission Type is an advisory recipe and "must not be prerequisites for governance resolution" (`charter-domain.md`, "Consulting a Charter"). **Fact.**
- The overlapping mission-keyed action context (ADR-0018) against the consultation context (ADR-0088) is D4's "overlapping consultation operations". That belongs to the contract lens. **Interp.**

### Wayfinder records D1–D4 contradict or qualify (proposed reconciliation; Architect approval needed per ADR-0001)

| Record | Effect |
|---|---|
| `docs/plans/open-decisions.md`, "The contracts Core adapts to" | Charter half answered by D1 (F3). |
| ADR-0004 (title "intended") and ADR-0006 §4 table | Qualified: pointer notes (F3). |
| `charter-domain.md:703`; glossary "Charter service" | "Open decision" wording is overtaken (F3). |
| `charter-domain.md:644`; DA-22; glossary "Active Charter" / "where definitions disagree" | Cardinality is the consumer's; Charter does not model projects (F5). |
| `contextual-governance.md`, "Rules of combination" ("Layers that may tighten…", line 273) | Unchanged in substance. Add that pack origin is not a layer (F1). |
| `contextual-governance.md`, "Establishing what applies" (Clear Deck §2.5) | Qualify where the guarantee holds (F2). |
| `charter-domain.md`, "Evolution and applicability" | Unchanged. Record that D2's rationale does not override the live default (F7). |
| `open-decisions.md`, "Provisioning the foundation pack" (B5: "Review the rationale behind ADR-0065 D3 and #773") | Answered in direction by D3 (F11). |

No record is contradicted outright. D1–D4 consolidate decided direction more than they reverse it. **Interp.**

## 3. Where this lens does not apply

- Route collisions and generated-client failures (K4, K7, #796) are the contract lens's.
- Whether removing levels breaks validators or tests, and what replacing a pack does to storage, is the provisioning lens's.
- I did not trace each `pack_level` use. 1,002 matches in `contracts/` and `service/` are counted only.
- D4's REST style and the `/meta` convention are technical-contract matters for Charter under ADR-0006. The domain lens has no standing to prescribe them.
- I found no domain argument against D1's "no central schema repository". ADR-0006 already implies it.
- D2's illustrative context examples are not a schema. I found nothing that needs one.

## 4. Representative journeys (§7)

1. **Register and apply published material to a project — strained.** Registering the foundation pack (`built-in`) is refused by ADR-0065 D3, which is exactly what D3 retires. A first establishment from a prepared arrangement is still open (who offers it).
2. **Two activations over shared offerings — coherent.** Activations are separate documents over shared registered packs. D2 says exactly this.
3. **Docs vs implementation guidance under one activation — coherent architecturally, strained in the material (F8).** The `env` activity facet exists. Open Packs rarely authors conditions against it.
4. **Discover a pack, inspect its metadata, retrieve an artefact — coherent.** Pack is a root. Artefacts are contained. `/meta` is optional.
5. **Effective governance without Core — coherent in domain terms.** ADR-0088 is service-only. Wayfinder K-1 makes reading without establishment a complete use. Contract defects are the other lens's.
6. **Replace a read-only offering without implicit adoption — strained (F7).** It is achievable only by a pin and a retained earlier revision. "Read-only" must become A1 scope, not `built-in` (F11).
7. **Consume a new contract without compensatory Core machinery — coherent once F4 defines what counts as "compensatory".**

## 5. Retirement, missing guarantees, questions

**Candidates for retirement** (each is a removal; none needs a replacement):
- the implicit cross-level layer merge (ADR-0053 d6, "project over org over built-in");
- `pack_level` as a gate on dependency, lineage, writability and storage root;
- ADR-0065 D3's built-in refusal, replaced by A1 scope that already exists;
- "level" in provenance, replaced by pack id plus the relation that put the version in force;
- Charter's glossary "One active charter per project".

**Genuine missing guarantees:**
- An explicit statement of where Clear Deck §2.5 holds when there are no levels and no organisational hierarchy (F2).
- The retention of pinned revisions across whole-pack replacement (F7), to be verified by the provisioning lens.

The commission rules out new machinery, and neither of these needs any.

**Questions for architectural judgement:**
- Q1. Is §2.5 satisfied by locks within an arrangement plus organisational authority outside Charter over A2 (F2)?
- Q2. Does D1 close the Charter half of "The contracts Core adapts to", and may the ADR-0004 and ADR-0006 pointer notes be added (F3)?
- Q3. Is an A3 selection an act of establishment, which would dissolve K8's proposal-state gap (F9)?
- Q4. Does D3 settle the pack-level half of KD12, leaving whole-artifact override open (F6)?
- Q5. Does D2's "availability is not adoption" extend to *revisions* of an adopted pack, or does the live default stand (F7)?

## 6. Verdict

D1–D4 are coherent with Wayfinder's intended architecture and mostly consolidate it:
- D1 resolves the long-open Charter half of "The contracts Core adapts to", consistently with ADR-0006.
- D2 matches the five standings, Charter's non-aggregator boundary and the realised ADR-0088 consultation.
- D3 applies a direction already decided on 14 December ("the same Pack concept").
- D4 fits an aggregate model of Pack and Activation that follows ADR-0087's authority boundaries.

The main domain risk is a quiet loss, not a contradiction. Pack levels are today the only thing that decides cross-pack precedence and realises "a project cannot silently relax an organisational obligation". Retiring them is right, but the record must say what carries those meanings afterwards:
- explicit `overrides` relations;
- order-independent locks;
- the adopter's establishment authority;
- referral of collisions as "not established".

Under D2, organisation-to-project propagation is explicitly future work and not a Charter guarantee. With F1, F2, F5 and F7 recorded, I recommend no reconsideration of any decision.
