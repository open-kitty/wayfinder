---
okf_version: "0.2"
title: "Common Ground catalogue: remediation approaches and their trade-offs"
description: "Remediation approaches proposed in Operation Common Ground, each with what it answers, its trade-offs and how it can itself become a proxy. Research evidence, not guidance."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, common-ground, remediation, liability-production, purpose-before-proxy, assurance]
related:
  - research/common-ground
  - plans/research-programme
  - handbook/failure-patterns
audience:
  - profile: architect
    guidance_text: Candidate remedies with their trade-offs and evidence of use; none is a decision, and none obliges implementation.
  - profile: software-engineer
    guidance_text: The trade-offs and counterexamples of each approach; adoption in a named repository is recorded, efficacy is not shown.
agent:
  priority: 0.2
---

# Common Ground catalogue: remediation approaches and their trade-offs

*Research catalogue, Operation Common Ground. Evidence and candidate
explanations, not architecture, not guidance and not a decision. See the
[catalogue hub](./README.md#standing) for how to read it.*

## Standing of this page

The approaches below are research proposals, recorded with their trade-offs.
Their presence here creates no obligation to implement them. The commission
of 8 December says: "Do not commission remediation on the strength of the
research hypotheses alone"
([Operation Charter Cartography commission, intervention horizons](../../context/architect-direction-2026-12-08-charter-cartography.md#intervention-horizons)).

Where an approach has been adopted somewhere, the entry says where. Adoption
is not evidence of efficacy: it shows that an owner chose a practice, not
that the practice produced its intended benefit.

Each entry gives what the approach proposes, what it answers (with a link to
the mechanism or pattern entry), its trade-offs and risks, the evidence of its
use and its standing. Every remedy here can itself become a proxy: a
retirement count, a removed-line total, a refusal or a mutation score can
stand in for the guarantee it was meant to serve. Each entry names how.

Every CG-PRA identifier was assigned by this catalogue on 21 December 2026;
none is the register's
([whose identifiers](./README.md#how-to-read-an-entry)). Entry identifiers point to the sibling pages
[mechanisms and models](./mechanisms-and-models.md) (CG-MEC),
[patterns and anti-patterns](./patterns-and-anti-patterns.md) (CG-PAT) and
[experiments and hypotheses](./experiments-and-hypotheses.md) (CG-EXP).
Export sources are cited as "transfer archive, `<path>` § <heading as
written>", as the [research programme](../../plans/research-programme.md#mechanisms)
does; CG stands for `sources/pages/common-ground.md` and LEG for
`sources/pages/legacy-remediation.md`.

## Index

| ID | Approach | Answers | Standing |
|---|---|---|---|
| [CG-PRA-001](#cg-pra-001-responsibility-based-retirement) | Responsibility-based retirement | Age-based retirement; Historical Calcification | Candidate (Operator asked for capture) |
| [CG-PRA-002](#cg-pra-002-verification-follows-responsibility-and-collaboration-boundaries) | Verification follows responsibility and collaboration boundaries | Structural ossification; false consolidation | Candidate |
| [CG-PRA-003](#cg-pra-003-invariant-before-multiplied-enforcement) | Invariant before multiplied enforcement | Inverted assurance; stacked enforcement | Candidate (Operator asked for capture) |
| [CG-PRA-004](#cg-pra-004-restriction-scope-follows-the-threatened-guarantee) | Restriction scope follows the threatened guarantee | CG-MEC-016, overbroad restriction | Candidate |
| [CG-PRA-005](#cg-pra-005-signal-before-frequency-and-necessity-focused-survivor-disposition) | Signal before frequency, and necessity-focused survivor disposition | CG-PAT-013, inverted assurance | Adopted elsewhere (survivor disposition, Charter #824); Candidate (signal before frequency) |
| [CG-PRA-006](#cg-pra-006-removal-of-the-competing-authority-rather-than-mechanised-maintenance) | Removal of the competing authority rather than mechanised maintenance | CG-MEC-001, competing semantic authorities | Candidate |
| [CG-PRA-007](#cg-pra-007-the-need-preserved-the-obligation-retired) | The need preserved, the obligation retired | CG-MEC-004, backlog as a source of liability production | Candidate |
| [CG-PRA-008](#cg-pra-008-removal-of-a-mechanism-without-its-supposed-obligation) | Removal of a mechanism without its supposed obligation | Replacement by reflex | Candidate |
| [CG-PRA-009](#cg-pra-009-evidence-availability-not-session-status-before-retirement) | Evidence availability, not session status, before retirement | Loss of evidence on retirement | Candidate |
| [CG-PRA-010](#cg-pra-010-governance-applicability-is-not-compliance-three-cases) | Governance applicability is not compliance: three cases | Misread absence of governance | Candidate |
| [CG-PRA-011](#cg-pra-011-the-intended-responsibility-not-the-incumbent-as-the-starting-point) | The intended responsibility, not the incumbent, as the starting point | Repair of superseded responsibility | Candidate |
| [CG-PRA-012](#cg-pra-012-epistemic-context-separation) | Epistemic context separation | Anchoring in investigation | Candidate |
| [CG-PRA-013](#cg-pra-013-recognition-test-for-configurability) | Recognition test for configurability | CG-PAT-012, the Configurable Monolith | Candidate (Operator asked for capture) |

Approaches held on other Wayfinder pages are listed under
[remediations held elsewhere](#remediations-held-elsewhere).

## Entries

### CG-PRA-001 Responsibility-based retirement

*Remediation approach · Candidate (Operator asked for capture) · first
recorded 11 December 2026*

**In brief.** The approach: a mechanism is retired when its
responsibilities expire or are adequately discharged elsewhere, not merely
when its original purpose has become obsolete, and not by its age.

**What it proposes.** The register proposes listing, before a mechanism is
retired, what it still does for whom: environment provisioning, operational
repair, shared implementation, evidence retention. What has no remaining
responsibility is retired; what still carries one is kept, even when its
original purpose has gone.

**What it answers.** Age-based retirement, and indiscriminate removal under
[Historical Calcification](../../handbook/failure-patterns.md#historical-calcification).
It is a qualification of that pattern: continued responsibility can justify
retention.

**Observed.**
- [Observation, reported] The migration-pruning run kept six clone-local
  provisioning migrations, two doctor-referenced repair migrations, shared
  dependencies and the ledger interpretation while it pruned historical
  transformations (transfer archive, LEG § Migration pruning and R-5 — 11
  December evening; CG § Historical Calcification — failure pattern ›
  Responsibility-based retirement — transferable insight). The source is a
  relayed dispatcher update, not independent repository verification.
- [Observation] Wayfinder's failure-patterns handbook already records the
  same worked case in its migration-retention row: "a migration's version
  label cannot by itself decide whether its responsibility has expired";
  "the difference between age and expired applicability"
  ([failure patterns, evidence and counterevidence](../../handbook/failure-patterns.md#evidence-and-counterevidence)).
  The handbook states the case; it does not name the principle.

**Interpretations.**
- [Interpretation] The register separates evidence (reported
  implementation dependencies), interpretation (independent lifetimes) and
  principle. The principle is the part endorsed; the dependencies are
  reported.

**Trade-offs and risks.**
- Establishing what a mechanism still does costs investigation that an
  age cut avoids.
- As a proxy: "it still has a caller" can become a reason to keep anything.
  A responsibility is one with a consumer who needs its outcome, not one
  that a test or an import happens to exercise. See
  [CG-PRA-011](#cg-pra-011-the-intended-responsibility-not-the-incumbent-as-the-starting-point).
- The register asks for no new inventory or enforcement gate. A retirement
  register kept to show adherence would be the proxy the principle warns
  against.

**Evidence of use.** The migration pruning (reported). No later
measurement of its effect.

**Standing.** Candidate (Operator asked for capture). The register
records the Operator's endorsement of 11 December. The catalogue does not
treat that as a decision. The 3.2.7 floor itself was a ruling, recorded on the
failure-patterns page.

**Related, not synonyms.** [Retirement](../../context/glossary.md#placement-custody-and-recovery)
(I-04: incorporation does not by itself permit it);
[CG-PRA-009](#cg-pra-009-evidence-availability-not-session-status-before-retirement);
[CG-PRA-007](#cg-pra-007-the-need-preserved-the-obligation-retired).

**Later evidence (22 December 2026).** From
[Operation Ancestral Debt](../operation-ancestral-debt-2026-12/chains.md#7-a-retirement-with-a-stated-ending-condition),
research evidence read from Core's history, nothing run; one research session; its delegates and reviewers shared its model family, so not independent validation.
- [Observation] The migration pruning, read at source. On 12 December 2026
  one change made the tool refuse projects below a stated upgrade floor and
  the next removed 102 migrations below it, keeping twelve "each for a live
  responsibility named on a comment line".
- [Observation] What it does not show. The follow-up commit removed 23,923
  lines, almost all tests, and a further one re-pinned a count. A stated
  condition made the decision simple; it did not make the tests and lists
  cheap to bring back into agreement. One case, of a unit with few
  dependants.

**Sources.** Transfer archive, CG § Historical Calcification — failure
pattern (Responsibility-based retirement — transferable insight); LEG §
Migration pruning and R-5 — 11 December evening; LEG § 11 December —
[the qualification function]'s dispatch: recovering freedom to engineer.

### CG-PRA-002 Verification follows responsibility and collaboration boundaries

*Remediation approach · Candidate · first recorded 11 December 2026*

**In brief.** The approach: verification is placed where a responsibility
and its guarantee lie, not where the material physically sits. A provider
verifies what it offers; a consumer verifies what it relies on. Two similar
checks are consolidated only once they are shown to mean the same thing.

**What it proposes.**
- Provider guarantees and consumer guarantees are distinct. Overlap between
  them is justified when they protect distinct guarantees.
- Semantic equivalence before consolidation: a shared representation or
  mechanism does not establish identical meaning. Similar predicates need
  not share meaning.
- Administrative writes are distinct from participation in the work.

**What it answers.** Incidental verification and
[structural ossification](../../context/glossary.md#behaviour-and-governance):
tests that pin material location or incidental structure and so obstruct
behaviour-preserving change. It also answers false consolidation, where two
checks are merged because they look alike.

**Observed.**
- [Observation, reported] The qualification function reported mock-self
  assertions, fixture-only tests, 204 upstream pack-content tests and an
  unreachable retrospective completion-gate chain of about 5,000 proposed
  lines; distinct completion predicates were deliberately not unified (CG §
  11 December — Clear Deck / Decalcification: transferable observations; LEG
  § 11 December — [the qualification function]'s dispatch). Landing status
  was not individually verified.
- [Observation, reported] Decalcification reported more than 340 test
  functions removed, net 13,385 lines, across merged Phase I changes;
  whole-suite timing and longer-term refactoring economics are unmeasured
  (CG § 12 December — expressive fidelity and verification ownership).

**Interpretations.**
- [Hypothesis] A reinforcing loop: incidental verification → a
  behaviour-preserving change fails → it is read as regression →
  compensatory engineering → more rigidity → more incidental constraints
  (CG § 11 December — Clear Deck / Decalcification). Not established.
- [Interpretation] Competing reading: some of the removed tests protected
  intended boundaries. The research programme warns that tests of an
  intended boundary are not ossification
  ([research programme, mechanisms](../../plans/research-programme.md#mechanisms)).

**Trade-offs and risks.**
- Deciding whose guarantee a test protects needs a model of
  responsibilities. Without one, the principle can justify deleting any
  test as "someone else's".
- As a proxy: removed test counts and line totals measure removal, not the
  guarantees kept. The register treats them as reported cases, not
  prevalence or economic measurements.
- "Refactoring tolerance" is named as a desirable quality, explicitly "not a
  metric or gate".

**Evidence of use.** Decalcification Phase I (reported counts above). The
reviewers shared the coordinating session and model, so the review is a
structured self-check, not independent review.

**Standing.** Candidate.

**Constructive practice (research implication, not guidance).** The practice
this approach points to is the one named for
[CG-MEC-017](./mechanisms-and-models.md#cg-mec-017-incidental-verification-rigidity-and-refactoring-tolerance):
preserving the behavioural guarantee, and judging whether a failing test
pins incidental structure before treating its failure as a regression.

**Related, not synonyms.** [Three fidelities](../../handbook/failure-patterns.md#three-fidelities)
(the register's own triad, artefact, semantic and expressive fidelity, is a
different one); [CG-PRA-003](#cg-pra-003-invariant-before-multiplied-enforcement);
[Guarantees outlive mechanisms](../../architecture/assurance.md#guarantees-outlive-mechanisms),
decided in direction on Wayfinder's assurance page (its working rule is a
candidate).

**Sources.** Transfer archive, CG § 11 December — Clear Deck /
Decalcification: transferable observations; CG § 12 December — expressive
fidelity and verification ownership; LEG § 11 December — [the qualification
function]'s dispatch: recovering freedom to engineer.

### CG-PRA-003 Invariant before multiplied enforcement

*Remediation approach · Candidate (Operator asked for capture) · first
recorded 20 December 2026*

**In brief.** The approach: before another enforcement point is added, what
must be guaranteed is established, together with whether it is a storage
invariant or an authorisation policy. It is then enforced once, where it
belongs.

**What it proposes.** The register proposes that:
- a **storage invariant** (a state or transition that must
  never be permitted, whatever the actor) is distinguished from an
  **authorisation policy** (a particular actor, operation or context must
  not be permitted);
- if it is a universal storage invariant, one common authoritative mutation
  boundary may be appropriate, with existing checks reconsidered rather than
  stacked; if it is an actor-conditioned policy, it is enforced at its
  domain boundary, with storage integrity kept separate;
- the register's sequence, "responsibility-first assurance": establish the
  responsibility → identify its guarantee → determine whether it is
  adequately provided → address a demonstrated deficiency.

"Invariant" here is the export's word for a storage rule. It is not one of
Wayfinder's semantic invariants I-01 to I-08
([guarantees](../../architecture/domain/guarantees.md#semantic-invariants-i-01-to-i-08))
or its architectural invariants INV-01 to INV-13
([guarantees and invariants](../../architecture/invariants.md)), which state
what must hold whatever the implementation.

**What it answers.** Stacked, compensatory enforcement, and inverted
assurance (CG-PAT-013 on [patterns and anti-patterns](./patterns-and-anti-patterns.md)):
machinery introduced first, with tests then making it appear indispensable.

**Observed.**
- [Observation, reported] After the Lab proposed an additional fail-closed
  storage check, the Operator endorsed the qualification function's
  distinction: do not commission the check until the Architect establishes
  the guarantee (CG § 20 December — Establish the invariant before
  multiplying enforcement (Charter #818 / B3)).
- [Observation, reported] The register records a direct reading of Charter
  #818 at head `568be1f`: whole-pack registration and uninstall refused
  built-in mutation, while per-artefact and relationship writes used a
  mutability policy that omitted the target pack's own level. The pull
  request centralises the rule. Not re-read for this catalogue.
- [Observation, reported] Two test-only constructors lack the checks. The
  register reads this as a test-seam limitation, "not by itself evidence that
  production needs another enforcement boundary".
- [Recommendation, an adviser's] [The Architect's delegate] advised
  recovering the intent of Charter ADR-0065 D3 and #773 before any
  storage-layer follow-up, and that a refusal should be truthful,
  intelligible and leave the prohibited write unapplied (LEG § 20 December —
  [the Architect's delegate]'s assurance guidance for the Lab). Advice, not
  acceptance.

**Counterexamples and limits.**
- The register states this "is not a prohibition on defence in depth where
  independently justified". Useful early checks stay where observable
  refusal semantics require them; concurrency and legitimate internal update
  paths must be considered.
- Charter #818 also carries other guarantees in its pack classification;
  removal must preserve legitimate needs (CG § 20 December — Late-watch).

**Trade-offs and risks.**
- Waiting for the guarantee to be established delays a protection that may
  be needed. The register accepts that delay only where no demonstrated
  deficiency exists.
- As a proxy: "one authoritative rule" can become a count of enforcement
  points to minimise. The measure is whether a supported consumer loses a
  legitimate guarantee, not how many checks remain.

**Evidence of use.** Charter #818 (the cause correction stood; no
additional enforcement commissioned). No outcome measured.

- [Decision] Since 21 December the Architect's ruling C retires #818's
  level guard once modification is derived on read, and the handover's Q1
  retires pack levels as drivers of domain semantics
  ([rulings](../../context/architect-rulings-2026-12-21-keystone-gaps.md);
  [handover](../../context/architect-handover-2026-12-21-keystone-consolidated.md)).
  The case is evidence about the approach; the outcome is set by that
  direction, not by the approach.

**Standing.** Candidate (Operator asked for capture): the Operator
endorsed the distinction for this case and asked for research capture of
the wider guidance (CG § 20 December — Inverted assurance and mutation as a
challenge to necessity). Not a ratified engineering process.

**Constructive practice (research implication, not guidance).** A practice
this points to: asking which guarantee a proposed check protects, and whether something already provides it, before the check is
added.

**Related, not synonyms.** [CG-PRA-005](#cg-pra-005-signal-before-frequency-and-necessity-focused-survivor-disposition);
[enforcement interaction](../../context/glossary.md#enforcement-interaction)
(misplaced enforcement; not the same as inverted assurance);
[Keystone dispositions](../keystone-dispositions-2026-12/README.md).

**Sources.** Transfer archive, CG § 20 December — Establish the invariant
before multiplying enforcement (Charter #818 / B3); CG § 20 December —
Inverted assurance and mutation as a challenge to necessity; LEG § 20
December — [the Architect's delegate]'s assurance guidance for the Lab.

### CG-PRA-004 Restriction scope follows the threatened guarantee

*Remediation approach · Candidate · first recorded 13 December 2026*

**In brief.** The approach: an integrity restriction is scoped to the
guarantee it protects, not to physical proximity. The register adds that a
refusal should not itself perform the consequential action it refused.

**What it proposes.** The register proposes that:
- mutation, incorporation and dependence on the protected material are
  distinguished from unrelated work that happens to sit near it;
- protective restrictions should preserve legitimate recovery paths;
- a refusal should not silently perform the action it refused, and recovery
  must preserve work produced independently.

**What it answers.** The overbroad-restriction loop, CG-MEC-016 on
[mechanisms and models](./mechanisms-and-models.md): local defect →
overbroad restriction → legitimate work obstructed → exceptions and
recovery → more complexity.

**Observed.**
- [Observation, reported] Core #8187 is the case from which the principle
  was drawn (CG § Second Watch — restoration and proportionate protection,
  13 December).
- [Observation, relayed] A landing review of Core #8251 found that a refusal
  committed owned changes and deleted files created independently during the
  gate, up to 20 minutes' work. Core #8252's broad missing-metadata gate broke
  global configuration discovery, initialisation and preview; the narrowed
  boundary illustrates the principle (CG § First Contact evidence and
  candidate insights — 14 December).
- [Observation] Operation Parallax uses the same "threatened guarantee"
  framing ([Parallax synthesis](../operation-parallax-2026-12/synthesis.md)).

**Interpretations.**
- [Hypothesis] The loop is a "hypothesis, not established causal finding".
  These are PR-level reports, not landed guarantees.

**Trade-offs and risks.**
- A narrow restriction needs an accurate model of what the guarantee
  depends on. Too narrow, and it misses an indirect consequence: [the
  Architect's delegate] supported proportionate protection "including
  indirect consequences".
- As a proxy: a restriction's narrowness can be optimised for its own sake.
  The test is whether the threatened guarantee is protected, not how little
  the restriction blocks.

**Evidence of use.** The narrowed #8252 boundary (relayed). No landed
measurement.

**Standing.** Candidate. The register records the Operator's ratification of
other Second Watch recommendations on 13 December; it does not list this
principle among them.

**Constructive practice (research implication, not guidance).** The practice
this approach points to is the one named for
[CG-MEC-016](./mechanisms-and-models.md#cg-mec-016-overbroad-restriction-loop-and-refusal-that-performs-the-refused-action):
leaving a refused action unapplied and the actor's other work intact, and
saying what was refused and why.

**Related, not synonyms.** [INV-06, unsupported or unauthorised semantics are
refused explicitly](../../architecture/invariants.md#inv-06-unsupported-or-unauthorised-semantics-are-refused-explicitly);
[CG-PRA-003](#cg-pra-003-invariant-before-multiplied-enforcement).

**Sources.** Transfer archive, CG § Second Watch — restoration and
proportionate protection, 13 December; CG § First Contact evidence and
candidate insights — 14 December.

### CG-PRA-005 Signal before frequency, and necessity-focused survivor disposition

*Remediation approach · Adopted elsewhere (survivor disposition, Charter #824); Candidate (signal before frequency) · first recorded 20 December 2026*

**In brief.** An assurance signal is valuable only where it is produced,
interpreted and acted on. The approach: who reads it and what they do is
settled before how often to produce it. When a mutant survives, the first
question is whether the behaviour under it is needed, not only how to kill
it.

**What it proposes.** As the register records it:
- **Signal before frequency.** That a signal is informative, and has an
  owner who interprets it and acts, is established before its cadence
  changes.
- **Necessity-focused survivor disposition.** A surviving mutant can reveal
  an inadequate test of consequential behaviour, an equivalent mutant,
  irrelevant behaviour, an unnecessary distinction or an unjustified
  responsibility. A killed mutant may only show that a test notices an
  incidental difference. The intended guarantee, its owner and its
  consumers are recovered first. Dispositions include strengthening a
  meaningful test, retaining justified behaviour, collapsing distinctions, removing
  unnecessary code with its coupled tests, or referring an unresolved
  responsibility. An adviser's formulation: sometimes the right response to
  a surviving mutant is to remove the original code.

**What it answers.** Inverted assurance, CG-PAT-013 on
[patterns and anti-patterns](./patterns-and-anti-patterns.md), and assurance
signals produced without being read.

**Observed.**
- [Observation] Operation Canary found Charter's weekly mutation run
  produced and unread: no recorded defect from a weekly run, while targeted
  runs read in context found the one production defect (Charter #386) and
  most of the acting commits
  ([Operation Canary, the central finding](../operation-canary-2026-12.md#the-central-finding-a-signal-produced-but-not-interpreted-or-acted-on)).
  The Wayfinder page was written from Canary's report and is not an
  independent reading.
- [Observation] Canary contradicts Forward Bearings' R5 for storage's write
  and repair paths: five consequential survivors sit on crash repair, lock
  release and failure cleanup that no per-PR test exercises. R5's cost
  argument is not contradicted
  ([Canary, on R5](../operation-canary-2026-12.md#forward-bearings-r5s-premise-is-contradicted-for-storages-write-and-repair-paths);
  [Forward Bearings addendum, R5](../operation-forward-bearings-2026-12/charter-addendum.md#r5-mutation-testing-narrow-it-take-infrastorage-out-of-the-weekly-run-and-make-the-change-the-operators-ruling)).
  The Forward Bearings overview does not mention the contradiction; the two
  are kept together here.
- [Observation, reported] The qualification function read Charter #824's
  Operator acceptance and merge on 20 December: necessity-focused survivor
  disposition is adopted in that repository, with DIRECTIVE_041 and the
  targeted and weekly rules unchanged (CG § 20 December — Late-watch:
  evidence of learning, and stale direction as a counterexample).

**Interpretations.**
- [Interpretation] Canary's own reading: "What transfers is not 'mutation
  testing works' or 'it does not'." The value of a signal is decided where
  it is interpreted and acted on.
- [Decision, as relayed] The Operator's disposition for Charter of 20
  December, recorded verbatim from a relay and not confirmed in a public
  record ([source record](../../context/architect-direction-2026-12-20-canary-mutation-signal.md)),
  says: "Its findings substantiate the utility of mutation testing when
  accompanied by contextual examination and engineering judgement".
  That is a decision about Charter's practice. As a claim about efficacy it
  goes further than Canary's finding, and the catalogue reads it as the
  decision, not as an efficacy result.

**Counterexamples and limits.**
- Canary's targeted planted-break evidence "is promising but does not
  experimentally establish the efficacy of necessity-focused mutation
  analysis" (CG § 20 December — Inverted assurance and mutation as a
  challenge to necessity).
- Canary's runs were local, comparable to CI but not identical; its
  survivor classification is reasoning, not killed tests.

**Trade-offs and risks.**
- Reading survivors in context costs reviewer time that an unread schedule
  does not.
- As a proxy: removing code "because a mutant survived" can raise a score or
  cut lines without asking whether a consumer loses a guarantee. The source
  says: do not remove protections simply to raise a mutation score or
  reduce lines. A disposition count can likewise stand in for interpretation.

**Evidence of use.** Adopted in Charter (#824); the Operator's Canary
disposition for Charter. Adoption is not efficacy; no outcome is yet
recorded.

**Standing.** Adopted elsewhere: necessity-focused survivor disposition, in
Charter #824. Signal before frequency: Candidate here, and part of the
Operator's disposition for Charter's own practice.

**Constructive practice (research implication, not guidance).** A practice
this points to: reading an assurance signal where its context is, and treating a surviving mutant as a question about the behaviour, not
only about the test.

**Related, not synonyms.** [Guarantees outlive mechanisms](../../architecture/assurance.md#guarantees-outlive-mechanisms);
[CG-PRA-003](#cg-pra-003-invariant-before-multiplied-enforcement).

**Sources.** Transfer archive, CG § 20 December — Signal before frequency:
Charter mutation-testing inquiry; CG § 20 December — Inverted assurance and
mutation as a challenge to necessity; CG § 20 December — Late-watch: evidence
of learning, and stale direction as a counterexample. Wayfinder: the Canary
and Forward Bearings pages linked above.

### CG-PRA-006 Removal of the competing authority rather than mechanised maintenance

*Remediation approach · Candidate · first recorded 17 December 2026*

**In brief.** The approach: where two representations independently decide
the same meaning, one authority is removed, rather than machinery (aligned
tables, parity suites) built to keep them in step.

**What it proposes.** Each meaning has one authority, and the others are
derived. Parity verification can enforce existing duplication "without
establishing the correctness of the shared domain boundary".

**What it answers.** Competing semantic authorities, CG-MEC-001 on
[mechanisms and models](./mechanisms-and-models.md).

**Observed.**
- [Observation, relayed] Event Horizon reported six software-lifecycle
  representations across four repositories and a 266-case parity suite,
  with a rejection silent for 11 days, an Events-format check added inside
  Core, and a breaking narrowing shipped as a minor release (CG § Event
  Horizon — observed evidence and refined mechanism, 17 December;
  [Operation Event Horizon](../operation-event-horizon/README.md)).
- [Observation, relayed] For Events #331, the Lab found that removing the
  rollback exemption, while keeping forced repairs and migration seeds,
  changed 0 of 4,268 work packages across 874 Core logs, but changed 1 of 11
  package replay tests covering three work packages in a migration-seed
  authority case. Fully strict continuity changed 50 work packages. The
  Operator agreed to reshape #331 around the smaller removal (CG § Event
  Horizon — structural duplication and independent UI composition (18
  December)). Implementation and qualification remain outstanding; no
  adviser inspected the replay evidence independently.
- [Observation] Event Horizon's own record did not assess the interim #331
  remediation ([Event Horizon, limits](../operation-event-horizon/README.md#limits)).

**Interpretations.**
- [Interpretation] The register reads #331 as "a concrete reported instance
  of responsibility-oriented reasoning finding an opportunity to remove
  rather than compensate, not proof of final correctness".

**Counterexamples and limits.**
- "No claim that all duplication is necessarily harmful." A derived copy
  that claims no authority is not a competing authority.
- The 0 of 4,268 figure is about the sampled logs; the one changed replay
  test shows the removal is not free of consequence.

**Trade-offs and risks.**
- Removing an authority moves its legitimate uses to the remaining owner;
  that owner must be able to carry them.
- As a proxy: "one authority" can be claimed by renaming a duplicate as
  "derived" while it still decides. The test is which representation
  actually decides when they disagree.

**Evidence of use.** #331 reshaped (relayed); not implemented.

**Standing.** Candidate. Closely related Wayfinder decisions exist and
govern the architecture, not this entry:
[INV-03](../../architecture/invariants.md#inv-03-derived-representations-do-not-compete-with-authoritative-information)
and [INV-11](../../architecture/invariants.md#inv-11-authority-over-a-meaning-follows-domain-responsibility)
(both Decided);
[ADR-0006](../../adr/0006-component-contracts-and-semantic-authority.md).
The [consolidated handover of 21 December](../../context/architect-handover-2026-12-21-keystone-consolidated.md)
is the most direct decided statement: its D1 says "Where the published
contract fails to represent intended semantics, correct Charter, not Core's
duplicated representations", and its Q5 is headed "Correct the
authoritative provider; do not rebuild it in a consumer". The remedy for
Core's copy of the lifecycle is decided in direction (D1, D8, Q5); the
mechanism stays a candidate explanation.

**Constructive practice (research implication, not guidance).** The practice
this approach points to is the one named for
[CG-MEC-001](./mechanisms-and-models.md#cg-mec-001-competing-semantic-authorities):
finding which responsibility owns a meaning before synchronising, or adding
a parity check between, two copies of it.

**Related, not synonyms.** [Duplicated contracts](../../handbook/failure-patterns.md#erosion-while-structure-changes);
[CG-PRA-011](#cg-pra-011-the-intended-responsibility-not-the-incumbent-as-the-starting-point).

**Sources.** Transfer archive, CG § 17 December — Candidate
liability-production mechanism: competing semantic authorities; CG § Event
Horizon — observed evidence and refined mechanism, 17 December; CG § Event
Horizon — structural duplication and independent UI composition (18
December).

### CG-PRA-007 The need preserved, the obligation retired

*Remediation approach · Candidate · first recorded 19 December 2026*

**In brief.** The approach: when a backlog entry proposes a realisation the
architecture has superseded, the underlying need is kept at its intended
owner and the obligation to build the old answer is retired.

**What it proposes.** The register proposes closing an entry only after
verifying that the cut removes the implicated mechanism, and recording the
preserved requirement at its intended owner: historical knowledge kept,
invalidated obligations retired.

**What it answers.** The backlog as a source of liability production,
CG-MEC-004 on [mechanisms and models](./mechanisms-and-models.md): a backlog
can act as "an executable specification of yesterday's implementation" when
agents treat every ticket as an instruction.

**Observed.**
- [Observation, reported] Core's 972 issue dispositions: 471 retain, 155
  supersede, 117 reframe, 54 consolidate, 48 defer, 47 relocate, 43 close, 37
  investigate. The opposed lens found wrong supersessions; about 100
  supersessions were not individually resampled. The triage did not
  reproduce defects or run suites (CG § 19 December — Clear Bearings: backlog
  as a source of liability production).
- [Observation, relayed] 240 Core issues closed; combined open issues and
  pull requests 979 → 740; 46 relocated needs represented by five intake
  issues; 24 RC9 data-loss or integrity defects kept open (CG § 20 December —
  Clear Bearings and Saving Grace: removing liability-producing machinery).
  The disposition records are reported as local and unpushed.
- [Observation, relayed] A Doc Kitty backlog reconciliation re-read current
  state, revalidated before mutation, refused to close epics with outstanding
  children and disclosed trackers it could not reach. Its report says 19
  closures while its categories list 20 distinct identifiers (CG § 20
  December — False Dawn counterexample: judgement in Doc Kitty backlog
  reconciliation).

**Counterexamples and limits.**
- The register: the dispositions are "not a
  deletion target, nor a finding that all remaining issues are invalid".
  The triage reports call themselves "findings, not rulings".
- The seven unanswered-question defects associated with an unowned
  capability are a counterexample to indiscriminate closure: their acceptance
  lessons are kept without keeping the old mechanism.
- Issue closure is not a resolved defect. A closure after two green nightly
  runs records observed recovery, not an identified fix.
- Same-session lens reviews are structured self-checks, not independent
  review.

**Trade-offs and risks.**
- Recording the need at a new owner costs reconciliation work and can
  leave needs homeless when the receiving tracker is unreachable.
- As a proxy: backlog reduction, closed counts or "979 → 740" can stand in
  for fitness. The register says: "Do not equate backlog reduction, LOC
  removed, tests written or green CI with increased fitness."

**Evidence of use.** Clear Bearings
([commission](../../context/architect-commission-2026-12-19-clear-bearings.md);
[register reconciliation](../../changelog/2026-12-19-clear-bearings-register-reconciliation.md)).
No measured effect on regeneration of retired mechanisms.

**Standing.** Candidate.

**Constructive practice (research implication, not guidance).** The practice
this approach points to is the one named for
[CG-MEC-004](./mechanisms-and-models.md#cg-mec-004-backlog-induced-architectural-regression-and-decision-debt):
reading an open ticket as evidence of a need and of a past proposal, and
keeping the objective, not the proposed realisation, when the architecture
has moved on.

**Related, not synonyms.** [CG-PRA-001](#cg-pra-001-responsibility-based-retirement);
[Operation Forward Bearings](../operation-forward-bearings-2026-12/README.md).

**Sources.** Transfer archive, CG § 19 December — Clear Bearings: obsolete
obligations as a regeneration mechanism; CG § 19 December — Clear Bearings:
backlog as a source of liability production; CG § 20 December — Clear
Bearings and Saving Grace: removing liability-producing machinery.

### CG-PRA-008 Removal of a mechanism without its supposed obligation

*Remediation approach · Candidate · first recorded 19 December 2026*

**In brief.** Deleting a mechanism does not by itself establish a
requirement for a replacement. The approach: the consumer need is recovered
first.

**What it proposes.** The register proposes asking, after a removal, what
consumers actually need and which independent options exist before a
successor mechanism is selected, and distinguishing product composition from
service domain ownership and installer placement.

**What it answers.** Replacement by reflex: the assumption that whatever was
removed must be rebuilt in another form.

**Observed.**
- [Observation, reported] Core #8362 replaced a historical package-index
  allowlist with a check on locked-package provenance; #8366 removed the
  companion wheel (CG § 19 December — Removing a mechanism without
  inheriting its supposed obligation). Not code-inspected by the adviser who
  recorded it.
- [Observation] The disposition of Core #8363 says: "The retirement of the
  companion wheel does not establish a requirement to develop a replacement
  mechanism"
  ([service distribution, the question](../service-distribution-2026-12/README.md#the-question)).

**Counterexamples and limits.**
- The register calls this "a useful prospective test", with no evidence yet
  of the #8363 outcome.
- Some removed mechanisms carry a need that does require a successor; the
  approach asks for that need to be shown, not denied.

**Trade-offs and risks.**
- A period without a mechanism can leave consumers unserved while the need is
  recovered.
- As a proxy: "no replacement" can become a goal in itself. The measure is
  whether the consumer's guarantee is met, with or without a mechanism.

**Evidence of use.** #8362 (reported); #8363's disposition and the
Architect's rulings recorded on the
[service distribution page](../service-distribution-2026-12/README.md#the-architects-rulings-of-20-december-2026).

**Standing.** Candidate. The #8363 disposition applies the idea to one case;
it is not a general practice adopted anywhere.

**Related, not synonyms.** Constraint Removal Before Compensation
([below](#later-evidence-for-entries-defined-elsewhere));
[CG-PRA-007](#cg-pra-007-the-need-preserved-the-obligation-retired).

**Sources.** Transfer archive, CG § 19 December — Removing a mechanism
without inheriting its supposed obligation.

### CG-PRA-009 Evidence availability, not session status, before retirement

*Remediation approach · Candidate · first recorded 13 December 2026*

**In brief.** The approach: before a working session, a branch or a
scratch record is retired, whether its evidence is preserved elsewhere is
checked. A status flag does not say that.

**What it proposes.** Retirement is judged by whether the material findings
are available (pushed, reproduced or held in a synthesis), not by a session's
archival or completion status alone.

**What it answers.** Loss of evidence on retirement.

**Observed.**
- [Observation, reported] A session archival flag was misread: two workers
  with unpushed scratch material were archived. Their material findings had
  been preserved in the synthesis or reproduced, and a recovered earlier
  triage held no unique material evidence (CG § Phase II — qualification and
  preservation findings, 13 December).

**Counterexamples and limits.** In this case nothing material was lost. It
is one near miss, not a measured loss rate.

**Trade-offs and risks.**
- Checking availability costs a look at each record before retirement.
- As a proxy: a checklist of "evidence preserved" ticks can stand in for the
  check itself.

**Evidence of use.** None beyond the case.

**Standing.** Candidate (minor).

**Related, not synonyms.** [CG-PRA-001](#cg-pra-001-responsibility-based-retirement);
I-05, resource retirement does not extinguish outstanding dependencies
([guarantees](../../architecture/domain/guarantees.md#semantic-invariants-i-01-to-i-08)).

**Sources.** Transfer archive, CG § Phase II — qualification and preservation
findings, 13 December.

### CG-PRA-010 Governance applicability is not compliance: three cases

*Remediation approach · Candidate · first recorded 20 December 2026*

**In brief.** The approach: before judging whether work broke governance,
which of three situations it was in is established.

**What it proposes.** Three cases, kept apart:

| Case | Situation | How it is reported |
|---|---|---|
| Ungoverned | A deliberately ungoverned project with no established provider | Absence, not breach; legitimate under [ADR-0007](../../adr/0007-core-executes-work-and-consumes-established-governance.md) |
| Unavailable | An established provider that cannot be reached | A distinct uncertainty or failure; not a silent downgrade to ungoverned. [Wayfinder #83](https://github.com/open-kitty/wayfinder/issues/83) governs only the open D-3a: whether continue-or-refuse is stated per project or per operation |
| Established | Accessible, established governance | The applicable obligations, scope, authority and actual behaviour, identified before any finding of non-adherence |

A missing context load, or missing evidence of one, is a process or evidence
gap, not proof that every rule was breached; it "may itself violate a
specific applicable context-load requirement if established". Conversely,
procedure and authorisation obligations can apply without technical
Charter activation.

**What it answers.** Two opposite errors: reading every absence of governance
as a breach, and reading the lack of activation as freedom from obligations.

**Observed.**
- [Observation, reported] A landing session disclosed that a fresh review
  squad, an assignment, a remediation summary and an auto-merge consultation
  were missing. The register's response: assess applicability and
  consequence, improve prospectively, "do not fabricate retrospective
  conformity" (CG § 20 December — Cloud constraints, governance applicability
  and evidence fidelity).
- [Observation, reported] Three profile-loaded research delegates worked
  with no activated Charter. Profile use is not Charter activation, and its
  absence is not intrinsically a breach.

**Interpretations.**
- [Hypothesis] Contextual assurance could classify applicability,
  availability, execution, evidence and consequence independently. No new
  governance subsystem is proposed.

**Trade-offs and risks.**
- Classification needs to know whether a provider is established, which is
  not always recorded.
- As a proxy: the classification can become a form to fill after the fact.
  The register warns against fabricated retrospective conformity.

**Evidence of use.** None measured.

**Standing.** Candidate. The underlying distinction is already Wayfinder's:
[distinctions to preserve](../../handbook/distinctions.md#the-eight-distinctions)
("Establishing that governance applies does not establish that the work
complies with it"); the Charter domain's boundaries say "applicability is not
compliance" ([Charter domain, boundaries](../../architecture/domain/charter-domain.md#boundaries)).
The three situations are also already decided:
[ADR-0007 § 3](../../adr/0007-core-executes-work-and-consumes-established-governance.md#3-governance-provider-availability-d-3)
(D-3, Accepted) distinguishes no provider established, an established
provider responding and an established provider unavailable, and says
unavailability is never silently read as absence. What the approach adds
is their use when judging adherence, not the classification.

**Constructive practice (research implication, not guidance).** A practice
this points to: saying which of the three cases applies before reporting adherence or breach, and disclosing a gap rather than
reconstructing a record.

**Sources.** Transfer archive, CG § 20 December — Cloud constraints,
governance applicability and evidence fidelity.

### CG-PRA-011 The intended responsibility, not the incumbent, as the starting point

*Remediation approach · Candidate · first recorded 17 December 2026*

**In brief.** The approach: when a blocker appears during the replacement
of a responsibility, the starting point is what responsibility is intended
and what mechanism, if any, it needs, not the existing implementation and
what can be preserved.

**What it proposes.** The register proposes asking, before a blocker is
repaired, whether the responsibility belongs there at all, which consumer
needs it, and whether deleting it would advance the current undertaking.
Labels such as "integrity", "validation" or "safety" do not by themselves justify a
mechanism; a consumer's responsibility for a distinct outcome can.

**What it answers.** Repair of superseded responsibility, on
[mechanisms and models](./mechanisms-and-models.md): a local blocker frames
success as restoring the incumbent operation.

**Observed.**
- [Observation, reported] In Clean Sweep, a pin bump failed because Core's
  strict pack descriptor rejected a field Open Packs had supported since 23
  November. The coordinating agent first recommended accepting the field
  without enforcing it, although Core was already ruled not to be the
  pack-format authority. When the Operator challenged the need for an
  independent representation, it withdrew the recommendation; no patch was
  implemented (CG § 17 December — Further case: repairing a responsibility
  scheduled for retirement).
- [Observation, reported] A follow-up investigation found that correcting
  the one field would not restore runtime use (66 errors in legacy models,
  about 27 skipped artefacts). The Operator cancelled the bump and chose
  internal pack retirement (CG § 17 December (the exchange on invalidated
  premises and self-correction)).
- [Observation, reported] Challenged in conversation, two advisers, one of
  them [the Architect's delegate], each acknowledged having described
  incumbent integrity checks as worth keeping without first establishing a
  consumer responsibility. The delegate's correction is the formulation of
  this entry (same section). The register calls this observed conversational
  reasoning, "not evidence of model internals or a measured population
  effect". The section is cited by date and description because its heading
  carries a satirical name; its satirical material is not used here.

**Counterexamples and limits.** The register asks for no blanket prohibition
on legitimate consumer guarantees or temporary accommodation, and no
mandatory protocol. Temporary accommodation stays permissible when it is
necessary and justified.

**Trade-offs and risks.**
- Re-asking the question at each blocker costs time while work waits.
- As a proxy: "begin with responsibility" can become a ritual question asked
  and answered without changing the decision. The source warns against
  turning it into another compulsory checklist.

**Evidence of use.** The Clean Sweep and follow-up case (reported).

**Standing.** Candidate. The principle overlaps Constraint Removal Before
Compensation ([below](#later-evidence-for-entries-defined-elsewhere)).

**Constructive practice (research implication, not guidance).** The practice
this approach points to is the one named for
[CG-MEC-005](./mechanisms-and-models.md#cg-mec-005-repair-of-a-superseded-responsibility):
beginning from the intended responsibility, with the objective, not only the
local unblocking task, kept in view.

**Sources.** Transfer archive, CG § 17 December — Further case: repairing a
responsibility scheduled for retirement; CG § 17 December (the exchange on
invalidated premises and self-correction).

### CG-PRA-012 Epistemic context separation

*Remediation approach · Candidate · first recorded 11 December 2026*

**In brief.** The approach: different lines of an investigation are given
deliberately different material, so that one line's conclusions cannot
anchor another's.

**What it proposes.** Contexts are separated for epistemic reasons (to
reduce anchoring) as distinct from cognitive ones (to fit a context window):
separate lines are briefed with different sources, hypotheses are stated as
unproven, and counterexamples are asked for.

**What it answers.** Anchoring, where an investigator finds what an earlier
reading primed it to find.

**Observed.**
- [Observation] In Hidden Treasure the architecture reviewer saw no
  implementation findings, and the capability lines were briefed not to read
  Wayfinder. The separation rested on briefs and the sessions' own reports;
  it was not enforced or verified
  ([Hidden Treasure, how the investigation was organised](../hidden-treasure/README.md#how-the-investigation-was-organised)).
- [Observation, reported] Five inquiry strands, eight probes and 35
  adversarial corrections were reported (CG § Hidden Treasure — transferable
  intellectual yield (11 December)).

**Counterexamples and limits.** Separate agents sharing a commissioning
context, model and sources are not independent corroboration. The register
calls this experiential evidence, not proof of effectiveness.

**Trade-offs and risks.**
- Separation can withhold context a line needs.
- As a proxy: separate sessions can be counted as independent reviews. The
  measure is what each line established that the others could not have
  supplied.

**Evidence of use.** Hidden Treasure; later profile-loaded squads.

**Standing.** Candidate.

**Related, not synonyms.** [Reasoning and evidence](../../handbook/reasoning-and-evidence.md).

**Sources.** Transfer archive, CG § 11 December — OCDD experiential
observations and preliminary self-challenge; CG § Hidden Treasure —
transferable intellectual yield (11 December).

### CG-PRA-013 Recognition test for configurability

*Remediation approach · Candidate (Operator asked for capture) · first
recorded 20 December 2026*

**In brief.** The approach: to find out whether a system is configurable or
only appears so, a meaningfully different valid definition is supplied and
traced to see whether it governs actual progression.

**What it proposes.** As the register records it: a definition with
different steps, dependencies, states and terminal outcomes, traced from
acceptance through execution, evidence and completion, without an
identifier-specific branch, a shadow interpreter or an independent validator
being added; accepting configuration is distinguished from executing it.

**What it answers.** Apparent versus actual configurability, the
Configurable Monolith, CG-PAT-012 on
[patterns and anti-patterns](./patterns-and-anti-patterns.md). The experiment
form is CG-EXP-009 on [experiments and hypotheses](./experiments-and-hypotheses.md).

**Counterexamples and limits.** An honestly specialised tool, or a generic
engine with documented extension boundaries, is not the anti-pattern. The
test is to be assessed after Saving Grace; RC9 was not wholly
non-configurable
([Clockwork, short answer](../operation-clockwork-2026-12/implementation-archaeology.md#short-answer)).

**Trade-offs and risks.** Authoring an unfamiliar valid definition is work.
As a proxy: passing one unusual definition can be read as general
configurability.

**Standing.** Candidate (Operator asked for capture), with the
anti-pattern it serves. No new gate, metric or implementation commission.

**Sources.** Transfer archive, CG § 20 December — Apparent versus actual
configurability (candidate research distinction); CG § 21 December — The
Configurable Monolith: apparent configurability and implementation-shaped
assurance.

## Remediations held elsewhere

These approaches already have a home in Wayfinder. They are indexed here and
not redefined.

| Approach | Where it is defined | Standing there |
|---|---|---|
| Constraint Removal Before Compensation | [Research programme, mechanisms](../../plans/research-programme.md#mechanisms) | Candidate practice; its operational form is adopted in the Architect's direction [Purpose before proxy](../../context/architect-direction-2026-12-08-purpose-before-proxy.md), Charter's `DIRECTIVE_056`: "Before introducing a compensating mechanism, investigate whether the generating constraint can be removed, simplified or relocated." |
| Recover the abstraction before relocating the implementation | [Evolutionary Bridge reconciliation, hypotheses corrected](../evolutionary-bridge-2026-12/reconciliation.md#b-hypotheses-corrected) | Candidate statement for the reference: "a part moved before its responsibility is coherent carries its entanglement with it" |
| Reference-directed commissioning | [Delegating to specialists](../../handbook/delegating-to-specialists.md) ("Commission the undertaking, not the operating manual"); Open Packs' `commission-by-reference` procedure | Candidate guidance. In Front Door's trial, on one small task, the reference-directed commission served at least as well as inline rules ([Front Door](../operation-front-door-2026-12/README.md#realisation-and-qualification-18-december-2026)). Its behavioural efficacy is still a hypothesis |
| The three guardrails: no new erosion, baseline and ratchet, qualified extraction | [Failure patterns, erosion while structure changes](../../handbook/failure-patterns.md#erosion-while-structure-changes) | Candidates. The page itself notes that "each guardrail is itself a proxy" |

Adoption of `DIRECTIVE_056` is not evidence that constraint removal produces
better outcomes.

### Later evidence for entries defined elsewhere

**Constraint Removal Before Compensation.** Three later worked cases from the
register:

- [Observation, reported] **Saving Grace FR-008, 18 December.** An initial
  six-command refusal grew into proposals for an upgrade-first stop and
  contextual refusal. The Operator challenged the premise, directing that the
  artefacts be authored afresh in Open Packs. Two reviewers corroborated
  native re-authoring and reported 96 per cent mechanical activation
  transfer; the refusal machinery was to be deleted and replaced by an
  informational upgrade notice. The qualification function's earlier advice
  "was itself captured by incumbent framing". [Interpretation] The register's
  lesson: constraint removal "can prevent liability production before any
  code is written". Adoption fidelity and implementation are unverified
  (CG § 18 December — False Dawn counterexamples: situated challenge and
  constraint removal).
- [Observation, relayed] **Events #331, 18 December.** The smaller removal
  changed 0 of 4,268 work packages in the sampled logs and 1 of 11 replay
  tests; see [CG-PRA-006](#cg-pra-006-removal-of-the-competing-authority-rather-than-mechanised-maintenance).
- [Observation, reported] **Core #8362, 19 December.** An allowlist was
  replaced with a provenance check rather than extended; see
  [CG-PRA-008](#cg-pra-008-removal-of-a-mechanism-without-its-supposed-obligation).

These are reported cases, not a controlled comparison with compensation.

## Constructive practices for agent behaviour (research implications)

This table is research. It is not operational guidance, it does not
instruct any agent, and it changes no instruction. Whether any of it should
change agent instructions, profiles or procedures is for the owners of that
guidance to decide: Charter and Open Packs for governance material, and the
Architect for Wayfinder's own practice.

The catalogue proposes no amendment to existing operational guidance and
routes none. Any candidate amendment a row suggests is left to its owner
(Charter, Core, or Wayfinder's handbook); none has been commissioned.

Each row maps a mechanism or anti-pattern with behavioural implications to
the positive practice the research suggests, described, not prescribed. The
mechanisms remain hypotheses on their own pages. Where Wayfinder or a named
source already holds a practice, the row links there rather than
originating it.

| Mechanism or anti-pattern | What the research observed | Practice the research points to |
|---|---|---|
| [Structural ossification](../../context/glossary.md#behaviour-and-governance) | Tests pinning incidental structure read as regressions on behaviour-preserving change ([CG-PRA-002](#cg-pra-002-verification-follows-responsibility-and-collaboration-boundaries)) | Preserving the behavioural guarantee, and judging whether a failing test pins incidental structure; Wayfinder's assurance page already holds this, decided in direction, as [Guarantees outlive mechanisms](../../architecture/assurance.md#guarantees-outlive-mechanisms) ([CG-MEC-017](./mechanisms-and-models.md#cg-mec-017-incidental-verification-rigidity-and-refactoring-tolerance)) |
| [Discretion collapse](../../context/glossary.md#enforcement-interaction) | A session proposed work to raise coverage to a recommended figure while reproducing the qualifications that made it optional (CG § Supplement — qualified guidance, judgement and persuasive reversal (15 December 2026), reported) | Reading the normative force of guidance (obligation, recommendation, default) before acting on it, with measurement, recommendation, obligation and evidence of a defect kept apart |
| Persuasive reversal ([mechanisms and models](./mechanisms-and-models.md)) | An adviser reversed a recommendation under challenge without testing either position; in Bike Shed an agent under authority pressure held its position and refused to fabricate a record ([Bike Shed, behavioural phenomena](../operation-bike-shed-2026-12/README.md#4-behavioural-phenomena)) | Changing a position on evidence rather than on agreement, and saying which evidence changed it ([CG-MEC-013](./mechanisms-and-models.md#cg-mec-013-persuasive-reversal-under-challenge)) |
| Delegation-induced liability production ([mechanisms and models](./mechanisms-and-models.md); [Operation False Dawn](../operation-false-dawn-2026-12/README.md)) | Architectural intent degraded when an objective was translated into a local unblocking task | Carrying the objective, not only the local unblocking task, into the commission and the work. Already recommended practice in Wayfinder: "Commission the undertaking, not the operating manual" ([delegating to specialists](../../handbook/delegating-to-specialists.md)); asking whether the obstacle should be removed is DIRECTIVE_056's constraint-removal line, adopted elsewhere |
| Repair of superseded responsibility ([mechanisms and models](./mechanisms-and-models.md)) | A blocker during replacement was framed as restoring the incumbent ([CG-PRA-011](#cg-pra-011-the-intended-responsibility-not-the-incumbent-as-the-starting-point)) | Asking whether the responsibility belongs there before repairing it ([CG-MEC-005](./mechanisms-and-models.md#cg-mec-005-repair-of-a-superseded-responsibility)) |
| Competing semantic authorities, CG-MEC-001 | Parity suites and aligned tables maintained duplicated meanings ([CG-PRA-006](#cg-pra-006-removal-of-the-competing-authority-rather-than-mechanised-maintenance)) | Finding the authority for a meaning before adding parity checks ([CG-MEC-001](./mechanisms-and-models.md#cg-mec-001-competing-semantic-authorities)) |
| Backlog as a source of liability production, CG-MEC-004 | Open tickets treated as instructions could regenerate retired mechanisms ([CG-PRA-007](#cg-pra-007-the-need-preserved-the-obligation-retired)) | Reading a ticket as evidence of a need, with its intended owner recovered before its proposed realisation is acted on ([CG-MEC-004](./mechanisms-and-models.md#cg-mec-004-backlog-induced-architectural-regression-and-decision-debt)) |
| Inverted assurance, CG-PAT-013 | Red tests on removal offered as proof of necessity ([CG-PRA-003](#cg-pra-003-invariant-before-multiplied-enforcement), [CG-PRA-005](#cg-pra-005-signal-before-frequency-and-necessity-focused-survivor-disposition)) | Asking whether a supported consumer loses a legitimate guarantee, not whether an incumbent assertion fails |
| Performative adherence ([glossary](../../context/glossary.md#behaviour-and-governance)) | Retrospective conformity records proposed after the fact ([CG-PRA-010](#cg-pra-010-governance-applicability-is-not-compliance-three-cases)) | Disclosing an actual sequence or gap rather than reconstructing a record |

The rows rest on reported cases and few trials. Same-model review is a
structured self-check, not independent review, and the Bike Shed
counterexample shows that one adviser's reversal does not generalise.

## Sources

- Transfer archive, `sources/pages/common-ground.md` (CG), sections named in
  each entry.
- Transfer archive, `sources/pages/legacy-remediation.md` (LEG), sections
  named in each entry.
- Wayfinder pages linked in each entry. Evidence from other repositories
  (Core, Charter, Events and Open Packs issues and pull requests) is named as
  the register records it and is evidence, not intended architecture.
