---
okf_version: "0.2"
title: "Common Ground catalogue: patterns and anti-patterns"
description: "Candidate patterns and anti-patterns of Operation Common Ground, CG-PAT-001 to 015, with evidence, counterexamples and standing. Research evidence, not guidance."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, common-ground, patterns, anti-patterns, candidate, counterexamples]
related:
  - research/common-ground
  - plans/research-programme
  - handbook/failure-patterns
  - context/glossary
  - architecture/assurance
audience:
  - profile: architect
    guidance_text: Candidate patterns and anti-patterns with the evidence and counterexamples behind each; nothing here is accepted direction.
  - profile: software-engineer
    guidance_text: Each entry records what was observed and what argues against it; an entry is not a rule for your work.
agent:
  priority: 0.2
---

# Common Ground catalogue: patterns and anti-patterns

*Research catalogue, Operation Common Ground. Evidence and candidate
explanations, not architecture, not guidance and not a decision. See the
[catalogue hub](./README.md#standing) for how to read it.*

This page holds the candidate patterns and anti-patterns of Operation Common
Ground. CG-PAT-001 to CG-PAT-009, consumer-oriented knowledge navigation and
Content Duplication as Capability Compensation moved here on 21 December 2026
from the [research programme](../../plans/research-programme.md), which listed
them by name and status. CG-PAT-001 to CG-PAT-009 are the register's
identifiers; CG-PAT-010 to CG-PAT-014 were assigned by this catalogue to
entries the register named but did not number, and CG-PAT-015 was added on
22 December 2026 and is not the register's
([whose identifiers](./README.md#how-to-read-an-entry)). Every entry keeps
the counterexample or open question the register recorded beside it.

A pattern on this page is a name for something seen or proposed. Being listed
here accepts nothing, commissions nothing and is not evidence that the
pattern holds. Mechanisms and causal models that already have a home on the
[research programme](../../plans/research-programme.md#mechanisms), the
[failure-patterns handbook](../../handbook/failure-patterns.md) or the
[glossary](../../context/glossary.md#research-vocabulary) are not redefined
here; they are listed under [Defined elsewhere](#defined-elsewhere).

| ID | Name | Kind | Standing |
|---|---|---|---|
| [CG-PAT-001](#cg-pat-001-semantic-firewall) | Semantic Firewall | Pattern | Candidate |
| [CG-PAT-002](#cg-pat-002-preserve-the-guarantee) | Preserve the Guarantee | Pattern | Candidate |
| [CG-PAT-003](#cg-pat-003-independent-lifetimes) | Independent Lifetimes | Pattern | Candidate |
| [CG-PAT-004](#cg-pat-004-manual-composition-before-automation) | Manual Composition Before Automation | Pattern | Candidate |
| [CG-PAT-005](#cg-pat-005-ratify-before-representing) | Ratify Before Representing | Pattern | Candidate |
| [CG-PAT-006](#cg-pat-006-capability-archaeology) | Capability Archaeology | Pattern | Candidate |
| [CG-PAT-007](#cg-pat-007-release-and-abandon) | Release and Abandon | Pattern | Candidate; setting superseded for Spec Kitty by ADR-0007 § 4 |
| [CG-PAT-008](#cg-pat-008-independent-utility) | Independent Utility | Pattern | Candidate |
| [CG-PAT-009](#cg-pat-009-normative-closure-preview) | Normative Closure Preview | Pattern | Candidate |
| [CG-PAT-010](#cg-pat-010-consumer-oriented-knowledge-navigation) | Consumer-oriented knowledge navigation | Pattern | Candidate |
| [CG-PAT-011](#cg-pat-011-content-duplication-as-capability-compensation) | Content Duplication as Capability Compensation | Anti-pattern | Candidate |
| [CG-PAT-012](#cg-pat-012-the-configurable-monolith) | The Configurable Monolith (apparent versus actual configurability) | Anti-pattern | Candidate (Operator asked for capture) |
| [CG-PAT-013](#cg-pat-013-inverted-assurance) | Inverted assurance | Anti-pattern | Candidate (Operator asked for capture) |
| [CG-PAT-014](#cg-pat-014-release-scope-entanglement) | Release-scope entanglement | Anti-pattern | Candidate; its maxim adopted elsewhere |
| [CG-PAT-015](#cg-pat-015-implementation-framed-decision-solicitation) | Implementation-framed decision solicitation | Anti-pattern | Candidate (Operator asked for capture) |

The page also holds one causal model,
[CG-MOD-001](#cg-mod-001-the-configurable-monoliths-reinforcing-loop), because
it belongs to CG-PAT-012.

## The capture convention

Common Ground records knowledge as Markdown records, each with a stable
identifier, a record type, a status, sources and explicit relations
(`derived-from`, `supports`, `challenges`). Evidence and interpretation are
kept in separate entries or clearly labelled passages. Contradictions and
unresolved points are recorded. Source revisions are kept where they affect a
finding.

| Record type | Purpose |
|---|---|
| Undertaking | Context, objective, constraints and intended outcome |
| Observation | What happened, with supporting evidence and provenance |
| Hypothesis | An explanation under investigation |
| Decision | Alternatives, rationale and consequences |
| Experiment | Method, expected behaviour and observed results |
| Insight | Transferable understanding derived from experience |
| Candidate pattern | Recurring problem, context, forces, response and trade-offs |
| Teaching vignette | An illustrative scenario derived from evidence, with fictional details labelled |

"Keep engineering evidence in its originating undertaking"; commissioning and
authorisation stay there too. This catalogue follows the convention: it
links to the research bodies that hold the evidence and adds the statement
labels of the [catalogue hub](./README.md#standing).

Sources: the [research programme](../../plans/research-programme.md) as it
stood at `41090ed`, § Emerging Patterns & Experiments, whose wording this
section keeps; transfer archive, `sources/pages/common-ground.md`
§ Portable capture convention, and the closing paragraph of § Experiment
register.

## The early register

### CG-PAT-001 Semantic Firewall

*Pattern · Candidate · proposed in Legacy, 30 November 2026; in the early register*

**In brief.** The pattern: a decision is escalated as its guarantee,
authority, alternatives and consequences, so that the person deciding does
not have to reconstruct incidental implementation machinery. Defined in the
[glossary](../../context/glossary.md#behaviour-and-governance).

**Observed.**
- [Observation] Operation Legacy reported escalations in which incidental
  machinery obscured the decision. The qualification function proposed the
  firewall in response; the Operator endorsed retaining the hypothesis and
  the suggestion for further investigation, not as a ratified finding
  (transfer archive, `sources/pages/legacy-remediation.md` § Workspace,
  lanes and consolidation — working hypothesis, and § Proposed semantic
  firewall).
- [Observation] The proposal names six things an escalation provides:
  1. the operational scenario, in user or domain terms;
  2. the expected outcome and the existing guarantees;
  3. the authority and the authoritative records;
  4. the observed failure or the genuine semantic conflict;
  5. the behavioural alternatives and their consequences;
  6. the recommended disposition, with its evidence.

  Its example: decide whether accepted work must remain recoverable after an
  execution environment is removed, not how to reconstruct a reference
  (same source, § Proposed semantic firewall).
- [Observation] A refinement by [the Architect's delegate] separates product
  authority (promises, accepted outcomes, permissible consequences) from
  technical authority (deriving reliable mechanisms) (same source,
  § Retirement contract and semantic firewall refinement).
- [Observation] The
  [architectural-coherence synthesis](../architectural-coherence/00-synthesis.md#the-semantic-firewall)
  found all three kinds of escalation in the record: ones that met the
  standard, ones loaded with machinery, and two dilemmas that could not be
  stated without the implementation. Several machinery-loaded escalations
  were restated without machinery by someone else.

**Interpretations.**
- [Interpretation] The synthesis judges that the conjecture, "is the
  inability to state a product dilemma apart from its implementation
  evidence of entanglement?"
  ([orientation and governance](../architectural-coherence/d-orientation-and-governance.md)),
  holds as a narrow signal, not a general one: it does not establish, "on its
  own", entanglement, and used alone it would misread relay effects, writing
  habit and legitimate infrastructure decisions.
- [Interpretation] First Light's reclassified evidence "supports Semantic
  Firewall", which the source calls "not independent validation" (transfer
  archive, `sources/pages/wayfinder.md` § First Light — v2 evidence
  disposition and next architectural slice (6 December)).

**Counterexamples and limits.**
- The register's open question: "Some legitimate decisions concern
  infrastructure directly. When does a filter omit information the
  decision-maker needs?" (transfer archive, `sources/pages/common-ground.md`
  § Candidate pattern register).
- [Interpretation] A contributor that cannot restate a dilemma may withhold a
  real decision as "engineering". A visible "not one for you" is reversible;
  a silent one is not
  ([synthesis](../architectural-coherence/00-synthesis.md#the-semantic-firewall)).
- The register's coverage review advises connecting the pattern to the
  [Airlock Problem](../../architecture/assurance.md#the-airlock-problem) and
  not making it a new approval ritual (transfer archive,
  `sources/pages/common-ground.md` § 21 December — Common Ground / Wayfinder
  pattern coverage review).

**Constructive practice (research implication, not guidance).** A practice
this points to: stating a decision in the terms of the guarantee it
affects, while keeping the implementation detail available to anyone who
asks for it.

**Related, not synonyms.** [CG-PAT-009](#cg-pat-009-normative-closure-preview);
[CG-PAT-005](#cg-pat-005-ratify-before-representing);
[the Airlock Problem](../../architecture/assurance.md#the-airlock-problem);
architectural entanglement ([glossary](../../context/glossary.md#lifetimes)).

**Sources.** As cited; the candidate practice as investigated is on
[architectural coherence](../architectural-coherence/README.md#a-candidate-practice-the-semantic-firewall).

### CG-PAT-002 Preserve the Guarantee

*Pattern · Candidate · in the early register; Legacy's operating boundary of 30 November 2026*

**In brief.** The pattern: when a mechanism is replaced, its intended
outcomes and protections are kept, not necessarily the mechanism or the
tests that defended it.
Defined in the [glossary](../../context/glossary.md#evolutionary-assessment);
Wayfinder's assurance architecture holds the working rule
[guarantees outlive mechanisms](../../architecture/assurance.md#guarantees-outlive-mechanisms),
Decided in direction and Candidate as a working rule.

**Observed.**
- [Observation] Wayfinder separates product promises, architectural
  invariants and implementation checks; Legacy shows why replacing a
  mechanism requires preserving its actual guarantees (transfer archive,
  `sources/pages/common-ground.md` § Candidate pattern register). Legacy's
  operating boundary put it as "preserve the guarantee, not the
  implementation" (paraphrased; `sources/pages/legacy-remediation.md`
  § Operating boundary).
- [Observation] A later case: Charter #823 removed a server field with no
  operational effect in the service, and review found it was still required
  by a generated client and a stored representation. "Removing a field with
  no service operational effect is not the same as removing a field with no
  public contract consequences" (reported; transfer archive,
  `sources/pages/common-ground.md` § 20 December — Establish the invariant
  before multiplying enforcement (Charter #818 / B3)).

**Counterexamples and limits.**
- The register's counterexample: "An existing mechanism may encode a
  guarantee absent from the tests. How do we establish parity before retiring
  it?" (§ Candidate pattern register). The Charter #823 case is an instance.
- [Interpretation] Responsibility-based retirement qualifies the pattern: a
  mechanism may be retired when its responsibilities expire or are discharged
  elsewhere, not merely when its original purpose is obsolete; continued
  responsibility can justify retention (§ Responsibility-based retirement —
  transferable insight).

**Constructive practice (research implication, not guidance).** A practice
this points to: preserving the behavioural guarantee at a stable boundary,
and judging whether a failing test pins incidental structure rather than
that guarantee. The same practice is named for
[CG-MEC-017](./mechanisms-and-models.md#cg-mec-017-incidental-verification-rigidity-and-refactoring-tolerance).

**Related, not synonyms.** Structural ossification and assurance debt
([glossary](../../context/glossary.md#behaviour-and-governance));
[CG-PAT-013](#cg-pat-013-inverted-assurance);
[Historical Calcification](../../handbook/failure-patterns.md#historical-calcification).

**Sources.** As cited.

### CG-PAT-003 Independent Lifetimes

*Pattern · Candidate · in the early register*

**In brief.** An Undertaking, an execution environment, a contribution,
evidence and dependencies may have different validity and retirement
conditions; the end of one does not justify retiring another. Defined in the
[glossary](../../context/glossary.md#lifetimes) and developed in
[placement, custody and recovery](../../architecture/domain/placement-and-lifetimes.md#things-that-end-separately).

**Observed.** The evidence is in
[Operation Independent Lives](../independent-lives/00-synthesis.md); the
glossary records lifetime conflation as "supported for one incident family,
not as a general explanation".
- [Observation] Later: the retirement of one operation's environment kept
  useful contributions and obligations, while uncertain scratch material was
  not automatically recovered (reported; transfer archive,
  `sources/pages/common-ground.md` § Paw and Claw — findings and revised
  disposition, 13 December 2026).

**Counterexamples and limits.**
- The register's open questions: "Which obligations genuinely share a
  lifecycle? Does the separation survive beyond Git-backed examples?"
  (§ Candidate pattern register).
- [Observation] The adversarial review of Independent Lives notes that seven
  of sixteen rows "is not a majority"
  ([review](../independent-lives/adversarial-review.md)).

**Related, not synonyms.** Lifetime conflation, ownership and concurrency
problems ([glossary](../../context/glossary.md#lifetimes));
[CG-PAT-014](#cg-pat-014-release-scope-entanglement), where a restriction on
one undertaking constrained another with an independent lifecycle.

**Sources.** As cited.

### CG-PAT-004 Manual Composition Before Automation

*Pattern · Candidate · in the early register*

**In brief.** The pattern: independently useful components are composed by
hand, on meaningful work, before their integration is automated, to learn
what has to cross the boundary.

**Observed.**
- [Observation] The Operator agreed to meaningful non-software manual
  composition; standalone Charter observations are a starting point, with
  qualified release-candidate catfooding kept separate (transfer archive,
  `sources/pages/common-ground.md` § Candidate pattern register).
- The plan is the [composition experiment](../../plans/composition-experiment.md):
  "Manual composition is an investigative technique, not a mandatory waiting
  period." The research programme still asks whether CG-EXP-005 is that
  experiment ([open questions](../../plans/research-programme.md#open-questions)).
  No run or outcome of CG-EXP-005 is recorded in the archive; see
  [experiments and hypotheses](./experiments-and-hypotheses.md).

**Counterexamples and limits.**
- "Manual transfer can hide timing and integrity failures or overwhelm
  users. What triggers automation?" (§ Candidate pattern register).

**Related, not synonyms.** The
[discover-before-building pattern](../../handbook/discover-before-building.md#not-the-same-as-its-neighbours)
has an agent realise a *capability* before its realisation is decided; this
pattern composes *components* by hand.
[CG-PAT-008](#cg-pat-008-independent-utility).

**Sources.** As cited.

### CG-PAT-005 Ratify Before Representing

*Pattern · Candidate · in the early register*

**In brief.** The pattern: a proposal is not presented in a form that
implies it has been authorised before the authorised decision exists.

**Observed.**
- [Observation] Wayfinder records proposals, authorised decisions and the
  risk of a representation implying approval; its ADR review work
  distinguishes authority from publication (transfer archive,
  `sources/pages/common-ground.md` § Candidate pattern register).

**Interpretations.**
- [Interpretation] The rationale: publication, repetition and distribution
  are visible, while authority is conferred by one recorded act, so a
  representation can be taken for a decision. In Wayfinder this is governed,
  not candidate:
  [ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md#3-what-never-confers-authority)
  lists what never confers authority and keeps a page's perspective apart
  from its approval state. The pattern names the general practice; ADR-0001
  governs approval here.

**Counterexamples and limits.**
- "Draft representations can help people reach a decision. Can the draft
  display its status clearly enough for reuse?" (§ Candidate pattern
  register). This catalogue is such a draft: public, and carrying its
  standing on every page.

**Related, not synonyms.** [CG-PAT-001](#cg-pat-001-semantic-firewall);
[CG-PAT-009](#cg-pat-009-normative-closure-preview).

**Sources.** As cited.

### CG-PAT-006 Capability Archaeology

*Pattern · Candidate · in the early register*

**In brief.** The pattern: the lineage, consumers and purpose of what
existing and earlier realisations already provide are recovered before what
is missing is decided.

**Observed.**
- [Observation] Open Packs recovery sought the lineage of authoring guidance
  and templates; a tree scan found related assets, their historical fate
  unresolved (§ Candidate pattern register).
- [Observation] A later known use: Front Door found that a bootstrap
  capability predated the current ecosystem and recovered it from history
  ([source recovery](../operation-front-door-2026-12/source-recovery.md)).
- Step 1 of the
  [discover-before-building pattern](../../handbook/discover-before-building.md#the-pattern)
  relies on this pattern; see also
  [Operation Living Blueprint](../operation-living-blueprint-2026-12/README.md).

**Counterexamples and limits.**
- "Filename absence can reflect a rename, another distribution path, or
  deliberate retirement. What establishes the lineage?" (§ Candidate pattern
  register).
- [Observation] Two searches for something lost found less than expected:
  Unfinished Business reported its forgotten-predecessor hypothesis "largely
  disproved" (§ Unfinished Business — corrected evidence, 13 December), and
  Native Kitty found no significant capability lost outright, most
  deliberately retired or relocated
  ([Native Kitty](../operation-native-kitty-2026-12/README.md#5-retired-relocated-lost)).

**Related, not synonyms.** Capability attrition through migration
([glossary](../../context/glossary.md#evolutionary-assessment)).

**Sources.** As cited.

### CG-PAT-007 Release and Abandon

*Pattern · Candidate · setting superseded for Spec Kitty by ADR-0007 § 4 · in the early register; Legacy's release strategy of 1 December 2026*

**In brief.** The pattern: an incumbent product is brought to a bounded,
qualified release that protects existing users and work, while its successor
architecture proceeds independently; it is then closed responsibly rather
than carried forward.

**Observed.**
- [Observation] The qualification function recommended bounded preservation
  and recovery remediation, an enforceable support envelope and immutable
  candidate qualification before a release candidate. The Operator clarified
  on 1 December that the release candidate was for manual catfooding on a
  stable distribution, separate from ongoing development. "If safe stable
  closure is disproportionate, consider foregoing stable publication while
  protecting existing users and work." Three milestones were kept
  independent: bounded Legacy qualification, Charter and Events maturity,
  and coherent successor composition (transfer archive,
  `sources/pages/legacy-remediation.md` § Release strategy and next
  decision).
- [Observation] The setting changed later. On 13 December the release
  candidate was described as "not a commitment to 4.0.0" (same source,
  § 13 December — Revised release and evolutionary direction, heading
  shortened). On 14 December the Architect's decision B rejected a separate
  long-lived successor branch for a single evolving product line (same
  source, § Decision B — single evolving product line;
  [closeout decisions of 14 December](../../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#2-q2--contribution-strategy)).
- [Decision] Since then, Wayfinder's accepted direction is one evolving
  product line with no long-lived successor branch: RC9 is its baseline,
  and stable 4.0.0 is intended to embody the capability replacement
  ([ADR-0007 § 4](../../adr/0007-core-executes-work-and-consumes-established-governance.md#4-one-evolving-product-line-d-10),
  accepted 16 December 2026). Charter integration gates Core 4.0.0
  ([answers of 19 December, A2](../../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md)).
  On 21 December the Architect ruled "The 4.0 line keeps its own track"
  superseded
  ([answers of 21 December, § 7](../../context/architect-answers-2026-12-21-keystone-reconciliation.md#7-the-40-line-keeps-its-own-track-and-capability-before-integration-are-superseded)),
  and with it the roadmap's heading of 14 December, "The Legacy release and
  the successor integration are distinct undertakings"
  ([§ 9](../../context/architect-answers-2026-12-21-keystone-reconciliation.md#9-the-r-1-heading-of-14-december-is-superseded)).

**Interpretations.**
- [Interpretation] For Spec Kitty, the "abandon" half no longer applies: the
  incumbent is not closed beside a separate successor, it evolves into it.
  What survives is the bounded, qualified release that protects existing
  users and work. Whether the pattern has transferable value where a
  separate successor *is* chosen is the only open question here; it is a
  research question, not a question about Spec Kitty's direction. The
  pattern's general content is kept above as research. Whether it keeps a
  place in Wayfinder's vocabulary is a
  [question for the Architect](./README.md#questions-for-the-architect).

**Counterexamples and limits.**
- "When would safe publishing or user continuity require a different
  disposition?" (transfer archive, `sources/pages/common-ground.md`
  § Candidate pattern register). Related to CG-EXP-004 in
  [experiments and hypotheses](./experiments-and-hypotheses.md).

**Related, not synonyms.** [CG-PAT-003](#cg-pat-003-independent-lifetimes);
the Rewrite Death Spiral (see [Defined elsewhere](#defined-elsewhere)).

**Sources.** As cited.

### CG-PAT-008 Independent Utility

*Pattern · Candidate · in the early register*

**In brief.** A capability supports meaningful work without compulsory
integration with neighbouring systems. Defined in the
[glossary](../../context/glossary.md#evolutionary-assessment).

**Observed.**
- [Observation] An independently usable Wayfinder and a reported standalone
  Charter showed different forms of usefulness before composition
  (§ Candidate pattern register).
- [Observation] Later: Bike Shed's contributor consumed the Charter service
  directly, without the CLI, on a bounded task
  ([Bike Shed](../operation-bike-shed-2026-12/README.md)); Native Kitty found
  integration breadth growing while the independent usefulness of what was
  delivered declined
  ([Native Kitty](../operation-native-kitty-2026-12/README.md)).

**Counterexamples and limits.**
- "Separate deployment alone may add cost without stand-alone user value.
  What task succeeds independently?" (§ Candidate pattern register).
- Bike Shed was one capable contributor with wide discretion; its own page
  says the hypothesis is "untested where it is most likely to fail".

**Related, not synonyms.** [CG-PAT-004](#cg-pat-004-manual-composition-before-automation);
compulsory mediation ([Native Kitty](../operation-native-kitty-2026-12/README.md#7-what-it-suggests-for-the-architecture)).

**Sources.** As cited; related experiments CG-EXP-003 and CG-EXP-005 are in
[experiments and hypotheses](./experiments-and-hypotheses.md).

### CG-PAT-009 Normative Closure Preview

*Pattern · Candidate · first recorded 6 December 2026*

**In brief.** The pattern: before ways of working are committed, what would
become binding is shown, with where it comes from, why it is included and
whether it applies, and accessible knowledge is kept apart from binding
obligation. Normative closure
is defined in the [glossary](../../context/glossary.md#behaviour-and-governance).

**Observed.**
- [Observation] In First Light's reconnaissance (6 December; Charter `main`
  `80f820fa` and release rc.3, Open Packs `88c38e6b`), selecting the 12
  directives of a candidate pack with the default unlimited `suggests`
  cascade put 159 artefacts in force, among them TDD and mutation-testing
  material; at depth 0 the count was 17 (transfer archive,
  `sources/historical/7b31cbdc-operation-first-light-reconnaissance.md`,
  "Transitive obligations"). One run, on rc.3.
- [Verified, from the run's logs, by the First Light follow-up's reviewer;
  not re-run] The delivery mapping confirmed the counts "with precision
  notes": both counts include a locked profile that is always in force; one
  of the 159 is, by inference, not active; all cascade numbers are rc.3, not
  `main` (transfer archive,
  `sources/historical/12e20a62-operation-first-light-delivery-mapping.md`).
  Not independently reproduced.
- [Observation] A separate observation from the same reconnaissance:
  requirements of unapplied presets were placed in force. The reconnaissance
  lists it apart from the 159; the register's summary counts it inside them
  ("159 artefacts in force, including requirements of unapplied presets").

**Interpretations.**
- [Interpretation] The register's candidate response: distinguish knowledge
  accessibility from binding obligations, and preview effective obligations,
  provenance, applicability and inclusion reasons before commitment. Its
  intended outcome: "meaningful adoption without accidental assent"
  (transfer archive, `sources/pages/common-ground.md` § Candidate pattern
  register).

**Counterexamples and limits.**
- "Candidate, not independently reproduced or ratified." A preview may itself
  cause approval overload. The register asks for concise summaries with
  inspectable detail, explicit live inheritance and mandatory prerequisites,
  confirmation of preset semantics, and a test of whether users understand
  the resulting obligations. No new relationship types or implementation were
  commissioned (§ Candidate pattern register).
- Bring Down the House also reports 159 applicable prompt items
  ([extension](../operation-bring-down-the-house/extension.md)). That is a
  different measure of a different system state. The two counts are
  unrelated.
- [Observation] The delivery mapping (same source) classed both behaviours
  as intended by Charter's decisions, from their documented intent:
  unlimited cascade depth by ADR-0059 D2.1, and binding of an unapplied governing preset's requirements by ADR-0031
  (rule C31). It called the consequence undocumented: a `suggests` link
  becomes a binding `selected` entry that cannot be told from a deliberate
  choice. The friction lies in undocumented semantics and in the gap between
  suggestion and obligation, not in a defect.

**Related, not synonyms.** Discretion collapse
([glossary](../../context/glossary.md#enforcement-interaction));
[CG-PAT-001](#cg-pat-001-semantic-firewall);
[CG-PAT-004](#cg-pat-004-manual-composition-before-automation);
[CG-PAT-005](#cg-pat-005-ratify-before-representing).

**Sources.** As cited; First Light's runs and baselines are summarised on the
[research programme](../../plans/research-programme.md#operation-first-light).

## Later patterns

### CG-PAT-010 Consumer-oriented knowledge navigation

*Pattern · Candidate · first recorded 7 December 2026*

**In brief.** The pattern: knowledge is organised for its consumers, not for
the convenience of its storage mechanism, and logical classification,
navigation, physical addressing and provenance are kept apart.

**Observed.**
- [Observation] A navigation review of Wayfinder reported 93 sidebar links
  across seven sections, 30 loose Context pages and 26 dated records, with
  folder-only generated grouping in Doc Kitty 0.7.1 (transfer archive,
  `sources/pages/common-ground.md` § Candidate pattern — Consumer-oriented
  knowledge navigation (7 December 2026)).
- [Hypothesis] A proposed grouping without moving files would reduce the
  working-branch Context opening from 36 lines to six and avoid 42 changes of
  published URLs. The source calls these "proposal figures, not implemented
  results".

**Interpretations.**
- [Interpretation] The forces named: discoverability, stable references,
  source fidelity and maintenance overhead. The proposed response was an
  interim handwritten sidebar with coverage validation, and a request for a
  logical grouping capability in the longer term.

**Counterexamples and limits.**
- Physical reorganisation may be warranted for independent ownership or
  maintenance reasons (same source). "Candidate, not validated."

**Related, not synonyms.** [CG-PAT-005](#cg-pat-005-ratify-before-representing).

**Sources.** As cited.

### CG-PAT-011 Content Duplication as Capability Compensation

*Anti-pattern · Candidate · first recorded 6 December 2026*

**In brief.** Reusable content is copied to compensate for an insufficient
composition capability, and the copies then need machinery to keep them
honest. Defined in the [glossary](../../context/glossary.md#patterns-and-anti-patterns).

**Observed.**
- [Observation] First Light's reclassified evidence treats one specimen as
  evidence of forced duplication, not a maintained pack. The source says this
  supports the anti-pattern but is "not independent validation" (transfer
  archive, `sources/pages/wayfinder.md` § First Light — v2 evidence
  disposition and next architectural slice (6 December)).
- [Observation] Bike Shed's map of Core
  ([section 5](../operation-bike-shed-2026-12/README.md#5-evolutionary-assessment-of-core))
  classes Core's offering catalogue (about 30k lines) and the core part of
  its activation and resolution (about 9k) as duplicating what the Charter
  service serves, and bundle sync, freshness, preflight and doctoring (about
  8k) as compensatory: "they keep Core's local copies honest". The map was
  made by a sub-reader; it is evidence at second hand and the classification
  is the squad's reading.
- [Interpretation] The register reads these as about 39k lines of duplicated
  offering and resolution and about 8k of freshness machinery, removable as
  estimates, "not actual deletion" (transfer archive,
  `sources/pages/common-ground.md` § 15 December evening — Bike Shed and
  Unencumbered Kitty). The figures are estimates of size, not of benefit.

**Counterexamples and limits.**
- [Interpretation] Local material can be legitimate where ownership and
  consistency guarantees differ (transfer archive, `PATTERN_INVENTORY.md`,
  later research). Bike Shed keeps consumer-side context rendering "only
  where a harness or a weaker contributor shows the need".
- Bike Shed's own counterexamples to "Core's governance machinery can go":
  outside a mission step the service cannot say what applies; the material
  assumes the CLI; nothing in the direct arrangement recorded what governed
  the work.
- One capable contributor, one run, same-session checks; not independent
  corroboration.

**Constructive practice (research implication, not guidance).** A practice
this points to: asking which missing capability a copy compensates for, and
whether its responsible owner can supply that capability, before machinery
is added to keep copies in step.

**Related, not synonyms.** Compensatory complexity
([glossary](../../context/glossary.md#complexity-and-assurance)); competing
semantic authorities and duplicated validation
([mechanisms and models](./mechanisms-and-models.md)), to which the register's
coverage review asks this entry to be connected;
[CG-PAT-012](#cg-pat-012-the-configurable-monolith).

**Sources.** As cited.

### CG-PAT-012 The Configurable Monolith

*Anti-pattern · Candidate (Operator asked for capture) · first recorded
20 December 2026*

Descriptive name: **apparent versus actual configurability**.

**In brief.** A system advertises a generic, configurable capability, while
its operational semantics remain an incumbent special case. Configuration
selects, renames or decorates what code already knows how to do; variants are
accommodated by type-name checks, conditionals, fixed states and duplicate
enforcement rather than by interpreting the supplied definition; tests then
protect the incumbent structure.

The distinction behind it: *apparent* configurability exposes configurable
representations, names, definitions or extension points while the operational
path imposes one methodology; *actual* configurability lets supported
variations change the relevant behaviour according to the authored
semantics, without the consumer recreating those semantics in code. The
register separates accepting a new definition from executing it, configuring
steps from deriving progression, exposing lifecycle abstractions from
interpreting transitions, and accepting state names from using them
throughout the journey (transfer archive, `sources/pages/common-ground.md`
§ 20 December — Apparent versus actual configurability (candidate research
distinction)).

The name began as a satirical formulation by [the Architect's delegate],
which the Operator endorsed on 20 December: "You may configure it to do
whatever it was hard-coded to do." On 21 December the Operator endorsed
recording it as a candidate anti-pattern "for capture". The quip is not
evidence. Neither is the endorsement.

**Observed.**
- [Observation] Clockwork found one work-package state machine fixed in code,
  identical at the three states it examined, with a second copy of its edge
  table in the Events package; no definition supplies its states, edges or
  guards. Static reading at pinned revisions; nothing was executed
  ([implementation archaeology, short answer](../operation-clockwork-2026-12/implementation-archaeology.md#short-answer)).
- [Observation] On the released CLI (4.0.0rc9), a transition legitimate under
  a novel Mission Type was refused by Core's hard-coded work-package machine;
  a lifecycle declared in a pack could not be referenced by a Mission Type,
  and one placed in the loaded definition was silently ignored. The lifecycle
  is written down six times across four repositories and kept agreed by a
  pinned revision and a 266-case parity corpus
  ([Event Horizon, short answer](../operation-event-horizon/README.md#short-answer)).
- [Observation] The Keystone research page, a draft, records a review
  squad's disposition of methodological entanglement as "Accepted as a lens,
  with a test". That is not an architectural decision; the handover states it
  as "Candidate research" (see CG-MEC-002 on
  [mechanisms and models](./mechanisms-and-models.md#cg-mec-002-methodological-entanglement)).
  The squad found evidence of one way of working in contract shapes as well
  as in content: CLI commands in step data, a required substantive-spec
  field, a test-path convention that presumes code, a research Mission Type
  that copies the software pipeline, and a fallback to the software-development
  default
  ([Keystone § 14.6](../keystone-dispositions-2026-12/README.md#146-the-handovers-5-methodological-entanglement-and-adr-0092)).
- [Observation] Bike Shed identified compensatory local governance copies,
  sync and freshness machinery, and stale rendered material
  ([section 5](../operation-bike-shed-2026-12/README.md#5-evolutionary-assessment-of-core)).
- [Observation] Reported by [the Architect's delegate] from a direct GitHub
  read: in the Saving Grace work, requirement grammar was selected by the
  hard-coded Mission Type identifier `research` at five locations. The work
  referred the missing declaration to Charter #826 and Open Packs #443
  instead of extending a type table (transfer archive,
  `sources/pages/common-ground.md` § 20 December — Evidence of
  purpose-directed implementation after False Dawn). The same record is a
  counterexample to compensatory engineering.
- [Observation] The Operator's synthesis adds four claims: Core's governance
  path did not reliably load supplied packs; tests pinned historical
  provisioning; ledger, reducer and transition semantics were duplicated;
  alternate Mission Types acquired special cases. The register asks that
  these be kept as distinct evidence claims, "not a single proven causal
  chain" (§ 21 December — The Configurable Monolith: apparent configurability
  and implementation-shaped assurance).
- **Unlocated specimen.** The Operator reports that tests demanded
  byte-identical governance artefacts for software-development Mission Types.
  The register says: "exact test path/revision not located in this audit";
  "confirm it before public factual citation". No path or
  revision was located in this audit either. It is not cited here as fact, and
  locating it is a [research need](./experiments-and-hypotheses.md).

**Interpretations.**
- [Interpretation] Clockwork judges the Architect's suspicion "borne out for
  lifecycle semantics, and in part for Mission Type behaviour at every state",
  and calls Core "a software-development tool with a general sequencer in
  it". Clockwork also says two readings of its evidence are defensible and
  does not choose between them.
- [Interpretation] The register's reading: a general sequencer did not
  establish general execution behaviour.

#### CG-MOD-001 The Configurable Monolith's reinforcing loop

*Causal model · Candidate (Operator asked for capture) · candidate causal
model, not a demonstrated repeated cycle*

```mermaid
flowchart TD
    A["Initial concrete use case"] --> B["Hidden assumptions"]
    B --> C["Tests enforce the historical shape"]
    C --> D["New use cases receive conditional accommodations"]
    D --> E["Apparent configurability grows; actual configurability stagnates"]
    E --> F["Historical structure gains authority"]
    F --> G["Further compensation"]
    G -->|"reinforces"| D
```

[Hypothesis] "This is a proposed reinforcing explanation, not a demonstrated
repeated causal cycle" (§ 21 December — The Configurable Monolith). The
edges are the register's sequence; the return edge from further compensation
to new accommodations is this catalogue's drawing of "reinforcing". No case
in the record traces the loop round more than once.

**Recognition test.** The register describes how the anti-pattern shows
itself (§ 21 December — The Configurable Monolith). It shows when a
meaningfully different valid definition, with different steps,
dependencies, states and terminal outcomes, is supplied, and its authored
semantics govern actual progression only once an identifier-specific
branch, a shadow interpreter or an independent validator is added. What
is at stake is the consumer guarantee, not a match with historical
packaging; and *acceptance* of configuration is a different thing from its
*execution*.

The source proposes no new gate, metric, mandatory framework or
implementation commission, and asks for the assessment after Saving Grace.
The unfamiliar-recipe qualification endorsed for Saving Grace's WP07 applies
the same inquiry; it is in [experiments and hypotheses](./experiments-and-hypotheses.md).

**Counterexamples and limits.**
- **Limits of the entry.** It generalises from one case, Core. Its key
  specimen, the tests demanding byte-identical artefacts, is reported by
  the Operator, and its test path and revision were not located. The loop
  of CG-MOD-001 closes by this catalogue's own drawing, not the register's.
- [Observation] RC9 was not wholly unconfigurable. It had partial authored
  step graphs with dependencies, step contracts as data, a workflow a Mission
  could select and a project override, one lifecycle gate bound by pack data,
  and a run template frozen per Mission
  ([Clockwork](../operation-clockwork-2026-12/implementation-archaeology.md#short-answer)).
  A novel Mission-level step sequence ran on the released CLI without change
  ([Event Horizon](../operation-event-horizon/README.md#short-answer)).
- [Observation] WP07 of Saving Grace reportedly removed several type-identifier
  and family assumptions. It does not alter the historical pins and does not
  demonstrate arbitrary lifecycles (transfer archive,
  `sources/pages/common-ground.md` § 20 December — Clockwork archaeology:
  methodological entanglement).
- [Interpretation] Legitimate specialisation is not the anti-pattern: "the
  counterexample is an honestly specialised tool, or a legitimate generic
  engine with constrained vocabulary and documented extension boundaries".
  The failure is claiming a generic capability that execution does not
  supply. Byte equality can be a meaningful fidelity check for a specific
  immutable release, though not a universal test of governance (§ 21
  December — The Configurable Monolith).
- The current, post-Saving Grace behaviour is not yet qualified. The
  register warns against generalising older findings to it.
- "[Saving Grace's] demolition is a remediation opportunity, not empirical
  proof that every removed mechanism or test had no value." (The source uses
  a satirical name for the removal.)
- [Decision] The Architect's direction of 21 December (consolidated
  handover, D8) is that Core's executor is a non-preconfigured,
  definition-driven state machine that interprets the supplied executable
  definition, with no inference from hard-coded Mission Type, step or state
  identifiers (**Decided**;
  [glossary](../../context/glossary.md#candidate-realisation-vocabulary);
  [handover](../../context/architect-handover-2026-12-21-keystone-consolidated.md)).
  That is direction about the alternative. It is not evidence about the
  anti-pattern.

**Constructive practice (research implication, not guidance).** A practice
this points to: qualifying a claim of configurability by executing an
unfamiliar valid definition end to end, and reporting an inexpressible variation as a gap in the contract
rather than accommodating it with an identifier check.

**Related, not synonyms.** The register lists methodological entanglement
(assumptions mistaken for domain semantics), structural ossification (tests
protect accidental structure), inverted assurance (tests manufacture
necessity), compensatory complexity, competing semantic authorities,
Historical Calcification and the Rewrite Death Spiral, and says "these are
not interchangeable". Methodological entanglement and competing semantic
authorities are in [mechanisms and models](./mechanisms-and-models.md);
[CG-PAT-013](#cg-pat-013-inverted-assurance);
[CG-PAT-011](#cg-pat-011-content-duplication-as-capability-compensation);
abstraction fidelity ([Clockwork](../operation-clockwork-2026-12/README.md)).

**Later evidence (22 December 2026).** From
[Operation Ancestral Debt](../operation-ancestral-debt-2026-12/chains.md#5-mission-types), research evidence
read from Core's history, nothing run; one research session; its delegates and reviewers shared its model family, so not independent validation.
- [Observation] The history the entry lacked. Fields of the first Mission
  Type definition language (`workflow.phases`, `validation.checks`) had no
  reader at any sampled release from October 2025 to the base of Saving
  Grace. Comparisons against a type identifier rose from 0 to 29 and fell at
  no sampled release before the removal. The cycle the entry describes is
  seen four times (January, April, September and October 2026).
- [Observation] Two tests may be the specimen this entry lists as not
  located: `test_workflow_software_dev_default_is_byte_stable.py` and
  `test_softwaredev_roundtrip.py`. Neither is confirmed as the one the
  Operator meant.
- [Observation] Against the entry: each turn of the cycle also had a
  proportionate local reason on record; configurability was an externally
  stated need from April 2026; and 19 of the 29 comparisons survive the
  removal, so most of this evidence is about code that was not removed.

**Sources.** As cited.

### CG-PAT-013 Inverted assurance

*Anti-pattern · Candidate (Operator asked for capture) · first recorded
20 December 2026*

**In brief.** Assurance is built from the mechanism outwards: a possible
enforcement mechanism is identified, circumstances are imagined in which it
might help, machinery is introduced, and tests are written that make its
continued existence look indispensable. The tests then protect the
implementation's existence rather than the purpose it was introduced for.

Its positive counterpart, **responsibility-first assurance**, runs the other
way: establish the responsibility, identify the guarantee that follows from
it, determine whether that guarantee is adequately provided, and address a
demonstrated deficiency.

Both come from a note by [the Architect's delegate] of 20 December, which the
Operator endorsed for research capture. The register calls it "research
interpretation, not a ratified engineering process" (transfer archive,
`sources/pages/common-ground.md` § 20 December — Inverted assurance and
mutation as a challenge to necessity).

**Observed.**
- [Observation] Charter #818: after a defect in built-in pack mutability, a
  Lab proposed an additional fail-closed storage check. The Operator endorsed
  the qualification function's distinction: not to commission it until the
  guarantee is established.
- [Observation, reported] The register records a direct reading of the
  pull request at `568be1f`, by a reader it does not name: the cause was
  as reported, a mutability policy that omitted the target pack's own level
  for per-artefact writes; the pull request centralises the rule. Not
  re-read for this catalogue. The pull request's own local verification is
  reported, not rerun (§ 20 December —
  Establish the invariant before multiplying enforcement (Charter #818 /
  B3)).
- [Decision] Since 21 December the Architect's ruling C retires #818's
  level guard once modification is derived on read, and the handover's Q1
  retires pack levels as drivers of domain semantics
  ([rulings](../../context/architect-rulings-2026-12-21-keystone-gaps.md);
  [handover](../../context/architect-handover-2026-12-21-keystone-consolidated.md)).
  The case is evidence about the anti-pattern; the outcome is set by that
  direction.
- [Observation] [Operation Canary](../operation-canary-2026-12.md#the-central-finding-a-signal-produced-but-not-interpreted-or-acted-on)
  found Charter's weekly mutation run producing a signal that nobody
  interpreted or acted on; the effort went to making the run finish.
- [Observation] Charter #823's planted breaks were reported to fail intended
  tests, while two findings were escalated because the old behaviour had no
  accepted design basis (reported; § 20 December — Establish the invariant
  before multiplying enforcement).

**Interpretations.**
- [Hypothesis] Red tests on removal become a false argument for necessity,
  and added enforcement can generate further liabilities, tests and
  compensatory machinery. The register calls this "a liability-production
  hypothesis".
- [Interpretation] The relevant counterfactual "is whether a supported
  consumer loses a legitimate guarantee, not whether an incumbent assertion
  fails".
- [Interpretation] Saving Grace: inherited test failures are "not in
  themselves evidence of a surviving requirement".

**Counterexamples and limits.**
- Not "a claim that all enforcement, test-first development or redundant
  safeguards are harmful". Defence in depth is not prohibited "where
  independently justified" (§ 20 December — Establish the invariant before
  multiplying enforcement).
- A killed mutant may only show that a test notices an incidental
  implementation difference; neither outcome of a mutation run proves that
  the underlying code deserves to exist.
- "Canary's targeted planted-break evidence is promising but does not
  experimentally establish the efficacy of necessity-focused mutation
  analysis." Canary itself: what transfers "is not 'mutation testing works'
  or 'it does not'".
- Charter #824 adopted a necessity-focused survivor disposition in Charter.
  That establishes adoption of guidance, not demonstrated efficacy
  (§ 20 December — Late-watch: evidence of learning, and stale direction as
  a counterexample).
- [Observation] Canary contradicts Forward Bearings R5 for storage paths; the
  two are kept together ([Canary](../operation-canary-2026-12.md#forward-bearings-r5s-premise-is-contradicted-for-storages-write-and-repair-paths)).

**Remediation and trade-offs.** Necessity-focused mutation, using a surviving
mutant to question the code as well as the test, is recorded as a practice:
CG-PRA-005 in [remediations](./remediations.md). Establishing the invariant
before multiplying enforcement (invariant against authorisation policy) is
also there.

**Constructive practice (research implication, not guidance).** A practice
this points to: recovering the guarantee, its owner and its actual consumers
before adding or defending a mechanism, and treating a red test on removal as a question about that
guarantee rather than as its answer.

**Related, not synonyms.** Structural ossification and assurance debt
([glossary](../../context/glossary.md#behaviour-and-governance)); the
enforcement-interaction terms, which the register's coverage review calls
"not identical to inverted assurance"
([glossary](../../context/glossary.md#enforcement-interaction));
[CG-PAT-002](#cg-pat-002-preserve-the-guarantee);
[CG-PAT-012](#cg-pat-012-the-configurable-monolith); Canary's producing,
interpreting and acting.

**Sources.** As cited.

### CG-PAT-014 Release-scope entanglement

*Anti-pattern · Candidate; its maxim adopted elsewhere · first recorded 14 December 2026*

**In brief.** A legitimate restriction on one undertaking, a bounded release
scope, is read as a restriction on independently progressing work. The
register's formulation: "Freeze obligations, not opportunities."

**Observed.**
- [Observation] Bounded RC9 scope was read as withholding otherwise qualified
  pull requests until two mandatory integrity pull requests landed. The
  Operator challenged the waste; the qualification function recognised that
  its own advice had enabled the conflation. After the correction a lander
  reported #8235 landed while the mandatory work stayed open. "No measured
  delivery-time benefit or causal proof beyond reported resumption"
  (transfer archive, `sources/pages/common-ground.md` § Common Ground —
  release-scope entanglement, 14 December 2026).

**Counterexamples and limits.**
- Holding has prospective costs (divergence, rebase and review, delayed
  feedback); inclusion has interaction and compatibility risks. The maxim is
  "not universal invariant or new enforcement rule" (same source).

**Adopted elsewhere.** Wayfinder holds the maxim as a Decided point of
direction: the
[closeout decisions of 14 December](../../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#2-q2--contribution-strategy),
the [roadmap](../../plans/roadmap.md#3-obligations-of-an-integration) and
[Charter integration dependencies](../../plans/charter-integration-dependencies.md#6-reconciled-with-the-roadmap-of-14-december).
Adoption is not evidence that it works.

**Related, not synonyms.** [CG-PAT-003](#cg-pat-003-independent-lifetimes);
architectural entanglement and methodological entanglement, which are
different mechanisms.

**Sources.** As cited.

### CG-PAT-015 Implementation-framed decision solicitation

*Anti-pattern · Candidate (Operator asked for capture) · first recorded
22 December 2026*

**In brief.** A decision is put to the person who owns it as a choice
between changes to the incumbent implementation: which function to keep,
which file to write, which test or gate to alter. The functional problem,
the guarantee at stake and what each option would change for a user are
left out, so the person deciding has to reconstruct the problem before
they can decide it.

It is the failure that
[CG-PAT-001 Semantic Firewall](#cg-pat-001-semantic-firewall) proposes a
response to. That entry already records earlier reported cases; this one
names the failure and adds a later set of specimens.

**How it came here.** Entered on the Operator's yes of 22 December 2026,
given in a question dialog of the dispatcher of the lab of
[the Architect's delegate] and relayed by that dispatcher as a commission
to a research session. This catalogue did not see the dialog. Open Packs
records that its issue 490 "names a Common Ground entry on
implementation-framed decision solicitation; there is none at that
revision" (evidence: open-kitty/open-packs at `9e754b1`,
`packs/foundation/tactics/autonomous-operation-protocol.tactic.yaml`,
`notes`). This is that entry, written afterwards.

**Observed.**
- [Observation, reported] Open Packs issue 490, section "Observed
  problem": "During Operation Shattered Glass (Core, batch 8), the
  performer put three architectural questions to the Operator: metadata
  readers; event-log writes; global-state and scanner gates. Each question
  described incumbent implementation details, test mechanics and proposed
  alternatives. None communicated well enough the underlying functional
  problem, the guarantee it was meant to protect, or the observable
  consequences of each choice. The Operator had to reconstruct each
  problem before they could assess the proposed solutions." The issue is
  reported as filed by the root dispatcher on the Operator's instruction
  of 22 December 2026. The session that wrote this entry could not reach
  the issue; the passage is as the dispatcher of the lab of
  [the Architect's delegate] relayed it on 22 December, stated as verbatim
  and read by that dispatcher from the issue the same day.
- [Observation, reported] Open Packs' tactic describes the same three as
  "each framed by incumbent implementation and test mechanics" (evidence:
  open-kitty/open-packs at `9e754b1`,
  `packs/foundation/tactics/autonomous-operation-protocol.tactic.yaml`,
  `notes`), a description that follows the issue.
- **The three questions' own text was not read for this entry**, by its
  author or by the dispatcher: they were asked in the Operator's own
  Shattered Glass session, and Shattered Glass has no research record on
  Wayfinder. Every account cited here traces to the issue, so they are one
  account of the questions, not several.
- [Observation, reported] The Operator gave guidance on 22 December 2026
  "on asking questions that enable informed decisions" (same file,
  `notes`). Its wording was not read here.
- [Observation] Open Packs changed its operational guidance in response,
  the same day: the escalation step of the foundation tactic
  `autonomous-operation-protocol` was extended, and "Implementation-framed
  questions" is now one of the tactic's named failure modes (evidence:
  open-kitty/open-packs, commits `46189f6` and `ae38229`, read at
  `9e754b1`). The tactic's paired examples, one of them about metadata
  readers, are "an illustration written for this tactic, not those
  specimens".
- [Observation] Earlier cases of the same kind are already in the record.
  Operation Legacy reported escalations in which incidental machinery
  obscured the decision, and the architectural-coherence synthesis found
  escalations loaded with machinery, several of which someone else
  restated without it
  ([CG-PAT-001](#cg-pat-001-semantic-firewall), Observed).

**Interpretations.**
- [Interpretation] Open Packs' wording of what is lost: "A well-formed
  question transfers the decision, not the work required to understand it"
  (issue 490, as relayed; the tactic's escalation step carries the same
  sentence).
- [Hypothesis] The framing follows from where the asker stands. Having
  investigated in terms of the mechanism in front of it, the asker offers
  options that all modify that mechanism, and the question of whether the
  guarantee needs the mechanism is never put. This is the direction of
  reasoning of [CG-PAT-013](#cg-pat-013-inverted-assurance), from the
  mechanism outwards, applied to a question instead of to a test. Not
  tested against these specimens.
- [Hypothesis] It is one more appearance of what
  [Operation False Dawn](../operation-false-dawn-2026-12/evidence/source-false-dawn-report.md#1-short-answer)
  found in section 1, finding 4: local optimisation shows most clearly "at
  the boundary between an architectural objective and an unblocking task",
  and sessions reasoned well where commissions "asked 'what is it for'
  first". A decision request is such a boundary. Not tested either.
- [Hypothesis] Where the vocabulary of one way of working has come to
  stand for the domain
  ([CG-MEC-002](./mechanisms-and-models.md#cg-mec-002-methodological-entanglement)),
  the implementation's terms may be the only ones the asker has for the
  problem. That would make the framing a symptom, not a lapse.

**Counterexamples and limits.**
- Three questions, one undertaking, one batch, one recipient, known here
  only by one report. How many other questions the same undertaking put well
  is not recorded, so this is a set of specimens, not a rate.
- The asking sessions' own account is absent. They may have judged the
  detail necessary.
- Some decisions are about the implementation. The register's open
  question on CG-PAT-001 applies unchanged: "Some legitimate decisions
  concern infrastructure directly. When does a filter omit information the
  decision-maker needs?" The synthesis found two dilemmas that could not be
  stated without the implementation, and judged that the signal, used
  alone, would misread relay effects, writing habit and legitimate
  infrastructure decisions (both as CG-PAT-001 records them).
  Implementation detail in a question is not the fault; its standing in
  for the problem is.
- The response has failure modes of its own, which Open Packs names beside
  this one: "Performative completeness", every element spelt out whatever
  the decision's size, and "Escalating what you could settle". The
  register's coverage review advises against making the Semantic Firewall
  a new approval ritual (as CG-PAT-001 records it), and the Op that made
  the Open Packs change records its request as "no template, gate,
  workflow or new artefact kind" (evidence: open-kitty/open-packs at
  `9e754b1`, `kitty-ops/01MAFJC6NW4HBYFBKTA6KDYQZV.jsonl`).
- Adoption is not efficacy. The guidance was adopted on 22 December 2026.
  No later decision request has been compared with the specimens.

**Remediation and trade-offs.** Operational guidance, which belongs to its
owner and not to this catalogue: the escalation step of Open Packs'
foundation tactic
[`autonomous-operation-protocol`](https://github.com/open-kitty/open-packs/blob/9e754b158e816c3f21d59826dfa74ecc48af4667/packs/foundation/tactics/autonomous-operation-protocol.tactic.yaml).
It is not restated here. No remediation entry is added for it.

**Constructive practice (research implication, not guidance).** The one
[CG-PAT-001](#cg-pat-001-semantic-firewall) points to: stating a decision
in the terms of the guarantee it affects, while keeping the implementation
detail available to anyone who asks for it.

**Related, not synonyms.**
[CG-PAT-001](#cg-pat-001-semantic-firewall), a proposed response, where
this is the failure;
[CG-PAT-013](#cg-pat-013-inverted-assurance), which concerns assurance
built from the mechanism outwards, not questions;
[CG-MEC-002](./mechanisms-and-models.md#cg-mec-002-methodological-entanglement),
a candidate cause, not the same thing; False Dawn section 1, finding 4, a
finding about commissions, of which a decision request is one small case.
Whether this entry and CG-PAT-001 should be one entry is open; they are
kept apart because the capture was asked for under this name.

**Sources.** As cited. Evidence from Open Packs is evidence of what that
repository says, not intended architecture.

## Defined elsewhere

These patterns have their home on another page. They are listed so that the
catalogue is complete; they are not redefined here.

| Pattern | Home | Standing, and later qualification in the register |
|---|---|---|
| Historical Calcification | [Failure patterns](../../handbook/failure-patterns.md#historical-calcification) | Inclusion is the Architect's direction of 11 December; the causal model is a candidate. Later: continued responsibility can justify retention (§ Responsibility-based retirement — transferable insight) |
| Erosion while structure changes: facade laundering, extraction theatre, shared-kernel dumping, compatibility sediment, duplicated contracts, test weakening, mission-local optimisation | [Failure patterns](../../handbook/failure-patterns.md#erosion-while-structure-changes) | Candidates from the advisers' collection of 1 December |
| Rewrite Death Spiral | [Research programme](../../plans/research-programme.md#causal-models); [glossary](../../context/glossary.md#patterns-and-anti-patterns); [failure patterns](../../handbook/failure-patterns.md#not-the-same-as-its-neighbours) | Endorsed candidate (8 December). False Dawn: "regenerating mechanisms are visible during replacement, not a demonstrated repeated cycle" (§ 17 December — Operation False Dawn: liability production during delegation). Paw and Claw: successor inheritance of obsolete containment "is a hypothesis, not established Rewrite Death Spiral causality" (§ Paw and Claw — findings and revised disposition, 13 December 2026) |
| Accommodation Creep (accommodation-driven complexity) | [Failure patterns](../../handbook/failure-patterns.md#not-the-same-as-its-neighbours); [glossary](../../context/glossary.md#patterns-and-anti-patterns); [research programme](../../plans/research-programme.md#mechanisms) | Candidate; Switchyard reportedly supports it only in part. Rare but consequential legitimate requirements are counterexamples (§ Candidate mechanism — accommodation-driven complexity (10 December)) |
| Agentic Learning Scaffold, Agentic Reasoning Scaffold | [ADR-0009](../../adr/0009-discover-the-operational-capability-before-its-software-realisation.md); [discover before building](../../handbook/discover-before-building.md) | Adopted elsewhere: ADR-0009, Accepted 2026-12-18; adoption is not evidence of efficacy. Later: the Lab dispatcher is "a practical, reported instance", with no claim of autonomous, durable or general multi-scale coordination (§ 20 December — Agentic Reasoning Scaffold: the Lab dispatcher as a provisional capability) |
| Explicit reconciliation | [Reconciliation event research](../reconciliation-event-2026-12/README.md) | Candidate pattern and research question; the Operator approved investigation, not implementation. Its specimen (Events #331) is a constructed case, not an observed production occurrence (§ Explicit reconciliation — preserve disagreement and its resolution (18 December)) |
| Purpose before proxy | [Source record](../../context/architect-direction-2026-12-08-purpose-before-proxy.md) | Adopted elsewhere: the engineering directive of 8 December, Charter's DIRECTIVE_056; adoption is not evidence of efficacy |
| Constraint Removal Before Compensation | [Research programme](../../plans/research-programme.md#mechanisms); [glossary](../../context/glossary.md#patterns-and-anti-patterns) | Candidate practice; its operational form is a line of DIRECTIVE_056. Later worked cases, all reported: re-authoring governance natively instead of refusing upgrades (§ 18 December — False Dawn counterexamples: situated challenge and constraint removal); a smaller removal that changed 0 of 4,268 work packages (§ Event Horizon — structural duplication and independent UI composition (18 December)); Core #8362 (§ 19 December — Removing a mechanism without inheriting its supposed obligation) |

Mechanisms and causal models defined elsewhere, and the later evidence for
them, are on [mechanisms and models](./mechanisms-and-models.md).

## Sources

- Transfer archive (export of 21 December 2026), cited by path and heading:
  `sources/pages/common-ground.md`; `sources/pages/legacy-remediation.md`;
  `sources/pages/wayfinder.md`; `sources/historical/7b31cbdc-operation-first-light-reconnaissance.md`;
  `sources/historical/12e20a62-operation-first-light-delivery-mapping.md`;
  `PATTERN_INVENTORY.md`. Provenance and exclusions are on
  [sources](./sources.md).
- Wayfinder research bodies, as linked in each entry. Each carries its own
  limits.
- The [research programme](../../plans/research-programme.md) at `41090ed`,
  § Emerging Patterns & Experiments, for the early register and the capture
  convention.
