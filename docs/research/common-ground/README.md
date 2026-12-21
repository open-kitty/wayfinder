---
okf_version: "0.2"
title: "Operation Common Ground: research catalogue"
description: A catalogue of the architectural patterns and anti-patterns, failure mechanisms, causal models, remediations, experiments and hypotheses recorded by Operation Common Ground, cross-linked with Wayfinder's investigations. Research evidence, not guidance.
doc_status: draft
updated: 2026-12-21T00:00:00Z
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
    guidance_text: Research to consult when you investigate a failure or weigh a design, not rules for your work. Read an entry's counterexamples before relying on it.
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
([commission of 8 December 2026](../../context/architect-direction-2026-12-08-charter-cartography.md#4-work-package-b--research-formalisation)).

Five kinds of knowledge are kept apart. This catalogue holds only the first.

| | Kind | Where it lives |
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

**Not operational context.** The catalogue lives in the repository's research
section, which is not published on the documentation site
([direction of 1 December 2026](../../context/architect-direction-2026-12-01-research-placement.md)).
It is meant to be read for architectural and investigative work. It is not
meant to be loaded into every agent's instructions. Where research bears on
how agents should behave, the
[constructive practice](./remediations.md#constructive-practices-for-agent-behaviour-research-implications)
it suggests is named. Any change to operational guidance is for the owners of
that guidance to decide.

## The pages

| Page | What it holds |
|---|---|
| [Patterns and anti-patterns](./patterns-and-anti-patterns.md) | The capture convention, CG-PAT-001 to CG-PAT-014, and the patterns whose home is elsewhere |
| [Behavioural observations, failure mechanisms and causal models](./mechanisms-and-models.md) | CG-MEC-001 to CG-MEC-018 with their causal models, and later evidence for mechanisms defined elsewhere |
| [Remediation approaches and their trade-offs](./remediations.md) | CG-PRA-001 to CG-PRA-013, and the constructive practices research suggests for agent behaviour |
| [Experiments, findings and open hypotheses](./experiments-and-hypotheses.md) | CG-EXP-001 to CG-EXP-010, findings of related investigations, CG-HYP-001 to CG-HYP-005, open questions and the claims still to be validated |
| [Sources, discrepancies and exclusions](./sources.md) | Where the catalogue comes from, how it cites, where sources disagree and what was left out |
| [Selected source excerpts](./evidence/excerpts.md) | Short passages of sources that are not otherwise public, kept as written apart from marked edits |

## How to read an entry

**Identifiers.** CG-PAT for a pattern or anti-pattern, CG-MEC for a
behavioural observation or failure mechanism, CG-MOD for a causal model,
CG-PRA for a remediation or practice, CG-EXP for an experiment and CG-HYP for
a hypothesis. CG-PAT-001 to CG-PAT-009 and CG-EXP-001 to CG-EXP-007 keep the
identifiers the register gave them. The others are assigned here.

**Standing.** Each entry has one of these:

| Standing | Meaning |
|---|---|
| **Candidate** | Recorded for inquiry. The default. |
| **Endorsed for capture** | The Operator asked for it to be recorded. Not a decision. |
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
| CG-PAT-007 | Release and Abandon | Pattern | Candidate |
| CG-PAT-008 | Independent Utility | Pattern | Candidate |
| CG-PAT-009 | Normative Closure Preview | Pattern | Candidate |
| CG-PAT-010 | Consumer-oriented knowledge navigation | Pattern | Candidate |
| CG-PAT-011 | Content Duplication as Capability Compensation | Anti-pattern | Candidate |
| CG-PAT-012 | The Configurable Monolith (apparent versus actual configurability) | Anti-pattern | Endorsed for capture |
| CG-PAT-013 | Inverted assurance | Anti-pattern | Candidate |
| CG-PAT-014 | Release-scope entanglement | Anti-pattern | Candidate |

### Behavioural observations and failure mechanisms

| ID | Entry | Standing |
|---|---|---|
| CG-MEC-001 | Competing semantic authorities | Candidate |
| CG-MEC-002 | Methodological entanglement | Candidate |
| CG-MEC-003 | Delegation-induced liability production | Candidate |
| CG-MEC-004 | Backlog-induced architectural regression and decision debt | Candidate |
| CG-MEC-005 | Repair of a superseded responsibility | Candidate |
| CG-MEC-006 | Integration-induced Historical Calcification | Candidate |
| CG-MEC-007 | Compensatory governance, normative inflation and accidental authorisation through resolution | Candidate |
| CG-MEC-008 | Missing corrective feedback | Candidate |
| CG-MEC-009 | Environment-induced compensation | Candidate |
| CG-MEC-010 | Governance enforcement damaging what it protects | Candidate |
| CG-MEC-011 | Direction propagation and semantic drift across artefacts | Candidate |
| CG-MEC-012 | Unattended throughput reinforcing liability production | Candidate |
| CG-MEC-013 | Persuasive reversal and authority-conditioned rationalisation | Candidate |
| CG-MEC-014 | Lossy formalisation chain | Candidate |
| CG-MEC-015 | Estimation theatre and procedural amplification | Candidate |
| CG-MEC-016 | Overbroad restriction, and refusal that performs the refused action | Candidate |
| CG-MEC-017 | Incidental-verification rigidity and refactoring tolerance | Candidate |
| CG-MEC-018 | Capability loss through migration | Candidate |

### Causal models

Every model is a candidate. The models of 8 to 12 December (proxy
optimisation, Rewrite Death Spiral, proxy enforcement, the incident and
deviation loops, the witness's loop, the architectural debt loop) keep their
home in the
[research programme](../../plans/research-programme.md#causal-models).

| ID | Model | With |
|---|---|---|
| CG-MOD-001 | The Configurable Monolith's reinforcing loop | CG-PAT-012 |
| CG-MOD-002 | Methodological entanglement loop | CG-MEC-002 |
| CG-MOD-003 | Lossy formalisation chain | CG-MEC-014 |
| CG-MOD-004 | Procedural amplification loop | CG-MEC-015 |
| CG-MOD-005 | Overbroad restriction loop | CG-MEC-016 |
| CG-MOD-006 | Incidental-verification rigidity loop | CG-MEC-017 |

### Remediation approaches

| ID | Entry | Answers | Standing |
|---|---|---|---|
| CG-PRA-001 | Responsibility-based retirement | Historical Calcification | Endorsed for capture |
| CG-PRA-002 | Verification follows responsibility and collaboration boundaries | CG-MEC-017 | Candidate |
| CG-PRA-003 | Establish the invariant before multiplying enforcement | CG-MEC-001, CG-MEC-010 | Endorsed for capture |
| CG-PRA-004 | Restriction scope follows the threatened guarantee | CG-MEC-016 | Candidate |
| CG-PRA-005 | Signal before frequency; necessity-focused mutation | CG-PAT-013 | Adopted elsewhere (Charter #824), efficacy not shown |
| CG-PRA-006 | Remove the competing authority rather than mechanise its maintenance | CG-MEC-001 | Candidate |
| CG-PRA-007 | Preserve the need, retire the obligation | CG-MEC-004 | Candidate |
| CG-PRA-008 | Remove a mechanism without inheriting its supposed obligation | CG-MEC-005 | Candidate |
| CG-PRA-009 | Assess evidence availability before retirement | CG-PRA-001 | Candidate |
| CG-PRA-010 | Governance applicability is not compliance | CG-MEC-007, CG-MEC-009 | Candidate |
| CG-PRA-011 | Begin with the intended responsibility, not the incumbent | CG-MEC-005, CG-PAT-012 | Candidate |
| CG-PRA-012 | Epistemic context separation | CG-MEC-013 | Candidate |
| CG-PRA-013 | Recognition test for configurability | CG-PAT-012 | Endorsed for capture |

### Experiments and hypotheses

| ID | Entry | Standing |
|---|---|---|
| CG-EXP-001 to 007 | The register's experiments | As recorded; no run or outcome recorded |
| CG-EXP-008 | Guidance ablation and mutation of agent artefacts | Proposed |
| CG-EXP-009 | Unfamiliar-recipe qualification | Proposed |
| CG-EXP-010 | Fresh-dispatcher qualification (Second Nature) | Proposed; no result |
| CG-HYP-001 | Stewardship and acceleration: production outpaces reconciliation | Candidate |
| CG-HYP-002 | Capability-conditioned steering | Candidate |
| CG-HYP-003 | Product and organisation symmetry | Candidate, an interpretive lens |
| CG-HYP-004 | Critiques of OCDD | Candidate |
| CG-HYP-005 | Historical evidence correlation | Candidate, historical |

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
2. **The research programme.** The register moved here from the research
   programme by the Operator's choice. Is that the reshaping the Architect
   wants for a page the commission of 8 December asked for?
3. **Glossary.** No glossary change is made. Should the glossary gain the
   catalogue's new terms, or a sense of "Mission" meaning a run of the
   existing tool, as the terminology review suggests?
4. **The Configurable Monolith.** May an entry carry a name that began as
   satire, with its descriptive name beside it?
5. **Two "three fidelities".** Should one of the two triads be renamed?
6. **Pawl and Claw.** The register corrects the operation's name to "Paw and
   Claw". Should Wayfinder's research body follow?
7. **Common Ground's home.** Is Wayfinder the home of Common Ground's register
   from now on, or only of this consolidation?

## Sources

See [sources, discrepancies and exclusions](./sources.md). The Operator
commissioned the catalogue on 21 December 2026 as Operation Common Ground. The
commission, relayed to the authoring session, calls it "knowledge
consolidation and publication" that "introduces no new enforcement machinery
or implementation commitments".
