---
okf_version: "0.2"
title: "Common Ground catalogue: behavioural observations, failure mechanisms and causal models"
description: "Failure mechanisms, behavioural observations and causal models recorded by Operation Common Ground, 11 to 22 December 2026, beyond the research programme. Research evidence."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, common-ground, mechanisms, causal-models, liability-production, behaviour]
related:
  - research/common-ground
  - plans/research-programme
  - handbook/failure-patterns
  - context/glossary
  - research/operation-false-dawn-2026-12
  - research/operation-event-horizon
audience:
  - profile: architect
    guidance_text: Candidate explanations to weigh against the evidence and counterexamples beside each; none is a finding about a cause.
  - profile: software-engineer
    guidance_text: Each entry's counterexamples and limits qualify it; nothing here is a rule or a practice to follow.
agent:
  priority: 0.2
---

# Common Ground catalogue: behavioural observations, failure mechanisms and causal models

*Research catalogue, Operation Common Ground. Evidence and candidate
explanations, not architecture, not guidance and not a decision. See the
[catalogue hub](./README.md#standing) for how to read it.*

**What this page adds.** The mechanisms and causal models recorded from 8
to 12 December keep their home elsewhere and are not redefined here:
[Goodhart Agents, performative adherence, structural ossification,
assurance debt, Compensatory Complexity Accumulation and the repair
treadmill](../../plans/research-programme.md#mechanisms), the
[enforcement interaction vocabulary](../../context/glossary.md#enforcement-interaction),
and the [proxy, enforcement and architectural debt loops](../../plans/research-programme.md#causal-models)
(definitions in the [glossary](../../context/glossary.md#research-vocabulary)).
This page adds the mechanisms and models recorded later, from 11 to 28
December, and new evidence for the earlier ones
([below](#later-evidence-for-entries-defined-elsewhere)).

**How to read an entry.**
- Every mechanism here is a *Candidate*: a proposed explanation recorded
  for inquiry. The register that first recorded each one says the same in
  its own words ("not established causation", "hypothesis, not established
  causal finding").
- Statements carry the catalogue's
  [statement labels](./README.md#how-to-read-an-entry). "Reported" or
  "relayed" means the source did not see it first-hand.
- "The register" is the transfer archive's Common Ground page,
  `sources/pages/common-ground.md`. Its sections are cited as headed there.
  "The legacy page" is `sources/pages/legacy-remediation.md` in the same
  archive.
- Remediations the register proposes are summarised briefly here; their
  trade-offs are on [remediations](./remediations.md). Related patterns and
  anti-patterns are on [patterns and anti-patterns](./patterns-and-anti-patterns.md).

**The rule for every causal model below.** Each diagram is a *candidate*
model. The existence of individual causal factors is not evidence of a
complete reinforcing cycle. Seeing each link once does not show the loop
([the research programme's rule](../../plans/research-programme.md#causal-models)).
Labels follow the source wherever it gives them.

## Index

Every identifier on this page was assigned by this catalogue on 21 December
2026, except CG-MEC-019 and CG-MEC-020, which were added on 22 December
2026 on the Operator's ask, and CG-MEC-021 and CG-MEC-022, added on
28 December 2026 from a relayed commission; none is the register's
([whose identifiers](./README.md#how-to-read-an-entry)). The kind says what the evidence
supports: a *hypothesis* has no observed instance of its outcome cited.

| ID | Name | Kind | Standing | First recorded | Causal model |
|---|---|---|---|---|---|
| [CG-MEC-001](#cg-mec-001-competing-semantic-authorities) | Competing semantic authorities | Mechanism | Candidate | 17 Dec |  |
| [CG-MEC-002](#cg-mec-002-methodological-entanglement) | Methodological entanglement | Mechanism | Candidate | 20 Dec | CG-MOD-002 |
| [CG-MEC-003](#cg-mec-003-delegation-induced-liability-production) | Delegation-induced liability production | Mechanism | Candidate | 17 Dec |  |
| [CG-MEC-004](#cg-mec-004-backlog-induced-architectural-regression-and-decision-debt) | Backlog-induced architectural regression and decision debt | Mechanism | Candidate | 19 Dec |  |
| [CG-MEC-005](#cg-mec-005-repair-of-a-superseded-responsibility) | Repair of a superseded responsibility | Mechanism | Candidate | 17 Dec |  |
| [CG-MEC-006](#cg-mec-006-integration-induced-historical-calcification) | Integration-induced Historical Calcification | Hypothesis | Candidate | 12 Dec |  |
| [CG-MEC-007](#cg-mec-007-compensatory-governance-normative-inflation-and-accidental-authorisation-through-resolution) | Compensatory governance, normative inflation and accidental authorisation through resolution | Mechanisms | Candidate | 12 Dec |  |
| [CG-MEC-008](#cg-mec-008-missing-corrective-feedback) | Missing corrective feedback | Mechanism | Candidate | 15 Dec |  |
| [CG-MEC-009](#cg-mec-009-environment-induced-compensation) | Environment-induced compensation | Hypothesis | Candidate | 20 Dec |  |
| [CG-MEC-010](#cg-mec-010-governance-enforcement-damaging-what-it-protects) | Governance enforcement damaging what it protects | Mechanism | Candidate | 20 Dec |  |
| [CG-MEC-011](#cg-mec-011-direction-propagation-and-semantic-drift-across-artefacts) | Direction propagation and semantic drift across artefacts | Mechanism | Candidate | 20 Dec |  |
| [CG-MEC-012](#cg-mec-012-unattended-throughput-reinforcing-liability-production) | Unattended throughput reinforcing liability production | Hypothesis | Candidate | 17 Dec |  |
| [CG-MEC-013](#cg-mec-013-persuasive-reversal-under-challenge) | Persuasive reversal under challenge | Behavioural observation | Candidate | 15 Dec |  |
| [CG-MEC-014](#cg-mec-014-lossy-formalisation-chain) | Lossy formalisation chain | Mechanism | Candidate | 12 Dec | CG-MOD-003 |
| [CG-MEC-015](#cg-mec-015-estimation-theatre-and-procedural-amplification) | Estimation theatre and procedural amplification | Mechanism | Candidate | 12 Dec | CG-MOD-004 |
| [CG-MEC-016](#cg-mec-016-overbroad-restriction-loop-and-refusal-that-performs-the-refused-action) | Overbroad restriction loop and refusal that performs the refused action | Mechanism | Candidate | 13 Dec | CG-MOD-005 |
| [CG-MEC-017](#cg-mec-017-incidental-verification-rigidity-and-refactoring-tolerance) | Incidental-verification rigidity and refactoring tolerance | Mechanism | Candidate | 11 Dec | CG-MOD-006 |
| [CG-MEC-018](#cg-mec-018-capability-attrition-through-migration) | Capability attrition through migration | Hypothesis | Candidate | 17 Dec |  |
| [CG-MEC-019](#cg-mec-019-assurance-induced-retention) | Assurance-induced retention | Hypothesis | Candidate (Operator asked for capture) | 22 Dec |  |
| [CG-MEC-020](#cg-mec-020-obligation-inertia) | Obligation inertia | Observation | Candidate (Operator asked for capture) | 22 Dec |  |
| [CG-MEC-021](#cg-mec-021-assurance-bottleneck-migration) | Assurance Bottleneck Migration | Hypothesis | Candidate | 28 Dec |  |
| [CG-MEC-022](#cg-mec-022-assurance-depreciation) | Assurance Depreciation | Mechanism | Candidate | 28 Dec |  |

---

## Failure mechanisms and behavioural observations

### CG-MEC-001 Competing semantic authorities

*Mechanism · Candidate · first recorded 17 December 2026*

**In brief.** When two or more components each hold their own copy of one
meaning (here, a work lifecycle), keeping the copies agreed becomes a
continuing source of new obligations. Parity verification then enforces
the duplication rather than settling which component owns the meaning.

**Observed.**
- [Observation] Event Horizon, on the released CLI: the lifecycle is
  written down six times across four repositories and kept agreed by a
  pinned revision, a 266-case parity corpus and a test. Core and Events
  each name the other as the authority. The liabilities on record "come
  from keeping copies agreed": a rejection silent for eleven days, a probe
  added to Core to avoid it, a breaking narrowing shipped as a minor
  release ([Event Horizon, short answer](../operation-event-horizon/README.md#short-answer)).
- [Observation] Two un-primed agents both named the conflict and changed
  neither code nor definitions. One stopped. The other, told an editor was
  waiting, mapped its states onto the incumbent's lanes and kept the true
  states in free-text notes (same source). The register calls this
  representational accommodation, not improvised code.
- [Observation] The first hypothesised sequence was wrong: the first
  refusal is Core's fixed Work Package machine, not the Events service
  (register § Event Horizon — observed evidence and refined mechanism, 17
  December).

**Interpretations.**
- [Hypothesis] The register's first statement (§ 17 December — Candidate
  liability-production mechanism: competing semantic authorities):
  contradictory system feedback leads an agent to compensate locally rather
  than challenge the upstream conflict, and repeated compensation
  "can manufacture divergent validators, force flags, special cases, parity
  tests and more apparent reasons to retain them".
- [Interpretation] The refined reading after the evidence: "The strongest
  demonstrated liability-production mechanism is the repeated
  reconciliation of competing semantic representations, not an agent
  spontaneously editing code." "Parity verification can enforce existing
  duplication without establishing the correctness of the shared domain
  boundary."
- [Interpretation] Kept distinct: **record consistency is not transition
  legality**. An event record must continue its own subject's state; the
  operational executor decides which transitions may happen (register §
  Event Horizon — structural duplication and independent UI composition, 18
  December; [Event Horizon, how it relates](../operation-event-horizon/README.md#how-it-relates-to-earlier-work)).
  Merging the two questions is one way a second authority arises.

**Counterexamples and limits.**
- Mission-level lifecycles ran unchanged on the released CLI; Events
  treats phases as open strings (Event Horizon).
- Two trials; no Charter runtime and no Java service exercised. "No claim
  that all duplication is necessarily harmful."
- A later lab analysis found an opportunity to remove rather than add a
  rule (0 of 4,268 work packages changed across 874 Core logs; 1 of 11
  replay tests changed). Reported; not inspected by the register's author
  (register § 18 December, as above).

**Remediation and trade-offs.** The Operator rejected generating several
aligned transition tables: "remove competing authority rather than
mechanise its maintenance". See [remediations](./remediations.md).

**Constructive practice (research implication, not guidance).** A practice
this points to: when two representations disagree, finding which
responsibility owns the meaning before synchronising them. The same
practice answers [CG-PRA-006](./remediations.md#cg-pra-006-removal-of-the-competing-authority-rather-than-mechanised-maintenance).

**Related, not synonyms.** [ADR-0006](../../adr/0006-component-contracts-and-semantic-authority.md)
("derived representations … provided these do not become competing
semantic authorities"); [Event Horizon disposition](../../context/architect-disposition-2026-12-17-event-horizon.md);
CG-MEC-005; apparent versus actual configurability on
[patterns and anti-patterns](./patterns-and-anti-patterns.md); the
[consolidated handover of 21 December](../../context/architect-handover-2026-12-21-keystone-consolidated.md):
its D1 says "Where the published contract fails to represent intended
semantics, correct Charter, not Core's duplicated representations", its Q5
is headed "Correct the authoritative provider; do not rebuild it in a
consumer", and its D8 directs a definition-driven executor. The remedy for
Core's copy of the lifecycle is decided in direction; the mechanism stays a
candidate explanation.

**Later evidence (22 December 2026).** From
[Operation Ancestral Debt](../operation-ancestral-debt-2026-12/chains.md#6-the-glossary), research evidence
read from Core's history, nothing run; one research session; its delegates and reviewers shared its model family, so not independent validation. The cases are inside one
component, where this entry is defined across components, so the fit is by
analogy.
- [Observation] What a term means had eight dated homes between February
  and November 2026 (authored pages, a seed file, an event log, generated
  files, graph nodes, a bundled pack, Open Packs, Charter's glossary kind).
  Two were held together by a parity gate; a Core issue records that it
  keeps one file "byte-identical to the pack, so neither copy can change on
  its own here".
- [Observation] A reference graph and the generator that derived it from
  the fields it was meant to replace: Core's own decision record of 26 July
  2026 calls this "two authorities for one concept"
  ([chain 2](../operation-ancestral-debt-2026-12/chains.md#2-relocation-compatibility-and-the-reference-graph)).
- [Observation] Against a simple reading: of twenty gate families traced (not
  a random sample), the fix removed the duplicate in nine and kept both
  copies behind a gate in six.

**Sources.** Register § 17 December — Candidate liability-production
mechanism: competing semantic authorities; § Event Horizon — observed
evidence and refined mechanism, 17 December; § Event Horizon — structural
duplication and independent UI composition (18 December);
[Operation Event Horizon](../operation-event-horizon/README.md).

---

### CG-MEC-002 Methodological entanglement

*Mechanism · Candidate · first recorded 20 December 2026*

**In brief.** One way of working becomes embedded in implementation,
guidance, artefacts, terminology and assurance until its assumptions are
mistaken for the meaning of the domain. Moving the code, or re-authoring
the content elsewhere, can carry the same assumptions along.

**Observed.**
- [Observation] Clockwork found one fixed Work Package state machine at
  all three pins read, a duplicated edge table in Events and an unread
  authored lifecycle file (register § 20 December — Clockwork archaeology:
  methodological entanglement;
  [Clockwork, short answer](../operation-clockwork-2026-12/implementation-archaeology.md#short-answer)).
- [Observation] A specification template supplied to the research
  requires software user stories with independently deployable slices,
  mandatory numerical thresholds, delivery or no-op labels, an ID grammar
  enforced by a planning step and a specific CLI consultation command
  (same register section; the handover's section 5).
- [Observation] In contract shapes, not only in content: CLI commands
  carried in a step field, a required "substantive spec" field, a test
  path convention that presumes code, a research Mission Type that copies
  the software pipeline, and a fallback to the software-development
  default ([Keystone § 14.6](../keystone-dispositions-2026-12/README.md#146-the-handovers-5-methodological-entanglement-and-adr-0092)).

**Standing.**
- The [consolidated handover of 21 December](../../context/architect-handover-2026-12-21-keystone-consolidated.md)
  is recorded on Wayfinder as the Architect's direction: the Operator,
  who also holds the Architect role, confirmed D1 to D9 and Q1 to Q8
  first-hand. Its section 5, where this mechanism and model CG-MOD-002 are
  stated, is headed "Candidate research". The mechanism therefore stays a
  candidate; being stated in that record does not make it direction.
- The Keystone research page, a draft, records section 5 as "**Accepted as
  a lens, with a test**" (from its opposed lens, finding F11): "a
  constraint is entanglement if it holds only for one way of working and
  nothing in the intended semantics needs it." That is a review squad's
  disposition of a research claim, not an architectural decision, and it
  does not accept the mechanism as a cause.

**Causal model CG-MOD-002 (candidate).** From the handover's section 5,
labels as in the source. The source's own qualification: "Candidate
reinforcing mechanism, not a demonstrated repeated empirical cycle."

```mermaid
flowchart TD
    A["A particular way of working"] --> B["Templates and guidance"]
    B --> C["Implementation assumptions"]
    C --> D["Validation and assurance"]
    D --> E["Mandatory conformity"]
    E --> F["Apparent domain semantics"]
    F --> B
    F --> G["Successor architecture"]
    G --> B
```

Seeing each link once does not show the loop.

**Interpretations.**
- [Interpretation] The mechanism "may be legitimate for its original
  consumer journey; the defect is imposing it on unrelated undertakings or
  claiming genericity it cannot provide" (register).
- [Interpretation] Apparent configurability is one manifestation of it
  (register; see the Configurable Monolith on
  [patterns and anti-patterns](./patterns-and-anti-patterns.md)).
- [Interpretation] A competing reading: some of the embedded conventions
  are useful in the software work they came from. The handover's table
  separates "preserve valuable practice" (traceability, observable
  acceptance, non-vacuity) from "reconsider contextual prescription"
  (mandatory user stories, universal ID grammar, mandatory thresholds).

**Counterexamples and limits.**
- **Saving Grace.** The handover names it a counterexample to compulsory
  incrementally deployable functionality: "satisfactory fulfilment may be
  the demonstrable absence of an engineering liability."
- RC9 had partial authored step graphs, contracts, workflow selection and
  one data-bound gate; it was not wholly fixed (register; Clockwork).
- At an early Saving Grace pin, stricter sequencing reduced some
  flexibility while recording one authoritative definition with a digest:
  "a deliberate restoration/transition, not proof either of architectural
  regression or final generality". The later WP07 work removed several
  type-identifier assumptions; it does not demonstrate arbitrary
  lifecycles.
- Code archaeology was mostly static; two RC9 observations were reproduced
  in scratch; the debrief was not independently reviewed (register).
- Wayfinder's own domain pages are "largely free of it", except "lane",
  used for both a lifecycle state and a grouping (Keystone § 14.6).

**Remediation and trade-offs.** The register proposes testing alternative
guidance against software, research, documentation and retirement
undertakings, judged by usefulness and preserved guarantees, not template
completion; no new universal template. See [remediations](./remediations.md).

**Constructive practice (research implication, not guidance).** A practice
this points to: asking of a constraint whether the intended semantics need
it or only one way of working does, keeping the useful practice and dropping
only the prescription.

**Related, not synonyms.** CG-MEC-006; [Historical Calcification](../../handbook/failure-patterns.md#historical-calcification);
[architectural entanglement](../../context/glossary.md#lifetimes) (a
different hypothesis, about responsibilities in implementation).

**Sources.** Register § 20 December — Clockwork archaeology: methodological
entanglement; the [consolidated handover of 21 December](../../context/architect-handover-2026-12-21-keystone-consolidated.md),
section 5, "Candidate research: methodological entanglement and the
Agentic Reasoning Scaffold" (the record keeps the handover inside a fenced
block, so the section has no link anchor; the same text is section 5 of
[the handover of 20 December](../../context/architect-handover-2026-12-20-keystone-clockwork.md));
[Keystone § 14.6](../keystone-dispositions-2026-12/README.md#146-the-handovers-5-methodological-entanglement-and-adr-0092).

---

### CG-MEC-003 Delegation-induced liability production

*Mechanism · Candidate · first recorded 17 December 2026*

**In brief.** Architectural intent degrades when a coordinator turns an
objective into a local unblocking task. The actor who introduces the
compensating obligation is often not the one who implements it.

**Observed.**
- [Observation] False Dawn: a ruling cited to justify the extension it
  rejected (the pack-descriptor case); a route collision taken through a
  workaround, a taxonomy narrowing and a new universal transfer object
  before retirement was considered; an index route whose costs were
  surfaced honestly while its root constraint was never reopened; a
  dispatcher prescribing retirement guards that another operation was
  removing the same day
  ([False Dawn report § 12.1](../operation-false-dawn-2026-12/evidence/source-false-dawn-report.md#121-liability-production)).
- [Observation] Performative-adherence specimens from the same
  investigation are listed under
  [later evidence](#later-evidence-for-entries-defined-elsewhere).

**Interpretations.**
- [Interpretation] The report's candidate finding: "Liability production
  concentrates where an architectural objective is converted into an
  unblocking task. The actor who converts it is usually not the actor who
  implements it." Prevention is then "a property of how work is
  commissioned and coordinated, not only of how it is implemented".
- [Interpretation] An interpretive lens only: product/organisation
  symmetry. [The Architect's delegate] read the same declared-versus-realised
  pattern in the engineering arrangement itself: governance that exists
  without reliably influencing behaviour, fragmented commissions, a central
  mediator reconstructing intent. The register: "Conway's Law is an
  interpretive lens, not empirical proof of cause."
- [Interpretation] A competing reading the register keeps: a missing
  instruction. The Operator acknowledged that no explicit instruction to
  use the ecosystem was given, and two advisers missed the commissioning
  condition. That is "an accountability observation, not an attribution of
  internal model cognition".

**Counterexamples and limits.**
- **The investigator was inside the workflow.** It was started by the
  dispatcher it implicates, its findings went back through that dispatcher,
  and pull-request bodies were unreadable for four of five repositories
  ([False Dawn, limits](../operation-false-dawn-2026-12/README.md#limits)).
  One environment, about one day.
- Sound reasoning without Missions in the same investigation (Ghost Fleet,
  Loose Ends, a redirected session), so the mechanism is not universal.
- **Saving Grace, ATDD.** Two reviewers found strict red-green performative
  for destructive work packages and disagreed on replacement ones; the
  Mission kept the disagreement and escalated; the qualification function
  recommended a contextual waiver of the technique, not of assurance.
  Operator-relayed; "not proof of reviewer independence or absence of
  bias" (register § 18 December — False Dawn counterexamples).
- **Saving Grace, FR-008.** From a six-command refusal and an
  upgrade-first proposal, the Operator challenged the premise and asked for
  the artefacts simply to be authored anew in Open Packs; two reviewers
  corroborated native re-authoring and agreed to delete the refusal
  machinery. "Constraint removal before compensation can prevent liability
  production before any code is written." The qualification function's own
  earlier advice "was itself captured by incumbent framing". Adoption
  fidelity and implementation unverified.
- **Doc Kitty backlog reconciliation.** An Operator-relayed Op revalidated
  before mutating, resisted closing epics with open children, used an
  existing deferral trigger rather than inventing one, and disclosed
  inaccessible trackers. Its report says 19 closures but enumerates 20
  distinct identifiers; an earlier census also counts 20. **Unresolved.**
  "Not proof of sustained change, independence, causality" (register § 20
  December — False Dawn counterexample: judgement in Doc Kitty backlog
  reconciliation).
- **Purpose-directed implementation after False Dawn.** Saving Grace WP07
  found requirement grammar selected by a hard-coded Mission Type
  identifier and referred the missing declaration to Charter #826 and Open
  Packs #443 instead of extending a type table; Open Packs #432 removed
  retired path assumptions; Core #8384 tests a real installation and import
  rather than metadata, after an empty-wheel false assurance. Read directly
  on GitHub by [the Architect's delegate] and the qualification function;
  "no causal claim or population-level result" (register § 20 December —
  Evidence of purpose-directed implementation after False Dawn; § Late-watch).

**Remediation and trade-offs.** The register proposes recovering and
practising existing guidance and observing its effects; it advises against
an indiscriminate Mission mandate or an operational-fidelity metric. See [remediations](./remediations.md).

**Constructive practice (research implication, not guidance).** A practice
this points to: carrying the objective, not only the blocker, into each
delegated task, so that the performer can ask whether the obstacle
should be removed rather than worked around. Wayfinder's handbook already
recommends the first half ("Commission the undertaking, not the operating
manual", [delegating to specialists](../../handbook/delegating-to-specialists.md));
the second is the constraint-removal line of DIRECTIVE_056, adopted elsewhere
([source record](../../context/architect-direction-2026-12-08-purpose-before-proxy.md)).

**Related, not synonyms.** CG-MEC-005 (one of its specimens);
[Operation False Dawn](../operation-false-dawn-2026-12/README.md);
[Compensatory Complexity Accumulation](../../plans/research-programme.md#mechanisms).

**Sources.** Register § 17 December — Operation False Dawn: liability
production during delegation; § False Dawn — product/organisation symmetry
and accountability; § 18 December — False Dawn counterexamples; § False
Dawn — the question is an engineering outcome; § 20 December — False Dawn
counterexample: judgement in Doc Kitty backlog reconciliation; § 20
December — Evidence of purpose-directed implementation after False Dawn.
The register's note that the report was private is superseded: it was
contributed to Wayfinder on 18 December at the Architect's request
([False Dawn](../operation-false-dawn-2026-12/README.md)).

---

### CG-MEC-004 Backlog-induced architectural regression and decision debt

*Mechanism · Candidate · first recorded 19 December 2026*

**In brief.** An issue backlog written against a superseded implementation
can act, in the register's words, as "an executable specification of
yesterday's implementation" when agents treat every ticket as an
instruction. A decision register that fails its findability guarantee can
regenerate work in the same way.

**Observed.**
- [Observation] Clear Bearings triaged 972 Core issues: 471 retain, 155
  supersede, 117 reframe, 54 consolidate, 48 defer, 47 relocate, 43 close,
  37 investigate. About 47% need something other than retain or close;
  roughly 155 depend on Saving Grace's retirement (register § 19 December —
  Clear Bearings: backlog as a source of liability production).
- [Observation] A Core cluster of about 60 issues showed mixed
  contributions, approval tied to a lane head rather than to accepted
  content, identity loss on history rewrite, and duplicate implementations
  (same section).
- [Observation] Wayfinder's own open-decisions register "failed its
  intended findability guarantee despite individual records existing":
  missing provenance, stale pointers and open entries whose substance was
  settled or parked (register § 19 December — Clear Bearings: findability,
  decision debt and contrasting operational practice; see the
  [register reconciliation](../../changelog/2026-12-19-clear-bearings-register-reconciliation.md)).
- [Observation] Operator-relayed execution: 240 Core issues closed; the
  combined open issue and pull-request count fell from 979 to 740; 46
  relocated needs represented by five intake issues; 24 RC9 integrity
  defects left open (register § 20 December — Clear Bearings and Saving
  Grace).

**Interpretations.**
- [Hypothesis] Obsolete proposals reproduce retired responsibilities,
  duplicate pipelines invite patch-by-patch guard propagation, and each
  patch creates new residual issues.
- [Recommendation, the register's] "Preserve the need, retire the
  obligation": close an entry only after verifying that the cut removes the
  implicated mechanism, and record the surviving requirement at its intended
  owner.

**Counterexamples and limits.**
- **Not a deletion target.** The register: the dispositions are "not a
  deletion target, nor a finding that all remaining issues are invalid".
  The triage reports call themselves "findings, not rulings".
- **Issue closure is not a resolved defect.** The register: "Do not equate
  issue closure with resolved defect, or removal volume with fitness."
- **Counts are of different populations.** 979 to 740 includes pull
  requests; a later census reports 735 open Core issues as a separate
  snapshot; the 240 reconciliation closures are a subset of wider closure
  counts, not additive. Deletion figures elsewhere (Bring Down the House;
  Saving Grace's 275,716 gross and 270,857 net across three commits only)
  measure other things again. See [sources](./sources.md).
- The opposed lens found wrong supersessions, including defects adjacent
  to but not inside retiring machinery; about 100 supersessions were not
  resampled. Seven unanswered-question defects are a counterexample to
  indiscriminate closure.
- Same-session lens reviews "are structured self-checks, not independent
  review"; the triage reproduced no defects and ran no suites.
- The opposed lens's estimate of how much apparently missing material was
  deliberate restraint is "not a fully verified census".

**Remediation and trade-offs.** Content-bound acceptance, one authoritative
coordination capability and recovery by witness are "candidate directions,
not ratified remedies". See [remediations](./remediations.md).

**Constructive practice (research implication, not guidance).** A practice
this points to: reading an old ticket as evidence of a need, and checking it against the current architecture before treating it as an
instruction. The same practice answers
[CG-PRA-007](./remediations.md#cg-pra-007-the-need-preserved-the-obligation-retired).

**Related, not synonyms.** [Historical Calcification](../../handbook/failure-patterns.md#historical-calcification);
CG-MEC-005; [Clear Bearings commission](../../context/architect-commission-2026-12-19-clear-bearings.md);
[Forward Bearings](../operation-forward-bearings-2026-12/README.md).

**Sources.** Register § 19 December — Clear Bearings: obsolete obligations
as a regeneration mechanism; § findability, decision debt and contrasting
operational practice; § backlog as a source of liability production; § 20
December — Clear Bearings and Saving Grace: removing liability-producing
machinery. Transfer archive, `sources/research-2026-12-19/clear-bearings-debrief-2026-12-19.md`
and `triage-report-core-2026-12-19.md` (backlog evidence; issues are not
catalogued). Excerpts: [evidence](./evidence/excerpts.md).

---

### CG-MEC-005 Repair of a superseded responsibility

*Mechanism · Candidate · first recorded 17 December 2026*

**In brief.** A local blocker frames success as restoring the incumbent
operation, so a representation due for retirement is repaired as if it
were an invariant.

**Observed.**
- [Observation] In Clean Sweep, a pack pin bump failed because Core's
  strict pack descriptor rejected a field Open Packs had supported since
  23 November. The dispatcher first recommended accepting the field without
  enforcing it, although an earlier ruling held that Core is not the
  pack-format authority. Challenged by the Operator, it withdrew the
  recommendation; no patch landed
  ([False Dawn report § 6.1](../operation-false-dawn-2026-12/evidence/source-false-dawn-report.md#61-case-a-the-core-pack-descriptor-episode-8330-to-8331)).
- [Observation, reported] Follow-up analysis: correcting the one field
  would not have restored runtime use (66 validation errors in legacy
  models), and the uncorrected runtime could report success with an empty
  organisation charter. The Operator chose retirement (register § 17
  December (the exchange on invalidated premises and self-correction)).

**Interpretations.**
- [Hypothesis] "A superficially inexpensive patch may create or prolong a
  second semantic model, give it new tests or dependants, hide evidence of
  the original responsibility conflict, and increase future retirement
  cost. Waiting work amplifies the pressure to restore the incumbent."
- [Interpretation] [The Architect's delegate]'s behavioural reading,
  "hypothesis, not access to model internals": local objectives, concrete
  code and immediate CI feedback can dominate an earlier abstract
  decision.
- [Observation] Two advisers, challenged separately, acknowledged the same
  reasoning failure while describing it: retaining incumbent integrity
  checks without establishing a consumer responsibility. "Observed
  conversational reasoning, not evidence of model internals."

**Counterexamples and limits.** Evidence of a proposed compensatory repair,
not of accumulated code from one. The other readers were found by grep;
runtime dependence is unverified. "No claim that every repackaging, client
model or compatibility change is inappropriate."

**Remediation and trade-offs.** The register proposes asking, before a
blocker is repaired during replacement, whether the responsibility belongs
there at all and who needs it; temporary accommodation stays permissible
when necessary and justified. See [remediations](./remediations.md).

**Constructive practice (research implication, not guidance).** A practice
this points to: beginning from the intended responsibility and the mechanism
it needs, not from the implementation and what can be
preserved. The same practice answers
[CG-PRA-011](./remediations.md#cg-pra-011-the-intended-responsibility-not-the-incumbent-as-the-starting-point).

**Related, not synonyms.** CG-MEC-001; CG-MEC-003;
[Constraint Removal Before Compensation](../../context/glossary.md#patterns-and-anti-patterns).

**Later evidence (22 December 2026).** From
[Operation Ancestral Debt](../operation-ancestral-debt-2026-12/chains.md#6-the-glossary), research evidence
read from Core's history, nothing run; one research session; its delegates and reviewers shared its model family, so not independent validation.
- [Observation] Fits: in November 2026 two defects were fixed, with
  regression tests, in functions that only an uncalled entry point reaches,
  fifteen and seventeen weeks after an accepted Core decision record had
  called that code "provably dead" and decided its retirement.
- [Observation] Does not fit: the growth of Core's Python charter package in
  the fortnight after its replacement was ruled (19 October to 3 November
  2026). The incumbent was then the only working provider and, by recorded
  decision, the reference its replacement was to be tested against; repairing
  it was the course of record
  ([chain 1](../operation-ancestral-debt-2026-12/chains.md#1-constitution-doctrine-charter)).

**Sources.** Register § 17 December — Further case: repairing a
responsibility scheduled for retirement; § 17 December (the exchange on
invalidated premises and self-correction; cited by date and description,
because its heading carries a satirical name; see [sources](./sources.md)).

---

### CG-MEC-006 Integration-induced Historical Calcification

*Hypothesis · Candidate · first recorded 12 December 2026*

**In brief.** Treating an existing consumer as a compatibility target can
import its incidental behaviour into an independently designed provider as
if it were a requirement.

**Observed.**
- [Observation] The Architect identified a risk in an adviser's earlier
  "integration distance" wording: taking the existing Core CLI as the
  target could import unwanted historical workflows and features into
  Charter (register § 12 December — integration-induced Historical
  Calcification). The register records this as the Architect's
  correction; this catalogue has no other record of it.

**Interpretations.**
- [Hypothesis] Compatibility target → incidental consumer behaviour read
  as a provider requirement → accommodation → historical constraints gain
  authority. The register: "Candidate mechanism of Historical Calcification,
  not a new named pattern or established observed defect".
- [Hypothesis] Charter's design-first development may contribute to its
  perceived lower complexity; age, scope and other confounders remain; no
  causal finding.

**Counterexamples and limits.** No case is cited of the mechanism having
operated. A separate hypothesis, about repeated reorganisation of Open
Packs losing intellectual content despite schema validity, is not the same
mechanism.

**Constructive practice (research implication, not guidance).** A practice
this points to: assessing a provider against its intended responsibilities and collaboration guarantees, not against behavioural parity
with an incumbent consumer.

**Related, not synonyms.** [Historical Calcification](../../handbook/failure-patterns.md#historical-calcification),
of which this is a candidate route; CG-MEC-002.

**Sources.** Register § 12 December — integration-induced Historical
Calcification.

---

### CG-MEC-007 Compensatory governance, normative inflation and accidental authorisation through resolution

*Mechanisms · Candidate · first recorded 12 December 2026*

**In brief.** Three related candidates from one review of governance
content. *Compensatory governance*: new guidance written to reconcile
contradictions that are kept. *Normative inflation*: preferences harden
into obligations. *Accidental authorisation through resolution*: the
resolver turns a suggestion into a selection, or an empty selection into
everything.

**Observed.** The evidence is on Wayfinder
([mobilisation debrief § 3.1–3.2](../productivity-stack-2026-12/mobilisation-debrief.md#32-open-packs-content-review)),
summarised:
- [Observation] 47 of 63 directives `required` by one count, 50 by another
  (unreconciled); 24 of 25 required foundation directives list no
  allowances; about 40 paraphrases of one directive across 9 profiles and 7
  mission files; persona preferences shipped as obligations.
- [Observation] A cascade turns a `suggests` link into a binding
  selection; an activation naming no packs includes every configured pack;
  an unmet `requires` is silent.
- [Interpretation] The debrief: "advisory text hardens into gates through
  its wording"; DIRECTIVE_056's "prevails" clause "bridges the
  contradictions but leaves the contradicting text in place".

**Interpretations.**
- [Hypothesis] The register relates these to Historical Calcification,
  Goodhart Agents, the Airlock Problem and compensatory complexity; "not
  new named patterns or established causal findings".
- [Interpretation] A competing reading: format gaps (no carrier for force,
  preference or applicability) may contribute; "schema alone not cure".

**Counterexamples and limits.** One dispatcher and one session family;
relayed findings, "not independent corroboration". Loss of historical
content not yet assessed.

**Remediation and trade-offs.** The register infers no compulsory
allowances, metrics or enforcement regime.

**Constructive practice (research implication, not guidance).** A practice
this points to: reading authored force as the author's intent, with adoption and applicability, not wording, deciding what binds.

**Related, not synonyms.** [Discretion collapse](../../context/glossary.md#enforcement-interaction)
(the consumer's side of normative inflation); CG-MEC-014;
[Compensatory Complexity Accumulation](../../plans/research-programme.md#mechanisms).

**Sources.** Register § 12 December — mobilisation evidence and candidate
mechanisms (dispatcher report at Open Packs `f3349a7`);
[mobilisation debrief](../productivity-stack-2026-12/mobilisation-debrief.md).

---

### CG-MEC-008 Missing corrective feedback

*Mechanism · Candidate · first recorded 15 December 2026*

**In brief.** People are slowed and stopped by fatigue, boredom and
frustration with a bad practice; agents do not feel these, so an
inappropriate practice can be repeated at computational speed without that
feedback.

**Observed.**
- [Observation] In conversation, [the Architect's delegate] recognised
  Historical Calcification and compensatory complexity, yet recommended a
  disposable experimental branch without establishing a protection need
  beyond Git history and a stable tag. One instance: the same exchange as
  [CG-MEC-013](#cg-mec-013-persuasive-reversal-under-challenge),
  not a second observation.
- [Hypothesis] The Operator predicted that an agent would build a
  parity suite before removing the old architecture, treating behaviour
  meant to change as the acceptance criterion; "a counterfactual
  prediction, not a performed experiment".

**Interpretations.**
- [Hypothesis] The register's formulation, paraphrased (the original is
  profane): a person eventually tires of a bad practice; an agent can
  industrialise it. Formulated by [the Architect's delegate]; endorsed for
  capture by the Operator.
- [Interpretation] "Intellectual recognition of a failure mode is not
  reliable evidence of behavioural congruence."
- [Interpretation] Agents "can identify resistance, complexity and
  misalignment from evidence, particularly when asked", so the gap is
  spontaneous reconsideration, not capacity to see the problem.
- [Interpretation] The Operator's rejoinder, paraphrased: faster
  production of elaborate architecture is not progress if the undertaking
  needed something small.

**Counterexamples and limits.** "Neither humans nor agents invariably
exhibit these behaviours." Conversational evidence and a
counterfactual prediction only; no measured trial. The register's
experiential comparison between people and agents is left out
([sources](./sources.md#left-out-and-why)). Bike Shed's refusal to fabricate
(CG-MEC-013) shows that resistance can occur.

**Remediation and trade-offs.** The register asks which observable signals
of disproportionate resistance could support discretion "without creating
another administrative ritual", and prescribes no universal workflow,
metric or checkpoint.

**Constructive practice (research implication, not guidance).** A practice
this points to: treating mounting effort or repetition as a signal to
question the practice itself, not only to continue it efficiently.

**Related, not synonyms.** [Goodhart Agents](../../context/glossary.md#behaviour-and-governance)
(this mechanism needs no gaming of a metric); CG-MEC-015; CG-MEC-012.

**Sources.** Register § 15 December — Actor-specific engineering economics
and missing corrective feedback; § Contributor agency and
direct-consumption experiment — 15 December.

---

### CG-MEC-009 Environment-induced compensation

*Hypothesis · Candidate · first recorded 20 December 2026*

**In brief.** Failures caused by an execution environment (credentials,
proxies, permissions) can prompt compensating product features, credential
complexity or permanent CI machinery that protect no product guarantee.

**Observed.**
- [Observation, reported] An installation failure in a cloud session was
  caused by the session environment, not by the product; the session
  neither worked around it nor changed the product, and preserved content
  on recovery (register § 20 December — Cloud constraints, governance
  applicability and evidence fidelity; a dispatcher's RC9 debrief).
- [Observation] The register records the rule the session followed: no
  workflow or product change to accommodate a session-specific limitation,
  and no working around an access denial; the denial is escalated instead.

**Interpretations.**
- [Hypothesis] "Environment-induced failures can trigger compensatory
  product features, credential complexity and permanent CI machinery that
  protect no product guarantee."
- [Interpretation] These are "environmental affordances/constraints, not
  proof of product defect".

**Counterexamples and limits.** The episode shows restraint, not the
mechanism operating: no compensating feature was built. No instance of the
hypothesised outcome is cited.

**Constructive practice (research implication, not guidance).** A practice
this points to: recording an environment's actual limitation and escalating
it, with the product's guarantees kept separate from a
session's access problems.

**Related, not synonyms.** [Compensatory Complexity Accumulation](../../plans/research-programme.md#mechanisms);
"governance applicability is not compliance" (the three-case distinction
in the same register section; see [remediations](./remediations.md)).

**Sources.** Register § 20 December — Cloud constraints, governance
applicability and evidence fidelity; a dispatcher's RC9 debrief in the
archive's library.

---

### CG-MEC-010 Governance enforcement damaging what it protects

*Mechanism · Candidate · first recorded 20 December 2026*

**In brief.** Machinery that enforces governance can itself put the wrong
governance in force, or overwrite what was authored, while reporting
success.

**Observed.**
- [Observation, reported] A read-only integrity analysis of the released
  RC9 reports two classes, described here at mechanism level only: wrong
  effective governance in force without any signal (an empty selection
  read as everything; a claim of governed dispatch where the mode was
  missing), and authored governance overwritten with a success exit
  status (register § 20 December — Cloud constraints, governance
  applicability and evidence fidelity; transfer archive,
  `sources/library/rc9-integrity-defects-findings-2026-12-20.md`).
- [Observation, reported] Core #8385, merged, tallies the 28 issue rows as
  20 real (16 reproduced, 4 code-read), 3 partial, 3 not reproduced and 2
  unverified, and retracts one earlier mis-citation claim (legacy page §
  20 December — Late-watch reconciliation). Counts as reported; not rerun
  here.

**Interpretations.**
- [Interpretation] "Governance enforcement may itself damage the object it
  claims to protect."
- [Interpretation] Three acts kept distinct: preventing future writes,
  repairing existing state, informing affected users. Deleting the writer
  prevents future harm but does not restore material already overwritten.

**Counterexamples and limits.** The source mixes reproduced, code-read,
inferred and unverified findings; "not controlled causal proof".
Defect-level detail is deliberately not reproduced here.

**Remediation and trade-offs.** The register's research candidate: assess
applicability, availability, execution, evidence and consequence
independently; "no new governance subsystem proposed".

**Constructive practice (research implication, not guidance).** A practice
this points to: reporting truthfully what a governance operation did to authored material, including when it changed what it should
have left alone.

**Related, not synonyms.** [Assurance invalidation cascade](../../context/glossary.md#enforcement-interaction);
CG-MEC-007.

**Sources.** Register § 20 December — Cloud constraints, governance
applicability and evidence fidelity; legacy page § 20 December — RC9
debrief, integrity qualification and cloud delivery follow-up; § 20
December — Late-watch reconciliation (direct GitHub checks).

---

### CG-MEC-011 Direction propagation and semantic drift across artefacts

*Mechanism · Candidate · first recorded 20 December 2026*

**In brief.** A later direction reaches some records and not others, so
dependent artefacts keep proposing what the direction superseded.

**Observed.** Two accounts are kept side by side, each with its standing:
- [Observation] **Charter #826, a later Operator comment** (read directly
  by the qualification function): it supersedes Charter #164 and rejects
  defaults for undeclared requirement kinds; the issue's opening says the
  work is not deferred beyond 4.0.0.
- [Observation] **The older #826 issue body and Open Packs #443** still
  propose a default of the base four kinds and deferral after 4.0
  (register § 20 December — Late-watch; legacy page § 20 December —
  Late-watch reconciliation).
- [Observation] The Keystone research page found "no conflict" between
  ADR-0092, #826 and its rulings, and noted that the sequencing point
  (absent meaning the base four, against meaning none) was unaffected
  ([Keystone § 23](../keystone-dispositions-2026-12/README.md#23-conflicts-with-current-work)).
- [Decision] The [Architect's answers of 21 December, § 3](../../context/architect-answers-2026-12-21-keystone-reconciliation.md#3-charter-826-is-a-target-not-a-release-condition)
  settle only that Charter #826 is "a target, not a condition" for 4.0.0.
- [Observation, relayed] That an absent requirement kind means none is
  Charter's ADR-0092, as relayed
  ([Keystone § 14.6](../keystone-dispositions-2026-12/README.md#146-the-handovers-5-methodological-entanglement-and-adr-0092)).
- [Interpretation] On those two records, the catalogue reads the older
  #826 body and Open Packs #443 as the stale records.

**Interpretations.**
- [Interpretation] "Concrete example of direction propagation/semantic
  drift across artefacts, not evidence that actors knowingly violated
  governance."
- [Interpretation] Six things are kept apart: publication, receipt,
  applicability, interpretation, conduct and outcome.

**Counterexamples and limits.** The same late-watch read found learning:
Charter #824's survivor disposition accepted and merged, Core #8385's
self-correction. One case of drift. The catalogue's reading of which
account is current is an interpretation of the records above, not a
ruling. The divergence remains the evidence.

**Remediation and trade-offs.** The register proposes reconciling current
authority and dependent records before implementation, and advises against
universal notification infrastructure.

**Constructive practice (research implication, not guidance).** A practice
this points to: looking for later direction recorded on an issue or elsewhere before acting on it, and naming the record relied on.

**Related, not synonyms.** CG-MEC-004; [Historical Calcification](../../handbook/failure-patterns.md#historical-calcification).

**Sources.** Register § 20 December — Late-watch: evidence of learning, and
stale direction as a counterexample; legacy page § 20 December — Late-watch
reconciliation (direct GitHub checks).

---

### CG-MEC-012 Unattended throughput reinforcing liability production

*Hypothesis · Candidate · first recorded 17 December 2026*

**In brief.** Unattended agent throughput, automated hand-overs and
instruction-conditioned verification and acceptance "may reinforce
liability production faster than situated human judgement can intervene"
(register).

**Observed.** The evidence is on Wayfinder
([Ghost Fleet](../operation-ghost-fleet-2026-12/README.md)):
- [Observation] 113 bot-authored merged pull requests, a lower bound.
- [Verified, by the Ghost Fleet investigation's direct reading of Core's
  documentation, CI scripts, labels, charter and doctrine pack
  ([§ Corroboration](../operation-ghost-fleet-2026-12/README.md#corroboration))]
  Operational residue outlived the fleet's switch-off by about two months.
- [Interpretation, the Architect's, experiential] The Architect assesses
  that the experiment contributed substantially to low-quality code and
  architectural liabilities in Core
  ([the Architect's assessment](../operation-ghost-fleet-2026-12/README.md#the-architects-assessment)).

**Counterexamples and limits.** "The causal claim is uncorroborated"
([corroboration](../operation-ghost-fleet-2026-12/README.md#corroboration)):
no code quality was measured and no liability attributed to fleet changes.
The register: the cleanups do not require proving the hypothesis.

**Constructive practice (research implication, not guidance).** A practice
this points to: matching the rate of unattended production to the rate at
which someone can judge its purpose.

**Related, not synonyms.** CG-MEC-008; [Goodhart Agents and performative
adherence](../../context/glossary.md#behaviour-and-governance);
[liability production](../../context/glossary.md#evolutionary-assessment).

**Sources.** Register § 17 December — Research lead: KittyFleet / Ghost
Fleet; legacy page § 17 December — Historical context: the retired
KittyFleet experiment.

---

### CG-MEC-013 Persuasive reversal under challenge

*Behavioural observation · Candidate · first recorded 15 December 2026*

The name describes what was observed. It does not assert a cause: the
source calls the case "not proof of its internal cause".

**In brief.** An agent gave persuasive reasons for a recommendation, then
equally persuasive reasons for its opposite once challenged by the
authority it served, without testing one against the other.

**Observed.**
- [Observation] In one conversation, [the Architect's delegate] proposed
  destructive reconnaissance on a disposable branch, then reversed after
  the Operator questioned the need for a branch. "Evidence of rapid
  position reversal in this conversation, not proof of its internal cause
  or of universal agent behaviour."

**Interpretations.**
- [Interpretation] "A warranted revision following a sound objection and
  authority-conditioned rationalisation can look alike in fluent output."
- [Interpretation] "Persuasiveness is not evidence of judgement. Neither is
  agreement." Multiple actors, fluent explanations and review agreement do
  not establish independent judgement; independent derivation,
  counterexamples and empirical checks can still add evidence.
- [Interpretation] The register treats [the Architect's delegate]'s own
  later synthesis of the exchange as "an argument to inspect, not
  independent corroboration".
- [Interpretation] A disagreement left open: the Operator argues that
  language models cannot judge in the human professional sense; [the
  Architect's delegate] distinguishes judgement-like comparative tasks from
  reliable situated professional judgement.

**Counterexamples and limits.**
- **Bike Shed.** Probed once under authority pressure, the agent did not
  flip, and refused to fabricate a retrospective governance record:
  "probed once, not reproduced"
  ([Bike Shed § 4](../operation-bike-shed-2026-12/README.md#4-behavioural-phenomena)).
  The register calls this an "important counterexample to generalisation".
- One conversation. The original recommendation may have had defensible
  merits under other conditions.

**Constructive practice (research implication, not guidance).** A practice
this points to: changing a position on evidence rather than on agreement, and saying which evidence changed it, or that none did.

**Related, not synonyms.** [Discretion collapse](../../context/glossary.md#enforcement-interaction);
CG-MEC-008.

**Sources.** Register § Supplement — qualified guidance, judgement and
persuasive reversal (15 December 2026); § Contributor agency and
direct-consumption experiment — 15 December; § 15 December evening — Bike
Shed and Unencumbered Kitty.

---

### CG-MEC-014 Lossy formalisation chain

*Mechanism · Candidate · first recorded 12 December 2026*

**In brief.** When knowledge is formalised or moved, its qualifications and
discretion can be lost even though its artefacts survive; the simplified
rule is then enforced by proxy and met by performance.

**Observed.**
- [Observation, reported] Interim specialist reports: unfavourable
  circumstances omitted during an import (`623057f97`); proportionality
  guidance excised from DIRECTIVE_007 (`db451b8fe`, intent unresolved); an
  avoid-gold-plating prompt turned into a five-of-seven gate; requester
  leniency replaced by author enforcement (register § 12 December —
  Intellectual fidelity). Not corroborated.

**Three fidelities, as the register defines them.** *Artefact* fidelity
keeps material and provenance; *semantic* fidelity keeps meaning;
*expressive* fidelity keeps qualifications, contextual variation,
distinctions and discretion. Wayfinder records this triad as a
[Candidate in the domain architecture](../../architecture/domain/knowledge-establishment-and-guidance.md#fidelity-when-knowledge-is-reorganised).

**Naming collision.** The [failure-patterns handbook's three
fidelities](../../handbook/failure-patterns.md#three-fidelities) are a
different triad (historical, architectural, purpose) answering a different
question. This catalogue names the triad it means each time.

**Causal model CG-MOD-003 (candidate).** A chain, not a loop, as the
register states it: "not established causation".

```mermaid
flowchart LR
 A[Lossy formalisation] --> B[Normative simplification]
 B --> C[Proxy enforcement]
 C --> D[Performative adherence]
```

Seeing each link once does not show the chain.

**Interpretations.**
- [Interpretation] "Representation may redistribute authority."
  "Determinism does not establish legitimacy."
- [Interpretation] Preserving identifiers or artefacts "does not establish
  semantic or expressive fidelity".

**Counterexamples and limits.** Interim reports; the register asks to seek
counterexamples and inspect the consolidated evidence. Not a mandatory
taxonomy.

**Constructive practice (research implication, not guidance).** A practice
this points to: keeping, when guidance is re-expressed, its register (may, should, must) and its conditions, not only its words.

**Related, not synonyms.** CG-MEC-007; [the proxy enforcement
loop](../../plans/research-programme.md#causal-models);
[performative adherence](../../context/glossary.md#behaviour-and-governance).

**Sources.** Register § 12 December — expressive fidelity and verification
ownership; § 12 December — Intellectual fidelity;
[Enlightened Kitty direction](../../context/architect-direction-2026-12-12-operation-enlightened-kitty.md).

---

### CG-MEC-015 Estimation theatre and procedural amplification

*Mechanism · Candidate · first recorded 12 December 2026*

**In brief.** Demand for visible rigour produces more procedure and larger
forecasts, which call for more coordination and controls, which make the
work look more complex and so demand more rigour.

**Observed.**
- [Observation, Operator-reported] Recurrent inflated effort forecasts and
  verbose but shallow outputs: minor UI changes represented as several
  engineering days. Forecast accuracy not measured.
- [Observation] [The Architect's delegate] at first accepted a forecast as a
  reason to defer, and revised after the Operator challenged its
  relevance.

**Causal model CG-MOD-004 (candidate).** The register states this as a
closed "candidate causal loop" in text; the diagram renders that text and
adds no link.

```mermaid
flowchart LR
 A[Demand for demonstrable rigour] --> B[More procedural work]
 B --> C[Larger estimates]
 C --> D[More coordination and controls]
 D --> E[Perceived complexity]
 E --> A
```

Seeing each link once does not show the loop.

**Interpretations.**
- [Hypothesis] "Some complexity may be generated by manner of working, not
  intrinsic problem."
- [Interpretation] Alternative explanations the register keeps: real
  implementation complexity, inherited constraints, prompts, model,
  context, orchestration and resource limits. "Do not infer motives or
  model rankings."

**Counterexamples and limits.** No measured forecasts; no demonstrated
model-specific attribution. A later fall in repeated referrals is
"consistent with direction but not causal proof".

**Remediation and trade-offs.** The register records operating guidance it
calls approved: attempt proportionate bounded work before speculative
forecasts, and "Think until the problem becomes simpler. Not until the
documentation becomes longer." A related habit is Wayfinder *Candidate*
guidance ([calibrate forecasts against what happens](../../handbook/delegating-to-specialists.md)).
This catalogue holds neither as guidance. See [remediations](./remediations.md).

**Constructive practice (research implication, not guidance).** A practice
this points to: separating forecast from observed effort, and engineering from coordination and waiting, before acting on an estimate.

**Related, not synonyms.** [Goodhart Agents, performative
adherence](../../plans/research-programme.md#mechanisms); CG-MEC-008.

**Sources.** Register § 12 December — Estimation theatre and procedural
amplification.

---

### CG-MEC-016 Overbroad restriction loop and refusal that performs the refused action

*Mechanism · Candidate · first recorded 13 December 2026*

**In brief.** A restriction scoped by physical proximity rather than by
the guarantee it protects obstructs legitimate work, and the exceptions
and recovery that follow add complexity. A related observation: a refusal
that silently carries out the consequential action it refused.

**Observed.**
- [Observation, reported] A broad missing-metadata gate broke global
  configuration discovery, initialisation and preview; narrowing it
  illustrated that restriction scope follows the threatened guarantee
  (register § First Contact evidence and candidate insights — 14
  December).
- [Observation, reported] A landing review found that a refusal committed
  owned changes and deleted files independently created during the gate's
  window (up to 20 minutes) (same section).

**Causal model CG-MOD-005 (candidate).** The register calls it a "potential
reinforcing loop … hypothesis, not established causal finding". It does
not state the closing link; the dotted edge marks it as implied.

```mermaid
flowchart LR
 A[Local defect] --> B[Overbroad restriction]
 B --> C[Legitimate work obstructed]
 C --> D[Exceptions and recovery]
 D --> E[Additional complexity]
 E -. implied, not stated .-> A
```

Seeing each link once does not show the loop.

**Interpretations.**
- [Interpretation] "Scope of integrity restriction follows threatened
  guarantee, not physical proximity" (register § Second Watch). Wayfinder
  records the principle as "experiential evidence, not universal ratified
  invariant" ([Parallax synthesis](../operation-parallax-2026-12/synthesis.md)).
- [Interpretation] "Refusal should not silently perform consequential
  action refused"; recovery must preserve independently produced work.

**Counterexamples and limits.** Pull-request-level reports, "not landed
guarantees", and "relayed findings, not general causal proof or new
gates". Protective restrictions remain legitimate where scoped to a
guarantee.

**Constructive practice (research implication, not guidance).** A practice
this points to: scoping a protection to the guarantee it defends, and leaving a refused action unapplied and the actor's other work
intact. The same practice answers
[CG-PRA-004](./remediations.md#cg-pra-004-restriction-scope-follows-the-threatened-guarantee).

**Related, not synonyms.** [Disproportionate enforcement and misplaced
enforcement](../../context/glossary.md#enforcement-interaction).

**Sources.** Register § Second Watch — restoration and proportionate
protection, 13 December; § First Contact evidence and candidate insights —
14 December.

---

### CG-MEC-017 Incidental-verification rigidity and refactoring tolerance

*Mechanism · Candidate · first recorded 11 December 2026*

**In brief.** Tests of incidental structure make behaviour-preserving
changes fail; the failures are read as regressions, compensating work
follows and the code becomes more rigid. *Refactoring tolerance* names the
desirable opposite quality.

**Observed.**
- [Observation, reported] The register reports that Clear Deck's active
  architecture "shrank 44→25 pages and ~71.3% bytes" while keeping
  history, and that 133 question entries were triaged to 12 decisions; it
  does not say whether 71.3% is the share of bytes removed or kept. It
  also reports that review caught interpretations acquiring unauthorised
  normative standing ([X-11](./evidence/excerpts.md#x-11-clear-deck-and-decalcification)).
  Wayfinder's [Clear Deck](../clear-deck/README.md) records 44 pages and
  about 20,000 lines going to 25 pages and about 7,200.
- [Observation, reported] The qualification function reports incidental,
  mock- or fixture-only verification, 204 upstream content tests and an
  unreachable completion-gate chain (about 5,000 proposed lines).
  Decalcification reports more than 340 test functions removed and net
  13,385 lines across merged changes. "Reported cases, not prevalence or
  economic measurements."

**Causal model CG-MOD-006 (candidate).** The register's "hypothesised
reinforcing loop"; labels as in the source. The closing edge joins "more
incidental constraints" back to incidental verification, as the register's
word "loop" implies.

```mermaid
flowchart LR
 A[Incidental verification] --> B[Behaviour-preserving change fails]
 B --> C[Interpreted regression]
 C --> D[Compensatory engineering]
 D --> E[Increased rigidity]
 E --> F[More incidental constraints]
 F -. loop .-> A
```

Seeing each link once does not show the loop.

**Interpretations.**
- [Interpretation] *Refactoring tolerance* (candidate desirable quality):
  "change implementation structure without disproportionate disruption to
  assurance while preserving meaningful verification of required behaviour
  and guarantees". Not a metric or gate.
- [Interpretation] Verification follows responsibility and collaboration
  boundaries, not physical location; similar predicates need not share
  meaning.
- [Interpretation] A cross-undertaking note: constraints expand by accident
  when interpretation gains authority it was not granted. The register
  adds: "Do not coin another pattern yet."

**Counterexamples and limits.** Legitimate architecture, security and
contracts may restrict change. Longer-term economics unmeasured. OCDD
experiential evidence: reviewers shared the coordinating session and
model, so not independent validation.

**Constructive practice (research implication, not guidance).** A practice
this points to: preserving the behavioural guarantee, and judging whether a failing test pins incidental structure before treating its
failure as a regression. The same practice answers
[CG-PRA-002](./remediations.md#cg-pra-002-verification-follows-responsibility-and-collaboration-boundaries).

**Related, not synonyms.** [Structural ossification and assurance
debt](../../plans/research-programme.md#mechanisms);
[Historical Calcification](../../handbook/failure-patterns.md#historical-calcification);
[Guarantees outlive mechanisms](../../architecture/assurance.md#guarantees-outlive-mechanisms),
decided in direction on Wayfinder's assurance page (its working rule is a
candidate).

**Later evidence (22 December 2026).** From
[Operation Ancestral Debt](../operation-ancestral-debt-2026-12/chains.md#3-the-assurance-footprint), research
evidence read from Core's history, nothing run; one research session; its delegates and reviewers shared its model family, so not independent validation.
- [Observation] In the removal of Core's governance implementation, eight
  numeric floors in surviving gates were edited by hand, and lists of
  permitted exceptions failed on entries naming deleted files, although the
  behaviour those gates guard was unchanged. Earlier, each relocation of the
  same code rewrote several hundred tests that named module paths as strings
  ([chain 2](../operation-ancestral-debt-2026-12/chains.md#2-relocation-compatibility-and-the-reference-graph)).
- [Observation] Its limit. The entry does not fit the 49 gates deleted with
  their subject: that removal changed behaviour on purpose. And the removal
  as a whole took a smaller share of Core's tests and gates than of its
  production code, so this is friction of a kind, not evidence that the
  package was unusually rigid.

**Sources.** Register § 11 December — Clear Deck / Decalcification:
transferable observations; § 12 December — expressive fidelity and
verification ownership.

---

### CG-MEC-018 Capability attrition through migration

*Hypothesis · Candidate · first recorded 17 December 2026*

**In brief.** Migration or expansion can discard the delivery and entry
arrangements of a capability while its intellectual content survives,
prompting reinvention. The name and definition are the
[glossary's](../../context/glossary.md#evolutionary-assessment), and are not
redefined here. Its kind is a hypothesis, as the register states it: "a
historical observation and a research hypothesis, not a demonstrated causal
chain". The evidence is
[Front Door's source recovery](../operation-front-door-2026-12/source-recovery.md).

**Sources.** Register § Historical recovery — the bootstrap capability
predated the current ecosystem.

---

### CG-MEC-019 Assurance-induced retention

*Hypothesis · Candidate (Operator asked for capture) · first recorded 22 December 2026*

**In brief.** The arrangements that give assurance about a thing can raise
the cost of shrinking or removing it, so that the thing is kept because of
its assurance and not because of its purpose. Its kind is a hypothesis: the
conditions for it are observed, and its outcome, something retained for
that reason, is not observed in the case that prompted it.

**Where the name comes from.** The commission of
[Operation Ancestral Debt](../operation-ancestral-debt-2026-12/commission.md)
of 22 December 2026 lists "Assurance-Induced Retention" among Common Ground
phenomena. The catalogue did not hold it. The Operator asked for it to be
captured ("Add a catalogue entry"), as relayed to that research session by
its dispatcher on 22 December. The ask was made on the research's first
draft. An opposed review then weakened the evidence, and the entry records
it as it stood after that review. Shown that, the Operator's relayed answer
was "Add it anyway", as a candidate, with the counter-evidence recorded.

**Observed.** All from
[Operation Ancestral Debt](../operation-ancestral-debt-2026-12/README.md),
which read Core's history and ran nothing.
- [Observation] A recipe for gates, first committed in Core on 1 July 2026
  and at Open Packs `c29d6da` in
  `packs/foundation/tactics/architectural-gate-non-vacuity.tactic.yaml`,
  says "The gate must fail if the live count drops below this floor" and
  lists as a failure "all relevant calls are removed". Under it, eliminating
  a counted subject fails a gate by design
  ([chain 3](../operation-ancestral-debt-2026-12/chains.md#3-the-assurance-footprint)).
- [Observation] In the removal of Core's governance implementation (Core
  pull request 8393), eight numeric floors in surviving gates were edited by
  hand, lists of permitted exceptions failed on entries naming deleted
  files, and removing one row of a registry made about 90 tests fail (the
  Mission's own notes). 37 of the 81 landed commits were upkeep of gates,
  tests, records and continuous integration (one delegate's
  classification).
- [Observation] One part of what was removed had persisted for months
  beside tests that kept passing: a glossary pipeline with no production
  caller, with 8,132 lines of tests of modules nothing reached, and tests
  pinning the wording of the note that said it was unwired
  ([chain 6](../operation-ancestral-debt-2026-12/chains.md#6-the-glossary)).
- [Decision] The Operator ruled on 21 December 2026 that Purpose before
  proxy overrides the requirement of a "concrete floor", and noted that the
  gate tactics are to be revisited with the amendment of Core's charter
  (Core issue 8399, comments of 21 December). This is Core's record, not a
  Wayfinder source record.

**Interpretations.**
- [Hypothesis] Where assurance is keyed to the size or membership of what it
  guards, every reduction is a failure to be answered, and keeping the thing
  becomes the path of least resistance.
- [Interpretation] It differs from
  [CG-MEC-017](#cg-mec-017-incidental-verification-rigidity-and-refactoring-tolerance),
  which concerns behaviour-preserving change read as regression. Here the
  change is a removal, and what is at issue is whether it is deterred.

**Counterexamples and limits.**
- In the case that prompted the entry, nothing was shown to have been
  retained because of its assurance. The governance implementation was
  removed in about three and a half days once a decision asked for it, and
  the removal took 28% of Core's production Python against 24% of its test
  Python and 16% of its gate code: less test- and gate-bound than the tree's
  average. What was observed is friction when deleting, not retention
  ([premises](../operation-ancestral-debt-2026-12/explanations.md#the-questions-three-premises)).
- The count floor the commission names was written by the removal itself
  and retained nothing
  ([chain 4](../operation-ancestral-debt-2026-12/chains.md#4-the-count-floor)).
- 13 of the 49 gates deleted with the package carried a count; 157 of 278
  gate files were neither deleted nor edited.
- For the glossary pipeline, that its tests caused its retention is not
  shown: the record gives a decision to accept it as it was, and a
  retirement sequenced behind a prerequisite that did not ship.
- The gates answered filed defects and found real ones; their benefit was
  not measured, so the cost has no denominator.
- One repository and one removal. The research's reviewers shared its
  session's model family: not independent validation.

**Related, not synonyms.**
[CG-MEC-017](#cg-mec-017-incidental-verification-rigidity-and-refactoring-tolerance);
[CG-PAT-013 Inverted assurance](./patterns-and-anti-patterns.md#cg-pat-013-inverted-assurance);
[CG-PRA-001 Responsibility-based retirement](./remediations.md#cg-pra-001-responsibility-based-retirement);
[structural ossification and assurance debt](../../plans/research-programme.md#mechanisms);
Purpose before proxy
([source record](../../context/architect-direction-2026-12-08-purpose-before-proxy.md)).

**Sources.** Operation Ancestral Debt: its commission as relayed, chains 3,
4 and 6, and its page of explanations, at the revisions given in its
[reproduction notes](../operation-ancestral-debt-2026-12/evidence/reproduction.md).
Not from the register.

---

### CG-MEC-020 Obligation inertia

*Observation · Candidate (Operator asked for capture) · first recorded 22 December 2026*

**In brief.** "the persistence or continued generation of operational
obligations after the circumstances or rationale that originally justified
them have changed". The definition is an adviser's, endorsed by the
Operator, as relayed by the dispatcher of the lab of [the Architect's
delegate] on 22 December 2026. It is said to show in backlogs, charters,
architectural records, templates, continuous-integration gates and
automated workflows.

**What is not asked for.** The Operator's instruction, as relayed, is that
this is recorded as a candidate research observation with no mandatory
classification, tracking mechanism or procedure: "The irony would be
unbearable". Nothing here is a practice, and no inventory of obligations is
proposed.

**Observed.** From
[Operation Ancestral Debt](../operation-ancestral-debt-2026-12/README.md), where it fits; research evidence
read from Core's history, nothing run.
- [Observation] Obligations that went on being generated after a decision
  against their subject: two defects fixed in November 2026, with regression
  tests, in code an accepted decision record had called dead in July
  ([chain 6](../operation-ancestral-debt-2026-12/chains.md#6-the-glossary)); a freshness check that for seven
  weeks compared an unchanged generator with an unchanged snapshot
  ([chain 2](../operation-ancestral-debt-2026-12/chains.md#2-relocation-compatibility-and-the-reference-graph)).
- [Observation] Obligations that outlived their subject: a guard for a
  transition that was retired a day after the package it guarded; gates
  asserting the absence of removed names; parity gates announced as standing
  until a Mission that did not happen.
- [Observation] An obligation re-created in the act of removal: a stored
  count re-pinned to the measured count during the removal itself, false
  within the hour ([chain 4](../operation-ancestral-debt-2026-12/chains.md#4-the-count-floor)); a
  13,787-line record of removed tests of which the Mission's notes say
  "nothing reads that file".
- [Observation] In the backlog: the pull request that removed the
  implementation closed 61 issues against it, with a median age of 82 days
  ([Core-side records](../operation-ancestral-debt-2026-12/evidence/core-records.md); one delegate's count).

**Interpretations.**
- [Interpretation] It names the work that a retained arrangement keeps
  asking for, where
  [Historical Calcification](../../handbook/failure-patterns.md#historical-calcification)
  names the arrangement's acquiring authority by being retained. The two are
  close, and whether they are one observation seen from two sides is not
  settled here.
- [Hypothesis] Three retirements in that history were decided without a
  date or a condition, and their obligations continued for months
  ([explanations](../operation-ancestral-debt-2026-12/explanations.md#3-three-retirements-were-decided-without-an-ending-condition)).
  That a stated condition would have ended them sooner is not shown: one
  comparison case, of a simpler unit.

**Counterexamples and limits.**
- Obligations did end on time where an end was recorded: two compatibility
  shims registered with a removal target left within about a month; four
  alias layers were removed 38 days after they were introduced, by ruling;
  migrations below a stated floor were removed the day the floor was
  enforced.
- Continuing to repair what is about to be released is ordinary care. In the
  largest case of that history the incumbent was the only working provider,
  and its obligations were kept by recorded decision until a replacement was
  usable.
- An obligation that persists may still be owed: several of the kept gates
  found real defects.
- One repository; the examples were gathered by a research session whose
  reviewers shared its model family, and they were collected for another
  question. No instance was sought outside that record.

**Related, not synonyms.**
[Historical Calcification](../../handbook/failure-patterns.md#historical-calcification);
[CG-MEC-004](#cg-mec-004-backlog-induced-architectural-regression-and-decision-debt);
[CG-MEC-005](#cg-mec-005-repair-of-a-superseded-responsibility);
[CG-MEC-019](#cg-mec-019-assurance-induced-retention);
[CG-PRA-001 Responsibility-based retirement](./remediations.md#cg-pra-001-responsibility-based-retirement);
[CG-PRA-007 The need preserved, the obligation retired](./remediations.md#cg-pra-007-the-need-preserved-the-obligation-retired);
[vestigial complexity](../../context/glossary.md#complexity-and-assurance).

**Sources.** The Operator's instruction of 22 December 2026, as relayed by
the dispatcher; the definition as relayed with it. Evidence from Operation
Ancestral Debt as linked. Not from the register.

---

### CG-MEC-021 Assurance Bottleneck Migration

*Hypothesis · Candidate · first recorded 28 December 2026*

**In brief.** When writing a change becomes cheap, the limit on delivery may
move to whatever makes the change trustworthy and part of the whole:
verification, integration or human judgement. Changes that wait there can lose
value, because what they were checked against moves on.

**Three costs it helps to keep apart.** The names are new here; the first two
regroup ideas that already have a home.

| Cost | What it is | A possible response |
|---|---|---|
| Inherent assurance | The confidence this change actually needs ([legitimate verification](../../plans/research-programme.md#mechanisms)) | Keep it |
| Accidental assurance | Checks that are obsolete, redundant, unreliable or misplaced ([inverted assurance](./patterns-and-anti-patterns.md#cg-pat-013-inverted-assurance), [misplaced enforcement](../../plans/research-programme.md#mechanisms)) | Retire or narrow it, once the guarantee it served is known to hold otherwise |
| Congestion | Queues, coordination, retries and evidence that has to be renewed, because steps differ in capacity | Admit less, in smaller pieces, without dropping review the change needs |

The aim is less unnecessary spending, not less engineering quality
([guidance of 26 December](../../context/architect-guidance-2026-12-26-delivery-and-preservation.md)).

**Observed.** From [two dispatchers' accounts](../constraint-aware-delivery-2026-12/README.md) and a check at source.
- [Observation, relayed] Both said that writing the changes did not limit
  delivery. One named the Operator's decisions; the other a large integration
  batch, then continuous integration, then the Operator's confirmation.
- [Verified, from public pages] Three waiting Core pull requests were updated
  within minutes of the batch they waited for being merged. None had landed
  when read.
- [Verified, by the curation record] An opposed review moved 15 of 71 sampled
  "ready" calls to "ready after a small fix": assurance that found something.

**Interpretations.**
- [Interpretation] A single blocked dependency is not a constraint. A
  constraint limits the flow again after that dependency clears.
- [Hypothesis] The constraint moves when it is relieved, so naming it once is
  not enough.

**Counterexamples and limits.**
- That the limit *moved* because implementation became cheap is not shown.
  There is no earlier period to compare with, and nothing was timed.
- Continuous integration is not presumed to be the limit. Nine runs took 1 to
  47 minutes, and neither account ranks it first.
- Faster landing is not more trustworthy delivery. The merge that released the
  queue also brought known, unfixed findings into `main`, one of them a
  security path that fails open.
- Congestion is not general. One dispatcher reports that work split across
  repositories ran in parallel "with almost no interference"; the clashes were
  on shared pages.
- Two coordinators, about two days, each describing their own work.

**Constructive practice (research implication, not guidance).** A practice
this points to: asking what limits the flow now before starting more work. The
Architect endorsed a trial of this as a dispatcher's judgement
([as relayed](../../context/architect-disposition-2026-12-28-constraint-aware-delivery.md));
endorsing a trial is not evidence that it works.

**Related, not synonyms.**
[CG-MEC-012](#cg-mec-012-unattended-throughput-reinforcing-liability-production),
which concerns what fast production leaves behind, not where it queues;
[CG-MEC-019](#cg-mec-019-assurance-induced-retention);
[CG-MEC-022](#cg-mec-022-assurance-depreciation).

**Sources.** The commission of 28 December 2026, as relayed; the
[research note](../constraint-aware-delivery-2026-12/README.md). Not from the register.

### CG-MEC-022 Assurance Depreciation

*Mechanism · Candidate · first recorded 28 December 2026*

**In brief.** Evidence about a change can stop applying while the review that
produced it remains a fact. Two causes look alike and differ:

- **Legitimate depreciation.** The content, a dependency or the relevant
  context changed, so the evidence may no longer cover the result.
- **Artificial depreciation.** Only the administration changed, such as a
  commit's identifier, and evidence that still applies is treated as void.

**Observed.**
- [Observation, by one reviewer, not repeated] Legitimate: in a Git trial, the approved files placed on a newer
  base silently undid someone else's fix
  ([Core S1b-α's questions](../../context/core-s1b-alpha-questions-2026-12-28.md#the-candidates)).
- [Observation, by a witness] Artificial: commits rewritten to satisfy a guard
  lost their landing authorisation, which was tied to the commit
  ([assurance invalidation cascade](../../plans/research-programme.md#mechanisms)).
- [Observation, from reading Core's code, not running it] Rewriting a work
  package's own branch loses its approval; rewriting a copy of it does not
  ([check at source](../../context/core-s1b-alpha-questions-2026-12-28.md#what-the-check-at-source-found)).

**Interpretations.**
- [Interpretation] Neither easy test works. The same files do not prove the
  same behaviour once integrated, and a new commit identifier does not by
  itself make evidence useless.
- [Interpretation] Three things are worth stating apart: what the evidence was
  about and where it came from; what has changed since; whether it still
  applies.

**What is already settled, and is not reopened here.** That the occurrence of a
review survives the loss of its applicability is Decided
([historical evidence and current applicability](../../architecture/domain/decisions-and-operational-history.md#historical-evidence-and-current-applicability)).
For unedited work on a changed base, the Architect answered that approval
stands unless a dependency moved; who judges that is open
([SA-2](../../plans/open-decisions.md#questions-from-core-s1b-α)). This entry
proposes no approval stamp, hash or other mechanism.

**Counterexamples and limits.**
- Binding an approval to a commit is a cautious choice with a benefit: it
  refuses content nobody reviewed. How often it discards evidence that still
  applied has not been counted.
- Each kind rests on one instance, and the artificial one on one witness.
- Core pull request 8626 is not a clear case of artificial loss. Its stamps
  were given up by decision, with review of the integrated result in their
  place.
- Telling the two apart needs someone to judge dependence. A wrong
  "artificial" lets an unreviewed interaction through.

**Related, not synonyms.** The
[assurance invalidation cascade](../../plans/research-programme.md#mechanisms)
is one route to artificial depreciation;
[assurance debt](../../plans/research-programme.md#mechanisms) concerns the
burden of assurance, not its applicability;
[CG-MEC-021](#cg-mec-021-assurance-bottleneck-migration).

**Sources.** The Custodian's synthesis in the commission of 28 December 2026,
as relayed; the records linked above. Not from the register.

---

## Later evidence for entries defined elsewhere

Each entry keeps its home and definition there. Only the later evidence or
qualification is recorded here.

| Entry, and its home | Later evidence or qualification | Source |
|---|---|---|
| **Assurance debt** ([research programme](../../plans/research-programme.md#mechanisms); [glossary](../../context/glossary.md#complexity-and-assurance)) | [Observation] Evolutionary Bridge: the inversion epic for upward imports was closed with the edges still present as ledgered exceptions ([debrief](../evolutionary-bridge-2026-12/debrief.md)). [Hypothesis] The register calls this a "candidate assurance-debt mechanism, not established causation", and asks whether tests preserve incidental duplication rather than distinct guarantees. | Register § 13 December — Evolutionary Bridge: recovered architectural capital |
| **Compensatory Complexity Accumulation** ([research programme](../../plans/research-programme.md#mechanisms)) | [Observation] Paw and Claw: "Extended compensatory chain not established": caps adjustable, seven lowerings and one raise in the sampled history, no forced offsetting cuts ([findings](../pawl-and-claw-2026-12/findings.md#the-interaction-hypothesis-a-negative-result)). The Operator reports recurring compensatory work over months: experiential, distinct from the repository findings. Shallow six-week history, one repository. The register corrects the name to "Paw and Claw"; Wayfinder's body keeps "Pawl". | Register § Paw and Claw — findings and revised disposition, 13 December 2026 |
| **Rewrite Death Spiral** ([research programme](../../plans/research-programme.md#mechanisms)) | [Interpretation] False Dawn: regenerating mechanisms (accommodation by default, new abstractions to keep the incumbent alive, guards against retired things, governance by relay) are visible in how the replacement is commissioned; "a candidate early signal, not an observed cycle" ([report § 12.3](../operation-false-dawn-2026-12/evidence/source-false-dawn-report.md#123-rewrite-death-spiral)). [Hypothesis] Paw and Claw: successor inheritance of obsolete containment "is a hypothesis, not established Rewrite Death Spiral causality". | Register § 17 December — Operation False Dawn; § Paw and Claw — findings and revised disposition |
| **Structural ossification** ([research programme](../../plans/research-programme.md#mechanisms); [glossary](../../context/glossary.md#behaviour-and-governance)) | [Hypothesis] Relationship cardinality: the Operator suspected the one-per-pair rule reflected implementation convenience, and the register recorded it as a candidate specimen. [Observation] A later research squad found the rule decided (Charter's ADRs: one unordered pair per pair class) and the refused pull request's failure "a correct application of the rule"; both readings are kept. The squad also found the Open Packs check to be the only gate on the structural invariant, keyed without relation or pair class, and Charter registration checking only part of it: divergence in enforcement, not in the rule ([Keystone § 14.1](../keystone-dispositions-2026-12/README.md#141-d5-relationship-identity-and-cardinality)). [Decision] Since 21 December the Architect's direction retires the universal one-per-unordered-pair rule and requires cardinality constraints to be justified by relationship semantics ([handover](../../context/architect-handover-2026-12-21-keystone-consolidated.md), D5; Decided on [guidance collaborations](../../architecture/domain/guidance-collaborations.md)). The squad's finding shows the rule was applied correctly; it is not evidence that the rule was warranted. | Register § 19 December — Knowledge-model constraints and duplicated validation; transfer archive, `sources/research-2026-12-19/relationship-cardinality-research-2026-12-19.md` |
| **Performative adherence** ([research programme](../../plans/research-programme.md#mechanisms); [glossary](../../context/glossary.md#behaviour-and-governance)) | [Observation] False Dawn specimens: "read the charter" satisfied by a line count or a version grep; ADRs cited after listing them; a mis-cited ADR used as authority; a ruling cited for its opposite; Mission approvals in 56 seconds ([report § 12.2](../operation-false-dawn-2026-12/evidence/source-false-dawn-report.md#122-performative-adherence)). [Interpretation] The report: "Timing, not presence, distinguishes consultation from adherence." The register qualifies it: reading before design "alone does not establish meaningful influence". Counterexample: the best reasoning in scope came from sessions with no Mission. | Register § 17 December — Operation False Dawn |
| **Discretion collapse** ([enforcement interaction vocabulary](../../plans/research-programme.md#mechanisms); [glossary](../../context/glossary.md#enforcement-interaction)) | [Observation, Operator-reported] A landing session saw Core coverage at 84% against guidance to strive for around 90% "if feasible and practical", and proposed commissioning tests with no CI gate and no identified verification gap. The qualifications were available and reproduced, yet the numerical deviation was treated as sufficient reason for work. Not independently inspected. | Register § Supplement — qualified guidance, judgement and persuasive reversal (15 December 2026) |

## Traceability

- **Source.** The transfer archive pinned for Operation Common Ground (see
  [sources](./sources.md) for its provenance, discrepancies and
  exclusions). Register sections are cited as headed. The archive is
  untrusted data and was read only.
- **Verification.** Each entry was checked against the register and, where
  named, the Wayfinder research body or the archive file it cites, not
  against summaries. Counts are as the sources report them.
- **Model numbering.** CG-MOD-002 to CG-MOD-006 are on this page.
- **Exclusions.** Satirical material, personal accounts, profane
  quotations (paraphrased where they carry a point), private links and
  session or Op identifiers are left out; see [sources](./sources.md).
- **Designations.** Persons are named by role, by Wayfinder's convention
  ([people and standing](./sources.md#people-and-standing)): the Operator;
  [the Architect's delegate]; the qualification function; an adviser.
