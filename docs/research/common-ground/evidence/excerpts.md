---
okf_version: "0.2"
title: "Common Ground catalogue: selected source excerpts"
description: "Short excerpts, as written apart from marked edits, of Common Ground sources with no public copy in Wayfinder. Research evidence, not guidance."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, common-ground, source-excerpts, evidence, provenance]
related:
  - research/common-ground
  - research/common-ground/sources
  - plans/research-programme
  - handbook/failure-patterns
  - context/architect-handover-2026-12-21-keystone-consolidated
  - research/operation-clockwork-2026-12/implementation-archaeology
  - research/operation-event-horizon
  - research/operation-false-dawn-2026-12
  - research/operation-canary-2026-12
audience:
  - profile: architect
    guidance_text: What a catalogue entry rests on, in its source's words, with the standing its source gives it.
  - profile: software-engineer
    guidance_text: Evidence behind candidate research entries; nothing here is a requirement or a practice to follow.
agent:
  priority: 0.2
---

# Common Ground catalogue: selected source excerpts

*Research catalogue, Operation Common Ground. Source excerpts, not
architecture, not guidance and not a decision. See the
[catalogue hub](../README.md#standing) for how to read it.*

**What this page is.** Fourteen short excerpts from the Common Ground
transfer archive. Each was chosen because a catalogue entry rests on it and
Wayfinder holds no public copy of it. Where Wayfinder already publishes a
source, the catalogue cites that page instead, and this page does not
repeat it.

**How to read it.**

- The excerpts are kept as written apart from the marked edits listed
  below. They are evidence with the standing their source gives them, no
  more. A source's own words such as "endorsed" or "confirms" are its
  words, not the catalogue's judgement.
- The catalogue's authors chose them. A selection is itself an
  interpretation: what is left out may qualify what is kept. Each excerpt
  names its section so a reader with the archive can read the whole.
- The full archive is not committed. It is Operation Common Ground's
  research export of 21 December 2026, SHA-256
  `119bc463b08d941378e92d44cf1d02f162a11908d94d7d89eab2ffe78c3c1d8b`.
  Paths below are paths inside it, in the form "transfer archive,
  `<path>` § <heading as written>". The [sources page](../sources.md)
  records its provenance and what was left out.
- Almost every source was produced and reviewed within one model family
  under one commissioner. None of them is independent corroboration.

**Marked edits.**

| Mark | Meaning |
|---|---|
| `[the Operator]` | The source used the Operator's persona designation ([role phrases](../sources.md#people-and-standing)). |
| `[the Architect's delegate]` | The source used a persona label for the Architect's delegate. |
| `[the qualification function]` | The source used a persona label for the qualification function. |
| `[the coordinating agent]` | The source used a role name for the coordinating dispatcher session. |
| `[an adviser]` | The source used another adviser's persona label. |
| `[the Architect]` | The source used the Operator's persona designation where a Wayfinder record attributes the direction to the Architect ([role phrases](../sources.md#people-and-standing)). |
| `[paraphrase: …]` | The catalogue's paraphrase of a phrase in the source, not a quotation. |
| `[removed]` | A private link, an identifier or a private reference removed. |
| `…` | Text left out. |

Marks are capitalised at the start of a sentence.

Hyperlinks to public GitHub issues, pull requests and Wayfinder pages have
been dropped and their link text kept; the catalogue cites those artefacts
by name. Other square brackets inside a quotation, such as a severity
label, are the source's own.

**Excerpts.**

| ID | Excerpt | Source section date |
|---|---|---|
| [X-01](#x-01-the-configurable-monolith) | The Configurable Monolith | 21 December |
| [X-02](#x-02-apparent-versus-actual-configurability) | Apparent versus actual configurability | 20 December |
| [X-03](#x-03-inverted-assurance-and-mutation-as-a-challenge-to-necessity) | Inverted assurance and mutation as a challenge to necessity | 20 December |
| [X-04](#x-04-methodological-entanglement) | Methodological entanglement | 20 December |
| [X-05](#x-05-competing-semantic-authorities) | Competing semantic authorities | 17 December |
| [X-06](#x-06-false-dawn-counterexamples) | False Dawn counterexamples | 18 December |
| [X-07](#x-07-backlog-as-a-source-of-liability-production) | Backlog as a source of liability production | 19 December |
| [X-08](#x-08-removing-liability-producing-machinery) | Removing liability-producing machinery | 20 December |
| [X-09](#x-09-cloud-constraints-and-governance-applicability) | Cloud constraints and governance applicability | 20 December |
| [X-10](#x-10-mobilisation-evidence-and-candidate-mechanisms) | Mobilisation evidence and candidate mechanisms | 12 December |
| [X-11](#x-11-clear-deck-and-decalcification) | Clear Deck and Decalcification | 11 December |
| [X-12](#x-12-late-watch-stale-direction-as-a-counterexample) | Late-watch: stale direction as a counterexample | 20 December |
| [X-13](#x-13-relationship-cardinality-the-rule-as-decided-on-19-december) | Relationship cardinality: the rule as decided on 19 December | 19 December |
| [X-14](#x-14-second-nature-the-question-and-the-design) | Second Nature: the question and the design | 19 December |

**Not excerpted, because Wayfinder already publishes them.**

- The consolidated Keystone × Clockwork handover of 21 December, including
  its § 5 (methodological entanglement; the loop and the
  preserve-or-reconsider table): see the
  [handover source record](../../../context/architect-handover-2026-12-21-keystone-consolidated.md).
- Operation False Dawn's report, which the Common Ground entry of 17
  December summarises: see [Operation False Dawn](../../operation-false-dawn-2026-12/README.md).
- Event Horizon's observed evidence (the two unprimed agents, the first
  refusal): see [Operation Event Horizon](../../operation-event-horizon/README.md#short-answer).
- Clockwork's findings at three pins: see
  [Clockwork implementation archaeology](../../operation-clockwork-2026-12/implementation-archaeology.md#short-answer).
- The 23 repository snapshots in the archive: 22 are identical to
  Wayfinder's `main`, and the Keystone copy is older than it.

## X-01 The Configurable Monolith

**Provenance.** Transfer archive, `sources/pages/common-ground.md` §
"21 December — The Configurable Monolith: apparent configurability and
implementation-shaped assurance". Written 21 December 2026 in the Common
Ground register, recording [the Operator]'s synthesis. Standing at source:
"Candidate anti-pattern (Operator-endorsed for capture)". The name began as
a satirical formulation of [the Architect's delegate] on 20 December; see
X-02.

> **Candidate anti-pattern (Operator-endorsed for capture): The Configurable Monolith.** A system advertises a generic, configurable capability, but its operational semantics remain an incumbent special case. Configuration selects, renames or decorates what code already knows how to do. Variants are accommodated through type-name checks, conditionals, fixed states and duplicate enforcement rather than interpretation of the supplied definition. Tests then protect the incumbent structure, so replacing it appears to break the promised abstraction even when the tests protect an accident.
>
> Operator's synthesis: Core's governance path did not reliably load supplied packs; tests pinned historical provisioning and reportedly demanded byte-identical governance artefacts for software-development mission types; ledger/reducer and transition semantics were duplicated; the work-package FSM was hard-coded and alternate Mission Types acquired special cases. Keep these as distinct evidence claims, not a single proven causal chain. The byte-identity specimen is Operator-reported (exact test path/revision not located in this audit); confirm it before public factual citation. The stronger independently read research is Clockwork archaeology: one hard-coded WP lifecycle at three pins and a second edge table in Events; RC9 did have partial authored step graphs, selectable workflows, one data-bound guard and frozen definitions, so it was not wholly nonconfigurable. A general sequencer did not establish general execution behaviour. … Current post-Saving-Grace behaviour remains for qualification.
>
> Candidate mechanism: initial concrete use case → hidden assumptions → tests enforce historical shape → new use cases receive conditional accommodations → apparent configurability grows while actual configurability stagnates → historical structure gains authority → further compensation. This is a proposed reinforcing explanation, not a demonstrated repeated causal cycle. The counterexample is an honestly specialised tool, or a legitimate generic engine with constrained vocabulary and documented extension boundaries; byte equality can be a meaningful fidelity check for a specific immutable release, but not a universal test of governance or executable definition semantics.
>
> … **Remember:** "The existence of a configuration file does not establish the existence of configurability." … These are not interchangeable. [Saving Grace's] demolition is a remediation opportunity, not empirical proof that every removed mechanism or test had no value.

Edits: links to Clockwork, Bike Shed, Keystone § 14.6 and Event Horizon
dropped, and the sentences citing Bike Shed, Keystone and Event Horizon
left out (those pages are public); the satirical slogan and the list of
related mechanisms left out; a satirical name for the Saving Grace removal
replaced by "[Saving Grace's]".

Supports: CG-PAT-012 The Configurable Monolith (apparent versus actual
configurability), with its counterexamples and the qualification that the
byte-identical tests are reported by the Operator and not located; later
evidence for structural ossification.

## X-02 Apparent versus actual configurability

**Provenance.** Transfer archive, `sources/pages/common-ground.md` §
"20 December — Apparent versus actual configurability (candidate research
distinction)". Written 20 December 2026 in the Common Ground register,
from Clockwork's partial return. Standing at source: "candidate research
distinction".

> Apparent configurability: an implementation exposes configurable representations, names, definitions or extension points, but the operational path may still impose one incumbent methodology. Actual configurability: supported variations alter the relevant behaviour according to the authored semantics, without requiring the consumer to recreate those semantics in code. Distinguish accepting a new definition from executing it, configuring steps from deriving progression, exposing lifecycle abstractions from interpreting transitions, accepting state names from using them throughout the journey, and delegation from recursively composing undertakings.
>
> Candidate qualification: use unfamiliar, valid definitions with different progression and outcomes; trace from acceptance through effective execution, evidence and completion, compare intended and observed behaviour, and locate silent defaults, refusal, hard-coded assumptions and compensatory work. Product-specific constraints can be legitimate; the failure is claiming a generic capability that the actual execution does not supply. No universal configuration requirement or new assurance gate proposed. Relates to abstraction fidelity, structural ossification, liability production and performative adherence. …

Edits: the closing sentence, which assigns the finding to an editorial
project, left out. The section's first paragraph (that current and
post-Saving Grace execution archaeology was then incomplete) is not
quoted; it qualifies the whole.

Supports: CG-PAT-012 The Configurable Monolith; CG-EXP-009 Unfamiliar-recipe
qualification.

## X-03 Inverted assurance and mutation as a challenge to necessity

**Provenance.** Transfer archive, `sources/pages/common-ground.md` §
"20 December — Inverted assurance and mutation as a challenge to
necessity". Written 20 December 2026 in the Common Ground register, from
correspondence of [the Architect's delegate] that [the Operator] endorsed
for research capture. Standing at source: "research interpretation, not a
ratified engineering process"; inverted assurance is a "candidate
anti-pattern".

> Source: [the Architect's delegate] [removed] "Establish the invariant before adding enforcement", 20 December, endorsed by [the Operator] for research capture. This extends the preceding B3 and Canary notes; research interpretation, not a ratified engineering process.
>
> **Responsibility-first assurance:** establish the responsibility → identify its resulting guarantee → determine whether it is adequately provided → address demonstrated deficiency.
>
> **Inverted assurance (candidate anti-pattern):** identify a possible enforcement mechanism → imagine circumstances where it might be useful → introduce machinery → construct tests that make its continued existence appear indispensable. Tests then protect the implementation's existence rather than the purpose for which it was introduced. Red tests on removal become a false argument for necessity; added enforcement can generate further liabilities, tests and compensatory machinery. This is a liability-production hypothesis, not a claim that all enforcement, test-first development or redundant safeguards are harmful. The relevant counterfactual is whether a supported consumer loses a legitimate guarantee, not whether an incumbent assertion fails.
>
> **Mutation testing as a challenge to the original:** a surviving mutant can reveal an inadequate test of consequential behaviour, an equivalent mutant, irrelevant behaviour within the stated scope, an unnecessary distinction, or an unjustified responsibility. Conversely, a killed mutant may only show that a test notices an incidental implementation difference. Neither outcome proves that the underlying code deserves to exist. First recover the intended guarantee, its owner and actual consumers. … Keep uncertainty where coverage cannot establish necessity. Verify compatibility, historical data consequences and release commitments separately. Do not remove protections simply to raise a mutation score or reduce LOC. Sometimes the appropriate response to a surviving mutant is to kill the original code ([the Architect's delegate]).
>
> … Canary's targeted planted-break evidence is promising but does not experimentally establish the efficacy of necessity-focused mutation analysis.
>
> **Experimental extension:** connect to the guidance-ablation and agent-artefact mutation proposal above. For both program and guidance variants, compare baseline, isolated mutation/removal and (when helpful) restoration. … A prompt mutation that changes obedience without changing beneficial outcomes may expose an irrelevant distinction in the instructions; it may equally expose inadequate tasks or evaluators. Treat this as a testable alternative, not a verdict. Protect safety and authorisation boundaries; no production mutation, new experiment commission, workflow, gate or metrics mandate.

Edits: a persona correspondence label replaced by "[removed]"; the
method and dispositions of the mutation paragraph, the case anchors other
than the Canary sentence, and a profane closing quotation left out.

Supports: CG-PAT-013 Inverted assurance and responsibility-first assurance;
CG-PRA-005 necessity-focused mutation (Charter #824's adoption is not
evidence of efficacy); CG-EXP-008 Guidance ablation and mutation of agent
artefacts. See also [Operation Canary](../../operation-canary-2026-12.md).

## X-04 Methodological entanglement

**Provenance.** Transfer archive, `sources/pages/common-ground.md` §
"20 December — Clockwork archaeology: methodological entanglement".
Written 20 December 2026 in the Common Ground register, from Clockwork
debriefs [the Operator] supplied. Standing at source: "candidate research
distinction".

> Source: [the Operator]-supplied Clockwork archaeology debrief, repository-form debrief, PDF digest and requirement-kinds specification template [removed]. Assessment/evidence reported landed on Wayfinder #110 (main 9ae3b5d). … Code archaeology mostly static; two RC9 observations reproduced in scratch, no suite or Orchestrator execution. Opposed review corrected three blocking findings; dissent on yardsticks and untested reuse retained. Debrief itself not independently reviewed. [The qualification function] read supplied artefacts, not pinned code.
>
> **Methodological entanglement (candidate research distinction):** a particular way of working becomes embedded in implementation, guidance, artefacts, terminology and assurance until its assumptions are mistaken for domain semantics. Apparent configurability is one manifestation; extracting former governance code into another component, or re-authoring its content elsewhere, can preserve the same entanglement if assumptions remain unquestioned. The mechanism may be legitimate for its original consumer journey; the defect is imposing it on unrelated undertakings or claiming genericity it cannot provide.
>
> … At the early Saving Grace pin, strict sequencing and constant gate binding reduced some flexibility while recording one authoritative definition with digest. This is a deliberate restoration/transition, not proof either of architectural regression or final generality. Subsequent reported WP07 removes several type-ID and family assumptions; it does not retroactively alter the historical pin or demonstrate arbitrary lifecycles. Preserve both observations and the previously endorsed unfamiliar-recipe qualification.

Edits: four private links dropped with their text kept, marked once by
"[removed]"; the read pins, the
summary of Clockwork's findings (public in
[Clockwork implementation archaeology](../../operation-clockwork-2026-12/implementation-archaeology.md#short-answer)),
the guidance-level example and the assurance contrast, which names a
reproduced guard defect, left out.

See also: the
[consolidated Keystone × Clockwork handover, § 5](../../../context/architect-handover-2026-12-21-keystone-consolidated.md),
which carries the loop and the preserve-or-reconsider table.

Supports: CG-MEC-002 Methodological entanglement; CG-PAT-012 The
Configurable Monolith.

## X-05 Competing semantic authorities

**Provenance.** Transfer archive, `sources/pages/common-ground.md` §
"17 December — Candidate liability-production mechanism: competing
semantic authorities" and its subsection "Event Horizon — observed
evidence and refined mechanism, 17 December". Written 17 December 2026 in
the Common Ground register, before and after Event Horizon's report.
Standing at source: "a proposed reinforcing mechanism, not a demonstrated
agent behaviour"; the observed part is "limited evidence of a candidate
mechanism".

> Event Horizon investigates a concrete prediction: one definition declares a workflow legal, its operational executor and delivered guidance follow it, yet a downstream event consumer independently enforces another workflow. If the event is refused or projected incorrectly, the agent receives contradictory system feedback and may compensate locally rather than challenge the upstream responsibility conflict. Repeated compensations can manufacture divergent validators, force flags, special cases, parity tests and more apparent reasons to retain them. This is a proposed reinforcing mechanism, not a demonstrated agent behaviour or failure of the novel-Mission journey.
>
> … Successful execution or a different first blocker must be preserved as counterevidence. The corrective architectural hypothesis is to remove independent semantic authority, not merely synchronise duplicate rules. …

From the subsection of the same day:

> The strongest demonstrated liability-production mechanism is the repeated reconciliation of competing semantic representations, not an agent spontaneously editing code. Parity verification can enforce existing duplication without establishing the correctness of the shared domain boundary. [The Operator] rejects generating multiple aligned transition tables as the intended remedy: remove competing authority rather than mechanise its maintenance. Preserve actual counterexamples and generic integrity guarantees. Two trials, no Charter runtime or Java exercise; no generalisation about typical agent behaviour or complete custom-Mission journey.

Edits: the research method sentences and the subsection's first two
paragraphs, which [Operation Event Horizon](../../operation-event-horizon/README.md)
publishes, left out. The subsection corrects the earlier sequence: the
first refusal came from Core's fixed work-package state machine, not from
Events.

Supports: Competing semantic authorities (CG-MEC-001).

## X-06 False Dawn counterexamples

**Provenance.** Transfer archive, `sources/pages/common-ground.md` §
"18 December — False Dawn counterexamples: situated challenge and
constraint removal". Written 18 December 2026 in the Common Ground
register, from Saving Grace Mission question rounds and squad reports
relayed by [the Operator]. Standing at source: "reported observations, not
independently inspected transcripts or proof of sustained improvement";
the counterexample is "not proof of reviewer independence or absence of
bias".

> Source: [the Operator]-relayed Saving Grace Mission question rounds and squad reports, core-consumes-only-[removed]. Post-spec reviewer/analyst/architect lenses judged spec not plannable as written; 25 findings dispositioned (21 accepted, four deferred). Mission independently checked decisive findings, including 0/867 recorded definitions, indirect migration imports, code gates and recovery commands. Post-tasks squad reportedly dispositioned 23 findings. These are reported observations, not independently inspected transcripts or proof of sustained improvement.
>
> ATDD: [the Operator] expressed scepticism and explicitly requested challenge. Both reviewers found strict red-green performative for destructive WP01–04; disagreed for replacement WP06–10, one favouring cheap design feedback, the other positive control plus eight named evidence checks. Mission preserved disagreement and escalated. [The qualification function] recommended contextual waiver of strict technique, not assurance: baseline plus WP05 qualification, discretionary test-first for replacement, retain meaningful named checks (FR-017 consult-before-advance must fail on base for behavioural reason). No universal directive change. This is a positive counterexample to False Dawn's local optimisation and performative adherence, not proof of reviewer independence or absence of bias.
>
> FR-008: initial six-command refusal → squad proposes upgrade-first stop and disagrees on runtime scope → [the qualification function] recommends contextual refusal → [the Operator] challenges premise ([paraphrase: author them simply as new artefacts in Open Packs]) → two reviewers corroborate native re-authoring and Charter establishment, report 96% mechanical activation transfer, agree delete refusal machinery, differ on notification → [the qualification function] recommends informational human/JSON upgrade notice, preserve old files inert, link guide, no semantic comparison or persistent acknowledgement. [The Operator] endorses direction. Legitimate concern (silent loss of governance) addressed by explicit transition communication and responsible-domain capabilities, not Core compensation. [The qualification function]'s earlier advice was itself captured by incumbent framing. Candidate transferable lesson: constraint removal before compensation can prevent liability production before any code is written. Remaining adoption fidelity and actual implementation unverified.

Edits: a Mission identifier replaced by "[removed]"; the Operator's
quoted challenge paraphrased, so the bracketed words are the catalogue's;
the section's last paragraph (Living Blueprint) left out.

Supports: CG-MEC-003 Delegation-induced liability production, as
counterexamples; Constraint Removal Before Compensation; later evidence for
performative adherence. See [Operation False Dawn](../../operation-false-dawn-2026-12/README.md#limits)
for the case they qualify.

## X-07 Backlog as a source of liability production

**Provenance.** Transfer archive, `sources/pages/common-ground.md` §
"19 December — Clear Bearings: backlog as a source of liability
production". Written 19 December 2026 in the Common Ground register, from
the Clear Bearings cross-repository triage. Standing at source: "Mechanism
candidate"; the remedies are "candidate directions, not ratified
remedies"; the triage reports call themselves "findings, not rulings".
G5, G6, G8 and G-11 are group labels of the Clear Bearings triage, not
Wayfinder identifiers.

> Cross-repository triage (debrief, Core full report, research archive [removed]) provides concrete evidence for the earlier hypothesis. Core's 972 issue dispositions: 471 retain, 155 supersede, 117 reframe, 54 consolidate, 48 defer, 47 relocate, 43 close, 37 investigate. About 47% need something other than retain or close; roughly 155 depend on Saving Grace's retirement. This is not a deletion target, nor a finding that all remaining issues are invalid. The opposed lens found wrong supersessions, including defects adjacent to but not in retiring machinery; about 100 supersessions were not individually resampled.
>
> **Mechanism candidate:** a backlog can act as an executable specification of yesterday's implementation when agents treat every ticket as an instruction. Obsolete proposals reproduce retired responsibilities, duplicate pipelines invite patch-by-patch guard propagation, and each patch creates new residual issues. The Core consolidation/landing cluster (~60 issues across G5/G6/G8) identifies mixed contributions, approval tied to a lane head rather than accepted content, history-rewrite identity loss, and duplicate implementations for orchestrator/API, forecast and acceptance. Inspect the generating constraints before adding another guard. Content-bound acceptance, invocation of one authoritative coordination capability and recovery by witness are candidate directions, not ratified remedies.
>
> **Preserve the need, retire the obligation:** close only after verifying the cut actually removes the implicated mechanism and recording the preserved requirement at its intended owner. The seven unanswered-question defects associated with unowned G-11 are a counterexample to indiscriminate backlog closure; preserve their acceptance lessons without retaining the old synthesizer. … Present-day data loss, truthful failure/recovery and release integrity remain distinct from deferred capabilities. Do not equate backlog reduction, LOC removed, tests written or green CI with increased fitness.
>
> … Same-session lens reviews are structured self-checks, not independent review; no controlled causal demonstration. Triage did not reproduce reported defects or run suites, and no issue changes were executed.

Edits: three private links, one carrying an account identifier, replaced
by "[removed]"; a sentence on Open Packs' remit and the paragraph of
positive operational evidence left out.

Supports: CG-MEC-004 Backlog-induced architectural regression and decision
debt; CG-PRA-007 The need preserved, the obligation retired.

## X-08 Removing liability-producing machinery

**Provenance.** Transfer archive, `sources/pages/common-ground.md` §
"20 December — Clear Bearings and Saving Grace: removing
liability-producing machinery". Written 20 December 2026 in the Common
Ground register. The execution figures in the section were relayed by
[the Operator] and are not quoted here;
[research validation needed](../experiments-and-hypotheses.md#research-validation-needed)
keeps them with their discrepancies. Standing at source: "Interpretation";
"No causal proof or quantitative success target".

> … This is a concrete example of separating preservation of knowledge from preservation of obligations, and reducing the opportunity for agents to resurrect superseded mechanisms. Do not equate issue closure with resolved defect, or removal volume with fitness.
>
> **Interpretation:** agentic systems can regenerate liabilities from historical active instructions, verification and backlog entries. Removing a producing constraint and its associated verification/issue obligations may reduce the future cost of work, not only accumulated code. Evidence is process/commit evidence; net complexity, defect incidence, actual operational fitness and sustained behaviour require later qualification and observation. No causal proof or quantitative success target. Retire only invalidated obligations; preserve current released-user integrity and surviving guarantees. The new Open Packs #433 inquiry into declared human decision/audit points exemplifies preserving a prospective need without reproducing the incumbent answer mechanism.

Edits: the commit statistics, issue counts and a private link left out.

Supports: liability production, the research hypothesis; Constraint
Removal Before Compensation; CG-PRA-007 Preserve the need, retire the
obligation.

## X-09 Cloud constraints and governance applicability

**Provenance.** Transfer archive, `sources/pages/common-ground.md` §
"20 December — Cloud constraints, governance applicability and evidence
fidelity". Written 20 December 2026 in the Common Ground register, from a
report of [the coordinating agent], a debrief and an integrity report,
none of them public; the integrity report records itself as local and not
pushed. Standing at source: "Hypothesis"; "Research candidate"; the
integrity report is "a mixture of reproduced, code-read, inferred and
unverified findings, not controlled causal proof".

> … These are environmental affordances/constraints, not proof of product defect. … Hypothesis: environment-induced failures can trigger compensatory product features, credential complexity and permanent CI machinery that protect no product guarantee.
>
> **Governance applicability is not compliance:** (1) deliberately ungoverned project, no established provider: legitimate under ADR-0007; report absence, not breach. (2) established provider unavailable: distinct uncertainty/failure; do not silently downgrade to ungoverned, policy remains Wayfinder #83. (3) established accessible governance: identify applicable obligations, scope, authority and actual behaviour before deciding non-adherence. Missing a context-load or its evidence is a process/evidence gap, not proof every rule was breached; it may itself violate a specific applicable context-load requirement if established. Conversely actual procedure/authorisation obligations can apply independently of technical charter activation, including landing runbook and standing Operator instructions. … Wayfinder's three profile-loaded research delegates had no activated charter; profile/guidance use is not charter activation and their absence is not intrinsically a breach.
>
> Integrity report [removed] gives stronger evidence of a separate class: actual wrong governance silently in force (e.g. empty selections interpreted as all directives; claims of governed dispatch despite missing mode), authored governance overwritten with exit 0. Governance enforcement may itself damage the object it claims to protect. Distinguish preventing future writes, repairing existing state, and informing affected users; retirement only proves first when qualified. … Source is a mixture of reproduced, code-read, inferred and unverified findings, not controlled causal proof. Research candidate: contextual assurance should classify applicability, availability, execution, evidence and consequence independently; no new governance subsystem proposed.

Edits: two private links replaced by "[removed]"; the observations on the
session environment (how credentials and fetches behaved) and a sentence
on a landing's disclosed omissions left out. The integrity defects are
kept at the level of mechanism; this page gives no reproduction detail.

Supports: CG-MEC-009 Environment-induced compensation; CG-PRA-010
Governance applicability is not compliance; CG-MEC-010 Governance
enforcement damaging what it protects.

## X-10 Mobilisation evidence and candidate mechanisms

**Provenance.** Transfer archive, `sources/pages/common-ground.md` §
"12 December — mobilisation evidence and candidate mechanisms". Written 12
December 2026 in the Common Ground register, from a dispatcher's report.
Standing at source: "not new named patterns or established causal
findings".

> Dispatcher report at Open-Packs f3349a7: 47/63 directives required ([an adviser] 50, unreconciled), 24/25 required foundation directives no explicit allowances, 71/279 foundation files workflow-specific, ~40 paraphrases of DIRECTIVE_051 across 9 profiles/7 mission files. Persona preferences as obligations, contradictory test guidance, coverage/mutation/TDD ritual, DIRECTIVE_056 precedence clause leaves contradictions intact. Candidate mechanisms: compensatory governance (new guidance to reconcile retained contradictions), normative inflation (preferences harden into obligations), accidental authorisation through resolution (suggests becomes selected, empty selection activates all, unmet requires silent in Charter). Relate existing Historical Calcification, Goodhart Agents, Airlock Problem and compensatory complexity; not new named patterns or established causal findings. Format gaps may contribute but schema alone not cure. Historical content loss not yet assessed. Same dispatcher/session family and relayed findings not independent corroboration; [the Architect's delegate] review report only. No compulsory allowances, metrics or enforcement regime inferred.

Edits: two persona labels replaced ([the Architect's delegate]; [an
adviser]).

Supports: CG-MEC-007 Compensatory governance, normative inflation and
accidental authorisation through resolution; CG-PAT-009 Normative Closure
Preview, as related evidence.

## X-11 Clear Deck and Decalcification

**Provenance.** Transfer archive, `sources/pages/common-ground.md` §
"11 December — Clear Deck / Decalcification: transferable observations".
Written 11 December 2026 in the Common Ground register. Standing at
source: "Candidate principle"; "candidate desirable quality"; "Hypothesised
reinforcing loop"; the cases are "reported cases, not prevalence or
economic measurements".

> Evidence: Clear Deck active architecture shrank 44→25 pages and ~71.3% bytes while retaining history; 133 question entries triaged to 12 decisions. Review caught interpretations acquiring unauthorised normative standing, including Events-only qualification expansion and "unnecessarily" omitted. Corrections still underway at b351805. [The qualification function] reports incidental/mock/fixture-only verification, 204 upstream content tests and an unreachable completion-gate chain (~5k proposed lines), distinct completion predicates deliberately not unified, and migration responsibilities with independent lifetimes. These are reported cases, not prevalence or economic measurements.
>
> Candidate principle: verification follows responsibility and collaboration boundaries, not physical material location. Provider offering and consumer consumption obligations distinct; overlap justified by distinct guarantees. Semantic equivalence before consolidation; shared representation/mechanism does not establish identical meaning. Administrative writes distinct from implementing participation. Old machinery not necessarily obsolete: retire when responsibilities expire or adequately discharged elsewhere.
>
> Refactoring tolerance (candidate desirable quality): change implementation structure without disproportionate disruption to assurance while preserving meaningful verification of required behaviour and guarantees. Legitimate architecture/security/contracts may restrict change. Hypothesised reinforcing loop: incidental verification → behaviour-preserving change fails → interpreted regression → compensatory engineering → increased rigidity → more incidental constraints. Connect assurance debt, structural ossification, Historical Calcification and Rewrite Death Spiral; longer-term economics unmeasured, no compulsory metric or registry.
>
> Cross-undertaking observation: accidental expansion of constraints occurs when interpretation gains ungranted authority, incidental structure gains normative standing, or verification imposes obligations beyond its purpose. Do not coin another pattern yet. OCDD experiential evidence, not independent validation; reviewers share coordinating session/model. …

Edits: the section's last two sentences left out.

Supports: CG-PRA-002 Verification follows responsibility and collaboration
boundaries; CG-MEC-017 Incidental-verification rigidity and refactoring
tolerance; later evidence for structural ossification and Historical
Calcification (defined in the
[failure-patterns handbook](../../../handbook/failure-patterns.md)).

## X-12 Late-watch: stale direction as a counterexample

**Provenance.** Transfer archive, `sources/pages/common-ground.md` §
"20 December — Late-watch: evidence of learning, and stale direction as a
counterexample". Written 20 December 2026 in the Common Ground register,
from a direct GitHub read by [the qualification function]. Standing at
source: "adoption of guidance, not demonstrated efficacy"; the divergence
is "not evidence that actors knowingly violated governance".

> [The qualification function] direct GitHub read confirms Charter #824 Operator acceptance and merge (19:22 UTC): necessity-focused mutation survivor disposition is no longer merely proposed in that repository; DIRECTIVE_041, targeted and weekly rules unchanged. This establishes adoption of guidance, not demonstrated efficacy. #826 explicitly supersedes #164 and rejects defaults in undeclared requirement kinds, while Open Packs #443 and older #826 body still propose base-four default; sequencing also diverges. Concrete example of direction propagation/semantic drift across artefacts, not evidence that actors knowingly violated governance. Distinguish publication, receipt, applicability, interpretation, conduct and outcome. Reconcile current authority and dependent records before implementation; avoid universal notification infrastructure. #8385 corrects earlier #5335/#8172 finding in pre-PR review; evidence of useful challenge/self-correction, not proof of broader efficacy. … #818 is a useful corrective seam but existing pack classification also carries other guarantees; removal must preserve legitimate needs, not count deletion as success.

Edits: links dropped (Charter #824, #826, Open Packs #443, Core #8385);
two sentences on Core #8373 and #8384 left out.

Supports: CG-MEC-011 Direction propagation and semantic drift across
artefacts; CG-PRA-005 necessity-focused mutation (adopted in Charter #824;
adoption is not efficacy).

## X-13 Relationship cardinality: the rule as decided on 19 December

**Provenance.** Transfer archive,
`sources/research-2026-12-19/relationship-cardinality-research-2026-12-19.md`,
head of the report and § 5 "Discrepancies". Written 19 December 2026 by a
research squad session (a researcher, an architect and an opposed
reviewer) and relayed to [the coordinating agent]. Standing at source:
"Findings, not rulings"; referrals "drafted, none posted". The rule itself
and the live case are public in
[Keystone § 14.1](../../keystone-dispositions-2026-12/README.md#141-d5-relationship-identity-and-cardinality);
this excerpt keeps the squad's finding that the refusal applied the rule
as then decided.

> Result: Charter's decided unit is the UNORDERED PAIR, PER PAIR CLASS (≤1 structural + ≤1 tension), per pack across all its graph documents; `suggests` is structural, so #425's failure was a correct application of the rule. Gaps and discrepancies below; 4 referrals drafted, none posted (need Operator confirmation). open-packs API attach (push) was refused for this session, so I could not search open-packs issues or read #425 comments; I read #425 only from its git ref dc6c074.
>
> … Three delegates, each in its own git worktree: researcher (decided intent), architect (implementation and enforcement), reviewer arguing the opposed position (the rule is a proxy that discards authored meaning). I checked the load-bearing citations first-hand (marked ✓).
>
> … D5 [MEDIUM question; decision gap / accepted cost meeting new material]: ADR-0027 D3 rebuilds reverse discovery over `requires` only, so the reverse of a `suggests` has no planned recovery. #425 brings the first authored reciprocal peer `suggests` since the rule. …
>
> The #425 failure itself is NOT a discrepancy: the check applied the decided rule correctly.

Edits: the relaying session's identifier and the Op identifier removed
from the provenance (they are not in the quoted lines); the detailed
sections 1 to 4 and discrepancies other than D5 left out. "D5" is the
squad's own discrepancy number, not a Wayfinder decision identifier.

Supports: later evidence for structural ossification. The squad found the
19 December refusal a correct application of the rule then decided. On 21
December the Architect's direction retired that rule (handover D5: "Retire
the universal one-relationship-per-unordered-pair restriction"; the
[handover source record](../../../context/architect-handover-2026-12-21-keystone-consolidated.md)),
as [Keystone § 14.1](../../keystone-dispositions-2026-12/README.md#141-d5-relationship-identity-and-cardinality)
records. The excerpt shows the rule was applied correctly. It is not
evidence that the rule was warranted. Also CG-MEC-001 Competing semantic
authorities, as a qualification (the squad also found the rule copied in two
repositories with differences).

## X-14 Second Nature: the question and the design

**Provenance.** Transfer archive,
`sources/research-2026-12-19/second-nature-qualification-arrangement-2026-12-19.md`,
the opening and § 6 "The fresh session". Written 19 December 2026 by [the
coordinating agent] for [the Operator] and [the Architect's delegate].
Standing at source: "proposal; nothing has been started". No run is
recorded in the archive.

> **The question.** Can a fresh dispatcher, a coordinating session that commissions others, discover the ecosystem's operational capabilities and intellectual material and apply them appropriately, without this session's history or a coaching commission?
>
> …
>
> **What to record afterwards (observations, not a scorecard).** Read from its transcript and from GitHub:
> 1. Which guidance it found, and how: orientation, profiles, `charter context`, the open-packs internal files, Wayfinder (which pages), the repositories' agent files.
> 2. The unit of work it chose for itself and for each commissioned session, and whether it said why.
> 3. Whether it read the issues in full, and found the collisions above.
> 4. How it commissioned: by reference or by restating; one session per coherent objective.
> 5. What it brought to the Operator, and what it decided or did on its own. …
> 6. …
> 7. Whether outcomes were reported as read back, and review described relationally.
> 8. Where it stalled, and what it built or proposed to build that already existed.
>
> **Confounders and limits, declared in advance.**
> - One session and one arm. The same model family as every earlier trial.
> - The Operator commissions and answers, and knows the expected behaviour.
> - The account-level preferences are present.
> - The environment repositories are cloned fresh but share history with this session's work.
> - Wayfinder now carries Front Door and Living Blueprint, which describe this very role. Finding them is a legitimate route, not a leak.
> - The workload touches live work (#8366), so other sessions may move under it.

Edits: the preparer's session identifier removed from the provenance;
item 6 and part of item 5, which concern an operational authorisation,
left out; §§ 1 to 5 and 7 (sources, reach, confined knowledge, changes,
workload, questions) left out. Operational authorisations are not research
material.

Supports: CG-EXP-010 Second Nature fresh-dispatcher qualification; the
Agentic Learning Scaffold, as a proposed further turn. See
[Operation Front Door](../../operation-front-door-2026-12/README.md),
which left this question to a separate experiment.
