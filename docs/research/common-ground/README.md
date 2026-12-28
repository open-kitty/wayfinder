---
okf_version: "0.2"
title: "Operation Common Ground: research catalogue"
description: "Operation Common Ground's research catalogue: patterns, failure mechanisms, causal models, remediations, experiments and hypotheses. Research evidence, not guidance."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Hub
tags: [research, common-ground, patterns, anti-patterns, mechanisms, causal-models, experiments, catalogue]
related:
  - research
  - plans/research-programme
  - handbook/failure-patterns
  - handbook/reasoning-and-evidence
  - context/glossary
audience:
  - profile: architect
    guidance_text: What the undertakings have observed and proposed, each entry with its standing, evidence and counterexamples. Nothing here is decided; the questions reserved to you are at the end.
  - profile: software-engineer
    guidance_text: Research to consult when you investigate a failure or weigh a design, not rules for your work. Each entry's counterexamples sit beside its claims.
  - profile: kitty-maintainer
    guidance_text: Candidate explanations of how engineering practice turned against its purpose, with the evidence each rests on. A remediation here is a proposal, not an obligation.
agent:
  priority: 0.2
---

# Operation Common Ground: research catalogue

*Research evidence. Not architecture, not guidance and not a decision.*

Operation Common Ground records what the engineering undertakings of the Spec
Kitty ecosystem have learned along the way: candidate patterns and
anti-patterns, behavioural observations and failure mechanisms, candidate
explanations, remediation approaches, and experiments with their outcomes or
lack of one. This catalogue brings that record into Wayfinder and connects it
with Wayfinder's own investigations. The research programme calls the same
body "Emerging Patterns & Experiments".

## Standing

The catalogue is research. Its presence does not establish architectural
acceptance, governance, applicability or an obligation to implement anything
it proposes. "Do not commission remediation on the strength of the research
hypotheses alone"
([commission of 8 December 2026](../../context/architect-direction-2026-12-08-charter-cartography.md#intervention-horizons)).

The commission of 21 December asks for five concerns to be kept apart.
This catalogue holds only the first.

| | Concern | Where it lives |
|---|---|---|
| 1 | **Architectural research and observed failure mechanisms** | This catalogue, the other [research bodies](../README.md) and the [research programme](../../plans/research-programme.md) |
| 2 | **Accepted architectural direction** | Accepted [decision records](../../adr/README.md), the Architect's [rulings and directions](../../context/founding-sources.md), and statements marked Decided on the [architecture pages](../../architecture/README.md) |
| 3 | **Recommended architectural practices** | The [design handbook](../../handbook/README.md), including the [failure patterns](../../handbook/failure-patterns.md) |
| 4 | **Contextually applicable operational guidance** | Not in Wayfinder: Charter, Open Packs and each component's own repository, applied where it applies |
| 5 | **Established governance** | [ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md), the [ways of working](../../operations/ways-of-working.md) and [repository governance](../../operations/repository-governance.md) |

An entry can be related to all five. Some entries are already binding
somewhere else, as a directive or an accepted decision. The catalogue says
where, and links there. The binding comes from that source, not from this
page.

**Qualifications that recur.** They apply wherever the entries touch them:

- **Adoption is not efficacy.** That an owner adopted a practice does not
  show that it produced its intended benefit.
- **Commissioning is not efficacy.** "Outcomes pending; do not infer
  efficacy from commissioning" (transfer archive,
  `sources/pages/common-ground.md` § Intervention checkpoint).
- **Issue closure is not a resolved defect.**
- **Counts of different populations are not added or compared.** Deleted
  lines measure removal, not benefit
  ([research validation needed](./experiments-and-hypotheses.md#research-validation-needed)).
- **Same-model review is a structured self-check, not independent review.**

**Not operational context.** The catalogue lives in the repository's research
section, which is not published on the documentation site
([direction of 1 December 2026](../../context/architect-direction-2026-12-01-research-placement.md)).
It is meant to be read for architectural and investigative work. It is not
meant to be loaded into every agent's instructions. Where research bears on
how agents behave, the
[practice it points to](./remediations.md#constructive-practices-for-agent-behaviour-research-implications)
is described, not prescribed. Any change to operational guidance is for the
owners of that guidance to decide.

## The pages

| Page | What it holds |
|---|---|
| [Patterns and anti-patterns](./patterns-and-anti-patterns.md) | The capture convention, CG-PAT-001 to CG-PAT-015, and the patterns whose home is elsewhere |
| [Behavioural observations, failure mechanisms and causal models](./mechanisms-and-models.md) | CG-MEC-001 to CG-MEC-022 (mechanisms, behavioural observations and hypotheses) with their causal models, and later evidence for mechanisms defined elsewhere |
| [Remediation approaches and their trade-offs](./remediations.md) | CG-PRA-001 to CG-PRA-013, and the practices the research points to for agent behaviour, described, not prescribed |
| [Experiments, findings and open hypotheses](./experiments-and-hypotheses.md) | CG-EXP-001 to CG-EXP-010, findings of related investigations, CG-HYP-001 to CG-HYP-005, open questions and the claims still to be validated |
| [Sources, discrepancies and exclusions](./sources.md) | Where the catalogue comes from, how it cites, where sources disagree and what was left out |
| [Selected source excerpts](./evidence/excerpts.md) | Short passages of sources that are not otherwise public, kept as written apart from marked edits |

## How to read an entry

**Identifiers.** CG-PAT for a pattern or anti-pattern, CG-MEC for a
behavioural observation, a failure mechanism or a hypothesised mechanism,
CG-MOD for a causal model, CG-PRA for a remediation approach, CG-EXP for an
experiment and CG-HYP for a hypothesis or an interpretive lens not tied to
one mechanism. Each entry also states its kind, which says what its
evidence supports; where the kind and the family differ, the kind governs
and the identifier is kept stable.

**Whose identifiers.** CG-PAT-001 to CG-PAT-009 and CG-EXP-001 to
CG-EXP-007 come from the register. Every other identifier (CG-PAT-010 to
CG-PAT-014, CG-EXP-008 to CG-EXP-010, and every CG-MEC, CG-MOD, CG-PRA and
CG-HYP identifier) was assigned by this catalogue on 21 December 2026 and is
not the register's. If the register assigns identifiers of its own, the two
are different registers. CG-MEC-019 and CG-MEC-020 were added on
22 December 2026 on the Operator's ask, relayed to the research session of
[Operation Ancestral Debt](../operation-ancestral-debt-2026-12/README.md);
they are not the register's either. CG-PAT-015 was added the same day on
the Operator's yes, relayed by the dispatcher of the lab of
[the Architect's delegate] to the research session of
[Operation Clockwork's follow-up](../operation-clockwork-follow-up-2026-12/README.md);
it is not the register's. CG-MEC-021 and CG-MEC-022 were added on
28 December 2026 from a commission relayed on the Architect's authority
([research note](../constraint-aware-delivery-2026-12/README.md)); they are
not the register's.

**Standing.** Each entry has one of these:

| Standing | Meaning |
|---|---|
| **Candidate** | Recorded for inquiry. The default. |
| **Candidate (Operator asked for capture)** | A candidate the Operator asked to have recorded. Not a decision, and not a higher standing than Candidate. |
| **Adopted elsewhere** | Binding in a named source outside the catalogue, which the entry links. Adoption is not evidence that it works. |
| **Proposed**, **Not run**, **Outcome not recorded** | For experiments. |

**Statement labels.** Within an entry, each evidential statement is labelled:
**[Observation]** (seen in an artefact or a run; "reported" or "relayed" when
the source did not see it first-hand), **[Verified]** (corroborated or
reproduced, and by whom), **[Interpretation]**, **[Hypothesis]**,
**[Recommendation]** and **[Decision]** (only with a link to the record of who
decided). They refine Wayfinder's
[kinds of statement](../../handbook/reasoning-and-evidence.md#seven-kinds-of-statement)
and the research programme's
[evidence discipline](../../plans/research-programme.md#evidence-discipline).

**Counterexamples travel with claims.** Each entry keeps its counterexamples,
competing interpretations and source qualifications beside its claims. A
causal model is a candidate: seeing each link once does not show the loop.

**People.** Persons are named by role, as elsewhere in Wayfinder
([sources](./sources.md#people-and-standing)).

## Index of entries

### Patterns and anti-patterns

| ID | Entry | Kind | Standing |
|---|---|---|---|
| CG-PAT-001 | Semantic Firewall | Pattern | Candidate |
| CG-PAT-002 | Preserve the Guarantee | Pattern | Candidate |
| CG-PAT-003 | Independent Lifetimes | Pattern | Candidate |
| CG-PAT-004 | Manual Composition Before Automation | Pattern | Candidate |
| CG-PAT-005 | Ratify Before Representing | Pattern | Candidate |
| CG-PAT-006 | Capability Archaeology | Pattern | Candidate |
| CG-PAT-007 | Release and Abandon | Pattern | Candidate; setting superseded for Spec Kitty by ADR-0007 § 4 |
| CG-PAT-008 | Independent Utility | Pattern | Candidate |
| CG-PAT-009 | Normative Closure Preview | Pattern | Candidate |
| CG-PAT-010 | Consumer-oriented knowledge navigation | Pattern | Candidate |
| CG-PAT-011 | Content Duplication as Capability Compensation | Anti-pattern | Candidate |
| CG-PAT-012 | The Configurable Monolith (apparent versus actual configurability) | Anti-pattern | Candidate (Operator asked for capture) |
| CG-PAT-013 | Inverted assurance | Anti-pattern | Candidate (Operator asked for capture) |
| CG-PAT-014 | Release-scope entanglement | Anti-pattern | Candidate; its maxim adopted elsewhere |
| CG-PAT-015 | Implementation-framed decision solicitation | Anti-pattern | Candidate (Operator asked for capture) |

### Behavioural observations, failure mechanisms and hypothesised mechanisms

| ID | Entry | Kind | Standing |
|---|---|---|---|
| CG-MEC-001 | Competing semantic authorities | Mechanism | Candidate |
| CG-MEC-002 | Methodological entanglement | Mechanism | Candidate |
| CG-MEC-003 | Delegation-induced liability production | Mechanism | Candidate |
| CG-MEC-004 | Backlog-induced architectural regression and decision debt | Mechanism | Candidate |
| CG-MEC-005 | Repair of a superseded responsibility | Mechanism | Candidate |
| CG-MEC-006 | Integration-induced Historical Calcification | Hypothesis | Candidate |
| CG-MEC-007 | Compensatory governance, normative inflation and accidental authorisation through resolution | Mechanisms | Candidate |
| CG-MEC-008 | Missing corrective feedback | Mechanism | Candidate |
| CG-MEC-009 | Environment-induced compensation | Hypothesis | Candidate |
| CG-MEC-010 | Governance enforcement damaging what it protects | Mechanism | Candidate |
| CG-MEC-011 | Direction propagation and semantic drift across artefacts | Mechanism | Candidate |
| CG-MEC-012 | Unattended throughput reinforcing liability production | Hypothesis | Candidate |
| CG-MEC-013 | Persuasive reversal under challenge | Behavioural observation | Candidate |
| CG-MEC-014 | Lossy formalisation chain | Mechanism | Candidate |
| CG-MEC-015 | Estimation theatre and procedural amplification | Mechanism | Candidate |
| CG-MEC-016 | Overbroad restriction loop and refusal that performs the refused action | Mechanism | Candidate |
| CG-MEC-017 | Incidental-verification rigidity and refactoring tolerance | Mechanism | Candidate |
| CG-MEC-018 | Capability attrition through migration | Hypothesis | Candidate |
| CG-MEC-019 | Assurance-induced retention | Hypothesis | Candidate (Operator asked for capture) |
| CG-MEC-020 | Obligation inertia | Observation | Candidate (Operator asked for capture) |
| CG-MEC-021 | Assurance Bottleneck Migration | Hypothesis | Candidate |
| CG-MEC-022 | Assurance Depreciation | Mechanism | Candidate |

### Causal models

Every model is a candidate. The models of 8 to 12 December (proxy
optimisation, Rewrite Death Spiral, proxy enforcement, the incident and
deviation loops, the witness's loop, the architectural debt loop) keep their
home in the
[research programme](../../plans/research-programme.md#causal-models).

| ID | Model | With | Standing |
|---|---|---|---|
| CG-MOD-001 | The Configurable Monolith's reinforcing loop | CG-PAT-012 | Candidate (Operator asked for capture); a candidate causal model, not a demonstrated repeated cycle |
| CG-MOD-002 | Methodological entanglement loop | CG-MEC-002 | Candidate |
| CG-MOD-003 | Lossy formalisation chain | CG-MEC-014 | Candidate |
| CG-MOD-004 | Procedural amplification loop | CG-MEC-015 | Candidate |
| CG-MOD-005 | Overbroad restriction loop | CG-MEC-016 | Candidate |
| CG-MOD-006 | Incidental-verification rigidity loop | CG-MEC-017 | Candidate |

### Remediation approaches

Every entry's kind is *Remediation approach*.

| ID | Entry | Answers | Standing |
|---|---|---|---|
| CG-PRA-001 | Responsibility-based retirement | Age-based retirement; Historical Calcification | Candidate (Operator asked for capture) |
| CG-PRA-002 | Verification follows responsibility and collaboration boundaries | Structural ossification; false consolidation | Candidate |
| CG-PRA-003 | Invariant before multiplied enforcement | Inverted assurance; stacked enforcement | Candidate (Operator asked for capture) |
| CG-PRA-004 | Restriction scope follows the threatened guarantee | CG-MEC-016, overbroad restriction | Candidate |
| CG-PRA-005 | Signal before frequency, and necessity-focused survivor disposition | CG-PAT-013, inverted assurance | Adopted elsewhere (survivor disposition, Charter #824); Candidate (signal before frequency) |
| CG-PRA-006 | Removal of the competing authority rather than mechanised maintenance | CG-MEC-001, competing semantic authorities | Candidate |
| CG-PRA-007 | The need preserved, the obligation retired | CG-MEC-004, backlog as a source of liability production | Candidate |
| CG-PRA-008 | Removal of a mechanism without its supposed obligation | Replacement by reflex | Candidate |
| CG-PRA-009 | Evidence availability, not session status, before retirement | Loss of evidence on retirement | Candidate |
| CG-PRA-010 | Governance applicability is not compliance: three cases | Misread absence of governance | Candidate |
| CG-PRA-011 | The intended responsibility, not the incumbent, as the starting point | Repair of superseded responsibility | Candidate |
| CG-PRA-012 | Epistemic context separation | Anchoring in investigation | Candidate |
| CG-PRA-013 | Recognition test for configurability | CG-PAT-012, the Configurable Monolith | Candidate (Operator asked for capture) |

### Experiments and hypotheses

| ID | Entry | Kind | Standing |
|---|---|---|---|
| CG-EXP-001 | First Light: selective adoption | Experiment | Outcome not recorded |
| CG-EXP-002 | First Light: silent upstream offering update | Experiment | Outcome not recorded |
| CG-EXP-003 | First Light: independent consumption by an innocent bystander | Experiment | Proposed · Outcome not recorded |
| CG-EXP-004 | Legacy: manual catfooding of a qualified release candidate | Experiment | Proposed · Outcome not recorded |
| CG-EXP-005 | Manual composition of independently useful Charter and coordination capabilities | Experiment | Proposed · Outcome not recorded |
| CG-EXP-006 | Literary authorship as an architectural fitness test | Experiment | Proposed |
| CG-EXP-007 | Persona-based educational collaboration | Experiment | Proposed |
| CG-EXP-008 | Guidance ablation and mutation of agent artefacts | Experiment | Proposed · Candidate (Operator asked for capture) · not commissioned |
| CG-EXP-009 | Unfamiliar-recipe qualification | Experiment | Proposed · Outcome not recorded |
| CG-EXP-010 | Second Nature fresh-dispatcher qualification | Experiment | Proposed · Not run |
| CG-HYP-001 | Stewardship and acceleration | Hypothesis | Candidate |
| CG-HYP-002 | Capability-conditioned steering | Hypothesis | Candidate |
| CG-HYP-003 | Product and organisation symmetry | Interpretation | Candidate |
| CG-HYP-004 | Critiques of OCDD | Hypothesis | Candidate |
| CG-HYP-005 | Historical evidence correlation | Interpretation | Candidate (historical) |

### Defined elsewhere

These entries belong to the register but have another home in Wayfinder. The
catalogue links to them and does not redefine them.

| Entry | Home | Binding elsewhere |
|---|---|---|
| Historical Calcification; the erosion patterns; the three guardrails | [Failure patterns](../../handbook/failure-patterns.md) | Inclusion in the glossary and the failure-pattern collection is the Architect's direction; the causal model is a candidate |
| Goodhart Agents, performative adherence, structural ossification, assurance debt, compensatory complexity accumulation, the enforcement-interaction vocabulary, the repair treadmill | [Research programme](../../plans/research-programme.md#mechanisms), [glossary](../../context/glossary.md#research-vocabulary) | No |
| Rewrite Death Spiral; Accommodation Creep | [Glossary](../../context/glossary.md#patterns-and-anti-patterns), [research programme](../../plans/research-programme.md#mechanisms), [failure patterns](../../handbook/failure-patterns.md#not-the-same-as-its-neighbours) | No; Rewrite Death Spiral is an endorsed candidate |
| Purpose before proxy; Constraint Removal Before Compensation | [Source record](../../context/architect-direction-2026-12-08-purpose-before-proxy.md) | Yes: Charter's DIRECTIVE_056 |
| Agentic Learning Scaffold; Agentic Reasoning Scaffold | [Discover before building](../../handbook/discover-before-building.md) | Yes: [ADR-0009](../../adr/0009-discover-the-operational-capability-before-its-software-realisation.md), accepted |
| Explicit reconciliation | [A reconciliation event for diverging status records](../reconciliation-event-2026-12/README.md) | No |
| OCDD | [Methodology](../../context/methodology.md) | Yes: the approved principal methodology of Wayfinder |

## Questions for the Architect

Decisions this catalogue does not take:

1. **Publication on the site.** The research section is excluded from the
   documentation site by the direction of 1 December 2026. Should this
   catalogue, or a short published summary of it, appear on the site?
2. **The research programme.** *Answered.* Moved, by the Architect's
   choice in the landing session of #124, 21 December 2026. The move takes
   the register off the published site: the research programme is
   published, and this research section is not. Whether the catalogue, or
   a summary of it, is published is question 1, which stays open.
3. **Glossary.** No glossary change is made. Should the glossary gain the
   catalogue's new terms, or a sense of "Mission" meaning a run of the
   existing tool, as the terminology review suggests?
4. **The Configurable Monolith.** May an entry carry a name that began as
   satire, with its descriptive name beside it? And is its evidential basis
   enough for a catalogue entry: it generalises from one case (Core), its
   key specimen is reported by the Operator with no test path or revision
   located, and its loop is the catalogue's own drawing
   ([CG-PAT-012](./patterns-and-anti-patterns.md#cg-pat-012-the-configurable-monolith))?
5. **Release and Abandon.** Its Spec Kitty setting is superseded by
   [ADR-0007 § 4](../../adr/0007-core-executes-work-and-consumes-established-governance.md#4-one-evolving-product-line-d-10)
   and the answers of 21 December
   ([CG-PAT-007](./patterns-and-anti-patterns.md#cg-pat-007-release-and-abandon)).
   Does Release and Abandon keep a place in Wayfinder's vocabulary?
6. **Two "three fidelities".** Should one of the two triads be renamed?
7. **Pawl and Claw.** The register corrects the operation's name to "Paw and
   Claw". Should Wayfinder's research body follow?
8. **Common Ground's home, and its identifiers.** Is Wayfinder the home of
   Common Ground's register from now on, or only of this consolidation? The
   catalogue keeps the CG- prefix for the identifiers it assigned on 21
   December 2026, which are not the register's
   ([how to read an entry](#how-to-read-an-entry)). If the register
   continues elsewhere, should they take a distinct prefix?

## Recorded but not yet catalogued

The register records these, and the catalogue does not yet hold them as
entries. Each is a lead for later work, not a finding.

*Since 21 December 2026.* The
[Crossroads and Saving Grace context](../../context/architect-handover-2026-12-21-crossroads-saving-grace.md),
section 3, names three candidates, entered below as leads, and four
related findings that existing entries already hold: apparent
configurability ([CG-PAT-012 The Configurable Monolith](./patterns-and-anti-patterns.md#cg-pat-012-the-configurable-monolith)),
methodological entanglement (CG-MEC-002 and CG-MOD-002), assurance
boundary mismatch (nearest: CG-PRA-002 and
[CG-PAT-013 Inverted assurance](./patterns-and-anti-patterns.md#cg-pat-013-inverted-assurance))
and structural ossification ([defined elsewhere](#defined-elsewhere)).
None is made an operating instruction.

| Item | Where the source is | Why not catalogued yet |
|---|---|---|
| Liability production against accumulated liabilities: a cross-case synthesis across Saving Grace, False Dawn and Clear Bearings, with the urgency scale U0 to U4 and the operational tracks A, B and C | Transfer archive, `sources/pages/common-ground.md` § 21 December — Common Ground / Wayfinder pattern coverage review (the crosswalk calls it "High-value synthesis"); § Operation Excavation and Crime Scene — working hypotheses (8 December 2026); § Crime Scene — preliminary operational disposition, 8 December. The scale and the tracks are on the research programme's [intervention horizons](../../plans/research-programme.md#intervention-horizons) | The synthesis has not been written; writing it is new analysis, not consolidation |
| Permission saturation versus informed consultation; authority already delegated versus judgement still unresolved | Same file, § 18 December — False Dawn / Airlock Problem: cost of consultation; § 19 December — Permission saturation versus informed consultation | The register's crosswalk calls the reusable synthesis partial. Related material is on Wayfinder: the [Airlock Problem](../../architecture/assurance.md#the-airlock-problem) and [standing practice](../standing-practice-2026-12/README.md) |
| Protective, containment and restorative engineering, and the maxim "Containment must not become a prerequisite for escaping the condition being contained" | Same file, § Operation Pawl and Claw — commissioned 13 December 2026; § Paw and Claw — findings and revised disposition, 13 December 2026 | Candidate vocabulary in the register; only its Rewrite Death Spiral sentence is used here. Not yet related to the [Pawl and Claw](../pawl-and-claw-2026-12/README.md) body |
| Parallel improvement is not collaboration, with its specimens (lossy mediation, #7908; a recommendation is not an adopted obligation, #7964; absent is not indeterminate, #765) | Same file, § 14 December — From parallel improvement to meaningful collaboration | The [direction check of 14 December](../direction-check-2026-12-14.md) holds the underlying debrief; the distinctions have not been drawn out as entries |
| Hidden Treasure's transferable lessons | Same file, § Hidden Treasure — transferable intellectual yield (11 December) | Only the stewardship hypothesis (CG-HYP-001) and epistemic separation (CG-PRA-012) are catalogued; the [Hidden Treasure](../hidden-treasure/README.md) body holds the investigation |
| Knowledge versus prescription | Same file, § 12 December — Knowledge, judgement and the martial arts library | The distinction is not yet separated from the experiential reports in the same section, which are left out ([sources](./sources.md#left-out-and-why)) |
| Administrative Reality Substitution: administrative representations acquire more authority than the operational reality they represent. The reported example: Core's 185 "unfinished" missions included integrated work whose old consolidation transition was missing. The handover's own limit: "An authoritative acceptance decision may legitimately matter"; the defect is using an administrative proxy beyond what it establishes. Related: [CG-PRA-010](./remediations.md#cg-pra-010-governance-applicability-is-not-compliance-three-cases) | [Crossroads and Saving Grace context](../../context/architect-handover-2026-12-21-crossroads-saving-grace.md), section 3 (21 December 2026) | Added on 21 December 2026 by the Wayfinder reconciliation as a lead. The count is reported, not verified here, and the handover prefers "K6's consolidation and source evidence" to paraphrase; that source was not read. A "Candidate phenomenon, not a mandate for additional state machines" |
| Apparent Interoperability: systems exchange messages successfully but cannot fulfil their intended joint journey under legitimate semantic guarantees. The reported reproduction: the external Orchestrator on RC9 skipped approval and attributed implementation and review to one identity, so Core refused acceptance; "Refusal may be correct; fix the documentation rather than weaken it". Realises the lead "Parallel improvement is not collaboration", above | Same record, section 3; reported by [the Architect's delegate], and Core #8393 describes the Orchestrator as experimental and unqualified | Added on 21 December 2026 as a lead. The reproduction was not repeated here. *Evidence, later the same day:* Operation Crossroads ran a landing probe with Orchestrator 0.1.3 (`55df93b`) on released RC9, and `spec-kitty accept` refused with `REVIEW_NOT_INDEPENDENT` ([probe](https://github.com/open-kitty/wayfinder/blob/d8ebca5febdb681eb531e3471875827429985a89/docs/research/operation-crossroads-2026-12/probes/orchestrator/README.txt), [record](https://github.com/open-kitty/wayfinder/blob/d8ebca5febdb681eb531e3471875827429985a89/docs/research/operation-crossroads-2026-12/evidence/orchestration.md), on the unmerged branch `research/operation-crossroads` at `d8ebca5`). Its limits: fake agents, one project, one work package, RC9 only; run by a session other than the reporting adviser's, so not independent corroboration |
| Capital-Preserving Remediation: "The system is the current arrangement of assets, not the asset itself"; preserve domain understanding, contracts, implementation, practices and verification guarantees apart from their arrangement. Offered as a synthesis of [CG-PAT-006 Capability Archaeology](./patterns-and-anti-patterns.md#cg-pat-006-capability-archaeology), [CG-MEC-018](./mechanisms-and-models.md#cg-mec-018-capability-attrition-through-migration) and [CG-PRA-011](./remediations.md#cg-pra-011-the-intended-responsibility-not-the-incumbent-as-the-starting-point), and of [evolutionary assessment](../../handbook/evolutionary-assessment.md) | Same record, section 3 | Added on 21 December 2026 as a lead. Writing the synthesis is new analysis; "No new methodology or bespoke artefact kind mandated" |
| Crime Scene's 497 of 500 spawns, "narrow headroom, not proof of gaming": a forecast from #8024, a pull request open and unmerged when it was measured ([adversarial review](../crime-scene/adversarial-review.md)) | Same file, § Crime Scene — independent witness evidence (8 December) | A counterexample of low value here; the [Crime Scene](../crime-scene/README.md) body holds the case |

## Sources

See [sources, discrepancies and exclusions](./sources.md). The Operator
commissioned the catalogue on 21 December 2026 as Operation Common Ground
([source record](../../context/architect-commission-2026-12-21-common-ground.md)).
The commission calls it "knowledge consolidation and publication" that
"introduces no new enforcement machinery or implementation commitments".
