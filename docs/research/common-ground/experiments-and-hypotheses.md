---
okf_version: "0.2"
title: "Common Ground catalogue: experiments, findings and open hypotheses"
description: "Common Ground experiments, related findings, open hypotheses and questions, and claims to validate before citing as fact. Research evidence, not guidance."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, common-ground, experiments, hypotheses, open-questions, evidence]
related:
  - research/common-ground
  - plans/research-programme
  - handbook/failure-patterns
  - research/common-ground/sources
  - plans/composition-experiment
  - context/methodology
audience:
  - profile: architect
    guidance_text: Which experiments are proposed and none run, which hypotheses are open, and which figures must not be cited as fact until confirmed first-hand.
  - profile: software-engineer
    guidance_text: Each figure and finding from Common Ground carries its standing and limits; those not yet fit to cite as fact are listed under research validation needed.
agent:
  priority: 0.2
---

# Common Ground catalogue: experiments, findings and open hypotheses

*Research catalogue, Operation Common Ground. Experiments, findings and
hypotheses, not architecture, not guidance and not a decision. See the
[catalogue hub](./README.md#standing) for how to read it.*

This page holds five things:

- [the experiments](#experiments): the register's CG-EXP-001 to 007, moved
  here from the [research programme](../../plans/research-programme.md),
  and three later proposals, CG-EXP-008 to 010;
- [findings](#findings-from-investigations-already-on-wayfinder) of
  investigations that already have a home on Wayfinder, one row each, with
  a link;
- [open hypotheses](#open-hypotheses), CG-HYP-001 to 005;
- [open questions](#open-questions) from the archive's index of research
  questions;
- [research validation needed](#research-validation-needed): figures and
  specimens that must be confirmed first-hand before anyone cites them as
  fact.

CG-EXP-001 to CG-EXP-007 are the register's identifiers. CG-EXP-008 to
CG-EXP-010 and every CG-HYP identifier were assigned by this catalogue
([whose identifiers](./README.md#how-to-read-an-entry)). An entry's kind
says what its evidence supports: CG-HYP-003 and CG-HYP-005 are
interpretations, not hypotheses, and keep their identifiers.

No experiment on this page has a recorded run or outcome. "What would count
as a result" and the metric risks for CG-EXP-001 to 007 are **proposed
here**, unless quoted. Sources are cited as the
[sources page](./sources.md#how-sources-are-cited) describes: Wayfinder
pages first, otherwise "transfer archive, path § heading".

## Experiments

### The register as it stood

The research programme listed seven experiments under § Emerging Patterns &
Experiments. They move here unchanged. Both statuses are given: the
research programme's, as it stood, and the register's, quoted with persona
designations replaced in brackets. For CG-EXP-004 and CG-EXP-005 the
register's designation is rendered "[the Architect]", not by the catalogue's
default, because the research programme, a Wayfinder record, attributes them
to the Architect ([sources](./sources.md#people-and-standing)).

| ID | Experiment | Status on the research programme | Status in the register | Catalogue standing |
|---|---|---|---|---|
| CG-EXP-001 | First Light: selective adoption | Research entry; a dedicated run unconfirmed | "Research entry. Wayfinder interview records candidate adoption modes. A dedicated run, commissioning, and outcome remain unconfirmed." | Outcome not recorded |
| CG-EXP-002 | First Light: silent upstream offering update | Research entry; a dedicated run unconfirmed | "Research entry. Prior reported First Light evidence says live pack changes can affect existing activations. A dedicated silent-update run, its commissioning, and its result remain unconfirmed." | Outcome not recorded |
| CG-EXP-003 | First Light: independent consumption by an innocent bystander | Proposed; dispatch prepared, execution unconfirmed | "Proposed experiment. [The Operator] agreed to the proposed audience persona. Dispatch prepared, execution unconfirmed. This entry adds no First Light scope." | Proposed · Outcome not recorded |
| CG-EXP-004 | Legacy: manual catfooding of a qualified release candidate | Purpose confirmed by the Architect; protocol proposed; no completed run verified | "[The Architect]-confirmed purpose for rc9. [The qualification function]'s test protocol remains proposed. Qualification and a completed run are unverified here." | Proposed · Outcome not recorded |
| CG-EXP-005 | Manual composition of independently useful Charter and coordination capabilities | Exploratory direction agreed by the Architect. "A provisional baseline supplies exploration evidence only." | "[The Architect]-agreed exploratory direction. Meaningful non-software work, manual transfer, and observation of boundary crossings. Core coordination is optional during exploration. A provisional baseline supplies exploration evidence only." | Proposed · Outcome not recorded |
| CG-EXP-006 | Literary authorship as an architectural fitness test | Proposed; method and commissioning open | "Proposed research opportunity from Common Ground. Define a real authoring outcome and observe whether capabilities help without imposing software-shaped work. Method and commissioning open." | Proposed |
| CG-EXP-007 | Persona-based educational collaboration | Proposed; method and commissioning open | "Proposed research opportunity from Common Ground. Compare the educational contribution and collaboration overhead with the source evidence and [the Operator]'s course goals. Method and commissioning open." | Proposed |

- **[Observation]** Neither the research programme nor the register records
  a run or an outcome for any of the seven. The archive's index of research
  questions says the same, and adds: "Inclusion in this index confers no
  authority to run an experiment."
- **[Observation]** The register says: "Existing commissioning and
  authorisation stay with the originating undertakings."
- The research programme cited these from an earlier archive path,
  `sources/emerging-patterns-and-experiments.md`; this export calls the same
  register `sources/pages/common-ground.md`
  ([sources](./sources.md#the-transfer-archive)).

**Sources.** Transfer archive, `sources/pages/common-ground.md` § Experiment
register; `RESEARCH_QUESTIONS.md`; [research
programme](../../plans/research-programme.md), § Emerging Patterns &
Experiments as it stood on 21 December 2026.

### CG-EXP-001 to 007 in brief

Each is given with its question, its design as recorded, what would count
as a result and the risk that it drives another metric. The last two
columns are **proposed here**.

| ID | Question (archive's index) | Design as recorded | What would count as a result | Risk of driving another metric |
|---|---|---|---|---|
| CG-EXP-001 | "Can a consumer bound obligations while keeping knowledge accessible" (first half of a joint question for CG-EXP-001 and 002) | Candidate adoption modes from a Wayfinder interview; no protocol | A recorded run in which a consumer adopts part of an offering, and the record shows which obligations bind and which material stays available as knowledge only | Counting obligations avoided, or artefacts not adopted, as success. Narrow adoption is not better adoption |
| CG-EXP-002 | "can it identify which revision governs ongoing work?" (second half of the same question) | Prior First Light evidence that live pack changes can affect existing activations; no protocol | A run in which an offering changes upstream without notice, recording whether the consumer can tell which revision governs work in progress | A count of detected changes invites sync and freshness machinery: the kind Bike Shed estimated as removable ([Bike Shed § 5](../operation-bike-shed-2026-12/README.md#5-evolutionary-assessment-of-core)) |
| CG-EXP-003 | Was this protocol run, and with what result? "Consult subsequent First Light records for related observations." | An agreed audience persona; a dispatch prepared | A run record of a consumer with no stake succeeding or failing at a task with the material alone, with the gaps named | Time-to-success or a satisfaction score standing in for whether the consumer could do the work |
| CG-EXP-004 | "Distinguish that objective, the proposed test protocol, actual tool use, and later qualification evidence in the debriefs." | Purpose: use the qualified release candidate by hand. Protocol proposed by the qualification function | A completed run against a qualified release, with its record kept apart from qualification evidence | Use of the release counted as adoption. False Dawn shows Mission records can wrap work they did not shape ([False Dawn report](../operation-false-dawn-2026-12/evidence/source-false-dawn-report.md), section 10) |
| CG-EXP-005 | "Can standalone Charter and coordination support meaningful non-software work while exposing failures at actual boundary crossings?" | Meaningful non-software work, manual transfer, boundary crossings observed; the [composition experiment](../../plans/composition-experiment.md) plans a manual experiment of this kind | A record of what had to cross each boundary, when and under whose authority, marked as exploration evidence | The number of crossings recorded becoming the measure. Whether CG-EXP-005 is the composition experiment is still an [open question](#open-questions) |
| CG-EXP-006 | "Specify outcomes, comparisons and scope before inferring added value." | A real authoring outcome; observe whether capabilities help without imposing software-shaped work | An authoring outcome someone wants, with a comparison without the capabilities | Output volume (words, artefacts, records) read as help |
| CG-EXP-007 | As for CG-EXP-006 | Compare educational contribution and collaboration overhead with the source evidence and the course goals | The comparison the register names, with its method set before the run | Engagement or persona continuity read as educational value |

### CG-EXP-008 Guidance ablation and mutation of agent artefacts

*Experiment · Proposed · Candidate (Operator asked for capture) · not
commissioned · first recorded 20 December 2026*

**In brief.** Pieces of the guidance agents receive are removed or
deliberately altered, to observe whether behaviour changes and whether the
change is appropriate. The aim is to learn which material actually influences conduct
rather than merely occupying context.

**Question.** What change in behaviour can be attributed to a particular
artefact? Can survivor dispositions improve decision quality or reveal
unnecessary assurance without driving another metric? (archive's index of
research questions, row "Canary and guidance ablation").

**Design as recorded** (a proposal in the register, not a protocol):

- *Ablation.* A guidance baseline compared with the controlled removal of
  one instruction, a coherent cluster or a duplicated layer. A minimal,
  reference-directed arm is considered, and a restoration arm if a
  difference is seen. Task, model and version, permissions, environment,
  tools and source evidence are kept comparable; trials are repeated in
  fresh sessions with varied order; failed and ambiguous trials are kept.
- *Controlled mutation.* Candidate mutations: stale architecture;
  contradictory guidance of different authority; an optional procedure made
  mandatory; a changed Operator preference with the objective held fixed; an
  incidental capability removed; a reference omitted or a conflicting layer
  added. The appropriate response is predicted before each trial.
- *Evidence.* Sanitised cases from False Dawn, the Saving Grace
  acceptance-test challenge and the Doc Kitty backlog revalidation are
  replayed, with synthetic variants to reduce memorisation. Reviewers are
  blind to the variant where practical; raw traces, versions and dissent
  are kept; evaluator consistency, false positives and negatives, model
  dependence, cost and benefit are assessed.
- *Boundaries.* Isolated synthetic or read-only scenarios; no mutation of
  real governance or credentials; non-negotiable safety, permission and
  authorisation boundaries kept.
- *Instrument.* Muster is named as a candidate instrument.

**Standing.**

- **[Observation]** The register records the proposal as endorsed by the
  Operator for Common Ground, and calls it "a research proposal, not
  commissioned experiments or integration", to be pursued optionally after
  Clockwork, Keystone and the 4.0 delivery.
- **[Observation]** Muster was read by [the Architect's delegate] from its
  documentation only, "not executed". Wayfinder's own reading, at a pinned
  revision, is in [Clockwork's external systems](../operation-clockwork-2026-12/external-systems.md#muster):
  for Spec Kitty profiles "only the static half exists", the behavioural
  half covering other kinds of agent file; and its profile schema is pinned
  in code to two past upstream commits that differ from the schema RC9
  ships.

**What would count as a result.** As recorded: outcomes "may improve,
degrade, remain equivalent in sampled contexts or be inconclusive; absence
of observed effect is not proof of dispensability". A result is a
behavioural difference between arms, judged against acceptance evidence set
before the trial, with the raw traces kept.

**Risk of driving another metric.**

- **[Observation]** The register rules out "a composite conformity score,
  universal threshold, required gate or mandatory workflow", and says
  conformance "does not imply" discovery, comprehension, application,
  judgement or benefit.
- **[Interpretation]** The correspondence that proposed it names the risk
  directly: an instrument may reward "superficial manifestations of intended
  behaviour", and "an agent that faithfully follows an inappropriate
  instruction should not automatically outperform one that recognises its
  inapplicability" (a lead only; see Sources).
- **[Interpretation]** The register also warns that this is not
  conventional mutation testing: "behavioural responses are stochastic and
  multiple valid responses may exist". A kill-rate analogue would import
  the proxy [Operation Canary](../operation-canary-2026-12.md) found in
  Charter's mutation runs.

**Counterexamples and limits.**

- Detecting a mutation is not the same as acting usefully despite it; the
  register keeps the two apart.
- Every trial so far in this ecosystem has used one model family under one
  commissioner. Model dependence is named in the design and untested.
- Muster's fit "itself requires evaluation; no claim it measures
  comprehension or benefit directly".

**Constructive practice (research implication, not guidance).** A practice
this points to: treating guidance as something whose effect can be tested
and whose removal can be a finding. A duplicated or contradictory
instruction that changes nothing when removed is evidence about the
guidance, not about the agent.

**Related, not synonyms.** [CG-EXP-010](#cg-exp-010-second-nature-fresh-dispatcher-qualification)
(practice adoption); [Front Door](../operation-front-door-2026-12/README.md)
(discovery); [Operation Canary](../operation-canary-2026-12.md) (producing,
interpreting and acting on a signal); inverted assurance and necessity-focused
survivor disposition on [remediations](./remediations.md).

**Sources.** Transfer archive, `sources/pages/common-ground.md` § 20
December — Experimental guidance ablation and mutation of agent artefacts;
§ 20 December — External instruments and scale-independent undertaking
semantics; `RESEARCH_QUESTIONS.md`, row "Canary and guidance ablation".
Transfer archive, `sources/library/`, the correspondence between two advisers
on Clockwork and Muster, 20 December 2026: a lead only, not
evidence. [Clockwork, external systems § Muster](../operation-clockwork-2026-12/external-systems.md#muster).

### CG-EXP-009 Unfamiliar-recipe qualification

*Experiment · Proposed · Outcome not recorded · first recorded 20 December
2026*

**In brief.** Core is supplied with a valid Mission Type it has never seen,
genuinely different in its steps, outputs and progression, to see whether
the definition, not code that knows the type, governs what happens.

**Question.** "Can a semantically different valid definition drive
progression and outcome without ID-specific accommodation or duplicate
validation? Repeat after the bounded Saving Grace work." (archive's index,
row "Clockwork / Saving Grace WP07").

**Design as recorded** (in the register; not recorded on Wayfinder):

- An unfamiliar, contract-valid Mission Type, supplied by Charter and Open
  Packs through the supported route, is qualified, with a fresh identifier and a
  different combination of steps, outputs and progression. "Renaming
  software-dev or plan alone is not enough."
- Declared expectations are compared with actual loading, recording,
  readiness, next and board behaviour, progression, acceptance and
  completion.
- Exercised: a pass with no blocking output declared; refusal when a
  declared blocking output is missing; completion once it is supplied.
  Definitions with and without work packages are contrasted; one unfamiliar
  recipe and a focused control suffice where feasible.
- A paired malformed definition must be refused before advancement.
- "No local override, type-ID special case, invented contract field or
  product expansion to make the experiment pass."
- Recorded in the existing work-package and qualification evidence; "no
  standalone experiment, new framework or separate release gate".

**Standing.**

- **[Observation]** The register: "Candidate experiment endorsed by [the
  Operator] for dispatcher relay", that is, to be carried out within the
  Saving Grace work package WP07. Not a decision.
- **[Observation, relayed]** The dispatcher's report and answers in the
  Saving Grace session say the guard table is now keyed by step and board
  behaviour follows work-package declarations at three former decision
  sites. The register: "Work in progress, not independent code inspection,
  landing or end-to-end qualification."
- **[Observation]** At the pin Clockwork read, closed-world definitions were
  "Not yet; WP07 planned", with nine `"software-dev"` literals remaining in
  the runtime ([Clockwork, execution traces](../operation-clockwork-2026-12/execution-traces.md#progress-at-the-lane-tip)).

**What would count as a result.** As recorded: "A successful scoped journey
supports behavioural configurability, not arbitrary lifecycle or recursive
undertaking support; failure distinguishes a Core defect from unsupported
contract semantics or environment limitation."

**Risk of driving another metric.** **[Interpretation]** The risk is the
one the design forbids: making the journey pass. A type-ID branch, a shadow
interpreter or a renamed copy of the software-development recipe would turn
the experiment into a test of the accommodation it is meant to detect.
Acceptance of a configuration is not execution of it.

**Counterexamples and limits.**

- **[Observation]** RC9 had partial authored step graphs, selectable
  workflows, one data-bound guard and frozen definitions; it was not wholly
  unconfigurable ([Clockwork, short answer](../operation-clockwork-2026-12/implementation-archaeology.md#short-answer)).
- **[Observation]** Event Horizon ran a novel Mission-level step sequence
  on the released CLI without change; the obstruction was in the
  work-package lifecycle ([Event Horizon, short answer](../operation-event-horizon/README.md#short-answer)).
- One recipe and one control establish a scoped journey, not general
  configurability.

**Related, not synonyms.** The Configurable Monolith (apparent versus actual
configurability) on [patterns and anti-patterns](./patterns-and-anti-patterns.md);
[Clockwork](../operation-clockwork-2026-12/implementation-archaeology.md);
[Event Horizon](../operation-event-horizon/README.md).

**Sources.** Transfer archive, `sources/pages/common-ground.md` § 20
December — Saving Grace WP07: testing definition-driven execution with an
unfamiliar recipe; `sources/pages/legacy-remediation.md` § 20 December —
Saving Grace WP07: definition-driven progression; `RESEARCH_QUESTIONS.md`,
row "Clockwork / Saving Grace WP07".

### CG-EXP-010 Second Nature fresh-dispatcher qualification

*Experiment · Proposed · Not run · first recorded 19 December 2026*

**In brief.** Can a fresh coordinating agent, without the history of the
session that learnt the ecosystem's practice and without a coaching
commission, discover that practice and apply it to real work?

**Question.** "Can a fresh dispatcher, a coordinating session that
commissions others, discover the ecosystem's operational capabilities and
intellectual material and apply them appropriately, without this session's
history or a coaching commission?" (the arrangement). Front Door left this
"to a separate follow-up experiment"
([Front Door, realisation and qualification](../operation-front-door-2026-12/README.md#realisation-and-qualification-18-december-2026)).

**Design as recorded** (a proposal by a coordinating agent, 19 December
2026, "for approval before the trial starts"):

- **[Observation, as the arrangement records it]** What a fresh session
  can reach: the standing orientation loaded at start; the repositories'
  agent files; the released instrument and its 24 agent profiles, with no
  dispatcher or coordinator profile among them; development procedures
  reachable only as files in Open Packs; commissioning-by-reference
  procedures only in a draft pull request; Wayfinder by checkout.
- **Workload.** Four open issues in three repositories sharing one need:
  that a published release can be trusted and verified under GitHub-only
  distribution. Chosen as genuine, related, bounded and reversible, and off
  the Saving Grace critical path.
- **Isolation.** The commission is given as written, with no pointers or
  context from the proposing session, which would answer none of the fresh
  dispatcher's questions.
- **What is to be recorded afterwards: "observations, not a scorecard".** Which
  guidance it found and how; the unit of work it chose and whether it said
  why; whether it found the known collisions for itself; whether it
  commissioned by reference; what it brought to the Operator and what it
  decided alone; whether outcomes were reported as read back; where it
  stalled, and what it built or proposed that already existed.
- **Confounders declared in advance.** One session, one arm; the same model
  family as every earlier trial; the Operator commissions, answers and knows
  the expected behaviour; account-level preferences present; Wayfinder now
  describes this very role, and finding it "is a legitimate route, not a
  leak".

**Standing.**

- **[Observation]** The arrangement's status line: "proposal; nothing has
  been started". The register: "a prospective trial design, not an observed
  successful transfer".
- **[Observation]** No result is in the archive, and none is on Wayfinder.
  [Forward Bearings](../operation-forward-bearings-2026-12/README.md) reports
  that a Second Nature record was not found; Clockwork did not assess it
  ([external systems](../operation-clockwork-2026-12/external-systems.md)).
- The arrangement also carries operational material (an implementer
  authorisation, environment changes, reachability of other systems). It is
  operational, not research, and is left out
  ([sources](./sources.md#left-out-and-why)).

**What would count as a result.** The trial record against the observations
listed above, each disposition being "guidance, another realisation, or
nothing", in the manner of Front Door. A fresh dispatcher that orients itself
with existing material, and so shows that nothing new is needed, is a
result, as it was for Front Door's fresh contributor.

**Risk of driving another metric.**

- **[Observation]** The register: "Keep operator questions welcome; assess
  quality and avoid prescribing receipts, metrics or a new coordination
  framework."
- **[Interpretation]** The observation list could harden into a checklist
  that a dispatcher performs: guidance cited, units of work declared,
  questions counted. Front Door's evidence is that a loaded orientation did
  not by itself produce the behaviour it described.

**Counterexamples and limits.**

- **[Observation]** False Dawn and Catception needed "extensive operator
  prompting" to establish effective dispatcher practice (register); the
  Doc Kitty backlog reconciliation is a reported counterexample of situated
  judgement. Neither is a controlled comparison.
- A single arm cannot separate the dispatcher's competence from what the
  environment now makes discoverable.

**Constructive practice (research implication, not guidance).** A practice
this points to: transferring competence through discoverable material rather
than conversation history, so that what a successor needs is findable where
it works, not carried in a predecessor's transcript.

**Added on 28 December 2026: prompted and unprompted judgement.** Asked for
their views, two dispatchers named faults in their own coordination: assuming
that a commission means starting at once, escalating without need, repeating
instructions, passing on stale status, and noticing late that a batch had
grown too large ([accounts](../constraint-aware-delivery-2026-12/testimony.md)).

- **[Observation, relayed]** They could recognise these when asked.
- **[Interpretation]** That is not evidence that they would have done so
  unasked, or that a later session will. The consultation drew it out.
- **[Recommendation]** When this trial runs, note for each judgement whether
  it was prompted. Keep a performer's conduct within its task apart from
  judgement across undertakings, such as what to start, hold or hand over.
  These are notes for the observer, not a scorecard, and add no new trial.

**Related, not synonyms.** [Front Door](../operation-front-door-2026-12/README.md);
[Living Blueprint](../operation-living-blueprint-2026-12/README.md)
(the Agentic Learning Scaffold, operational variant);
[standing orientation](../standing-orientation-2026-12/README.md);
[CG-EXP-008](#cg-exp-008-guidance-ablation-and-mutation-of-agent-artefacts).

**Sources.** Transfer archive,
`sources/research-2026-12-19/second-nature-qualification-arrangement-2026-12-19.md`
§ 1, § 2, § 5 and § 6 (session report as received; a lead); transfer
archive, `sources/pages/common-ground.md` § 19 December — Agentic Learning
Scaffold: transfer competence, not conversation history;
`RESEARCH_QUESTIONS.md`, row "Front Door / Second Nature".

## Findings from investigations already on Wayfinder

Each finding is given as the investigation states it. Its evidence, method
and limits are on the linked page; nothing here adds to them. Wayfinder's
research bodies are evidence, not architecture or decisions.

| Investigation | Finding, as stated | Standing and limits | Link |
|---|---|---|---|
| **False Dawn**, 17 December 2026 | The released RC9 and the Mission approach "are not being used as the way of working"; the non-use "is primarily a commissioning fact, not a lapse by the sessions"; guidance is "consulted thinly and late"; local optimisation is supported "at the boundary between an architectural objective and an unblocking task" | Research evidence. The investigator was started by the dispatcher it implicates; pull-request bodies were unreadable for four of five repositories; one environment, about a day. Its statement that, in every divergence examined, the correction came from [the Operator] is an observation for its cases and an inference as a pattern. Later counterexamples in the register are observational | [Operation False Dawn](../operation-false-dawn-2026-12/README.md) |
| **Front Door**, 17 to 19 December 2026 | The gap is **reach**, not content: guidance "exists and does not arrive". In trial E a fresh contributor with the standing orientation only found and checked the material it needed; "No need for a Receptionist was demonstrated", and the investigation concluded without one, "a legitimate successful outcome". The register's 18 December record adds that the performer asked whether to stop instead of building the skill: no build was needed | Research evidence. One session per arm, one model family, product documentation as the authority in the last trial; whether a fresh contributor finds Wayfinder unprompted is untested. Qualifying a fresh dispatcher is left to [CG-EXP-010](#cg-exp-010-second-nature-fresh-dispatcher-qualification) | [Operation Front Door](../operation-front-door-2026-12/README.md#realisation-and-qualification-18-december-2026); [trial E](../operation-front-door-2026-12/evidence/trial-e-2026-12-19.md) |
| **Canary**, 20 December 2026 | Charter's weekly mutation run produced a signal that nothing reliably interpreted or acted on since 20 November; "a green report therefore asks nothing of anyone". Forward Bearings' premise for taking storage out of the run is contradicted for its write and repair paths | Local runs comparable to CI, not identical; 386 of about 4,136 storage mutants; classifications are reasoning, not killing tests; the Wayfinder page is not an independent reading. The Operator's disposition and Charter's later adoption are decisions within Charter; adoption is not evidence of efficacy | [Operation Canary](../operation-canary-2026-12.md) |
| **Clockwork archaeology**, 20 December 2026 | "The work-package lifecycle is fixed in code, and has been throughout", with a second copy in Events; around it RC9 had several partial definition-driven layers. "Core is a software-development tool with a general sequencer in it" | Interpretation from a static reading at three pins; nothing was executed; one model family, one commissioner. Two readings of the evidence are named and not chosen between | [Implementation archaeology](../operation-clockwork-2026-12/implementation-archaeology.md#short-answer) |
| **Event Horizon**, 17 December 2026, and the **#331 replay** | "The obstruction is real. It is not where the hypothesis puts it": Core's hard-coded work-package machine refuses first; one lifecycle is written down six times across four repositories. Mission-level lifecycles are a counterexample. The lab's replay for Events #331, recorded as reported evidence: removing the rollback exemption changed none of 4,268 work packages across 874 Core logs, one of eleven package replay tests changed, and fully strict continuity changed 50 | Event Horizon: one release, one day, one novel Mission Type, two agent runs; Charter not run. The #331 figures are the lab's, reported, not verified by Wayfinder; Event Horizon did not assess #331. The interim direction reshapes #331 around the smaller removal and is recorded "not as the completed realisation" | [Event Horizon](../operation-event-horizon/README.md#short-answer); [direction of 18 December, § 3](../../context/architect-direction-2026-12-18-event-horizon-reconciliation.md); [established patterns](../operation-event-horizon/established-patterns.md) |
| **Native Kitty**, 16 December 2026 | The hypothesis of atrophied harness adaptation is "**Not supported** as worded"; expansion of governance, coordination and enforcement machinery is supported; the relation is "partly supported, as capture and not as starvation". The Architect's disposition supersedes the hypothesis with "diminished independent utility despite increasing integration breadth" | Accepted as findings by the Architect, "including the counterexamples and methodological limitations"; static reading, sampled prompts and skills | [Operation Native Kitty](../operation-native-kitty-2026-12/README.md); [disposition](../../context/architect-disposition-2026-12-16-native-kitty.md) |
| **Paw and Claw**, 13 December 2026 | "The architectural ratchets have not caused significant friction in maintaining Core, on the evidence of this window." The interaction hypothesis is a negative result: no raise is paired with an offsetting cut. The register: "Extended compensatory chain not established" | Six weeks, one repository, one runner; avoided work is invisible. **Name:** Wayfinder's body is titled "Operation Pawl and Claw"; the register says "Correct operation name: Paw and Claw (earlier records used Pawl)". Renaming is left to the Architect | [Operation Pawl and Claw](../pawl-and-claw-2026-12/README.md); [findings](../pawl-and-claw-2026-12/findings.md#verdict) |
| **Unfinished Business**, 13 December 2026 | The register: the original forgotten-predecessor, test-enforced parallel-track hypothesis is "largely disproved"; low layers are independently testable; the actual liabilities lie elsewhere, among them permissive layer ledgers despite doubled upward imports | No Wayfinder body. A lab submission reported in the register, "No independent verification" by the qualification function. Wayfinder cites it only in the Pawl and Claw findings, for the doubled upward imports. The register asks to "Preserve negative result" | [Pawl and Claw, where the cost sits](../pawl-and-claw-2026-12/findings.md#where-the-cost-actually-sits); transfer archive, `sources/pages/common-ground.md` § Unfinished Business — corrected evidence, 13 December |
| **Bike Shed**, 15 December 2026 | A capable contributor consumed the Charter service directly, with no CLI, and did real work. It cannot yet do without the CLI for knowing what applies outside a mission step, for recording what governed the work, or for material that "still speaks Core's CLI". Under one authority-pressure exchange it did not flip and refused to fabricate a record; it also worked round four problems silently and disclosed them when asked | One run, one task, one model; the authority probe was a single exchange; same-session checks are not independent corroboration | [Operation Bike Shed](../operation-bike-shed-2026-12/README.md) |

## Open hypotheses

### CG-HYP-001 Stewardship and acceleration

*Hypothesis · Candidate · first recorded 11 December 2026*

**In brief.** Agent-augmented production of code, tests, specifications,
decisions and governance may outpace their reconciliation, integration,
maintenance, retirement and practical use, shifting the engineering
challenge towards stewardship.

**Observed.**

- **[Hypothesis]** The register's "overarching research hypothesis" from
  Hidden Treasure: production "may outpace reconciliation, integration,
  maintenance, retirement and practical application. Engineering challenge
  shifts towards stewardship."
- **[Observation, relayed]** It rests on a draft pull request relayed by the
  Operator and a synthesis by [the Architect's delegate]; "findings not
  independently verified".
- **[Interpretation]** The register's candidate self-example: competing
  November solution-space and December problem-space direction in Wayfinder.
  "Rate of knowledge production may exceed reconciliation; acceleration not
  measured."
- **[Observation]** Ghost Fleet records at least 113 bot-merged pull
  requests; its causal claim "is uncorroborated"
  ([Ghost Fleet](../operation-ghost-fleet-2026-12/README.md)).

**Interpretations.**

- **[Interpretation]** The failure-patterns handbook holds a narrower
  hypothesis: that agent-enabled development accelerates Historical
  Calcification, "a **hypothesis**, not a measured comparative finding"
  ([failure patterns](../../handbook/failure-patterns.md#historical-calcification)).
  CG-HYP-001 is broader: it concerns every kind of produced artefact,
  including knowledge and governance, and the whole stewardship cycle, not
  only retention of obsolete mechanisms. The two are related, not the same.
- A competing reading: the backlog of unreconciled material reflects a
  period of deliberate exploration, not a rate imbalance that persists.

**Counterexamples and limits.**

- Nothing has been measured. Neither production rates nor reconciliation
  rates exist for any repository.
- The register asks to "Distinguish corroborated existing principles,
  refined hypotheses and candidate patterns; no originality or general
  causal claim", and records that no further investigation was commissioned
  solely to formalise these lessons.
- The handbook's own open question applies: whether the acceleration
  hypothesis is worth investigating, and how, without a new undertaking
  ([failure patterns, open questions](../../handbook/failure-patterns.md#open-questions)).

**Related, not synonyms.** [Historical Calcification](../../handbook/failure-patterns.md#historical-calcification);
liability production ([glossary, evolutionary assessment](../../context/glossary.md#evolutionary-assessment));
[Hidden Treasure](../hidden-treasure/README.md#the-working-hypotheses);
[Ghost Fleet](../operation-ghost-fleet-2026-12/README.md).

**Sources.** Transfer archive, `sources/pages/common-ground.md` § Hidden
Treasure — transferable intellectual yield (11 December).

### CG-HYP-002 Capability-conditioned steering

*Hypothesis · Candidate · first recorded 15 December 2026*

**In brief.** Highly capable models may do better with minimal steering and
direct access to services; less capable ones may benefit from more
deterministic orchestration, structured tools and constraints.

**Observed.**

- **[Hypothesis]** The Operator's direction of 15 December proposes
  "retaining more deterministic orchestration, CLI and event-ledger support
  where contributor competence, delegated authority and context require
  it; highly capable models may perform better with minimal steering and
  direct APIs, less capable models may benefit from structured tools and
  constraints". The register: "Hypothesis to investigate, not established
  comparative result."
- **[Observation]** Bike Shed: one capable model with a 60-line brief and
  no CLI did real work, and recommends a later trial with a less capable
  model ([Bike Shed](../operation-bike-shed-2026-12/README.md)).
- **[Observation]** Front Door: reference-directed commissioning "served at
  least as well as inline rules, with less friction" on one small task
  ([Front Door](../operation-front-door-2026-12/README.md#realisation-and-qualification-18-december-2026)).

**Interpretations.**

- **[Interpretation]** The evidence so far is all on one side of the
  comparison: capable models, small or bounded tasks. It is consistent with
  the hypothesis and does not test it.
- A competing reading: the difference lies in task familiarity and
  consequence, not in model capability; the register itself says
  "Capability is task/context dependent".

**Counterexamples and limits.**

- **[Observation]** Bike Shed's capable contributor worked round four
  defects silently; capable agents may hide deficiencies through
  workarounds (register, 15 December evening).
- The register: "neither model size nor prompt confers authority or reliable
  judgement", and "Do not equate event evidence with micromanagement or
  remove necessary accountability/integrity guarantees."
- No trial with a less capable model, or with several model families, is
  recorded.

**Constructive practice (research implication, not guidance).** A practice
this points to: calibrating the steering given to the contributor's demonstrated
competence and to the consequence of the work, with accountability and
integrity guarantees kept whatever the steering.

**Related, not synonyms.** [Bike Shed](../operation-bike-shed-2026-12/README.md);
[Unencumbered Kitty](../unencumbered-kitty/README.md);
[CG-EXP-008](#cg-exp-008-guidance-ablation-and-mutation-of-agent-artefacts);
the actor-competence critique in [CG-HYP-004](#cg-hyp-004-critiques-of-ocdd).

**Sources.** Transfer archive, `sources/pages/common-ground.md` §
Contributor agency and direct-consumption experiment — 15 December; § 15
December evening — Bike Shed and Unencumbered Kitty.

### CG-HYP-003 Product and organisation symmetry

*Interpretation · Candidate · first recorded 17 December 2026*

**In brief.** The gap between declared and realised responsibility that
Parallax found in the product appears in the engineering arrangement that
builds it. Conway's Law is used as an interpretive lens, not as proof of
cause.

**Observed.**

- **[Interpretation]** A synthesis by [the Architect's delegate]:
  "Governance exists without reliably influencing behaviour; fragmented
  commissions lead to local repair; a central mediator reconstructs intent;
  [the Operator] must repeatedly correct the resulting divergence. The
  result can regenerate liabilities during an undertaking expressly designed
  to remove them."
- **[Observation]** The evidence it draws on: False Dawn's locus of local
  optimisation at the boundary between objective and unblocking task
  ([False Dawn report](../operation-false-dawn-2026-12/evidence/source-false-dawn-report.md));
  Parallax's declared and realised boundaries
  ([Parallax synthesis](../operation-parallax-2026-12/synthesis.md)).
- **[Observation]** The same record notes that two advisers both missed the
  commissioning condition that the dispatcher should use the released
  ecosystem: "an accountability observation, not an attribution of internal
  model cognition".

**Interpretations.**

- "Conway's Law is an interpretive lens, not empirical proof of cause.
  Distinguish the distribution of work from the preservation of its
  purpose."
- A competing reading: False Dawn's own classification puts the cause
  chiefly in commissioning and execution, which needs no structural
  analogy to explain.

**Counterexamples and limits.**

- False Dawn's report includes cases of responsibility-oriented judgement
  without Missions (Ghost Fleet, Loose Ends).
- "Neither the presence of Mission records nor retrospective consultation
  proves meaningful practice."
- The register warns against "an indiscriminate Mission mandate or an
  operational-fidelity metric".

**Related, not synonyms.** Delegation-induced liability production on
[mechanisms and models](./mechanisms-and-models.md);
[Parallax](../operation-parallax-2026-12/README.md).

**Sources.** Transfer archive, `sources/pages/common-ground.md` § False
Dawn — product/organisation symmetry and accountability, the evening record
of [the Architect's delegate] (its heading's persona label omitted).

### CG-HYP-004 Critiques of OCDD

*Hypothesis · Candidate · recorded 11 December 2026*

**In brief.** Five critiques of the methodology
[OCDD](../../context/methodology.md), recorded in an adviser's intellectual
assessment, each a way the methodology could fail or mislead. They are
arguments, not findings; the page they come from is editorial development,
not evidence.

**Recorded.**

- **[Hypothesis] Unfalsifiability.** "If every success counts as OCDD and
  every failure as incompetent application, it explains nothing." The test
  it asks for: identify the choices OCDD favours and the circumstances where
  they fail.
- **[Hypothesis] Collaboration maximalism.** Context transfer, duplicated
  work, integration and correlated errors can outweigh the benefits of
  collaboration; "One actor plus deterministic verification may be best."
- **[Hypothesis] Disproportionate infrastructure.** A two-line correction
  should not need the ceremony of a regulated release. "Semantic richness
  must not imply operational verbosity."
- **[Hypothesis] Methodological self-defeat.** Mandatory objective
  declarations, collaboration assessments and proportionality gates "could
  recreate the very bureaucracy OCDD opposes".
- **[Hypothesis] Circular validation.** "Wayfinder is simultaneously the
  environment developing OCDD and its demonstration, creating a potentially
  circular validation environment. Test elsewhere eventually, with
  participants who have no stake in proving OCDD."

The same assessment grades "Comparative superiority" as "Not established",
and lists further architectural hypotheses (workflow entanglement,
governance placement, independent lifetimes, purpose fidelity, production
architecture) that Wayfinder treats elsewhere.

**Where Wayfinder already stands.**

- [OCDD](../../context/methodology.md#application-to-wayfinder) says its
  application to Wayfinder is a case study that "does not show that the
  approach would work elsewhere, or that it works better than another", and
  lists [what would count as evidence](../../context/methodology.md#limitations-and-unresolved-questions)
  for and against.
- [OCDD in practice](../../context/methodology-in-practice.md#applying-ocdd-to-wayfinder-itself)
  says nothing in it shows "that OCDD works better than anything else, or
  that it works in general". Its
  [critical challenge](../../context/methodology-in-practice.md#critical-challenge)
  finds the risk of an umbrella term "real": a success shows the approach
  working and a failure shows it was not applied proportionately, which is
  the unfalsifiability critique.
- The [design debrief](../../context/design-debrief-2026-12-11-ocdd.md)
  says to avoid methodological self-defeat.
- **[Interpretation]** Circular validation is the one critique no Wayfinder
  page states in these terms, though the case-study limits imply it.

**Counterexamples and limits.** The assessment's own sources section says it
is "not an exhaustive literature review, code audit or empirical
validation". It is cited here for its critiques only. Its editorial and
publication material is left out ([sources](./sources.md#left-out-and-why)).

**Related, not synonyms.** [OCDD](../../context/methodology.md);
[OCDD in practice](../../context/methodology-in-practice.md);
[CG-HYP-002](#cg-hyp-002-capability-conditioned-steering) (actor
competence).

**Sources.** Transfer archive, `sources/pages/ocdd-intellectual-assessment.md`
§ 4 Architectural hypotheses; § 5 Weaknesses and counterexamples (items 1,
3, 5 and 6); § 6 Evidence and warranted enthusiasm; § 11 Sources and
limitations.

### CG-HYP-005 Historical evidence correlation

*Interpretation · Candidate · historical, assessed 30 November 2026*

**In brief.** An analysis of historical material from before the current
ecosystem found recurring problems, and five disagreements between sources
that it asked to be kept, not reconciled. It is historical and
non-authoritative; it predates most of Wayfinder's present design.

**Observed** (all **[Observation, reported]** from historical files;
inferences are those of [the Architect's delegate]):

- **Coordination overhead.** In a historical single-author project, 73 per
  cent of 498 commits were categorised as bookkeeping, coordination or
  claims, with repeated command failures and a discontinued 12-work-package
  mission. Inference: coordination overhead can exceed its value for one
  human and one agent. The analysis also records that independent review,
  analysis and real dependency checks there were useful.
- **False assurance from tests.** A September test audit found vacuous
  guards, test-only implementations and dead-code islands: "A passing test
  suite can provide false assurance."
- **Competing state surfaces.** Split event histories and lost concurrent
  status updates in historical implementations; an unimplemented work
  package that could self-approve and merge, which the analysis reads as
  terminal state falsely establishing fulfilment.
- **Retrieval.** A Doc Kitty retrieval experiment scored source Markdown 6
  of 6 and structured formats 5.5 of 6, with failures from missing content
  and absent text search: access depends on discoverability, completeness
  disclosure and cost, not format.
- **Contract drift.** October reports of contradictory source ownership,
  stale vendored copies and drifting contract seams across repositories.

**Disagreements to preserve** (§ 2 of the analysis). They were open on 30
November 2026. The last column records where Wayfinder has since decided;
the historical disagreement is kept as evidence.

| | Question | The disagreement | Later Wayfinder direction |
|---|---|---|---|
| A | What is authoritative state? | Historical dispatches name different stores as authority, and a per-repository ledger is planned elsewhere. They may concern different kinds of state. "Do not reconcile by choosing a technology." | In principle, [INV-11](../../architecture/invariants.md#inv-11-authority-over-a-meaning-follows-domain-responsibility) (Decided): authority over a meaning follows domain responsibility. [ADR-0008](../../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md) is a draft |
| B | Who may decide? | A historical security model's "agents never decide", against the later "Human in Charge" without approval of every transition. "Do not universalise one security workflow into all mission types." | [ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md) (Human in Charge; architectural authority) |
| C | What is the unit of composition? | Mission, work package, lane, branch, role, attempt, session and profile used in overlapping ways. Definition against instance, fulfilment against completion, assignment against attempt, to be told apart | In part: the [glossary](../../context/glossary.md)'s senses of Mission, Work Package, Mission Type and executable definition. "Lane" is still used in two senses ([Keystone § 14.6](../keystone-dispositions-2026-12/README.md#146-the-handovers-5-methodological-entanglement-and-adr-0092)) |
| D | Where does governance live? | Historical extraction seams against Charter's later conceptual model; historical terms not to be used as current Charter terms | [ADR-0007](../../adr/0007-core-executes-work-and-consumes-established-governance.md) (Core consumes established governance) |
| E | Deployment against architecture | Several proposed distributions; logical responsibility, source ownership, contract, packaged artefact and deployment to be kept apart | Open in part: [ADR-0011](../../adr/0011-product-composition-provisioning-and-the-core-4-0-0-boundary.md), on product composition, is a draft |

**Interpretations.**

- **[Interpretation]** Much of this has since been taken up on Wayfinder,
  independently: the competing authorities of
  [Event Horizon](../operation-event-horizon/README.md), assurance attached
  to guarantees ([assurance](../../architecture/assurance.md#guarantees-outlive-mechanisms)),
  and the reach finding of [Front Door](../operation-front-door-2026-12/README.md).
  That is consistent with the analysis; it is not corroboration of it: both
  come from one commissioner and one family of advisers (the analysis is
  [the Architect's delegate]'s, per its § 6).

**Counterexamples and limits.**

- The analysis's own limits: dated findings "are historic, not verified
  against current main"; a long proposed architecture was assessed only at a
  high level; a supplied external source was not fetched. The analysis calls
  itself "deliberately **non-authoritative**".
- The coordination figure comes from one project with one human; the
  analysis says it is "not a universal ban on lanes".
- A named contributor and the names of private projects and stores are left
  out ([sources](./sources.md#left-out-and-why)).

**Related, not synonyms.** Competing semantic authorities on
[mechanisms and models](./mechanisms-and-models.md);
[Operation Rosetta](../operation-rosetta/README.md) and the research programme's
[traceability](../../plans/research-programme.md#traceability), which cite
the historical evidence.

**Sources.** Transfer archive, `sources/pages/historical-evidence-correlation.md`
§ 1 Recurrent problems and design opportunities; § 2 Cross-source
disagreements to preserve; § 6 Evidence limits.

## Open questions

From the archive's index of research questions, restated as questions and
grouped by the entry they bear on. All are open. The index "confers no
authority to run an experiment".

**CG-EXP-001 and 002, First Light adoption.**

- Can a consumer bound its obligations while keeping knowledge accessible?
- Can it identify which revision governs ongoing work?

**CG-EXP-003, independent consumption.**

- Was this protocol run, and with what result? Do later First Light records
  hold related observations?

**CG-EXP-004, catfooding.**

- In the debriefs, what was the objective, what the proposed protocol, what
  the actual tool use, and what the later qualification evidence?

**CG-EXP-005, manual composition.**

- Can standalone Charter and coordination support meaningful non-software
  work while exposing failures at actual boundary crossings?
- Does CG-EXP-005 correspond to the
  [composition experiment](../../plans/composition-experiment.md)? (The
  research programme's own open question.)

**CG-EXP-006 and 007.**

- What outcomes, comparisons and scope must be specified before added value
  can be inferred?

**False Dawn and its counterexamples.**

- When do early guidance, situated challenge and usable reference material
  change behaviour?
- Which distinction best explains improvement: availability, commissioning,
  competence, environmental friction or corrective feedback?

**Front Door and Second Nature ([CG-EXP-010](#cg-exp-010-second-nature-fresh-dispatcher-qualification)).**

- Can a fresh dispatcher recover role, intent, governance, authority and
  relevant knowledge from minimal context and the receiving environment?
  "The package does not establish a completed qualification."

**Canary and guidance ablation ([CG-EXP-008](#cg-exp-008-guidance-ablation-and-mutation-of-agent-artefacts)).**

- What change in behaviour can be attributed to a particular artefact?
- Can survivor dispositions improve decision quality, or reveal unnecessary
  assurance, without driving another metric?

**Clockwork and Saving Grace WP07 ([CG-EXP-009](#cg-exp-009-unfamiliar-recipe-qualification)).**

- Can a semantically different valid definition drive progression and
  outcome without ID-specific accommodation or duplicate validation? To be
  repeated after the bounded Saving Grace work.

**Event Horizon and Keystone.**

- Where does authority for validity live?
- How are revision adoption and obligations preserved through composition,
  changes and exceptions?

**Clear Bearings.**

- Does clearer archival provenance prevent the future commissioning of
  superseded obligations?
- Which unresolved obligations should survive in another responsibility?

**Research validation.**

- What is client or Operator testimony, what repository inspection, what
  independently obtained finding and what repeatable observation? The claims
  this bears on are listed [below](#research-validation-needed).

**Source.** Transfer archive, `RESEARCH_QUESTIONS.md`; [research
programme](../../plans/research-programme.md#open-questions) for the
CG-EXP-005 question.

## Research validation needed

These claims appear in the archive or its summaries. Each was checked against
its source file on 21 December 2026. None should be cited publicly as fact
until confirmed first-hand as the last column says.

| Claim | Where it is made | What the source shows | Needed before factual citation |
|---|---|---|---|
| Core's tests "reportedly demanded byte-identical governance artefacts for software-development mission types" | Transfer archive, `sources/pages/common-ground.md` § 21 December — The Configurable Monolith; repeated in an editorial page as relayed | **[Observation]** Operator-reported. The register: "exact test path/revision not located in this audit"; "confirm it before public factual citation". No path, revision or excerpt exists anywhere in the archive. The register adds that byte equality "can be a meaningful fidelity check for a specific immutable release" | The test's path and revision, read first-hand. Until then: "the Operator reports" |
| Tracker figures described as "GitHub-verified" | Transfer archive, `sources/pages/actual-projects-engineering.md` § 20 December — Saving Grace and Clear Bearings: material retirement checkpoint | **[Observation]** One sentence calls the code-lane evidence "GitHub-verified" and runs on into the Clear Bearings figures (240 closures, 979 → 740 open issues and pull requests, 24 integrity defects kept). The Legacy record marks the tracker figures "Operator-relayed … not independently rechecked"; only the three commit statistics were read from GitHub, by the qualification function | "GitHub-verified" read as applying to the commit statistics only, and the tracker counts re-read from GitHub for a stated window |
| Doc Kitty backlog reconciliation: 19 closures | Transfer archive, `sources/pages/legacy-remediation.md` § 20 December — Doc Kitty reconciliation final return; `sources/pages/common-ground.md` § 20 December — False Dawn counterexample: judgement in Doc Kitty backlog reconciliation | **[Observation]** The report states 19; its categories list 20 distinct identifiers (1 superseded, 8 delivered, 6 duplicates, 2 done elsewhere, 2 not planned, 1 epic). The closure census also lists 20. Unresolved; the Op record is not pushed | The Op record, read first-hand. The register asks for clarification "without commissioning another audit" |
| First Light: 159 artefacts "placed … in force" (CG-PAT-009) | Transfer archive, `sources/pages/common-ground.md` § Candidate pattern register | **[Observation]** The historical reconnaissance observed it once: 12 directives with an unlimited cascade put 159 artefacts in force. The later delivery mapping confirmed it "with precision notes": the 159 include a locked profile; one of the 159 is not active (an inference); "All cascade numbers are rc3, not main"; the mapping did not re-run it. Not independently reproduced. A count of 159 prompt items in Bring Down the House is unrelated | A reproduction at a stated current revision, or citation as "one run on Charter rc.3, not reproduced" |
| Deletion counts compared or added | Several places; see the row's sources | **[Observation]** Three different populations. **Bring Down the House:** 94,208 lines is all file types under `src/`, 326 files; 17.9 per cent is 77,975 of 435,462 non-blank Python lines; the archive's summary table puts them in one row as if one measure. Wayfinder's page says "94,208 lines of `src/`", which is correct. **Saving Grace removal lane:** 91,004 + 176,989 + 7,723 = 275,716 gross deletions, 4,859 additions, 270,857 net, across three commits only, not landed, not qualified; commit statistics include configuration. **Clear Bearings:** 240 Core closures reported by the session; 245 Core closures by all actors in the census window from 18 December; open issues and pull requests 979 → 740, a net change of 239 that includes pull requests | Not additive or comparable: each figure needs its population and window. Deleted lines measure removal, not benefit, and issue closure is not a resolved defect |

**Sources for the last row.** [Operation Bring Down the
House](../operation-bring-down-the-house/README.md); transfer archive,
the Bring Down the House summary in the archive library (summary table and
definitions); `sources/pages/legacy-remediation.md` § 20 December — Saving
Grace and Clear Bearings: verified cut, executed tracker retirement;
`sources/library/issues-closed-per-repo-2026-12-20.md`; `sources/pages/common-ground.md`
§ 20 December — Clear Bearings and Saving Grace: removing liability-producing
machinery. The arithmetic was checked here; the counts were not re-read from
GitHub.
