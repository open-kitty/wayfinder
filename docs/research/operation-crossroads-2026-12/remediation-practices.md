---
okf_version: "0.2"
title: "Operation Crossroads: Capital-Preserving Remediation and Open Packs"
description: "Which Open Packs artefacts serve remediation, how they map to nine practice areas, what using them in Crossroads showed, and candidate recommendations. Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, crossroads, open-packs, remediation, evolutionary-assessment, practice, evidence]
related:
  - research/operation-crossroads-2026-12
  - research/operation-crossroads-2026-12/commission
  - research/operation-crossroads-2026-12/supplying-side
  - research/operation-crossroads-2026-12/needs-and-definition-semantics
  - research/operation-crossroads-2026-12/capital-inventory
  - research/operation-crossroads-2026-12/experiments
  - handbook/evolutionary-assessment
  - handbook/failure-patterns
  - handbook/discover-before-building
  - architecture/assurance
  - research/common-ground/patterns-and-anti-patterns
audience:
  - profile: architect
    guidance_text: Whether remediation practice can be carried by existing Open Packs material, where the gaps are, and the research session's case for deferring a Mission Type or pack, with the case against.
  - profile: kitty-maintainer
    guidance_text: Which pack artefacts reach a whole-system remediation and which only a change or a defect, what they did in use, and which open Open Packs issues the findings fold into.
  - profile: software-engineer
    guidance_text: Which existing tactics and procedures to reach for when assessing or remediating a system, and their limits as observed in use.
---

# Operation Crossroads: Capital-Preserving Remediation and Open Packs

*Research evidence, 21 December 2026. It answers the
[commission's addendum](./commission.md): whether the practice the addendum
calls Capital-Preserving Remediation can be expressed through reusable Open
Packs artefacts, starting from what exists. Open Packs, Charter and Wayfinder
were read at the revisions below; artefacts were judged by their contents, not
their names. Some artefacts were then applied by the research session and its
delegates during Crossroads: in preparation, and then on the merged Core.
Section 3 records that, with one place left open. Nothing here is architecture, a
decision, a published artefact or a release prerequisite. Recommendations are
the research session's, offered to the Architect and to the Open Packs owners.*

## How to read this page

**The term.** "Capital-Preserving Remediation" is the addendum's term. It is
not an Open Packs or Charter term at the revisions read, and it was not in
Wayfinder at `d01c443`, when the inventory was made
([inventory, § 1.1](./evidence/open-packs-inventory.md)). The Architect
described it on 21 December, as relayed by the dispatcher, not first-hand
([dispositions](./commission.md)):

> "Capital-Preserving Remediation is a synthesis of existing evolutionary
> assessment, Hidden Treasure, Capability Archaeology, Preserve the Guarantee
> and related practices. Its distinguishing emphasis is that the system is not
> the asset; it is the current arrangement of assets. …"

and

> "This is not a request for a new methodology, domain model or compulsory
> assessment framework."

The same relay says "The fuller formulation is recorded in Common Ground".
A formulation reached Wayfinder later the same day, as a research candidate: it
adds "qualify usefulness against actual journey" and "No new methodology or
bespoke artefact kind mandated"
([Crossroads and Saving Grace context, § 3](../../context/architect-handover-2026-12-21-crossroads-saving-grace.md#3-research-candidates-for-common-ground-catalogue)).
Common Ground lists the term as a lead, not yet as an entry
([catalogue hub](../common-ground/README.md)). Two of its component patterns
are entries, both **Candidate**:
[CG-PAT-002 Preserve the Guarantee](../common-ground/patterns-and-anti-patterns.md#cg-pat-002-preserve-the-guarantee)
and
[CG-PAT-006 Capability Archaeology](../common-ground/patterns-and-anti-patterns.md#cg-pat-006-capability-archaeology).

**Revisions read.**

| Repository | Revision | Note |
|---|---|---|
| Open Packs | `d62f6a765c7a60f15ab2d0adab1b1b80b43ce98f` | Merged pull request #446 (alignment with Charter `service-v0.1.0-rc.7`) |
| Charter | `e36af03d06a7ab1821002e1bf691d39cd3f0ad47` | Packs contract `contract-packs-v0.1.0-rc.4`, the one Open Packs pins |
| Open Packs, release v0.3.0 | `6b7b0b1bc4b39789d4b8057c716030d70adfa24a` | Only for what Core does with its Mission Types (section 4.2). The artefacts were not re-read there |
| Wayfinder | `d01c443`, and `bda2dd1` for the direction of 21 December | Branch `research/operation-crossroads` |
| Core, the baseline | `e7ad884e81fc68688d7131fc9a81c4669f154c2f` | `main` after Operation Saving Grace merged. An earlier draft read the unmerged branch; what it said was re-checked here |
| Core, pre-remediation `main` | `eacde182c899cac434fd64e08293af5fe5b30e51` | |
| Core, released RC9 | `5876f31f3ab1673f5182929af76f9cb31aa7e864` | The installed CLI, used as the instrument |

**Labels.** *Observation*: what a source says, checked at the source.
*Interpretation*: what the research concludes from it. *Hypothesis*:
unsourced. [Run] marks something executed; [Read] something read, not run.
The full artefact table, the verdicts per practice area and the candidate
recommendations come from a preparation delegate of the research session
(profile `researcher-robbie`, with `doctrine-daphne` read as the curator's
lens); its record is the
[Open Packs inventory](./evidence/open-packs-inventory.md). That record is
unchanged. After the Core assessment this page was updated: section 3, the
"after application" columns in 2.1 and 4.1, section 2.3, candidates C14 to C17
and the baseline facts in 4.2 are the drafting delegate's additions from the
later records (interpretation, for the lead to confirm).

**Four responsibilities, kept apart.** The addendum asks that they stay
distinct, and every recommendation below is placed in one of them:

| Responsibility | Holder | On this page |
|---|---|---|
| Architectural research | Wayfinder | The causal models, the evolutionary-assessment method as Wayfinder states it, the intended architecture, this record |
| Constructive operational guidance | Open Packs | Tactics, procedures, anti-patterns, templates, profiles a team applies |
| Contextual establishment | Charter | Which guidance applies where, under which contract |
| Execution support | Core | Running definitions, guards, recovery and migration machinery |

## 1. Referenced inventory

### 1.1 The packs and their identity

Identity and version live only in each pack's `pack.yaml` (`name`, `pack_id`,
`pack_version`, `pack_level`). Individual artefacts carry no version of their
own: an artefact's version is its pack's. The table gives the packs that hold
artefacts relevant here, as each `pack.yaml` states them at `d62f6a7`
(observation, re-checked for this page).

| Directory | `name` | `pack_id` | `pack_version` | Level |
|---|---|---|---|---|
| `foundation` | foundation | `01M75HSYR9S9KPA372PHGT0EX3` | 3.14.0 | built-in |
| `planning-analysis` | planning-analysis | `01M75PCTEKGDXQW59TGSFQQ9QT` | 3.14.0 | built-in |
| `architecture` | architecture | `01M75PCTDT75M19ZMXHRES4CSJ` | 3.14.0 | built-in |
| `refactoring` | refactoring | `01M75PCTD0V3AFZA9EAXDJ894D` | 3.14.0 | built-in |
| `testing` | testing | `01M75PCTC6HS38NX8HJGT26VTP` | 3.14.0 | built-in |
| `writing` | writing | `01M75HSYS69RYRFPB4WCC5AC9D` | 3.14.0 | built-in |
| `built-in` | built-in | `01ARWG13C000000000000000FG` | 5.14.0 | built-in (distribution pack over the six above) |
| `internal` | **spec-kitty-internal** | `01M4P01D5TWB5FKZGNNQG3943R` | 5.0.1 | org |
| `qa` | **quality-assurance** | `01M6MF4FV4AMQF4RC8CY6JNESX` | 5.3.1 | org |
| `pack-authoring` | pack-authoring | `01M75PCTG46SQ9VA5NQF8ZZ2AG` | 1.5.2 | org |
| `python` | python | `01M75PCTGWP7QYGK1DGE24WTKC` | 3.0.0 | org (only for a profile used in practice) |

Two packs have a `name` that differs from their directory: `internal` is
`spec-kitty-internal`, and `qa` is `quality-assurance`. Cite them by `name`
and `pack_id`. The other packs (event-driven, spdd, cave-kitty, the language
packs) hold nothing relevant here; their identities are in the
[inventory, § 2.1](./evidence/open-packs-inventory.md).

**The published catalogue.** The Open Packs README links a generated site
from `docs/packs/*.md`; it was not fetched, and `docs/packs/` was read on disk.
`docs/packs/catalog-proposal.md` is marked "Proposal, not a materialized
catalog" and holds no remediation or legacy pack (observation).

**The instrument does not serve all of it.** [Run] The released RC9 CLI
refused three procedures by id with "No procedure found for selector":
`rehydrate-an-undertaking` and `orient-on-entering-work` (both foundation,
added in December 2026) and `project-evolution-postmortem`
(spec-kitty-internal). It resolved `legacy-codebase-triage`,
`forensic-repository-audit`, `refactoring-strangler-fig`,
`brownfield-onboarding` and `semantic-compression-behavioral-boundary-mapping`.
Anything newer than RC9's bundled copy, and the whole spec-kitty-internal pack,
had to be read at source. Section 3 records what that meant in practice.

### 1.2 The artefacts that matter for the nine practice areas

Scope says whether an artefact, as written, applies to **a whole system**, or
only to something narrower: **partial** (useful at system level with
reframing, or as one input), **narrow** (written for a module, a change, a
defect or a test file), **name-only** (the name suggests remediation; the
contents do not reach it). Paths are under
[`open-packs/packs/`](https://github.com/open-kitty/open-packs/tree/d62f6a765c7a60f15ab2d0adab1b1b80b43ce98f/packs).
The scope judgements are the inventory delegate's, on reading.

| Pack (version) | Artefact (kind) | What it actually instructs | Scope |
|---|---|---|---|
| planning-analysis 3.14.0 | `legacy-codebase-triage` (procedure) | Forensic audit, churn × bugs × complexity, optional domain and security overlays, Eisenhower buckets (fix this week / quarter / don't worry / parallelisable), human review | Partial: a system-wide evidence pass whose output is a refactoring-investment plan, not dispositions. Buckets measure urgency, not retain or replace |
| foundation 3.14.0 | `forensic-repository-audit` (tactic) | Git-history recipes: churn, bus factor, bug hotspots, velocity, firefighting; findings as questions, "not a verdict" | Partial: archaeology input; measures change cost, not capability or guarantee |
| planning-analysis 3.14.0 | `brownfield-onboarding` (paradigm) | "Legacy code is the durable record of constraints, edge cases, and prior decisions the team has already paid for"; "Document and transfer, then refactor"; "Respect without inertia" | Partial to whole-system as a stance; the closest pack statement of capital preservation, but "already paid for" leans to retention, with no counterweight on spent cost |
| planning-analysis 3.14.0 | `situational-assessment` (procedure) | System Context Canvas, stakeholders, decomposition, pre-design experiments, a prestudy with considered approaches | Partial: right altitude, no notion of existing assets or dispositions |
| planning-analysis 3.14.0 | `spike-timebox-policy` (procedure) | Written hypothesis, fixed budget, exit criteria before starting, decide or abandon, record | Whole system: fits commission § 6 experiments directly |
| planning-analysis 3.14.0 | `analysis-extract-before-interpret` (tactic) | Extract verbatim, stop, then interpret separately | Whole system, as evidence discipline |
| foundation 3.14.0 | `dialectic-research` (tactic) | One falsifiable claim; independent investigators for and against; steelman; reconcile | Whole system: "credible arguments for both evolutionary paths" |
| foundation 3.14.0 | `premortem-risk-identification` (tactic) | Assume the plan failed; list, rate, mitigate | Whole system, per option |
| foundation 3.14.0 | `safe-to-fail-experiment` (tactic) | Hypothesis, timebox, isolation, guardrails, share negative results | Partial: overlaps the spike procedure |
| foundation 3.14.0 | `split-brain-authority-detection` (tactic) | Name the fact and its authority boundary, epochs and fencing tokens, inject disagreement, diff durable against reported truth | Partial: a lens on duplicated transition semantics, written for runtime authority |
| foundation 3.14.0 | `stopping-conditions` (tactic) | Success criteria, warning signals, hard limits "protecting against over-investment and sunk-cost fallacy" | Partial: the only artefact naming sunk cost; about stopping a pursuit, not valuing an asset |
| foundation 3.14.0 | `reverse-speccing` (tactic); testing 3.14.0 `test-to-system-reconstruction` (tactic) | Reconstruct a module from its tests alone, compare with ground truth, score | Partial, module-scale, with numeric targets in tension with DIRECTIVE_056; the two are near-duplicates |
| foundation 3.14.0 | `frozen-baseline-shrink-only-ratchet` (tactic) | Committed baseline count; CI fails on growth; say how a debt list ends | Whole system: counterpart of Wayfinder's "baseline and ratchet" guardrail |
| foundation 3.14.0 | `canonical-source-unification` (tactic), DIRECTIVE_044 | Route a split surface through one canonical source; retire the copy | Partial: templates, skills, code surfaces |
| foundation 3.14.0 | `durable-fix-investigation` (procedure), DIRECTIVE_052; `five-paradigm-structural-intervention` (procedure), DIRECTIVE_040; `defect-class-construction-gate` (procedure) | Structural remediation of one defect or one recurring defect class | Narrow: defect scale. The method (independent lenses, falsified hypotheses) transfers |
| foundation 3.14.0 | `adversarial-squad-deployment` (procedure) | Bounded, profile-loaded parallel delegates at a point-cut; structured output; synthesis; disposition every finding | Whole system, as method: commission § 7 "architectural scrutiny" |
| foundation 3.14.0 | `orient-on-entering-work`, `commission-by-reference`, `rehydrate-an-undertaking` (procedures) | Orient before acting; delegate by reference; resume recorded work | Execution of an undertaking, not remediation; not served by RC9 (the first and third) |
| foundation 3.14.0 | `decision-record-keeping` (procedure), `adr-drafting-workflow` (tactic) | Record decisions, alternatives, rationale; trade-off matrix | Partial: a vehicle for dispositions, with no disposition vocabulary |
| foundation 3.14.0 | DIRECTIVE_041 Tests as Scaffold, Not Friction | A test fails exactly when the guarded contract is violated | Partial: the right criterion for verification assets; scoped to tests touched by a change |
| foundation 3.14.0 | DIRECTIVE_056 Purpose Before Proxy | "Engineering practices exist to realise benefits. Observable adherence is not a substitute" | Whole system: a constraint on any remediation guidance, and on this research's own use of artefacts |
| foundation 3.14.0 | `delete-the-assertion-not-the-test` (tactic) | Classify a friction test, replace the wrong assertion with a contract-pinned one, delete only with zero unique coverage | Narrow (per test); assumes the contract survives |
| refactoring 3.14.0 | `semantic-compression` (paradigm) and six tactics, profile `randy-reducer` | "Behaviour is the fixed point"; map the behavioural envelope, find redundancy, prove dead weight unobservable, consolidate, verify equivalence | Partial, and the strongest material for guarantee preservation and liability removal; but it preserves *all observable behaviour*, where capital-preserving remediation preserves *guarantees* and may drop behaviour |
| refactoring 3.14.0 | `refactoring-strangler-fig` (tactic) | Six one-line steps: protect behaviour, build alongside, reroute one slice at a time, remove the legacy path | Partial: the right shape, code-level and thin; nothing on persisted state, coexistence or rollback |
| refactoring 3.14.0 | `big-bang-rewrite` (anti-pattern) | Single-step cutover where strangling was possible | Name-only against Wayfinder's Rewrite Death Spiral; read naively it presumes against reconstruction |
| architecture 3.14.0 | `anti-corruption-layer` (tactic) | Translate at a boundary to a legacy system; "Plan for decommissioning or permanence" | Partial: the only artefact with a decommissioning step |
| architecture 3.14.0 | `strategic-domain-classification`, `context-mapping-classification`, `connascence-analysis`, `ammerse-impact-analysis`, `reference-architectural-patterns` (tactics); `event-storming-discovery` (procedure) | Lenses for investment, coupling, impact, pattern choice; domain discovery that may start from legacy code | Partial: none asks of an existing implementation "retain or replace?" |
| architecture 3.14.0 | `user-journey-template` (template) | A user-journey template | Partial: commission § 3 traces journeys |
| spec-kitty-internal 5.0.1 | `test-suite-quality-assessment` (procedure) | Rank every test file statically; domain squads read the top against Test Desiderata; KEEP / FIX / RETIRE / SPLIT; verify each retirement "with a planted break" | Whole system for verification assets (the only suite-wide one); not served by RC9 |
| spec-kitty-internal 5.0.1 | `charter-offering-scenario-extraction` (procedure) | Promise-first scenarios ahead of an extraction; the suite "becomes the conformance net that survives the repo split" | A worked precedent of guarantee preservation across an extraction; Charter-specific |
| spec-kitty-internal 5.0.1 | `project-evolution-postmortem` (procedure) | How a project moved over a window, by parallel squads, every figure attributed | Partial: longitudinal evidence; produces a report, not dispositions; not served by RC9 |
| quality-assurance 5.3.1 | `qa-promise-elicitation` (tactic), QA_007 Promise Traceability (directive) | A promise set from what the product tells users, `candidate` until a named authority ratifies; "What the product promises decides what must be verified, not the tests that happen to exist." | Whole system for "preservation of meaningful behavioural guarantees" |
| quality-assurance 5.3.1 | `qa-coverage-gap-analysis`, `qa-go-no-go-readiness-review` (procedures); `qa` (Mission Type) | Coverage gaps; release go/no-go; a seven-step QA lifecycle | Partial: qualification |
| foundation 3.14.0 | `research` (Mission Type) | Linear steps scoping → methodology → gathering → synthesis → output → accept | Partial: the nearest Mission Type to an assessment; nothing on existing assets, options or dispositions |
| pack-authoring 1.5.2 | `migrate-project-guidance-to-spec-kitty-charter` (procedure) | Migrate a project's guidance into Charter packs | Name-only for migration and continuity |
| testing 3.14.0 | `disciplined-defect-diagnosis` (procedure), `single-hypothesis-anchoring` (anti-pattern) | Reproduce, rank falsifiable hypotheses, test one prediction at a time, then fix | Narrow: a defect on its way to a fix. The method for establishing a cause transfers. *Added after application* |
| writing 3.14.0 | `research-citation-discipline` (styleguide) | Every claim carries a source; evidence apart from inference; sources ranked by strength; a count carries its command | Whole system, as evidence discipline. *Added after application* |
| — | characterisation tests | No dedicated artefact; mentioned only inside other tactics | Gap |

About 140 further artefacts were judged by listing only; the
[inventory, § 2.2](./evidence/open-packs-inventory.md) names them.

## 2. Mapping: remediation needs against existing material

### 2.1 The nine practice areas

The verdicts are the inventory delegate's (interpretation). "Satisfied" means
satisfied as is; "compose" or "amend" means existing material serves with
composition or amendment; "gap" means a genuine gap. The last column says what
using the material on the merged Core changed. P numbers are rows of
[section 3.1](#31-the-practice-log).

| Practice area | Existing material | Verdict on reading | What is missing | After application |
|---|---|---|---|---|
| Capability archaeology | legacy-codebase-triage, forensic-repository-audit, brownfield-onboarding, event-storming-discovery, reverse-speccing, project-evolution-postmortem | **Compose and amend** | All of it locates change cost and risk; none inventories capabilities and the journeys that exercise them. A capability-tracing tactic (journey → entry point → code path → guarantee → evidence, labelled read or run). Open Packs #140 is the natural home | **Gap confirmed.** History-based recipes failed (P11, P12). Journey and guarantee tracing was improvised twice (3.5) |
| Recovery of intellectual and engineering capital | brownfield-onboarding, decision-record-keeping, charter-offering-scenario-extraction (precedent) | **Gap** | Nothing asks, per asset and independently of where it is implemented, for purpose, relevant guarantees, evidence of utility, fit, coupling, extraction feasibility and the consequences of retirement | **Gap confirmed, and a filling tried.** The [capital inventory](./capital-inventory.md) asked eight questions of 40 assets. Useful, with one question to add and a poor fit for knowledge and data (P17) |
| Comparative evolutionary assessment | dialectic-research, premortem, situational-assessment, adr-drafting-workflow, stopping-conditions, ammerse-impact-analysis | **Compose, and gap** | The two-sided method exists. The seven alternatives, the prospective criteria, "spent cost is not future value", prevention against repayment and the five symmetric biases exist only in Wayfinder. Scoring tactics sit uneasily with "No arbitrary quantitative penalties" | **Practised in part.** Per-asset dispositions with the seven verbs and the question "does it depend on the option?"; paired experiments with equal budgets (P8). Two blind advocates argued one arrangement each and converged on most of it (3.6) |
| Architectural fitness and prospective value | strategic-domain-classification, context-mapping-classification, connascence-analysis, deepening-opportunity-assessment, component-boundary-definition, bounded-context-identification | **Compose** | The lenses exist; none evaluates an existing realisation against an intended architecture held elsewhere | **Done without a pack artefact.** Fit was judged against a yardstick written first, from journeys. None of the listed lenses was applied. The verdict stands on reading alone |
| Preservation of meaningful behavioural guarantees | semantic-compression boundary mapping and equivalence verification, qa-promise-elicitation, QA_007, DIRECTIVE_041, delete-the-assertion-not-the-test, test-suite-quality-assessment, charter-offering-scenario-extraction | **Largely satisfied by composition; one amendment** | The distinction of guarantee, behaviour and mechanism. Nothing covers "Tests and checks that are coupled to a mechanism are retired together with that mechanism". No characterisation-testing tactic | **Composition worked for tests, and the missing piece is sharper.** Planted breaks and "mine the coverage first" served X-D (P14 to P16). No artefact has a unit for the thing worth keeping, or a verdict for "keep the sentence, rewrite the act" |
| Identification and removal of liability-producing mechanisms | DIRECTIVE_052 and durable-fix-investigation, DIRECTIVE_040 and five-paradigm-structural-intervention, defect-class-construction-gate, frozen-baseline ratchet, canonical-source-unification, DIRECTIVE_056, dead-weight elimination | **Partial: a scale gap** | Everything starts from a defect or a split surface. The system-level generating mechanisms are Wayfinder's | **Untouched.** Liabilities were named in the inventory's section 5; none was removed, by commission |
| Selective retirement, extraction and reconstruction | refactoring-strangler-fig, anti-corruption-layer, big-bang-rewrite, semantic-consolidation, canonical-source-unification, development-assist-test-cleanup | **Gap at system scale** | Qualified-extraction criteria and the erosion family; a counterweight to big-bang-rewrite | **Extraction practised in experiment.** X-B reused five parts of Core behind adapters; whether to import, copy or keep only the knowledge differed by part. Coexistence and retirement were not practised |
| Migration and operational continuity | anti-corruption-layer's decommissioning step, strangler-fig's rerouting, split-brain-authority-detection's migration overlap | **Gap** | Continuity of recorded state across a replacement, coexistence of old and new readers, compatibility windows, rollback | **Not practised as guidance.** Core's upgrade and late recording of definitions were observed at work, which is execution support |
| Qualification of remediated systems | the quality-assurance pack, equivalence verification, mutation-testing-review, spike and safe-to-fail | **Compose, and gap** | Qualification against preserved guarantees and the intended architecture, not against the incumbent's tests; showing "meaningful progress towards the intended architecture" | **Not practised.** The guarantee-first order was used for assessment only |

### 2.2 Wayfinder guidance with no Open Packs counterpart, and where it belongs

The placements are the inventory delegate's (interpretation), sorted into the
four responsibilities.

| Wayfinder guidance (standing) | Where it belongs | Why |
|---|---|---|
| Hidden Treasure § 7: the nine kinds of capital; "Distinguish the value of the underlying knowledge, purpose and guarantees from the value of retaining its current implementation" ([commission](../../context/architect-direction-2026-12-11-hidden-treasure.md#7-preserve-and-identify-valuable-capital); Architect's commission, a source record) | **Open Packs**, as a capital-inventory tactic and template, once practised | It is method a team applies |
| [Seven alternatives](../../handbook/evolutionary-assessment.md#seven-alternatives), prospective criteria, "Spent cost is not future value", prevention against repayment, the [five biases](../../handbook/evolutionary-assessment.md#biases) checked symmetrically (Draft page; three bias definitions "proposed here") | **Open Packs** as a tactic, sourced to Wayfinder, or kept in Wayfinder and linked | It is method; but transplanting a Draft page would give a candidate the look of doctrine |
| [From problem to deployment](../../handbook/evolutionary-assessment.md#from-problem-to-deployment) (the seven distinctions) and [A capability need not mean new software](../../handbook/evolutionary-assessment.md#a-capability-need-not-mean-new-software) | **Wayfinder** | Architectural method and Wayfinder's own reference; a pack artefact points to "the intended architecture the undertaking names" instead of restating it |
| [Guarantees outlive mechanisms](../../architecture/assurance.md#guarantees-outlive-mechanisms) (Decided in direction; Candidate as a working rule) | **Open Packs**, as the guarantee-envelope amendment (C2 below) | It changes how a team retires tests |
| [Erosion while structure changes](../../handbook/failure-patterns.md#erosion-while-structure-changes): facade laundering, extraction theatre, shared-kernel dumping, compatibility sediment, duplicated contracts, test weakening, mission-local optimisation; the three guardrails including qualified extraction ("aids to judgement, not rules for contributors"; "Each guardrail is itself a proxy") | **Open Packs**, as anti-patterns and a qualified-extraction tactic, with Wayfinder's caveats carried over | Constructive and tool-independent |
| The [mechanisms](../../plans/research-programme.md#mechanisms) (Compensatory Complexity Accumulation, Repair Treadmill, Structural Ossification, Historical Calcification and others) and their causal models | **Wayfinder** | Hypotheses under investigation. The constructive move, "investigate removing or relocating the generating constraint before adding another corrective layer", is already in DIRECTIVE_056 and DIRECTIVE_052 in substance; Open Packs #445 proposes amendments that extend it |
| The [intervention horizons](../../plans/research-programme.md#intervention-horizons) U0–U4 and the three tracks | **Neither**: "These tracks are the qualification function's, not Wayfinder's" | Route a question to the qualification function, not an artefact |
| [ADR-0009](../../adr/0009-discover-the-operational-capability-before-its-software-realisation.md#decision), the operational Agentic Reasoning Scaffold (Accepted 18 December) | **Wayfinder**, as the rule for how practice becomes guidance | Its step 6 names where distilled practice goes ("procedures, collaboration contracts, toolguides and decision boundaries"); it adds "no directive, no enforcement mechanism and no mandatory lifecycle phase" |

**Charter and Core in this mapping.** Charter's part is contextual: which
guidance applies where, and the packs contract that bounds what a Mission
Type can say (section 4.2). Core's part is execution support: the recovery and
migration machinery that the continuity gap partly concerns, and the guards
that run a definition. Part of the migration-and-continuity gap is Core's and
Events' (record continuity), not Open Packs' (interpretation, inventory § 3.8).

### 2.3 The Operator's instruction, read as practice

On 21 December the Operator instructed this research, as relayed by the
dispatcher ([commission page](./commission.md#the-operators-instruction-on-the-first-findings-as-relayed)).
Its subject is Crossroads. Two of its sentences also state how to remediate:

> "Investigate recorded-definition integrity and execution continuity as
> substantive guarantees, rather than immediately proposing additional
> enforcement machinery."

> "The objective remains to establish what is worth keeping, not to make every
> surviving component work regardless of its architectural suitability."

Read together: recover the guarantee before the mechanism, and ask whether a
component should survive before repairing it (interpretation).

| Statement of practice | Already said in Open Packs | Not said in Open Packs | Said in Wayfinder |
|---|---|---|---|
| Do not answer a finding with more enforcement at once | DIRECTIVE_056: "Do not introduce additional enforcement merely because an expectation exists"; "Establish whether an existing actor, mechanism or boundary already provides the necessary protection"; first investigate "whether the generating constraint can be removed, simplified or relocated" | DIRECTIVE_043 pulls the other way for recurring defects: a process rule "without a corresponding structural gate, is non-compliant". DIRECTIVE_056 says that it prevails where other doctrine contradicts it. A reader who meets 043 alone will not know | [CG-PRA-003 Invariant before multiplied enforcement](../common-ground/remediations.md#cg-pra-003-invariant-before-multiplied-enforcement) (Candidate) |
| State the guarantee first: what it is, who relies on it, what holds it today | For consumer promises, `qa-promise-elicitation` and QA_007; for scenarios, `feature-and-scenario-authoring`: "Lead from the promise, not the command". For code, boundary mapping separates protected behaviour from "negotiable internals" | Nothing asks these questions of an internal guarantee, such as a definition staying what it was when work began. Boundary mapping protects behaviour, not guarantees | [CG-PAT-002 Preserve the Guarantee](../common-ground/patterns-and-anti-patterns.md#cg-pat-002-preserve-the-guarantee) (Candidate); [Guarantees outlive mechanisms](../../architecture/assurance.md#guarantees-outlive-mechanisms) (Decided in direction; Candidate as a working rule) |
| Ask whether a component is worth keeping before making it work | `brownfield-onboarding`: "Respect without inertia". `stopping-conditions` names sunk cost, for a pursuit. DIRECTIVE_056: no "unrelated historical cleanup" | No artefact that starts from a defect asks this. DIRECTIVE_052 and `durable-fix-investigation` go from the defect to its root cause and to the size of the fix. The option "do not repair; this part may be retired" is absent | [CG-PRA-011](../common-ground/remediations.md#cg-pra-011-the-intended-responsibility-not-the-incumbent-as-the-starting-point) (Candidate): ask first "whether the responsibility belongs there at all"; the [seven alternatives](../../handbook/evolutionary-assessment.md#seven-alternatives) |

**In use.** The [surviving-implementation page](./surviving-implementation.md#two-guarantees-behind-these-observations)
states the two guarantees with four questions: what is guaranteed, who relies
on it, what holds it today, and what does not. That short form states
a finding without proposing a mechanism: nothing compares a recorded definition
with its digest. It is the nearest thing practised here to the guarantee envelope of
candidate C2.

## 3. Observations from actual application

**This section has one open place.** Two advocates are at work as this is
written; their notes go in [section 3.6](#36-the-two-advocates-notes).

**What this evidence is.** One undertaking, run by agents of one harness and
one model family, commissioned by the same lead. It shows what an artefact did
for this work and where it fell short. It does not show that an artefact works
in general. Wayfinder's Common Ground catalogue states the qualification:
"**Adoption is not efficacy.** That an owner adopted a practice does not show
that it produced its intended benefit"
([Common Ground, § Standing](../common-ground/README.md#standing)). The same
list adds "Same-model review is a structured self-check, not independent
review", which applies to every review entry below. Every "gap" is a gap at
n=1.

### 3.1 The practice log

Sources: the lead's [practice log](./probes/practice-log.txt), 23 entries, and
the notes on Open Packs artefacts in the delegates' records. Entries about the
same artefact are merged. The last column names the log entries (L1 to L23) or
the record. "Lead" is the research session's lead. Versions are those of the
packs at `d62f6a7`. The profile texts are the exception: RC9 served its own
bundled copies.

**Starting and commissioning**

| Row | Artefact (pack, version) | Applied by, to what | What it did for the work | Shortcoming or limit seen | Source |
|---|---|---|---|---|---|
| P1 | `orient-on-entering-work` (foundation 3.14.0) | Lead, on entering the commission | Gave the order of the first twenty minutes. Its rules not to install or repair anything to make orientation succeed, and to treat offered material as available and not in force, both applied | Assumes one repository; the commission spans seven. Silent on a session that starts outside any repository. Not served by RC9 | L1, L8 |
| P2 | `commission-by-reference` (foundation 3.14.0) | Lead, briefing every delegate | One common brief plus a task each. Delegates found and used artefacts the brief did not name | Silent on a commission that itself reached the commissioner by relay. A second limit: the brief for the code traces prescribed the method, and one tracer then applied no artefact, because "nothing in my loading path (profile, brief) pointed me to them at the moment of choosing a method" | L2; [progression trace, § 12](./evidence/trace-progression-and-lifecycle.md) |
| P3 | `cloud-session-dispatch`, `semi-auto-delivery`, `landing-contributor-prs`, `mission-wrap-up-sequence` (spec-kitty-internal 5.0.1); `commission-by-reference`, `rehydrate-an-undertaking` (foundation 3.14.0) | Delegates for [orchestration](./evidence/orchestration.md) and [journeys](./evidence/journeys.md). Read as evidence, not followed | The strongest evidence that higher-level coordination is carried today by agents with guidance. Their entry and exit conditions state precisely an undertaking whose work is a decision about other work | Written for Spec Kitty maintainers. Almost nothing on recording a delegation link or returning a delegated outcome as evidence. Conditions are written in Core's state names ("every work package … approved") | L14, L19 |

**Challenge and checking**

| Row | Artefact (pack, version) | Applied by, to what | What it did for the work | Shortcoming or limit seen | Source |
|---|---|---|---|---|---|
| P4 | `adversarial-squad-deployment` (foundation 3.14.0), casting | Lead, casting the preparation squad | "Distinct lenses over headcount" and profile loading shaped the cast. Self-loading worked for every preparation delegate | Written for review of a work product. A squad that *produces* evidence fits only under "ad-hoc decision". Its rule that a delegate does not prototype had to be set aside for the experiments: the procedure's own exception, easy to miss, and one delegate relied on it without reading it | L3; [X-B, § 11](./evidence/x-b-record.md) |
| P5 | `adversarial-squad-deployment` (foundation 3.14.0), review | A delegate cast as the opposed lens, on the [journey-derived yardstick](./evidence/yardstick-opposed-review.md) | Twenty findings, each dispositioned. Three blocking ones were right and changed the yardstick's structure | Assumes a code diff. Nothing on checking the *sufficiency* of a yardstick against a reference, which is what found the blocking omissions. A separate person to recount numbers and quotations is not in it; pairing one who reasons with one who recounts ([verification](./evidence/yardstick-verification.md)) found fourteen more errors | L16 |
| P6 | The same procedure's step "Check claims first-hand before a ruling" | Lead, on claims about to leave the session | The lead re-ran a refusal before relaying it, and the refusal was real | It asks for the *blocker* to be reproduced. That confirmed the effect and not the cause given with it. Section 3.3 | L20, L22, L23 |
| P7 | `analysis-extract-before-interpret` (planning-analysis 3.14.0), as observation and interpretation labels | Delegates for [prior art](./evidence/prior-art.md) and the inventory; later the traces and experiments | Made the records checkable. The lead re-verified three claims from the labels alone | Read here as separating a statement from its meaning. It does not say that a cause is an interpretation, nor that an interpretation needs a test of its own. Section 3.3 | L6, L20 |

**Experiments**

| Row | Artefact (pack, version) | Applied by, to what | What it did for the work | Shortcoming or limit seen | Source |
|---|---|---|---|---|---|
| P8 | `spike-timebox-policy` (planning-analysis 3.14.0) | Lead, designing [X-A to X-D](./experiments.md) before the Core baseline existed; the delegates who ran them | The most useful single artefact. Criteria fixed in advance made "partial" a defined result, and exposed badly posed criteria instead of letting them be reworded after the fact | In three of four experiments a criterion was badly posed or handed over in two versions. It asks for criteria before the run. It does not ask anyone to try to misread them first, and has no outcome for criteria that do not exclude each other or a result outside all of them. Also: nothing on paired spikes that must not favour one option, on phases, on the unit of "budget spent"; `role: operator` on the budget step does not fit a delegate; no record template. Section 3.4 | L4, L9, L21; X-A, §§ 3, 6 and 12; X-B, §§ 11 and 2.4 |
| P9 | `safe-to-fail-experiment` (foundation 3.14.0) | Delegates for orchestration, [the supplying side](./evidence/supplying-side.md) and [places and landing](./evidence/trace-places-landing-composition.md) | Shaped the Orchestrator probe: own virtual environment, scratch project, instrument untouched | Redundant beside P8 when both are read. Little on recording the result for others. The third delegate read it and wrote no criteria first | L10; places trace, § 10 |

**Recovering what exists**

| Row | Artefact (pack, version) | Applied by, to what | What it did for the work | Shortcoming or limit seen | Source |
|---|---|---|---|---|---|
| P10 | `split-brain-authority-detection` (foundation 3.14.0) | Six delegates, on who decides a move, a verdict, a landing, and which record proves it | The most widely useful lens for reading the system. "Name the exact fact, then diff durable truth against reported truth" led one tracer to edit a recorded definition and find that nothing compares it with its digest. Another used it to expose a run cursor kept in no committed record | Its steps and examples assume clusters, epochs and fencing tokens; every user translated them, and one calls it "far too long for this use". It assumes one authority per fact. It does not cover rule copies mirrored across codebases, or two authorities that disagree without harm. One applied it after most of the analysis ("I cannot claim it guided the work"), and another read the file only after writing | L5, L11; [surface trace, § 8](./evidence/trace-surface-and-intake.md); [state trace, § 13](./evidence/trace-state-events-recovery.md); places trace, § 10 |
| P11 | `forensic-repository-audit` (foundation 3.14.0) | Delegates for orchestration and [recorded use](./evidence/recorded-use.md) | Stance only: several time windows, findings as questions, exclusions recorded | Its recipes read git history. The checkouts were single-commit clones, and the evidence of use was in event logs | L13, L17 |
| P12 | `legacy-codebase-triage` (planning-analysis 3.14.0) | Delegate for the surface trace. Read in full, not used | — | "Did not fit": it starts from churn, bug and ownership history, asks for a stakeholder review, and "has no step for tracing a journey from entry point to disk" | Surface trace, § 8 |
| P13 | `reverse-speccing` (foundation 3.14.0) | Delegates for prior art and places. Read, not followed | Its framing, what tests say against why, helped one reading of the test estate | Asks for a naive pass over 50 to 100 tests; the scope had thousands. Starts from code and tests, not from operational records | Places trace, § 10; L18 |

**Test assets, and capital**

| Row | Artefact (pack, version) | Applied by, to what | What it did for the work | Shortcoming or limit seen | Source |
|---|---|---|---|---|---|
| P14 | `test-suite-quality-assessment` (spec-kitty-internal 5.0.1) | Delegate for [X-D](./evidence/x-d-record.md), 90 sampled tests and nine planted breaks | "Cheapest first" and "candidates, never verdicts" shaped the work. "Verify with a planted break" is called its best step: of eight tests tried, one proved vacuous and one watched a call instead of the guarantee | Ranks the *worst* files, which suits repair; an estimate needs a random draw. KEEP, FIX, RETIRE and SPLIT-BY-KIND ask whether a test is good for *this* code. No verdict for "keep the sentence, rewrite the act", the commonest useful outcome (37 of 90), nor for "travels with the module". Passes over feature files, where the best asset was | X-D, "as applied" |
| P15 | `delete-the-assertion-not-the-test` (foundation 3.14.0) | The same | The most useful of the three. "Mine the non-obvious coverage first" is why the record has a knowledge column, where most of the capital turned out to be | It keeps the setup and replaces the assertion. Moving a test to another implementation needs the reverse: keep the assertion and the circumstance, discard the setup and the act. "Followed literally it would steer someone to port fixtures" | X-D |
| P16 | DIRECTIVE_041 Tests as Scaffold, Not Friction (foundation 3.14.0) | The same | Its first rule, that a test which stays green when the code regresses gives no coverage, exposed the vacuous test | Written for living tests. Does not say that whole classes of test end with their mechanism; Wayfinder's [assurance page](../../architecture/assurance.md#guarantees-outlive-mechanisms) does, "and was the better guide" | X-D |
| P17 | none; this page's own candidate C8, a capital inventory | Delegate for the [capital inventory](./capital-inventory.md#limits), 40 cards from four traces and three experiments | Asking the same eight questions of each asset "exposed missing evidence well". Reading candidates against the five biases found tilted ones | Served knowledge and data poorly, where coupling and extraction have little meaning. Needed one more question: *does the answer change with the arrangement?* The tracers measured coupling in three ways, so the figures had to be taken again by one method. It lists what exists, so no card says "introduce" | Capital inventory, "Limits" and §§ 6 and 7 |

**Profiles**

| Row | Artefact (pack, version) | Applied by, to what | What it did for the work | Shortcoming or limit seen | Source |
|---|---|---|---|---|---|
| P18 | `python-pedro` (python 3.0.0) | Delegates for X-A, X-B, [RC9 journeys](./evidence/rc9-journeys.md) and places | Its boundaries held in the experiments: no production code, scratch only, smallest change | Its test-first rule was not followed in either spike. "Of no practical use" for scripting journeys; "gave little for tracing". One delegate loaded it late, after the work. A delivery profile fits research only in part | L15; X-A, § 12; places trace, § 10 |
| P19 | `analyst-annie` (foundation 3.14.0); `reviewer-renata` (foundation 3.14.0); `researcher-robbie` (planning-analysis 3.14.0); `scribe-sally` (writing 3.14.0) | Places trace; X-D and the verifier; the inventory delegate; the drafting of this page | `analyst-annie` "fitted better" for tracing | RC9 reports their source layer as "built-in", so the text applied is RC9's copy, not compared with `d62f6a7`. `scribe-sally` rules out new interpretation, which the updating of this page required; the labels mark where | Places trace, § 10; X-D |
| P20 | `qa-test-designer-tessa` (quality-assurance 5.3.1) | X-D. RC9 refused it ("not activated"); read at source | One idea: link each test to a requirement | Covers authoring test cases, not assessing existing ones | X-D |

Not every delegate applied an artefact. The inventory delegate judged them and
applied none. The progression tracer listed five and read none. The journeys
re-run used Open Packs *definitions* as inputs and no procedure.

### 3.2 The instrument observation

[Run] The released RC9 CLI does not serve several recent procedures:
`rehydrate-an-undertaking`, `orient-on-entering-work` and
`project-evolution-postmortem` were refused by id. Those three, the rest of
the spec-kitty-internal pack and anything newer than RC9's bundled offering
were read as plain files at `d62f6a7`. This is an observation about the
instrument and its release, not about Open Packs (interpretation, inventory
§ 7).

### 3.3 Claims passed on without their primary evidence

The lead's own errors are the most instructive entries in the log. Three
times on 21 December a claim left the session with its source marked and its
primary evidence unread.

| Log | What was passed on | What had been checked | What was wrong | What caught it |
|---|---|---|---|---|
| L20 | The external Orchestrator's Missions are refused at acceptance, for two causes | The refusal: re-run by the lead, and real | One of the two causes. An unforced move from `in_review` to `done` does count as an approval (`_enters_lane` in [`consolidation/preflight.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/consolidation/preflight.py)) | The delegate who had made the claim, on the merged Core, by controls that changed one thing at a time ([correction](./orchestration.md#correction-of-21-december-2026)) |
| L22 | On the merged Core, `upgrade --dry-run` does not announce that in-flight work will stop the real run | That a delegate had run it. The transcript was not read | The claim. The transcript shows the notice, "a real run stops until you choose" (re-read for this page) | A second delegate, checking a page against the first one's transcript |
| L23 | The text of the ruling "Key guards on step ids" was not found | One place, the Mission's specification | "Not found" was relayed to two sessions and travelled as "not recorded". The text was in the same Mission's work-package file ([WP07](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/kitty-specs/core-consumes-only-01MA3P9W/tasks/WP07-closed-world-definitions-and-declared-capabilities.md)) | Another delegate, compiling a status note |

*Two qualifications to the log.* It says of L20 and L22 that both were caught
by a second reader. L20 was not: its author found it, by controls. And it says
the wrong cause "reached Core's published guides within hours". The guides on
the merged Core do state it, but whether they took it from this session is not
established ([orchestration](./orchestration.md#correction-of-21-december-2026)).

**What existing artefacts already cover** (observation, read at `d62f6a7`):

| Artefact | Covers | Does not cover |
|---|---|---|
| `adversarial-squad-deployment` (foundation), "Check claims first-hand before a ruling" | Reproduce a blocker against the current head and record how | A cause stated with the blocker. A claim leaving the session outside a ruling |
| `disciplined-defect-diagnosis` (testing), and its anti-pattern `single-hypothesis-anchoring` | Establishing a cause: ranked falsifiable hypotheses, each with a prediction, tested "one prediction at a time" | Anything but a defect on its way to a fix. Nobody here thought to load it for a research claim |
| `durable-fix-investigation` (foundation), DIRECTIVE_052 | Root cause before a fix | Causes in a report where no fix is planned |
| `analysis-extract-before-interpret` (planning-analysis) | Keeping what a source says apart from what it means | Testing the interpretation |
| `research-citation-discipline` (writing styleguide) | Tiers sources, with primary above secondary; "Every claim carries a source"; a count carries the command that produced it | A statement that something was *not* found. That a relayed claim needs its primary source opened, not only named |

So the log's sentence that no artefact separates "reproduced the observation"
from "established the cause" is too strong. The technique exists, in a testing
procedure about defects. What is missing is a pointer to it at the moment a
claim is passed on (interpretation). Candidates C14 and C15 propose adaptations,
and no new artefact.

### 3.4 Criteria written in advance, and still badly posed

The [experiments page](./experiments.md) records the outcomes. What bears on
the practice:

- X-A's three outcomes did not exclude each other. The run met clauses of all
  three at once. "Touch points" could count edits (20) or places that go on
  deciding by name (several hundred), and the two point in opposite directions.
- X-B's result fell outside all three outcomes. "A closure that excludes
  `specify_cli.cli`" named a package where the concern was the command surface:
  one of four as written, four of four by its evident purpose. Its size limit
  did not say what it counted.
- X-C's middle case was named differently in the lead's design and the
  delegate's own criteria.
- X-D's criterion could be applied, but its result depends on how "fixture
  changes only" is read.
- X-E, added late, was the one design where someone was asked to try to misread
  the criteria first. Its author wrote twelve possible misreadings before
  running, and one of them decided the result: "its line executed" has two
  readings, and the threshold fell between them. But the request came after the
  thresholds were fixed, so nothing could be changed. An opposed reviewer had
  meanwhile estimated the result from the source and shown that one threshold
  could never be reached. The lead withdrew the use it had committed to before
  the finished result was read.

Fixing the criteria first did its job: nobody could reword them after seeing a
result, and both readings are reported. The lead wrote all of the designs'
criteria. For the first four, no second person tried to misread them before the
runs. For the fifth, one did, too late. Four of the five had a flaw.

### 3.5 Gaps met in practice

A gap is listed only where no artefact was found that covers it at
`d62f6a7`. The last column says which existing artefact could take it.

| Gap | Met by | How it was done instead | Could be taken by |
|---|---|---|---|
| Tracing an existing system's guarantees: which are enforced, advised or vacuous; following one journey from entry point to disk | Tracers for surface and for places | Improvised: "for each guard, name the need, the arrangement, and what it compares; then try to pass it wrongly" | Open Packs #140, or C2 |
| Assessing tests for transfer to another implementation | X-D | A seeded draw, transfer grades, a knowledge column, planted breaks | `test-suite-quality-assessment`, by adaptation (C17) |
| Recovering prior research and classifying each finding by standing | Prior-art delegate (L7) | Wayfinder's ways of working and ADR-0001 | Not established |
| Recovering journeys and requirements from records of real runs; mining an event or ledger record for what was used | Journeys and recorded-use delegates (L17, L18) | Scripts over event logs, then the cited prose | Open Packs #140, as further sources of evidence |
| Characterising a published contract by probing its validator | Supplying-side delegate (L12) | 25 mutations through Charter's `pack-doctor` ([probes](./probes/definitions/)) | Not established |
| Checking the sufficiency of a research yardstick against a reference | Opposed-lens reviewer (L16) | Comparing it with the domain pages | `adversarial-squad-deployment`, by adaptation |

### 3.6 The two advocates' notes

Two delegates each argued one arrangement, evolution in place and selective
reconstruction, under `dialectic-research` and `premortem-risk-identification`
(both foundation 3.14.0). Neither saw the other's work or the lead's leaning.
Both were allowed to borrow from the other path. Their records are
[the case for evolution](./evidence/advocate-evolution.md) and
[the case for selective reconstruction](./evidence/advocate-reconstruction.md);
each ends with a section on the two tactics. What follows is the two sets of
notes side by side (observations, the advocates'; n=2, one undertaking).

| Tactic | What it did for the work | Shortcoming seen, and by whom |
|---|---|---|
| `dialectic-research` | Its "single falsifiable statement" and "decisive test" steps made each advocate name the one observation that would defeat its own case. Both named the same missing measurement, in opposite directions, which the lead then commissioned ([experiment X-E](./experiments.md)). Self-rating of each argument was useful to both | It assumes one proposition that is true or false. This dispute was about some ten assets and an order of work (both). It gives a blind advocate no way to state the other side's objection, and has no step for "what would change your mind" (evolution). It has no place for evidence that binds both sides equally, gives an advocate nowhere to say what it would borrow, and does not warn that advocates who may borrow can converge (reconstruction) |
| `premortem-risk-identification` | Listing failures before ranking them surfaced one each advocate had not argued: "Core fills other components' gaps" (evolution) and "nobody needed it" (reconstruction). Its "when X, I will Y" form became each advocate's stop condition | Its high, medium and low ratings are weights without a basis. It asks for owners a delegate cannot assign. It is one-sided: nothing asks for a premortem of the alternative (both). The template it points to was not found by name (reconstruction) |

Three further observations, the lead's.

- **The adaptation served, and showed a gap in the tactic.** The lead's brief gave
  each advocate an *arrangement* to argue, not a claim and its negation, and
  asked each for its own strongest objections, a premortem and what would change
  its mind. Those additions are where the useful output came from. The tactic as
  written would not have produced them.
- **Convergence is a product of the method, and has to be read as one.** The two
  arrangements agree on most assets and on the first step. Both advocates said,
  unprompted, that this agreement is not corroboration. No artefact read here
  says how to tell agreement from a shared evidence pack and shared framing.
- **Two advocates' stop conditions named the same observation and drew opposite
  conclusions from it.** Neither tactic asks a third reader to check that the
  observation each side would yield to actually separates the sides. The opposed
  lens was asked to; see [the comparison](./comparison.md).

### 3.7 After the comparison: the opposed lens and the verifiers

Two applications came after the rest of this section was written. Both are entries in the
lead's [practice log](./probes/practice-log.txt) (24 and 25). Observations, the lead's; n=1.

| Artefact | Applied by, to what | What it did for the work | Shortcoming seen |
|---|---|---|---|
| `adversarial-squad-deployment` (foundation 3.14.0), as an opposed lens | A delegate briefed to argue against the lead's leaning, on the lead's first statement of [the comparison](./comparison.md) | Twenty-five findings, five blocking; all accepted after the lead read the blocking ones at source. It found direction already recorded that neither advocate nor the lead had applied to the choice, and three wrong claims the leaning rested on. The lead's leaning had survived two advocates and fell to this | A lens cast against one side finds what cuts against that side: nine findings toward evolution, three toward reconstruction, by its own count. A verifier then found a decided text it had not cited, which cuts the other way. The procedure says nothing on a lens that is cast to argue, on casting a second one the opposite way, or on searching recorded direction without a position steering the search |
| None; the squad procedure's verifier role | Two delegates over the finished pages: quotations, statements of standing and numbers against primary sources | Eight errors that would have changed a reader's conclusion and about thirty on details, on pages already reviewed twice. The most consequential: a reading presented as Decided, and a passage marked corrected that was still wrong | Each sampled about 100 claims of several hundred, and neither re-ran an experiment. What a verifier is not asked to check stays unchecked |

What this adds to the candidates in section 4: it strengthens C14 (a claim's cause, standing or
source is checked separately from its effect before it is passed on), and it suggests one more
adaptation of the squad procedure, not proposed as a new artefact: where a lens is cast to argue one
way, say so in its output, count its findings by direction, and have recorded direction searched by
someone who holds no position.

## 4. Recommendations

### 4.1 Candidates

C1 to C13 are the inventory's, with its argument against each. C14 to C17
come from the application. "After application" says whether practice
strengthened a candidate, weakened it or left it untouched, and why (P numbers
are rows of [section 3.1](#31-the-practice-log)). The Architect and the Open
Packs owners decide; nothing here is approved.

| # | Verb | Candidate | Argument against | After application |
|---|---|---|---|---|
| C1 | **Reuse** | Use dialectic-research, premortem, spike-timebox-policy, safe-to-fail-experiment, adversarial-squad-deployment and commission-by-reference unchanged during Crossroads | Reuse in one undertaking is n=1, by agents of one model family; adoption is not efficacy | **Strengthened for use, weakened for "unchanged".** Three did real work: spikes (P8), squads (P4, P5), commissioning (P2). Each showed limits that adaptation could close: C16 for spikes; for squads, producing evidence, sufficiency checks and a separate person who recounts. `safe-to-fail-experiment` added little beside the spike procedure (P9). `dialectic-research` and `premortem-risk-identification` did real work only as adapted by the brief (3.6): arrangements in place of one claim, a step for what would change the advocate's mind, and a third reader for the stop conditions |
| C2 | **Adapt** | A sibling to boundary mapping: a *guarantee envelope* (protected guarantee / negotiable behaviour / mechanism-coupled check retired with its mechanism; a named ratifier), leaving semantic compression's purpose intact | Semantic compression is coherent because behaviour is fixed; a sibling may duplicate it. "Guarantees outlive mechanisms" is a Candidate rule, and codifying it could harden it | **Strengthened as a need; the artefact itself is untried.** Three records met the gap separately. X-D: 37 of 90 sampled tests hold a sentence worth keeping in a test that must be rewritten. X-A: with the incumbent's own lifecycle read from its file, 46 of 50 failing tests were guarantees the file does not state. The places tracer improvised a guarantee trace (3.5). X-D suggests the unit: "guarantee, circumstance that broke it, boundary where it can be seen, how to break it on purpose". The named ratifier was not tried |
| C3 | **Adapt** | legacy-codebase-triage: an optional disposition overlay (the seven alternatives) beside the urgency buckets, or a pointer to a disposition tactic | Changes a coherent refactoring triage for another purpose; composition (C5) may be cleaner | **Weakened.** The triage did not fit the one tracer who tried to use it (P12), and its forensic input fails on single-commit clones (P11). Dispositions were made without it. A pointer to a disposition tactic is the more defensible half |
| C4 | **Adapt** | refactoring-strangler-fig: system-scale steps (coexistence boundary, persisted-state continuity, rollback, retirement evidence), a link to anti-corruption-layer; a counterweight in big-bang-rewrite ("a rewrite that removes the generating constraint is not this anti-pattern") | The tactic is deliberately small and code-level; system-scale content may belong in a new procedure. Amending an anti-pattern to admit rewrites may read as endorsing Option B | **Untouched.** Neither experiment ran old and new side by side for users, and nothing was retired. One thing to carry if it is taken up: X-B found that import, copy and "knowledge and tests only" are different forms of recovery, and which fits differs by part |
| C5 | **Compose** | A procedure, "evolutionary-disposition assessment": forensic audit → capability tracing → guarantee envelope with promise elicitation → test-asset triage → dialectic per option → premortem → bounded spikes → disposition record. Home: planning-analysis or architecture | Premature: ADR-0009 step 6 comes after practice, and Crossroads has not yet run it. A procedure invites checklist adherence (DIRECTIVE_056) | **Weakened as written, better informed.** The chain's first step was unusable (P11). The order that was used differs: a yardstick from journeys first, then traces, an inventory, spikes and a test sample, then advocates. The needs-first step is missing from the chain. The pieces ran separately under one lead; nobody has run them as one procedure |
| C6 | **Introduce** | A tactic for the seven dispositions, prospective criteria, prevention against repayment and the five symmetric biases, sourced to Wayfinder | The Wayfinder page is Draft and three bias meanings are "proposed"; Open Packs would carry a candidate as guidance. It could instead stay a Wayfinder page linked from a tactic | **Untouched as a pack artefact; the content was used.** The seven verbs and the five biases carried the inventory and the bias checks. Every delegate reached them by a link to Wayfinder's page. That a link sufficed is mild evidence for the alternative in the argument against |
| C7 | **Introduce** | Anti-patterns for the erosion family and a qualified-extraction tactic | Wayfinder calls them "aids to judgement, not rules for contributors"; anti-patterns tend to become review gates; "Each guardrail is itself a proxy" | **Split.** The erosion family: untouched. Qualified extraction: mildly strengthened. X-B showed that "it imports and runs" is a poor test: three parts did so and could still carry only Core's own lifecycle. Import size also misled, because it measures package layout |
| C8 | **Introduce** | A capital-inventory tactic and template (Hidden Treasure § 7's nine kinds; commission § 4's eight questions per asset) | May be one-off to Crossroads; Wayfinder's research record may be the right home until a second undertaking needs it | **Strengthened, with two amendments.** Tried on 40 assets (P17). Add the question "does the answer change with the arrangement?", and give knowledge and data questions of their own. Add a place for needs that have no asset. The argument against stands: it is one undertaking |
| C9 | **Introduce, later** | Migration and operational-continuity guidance | No concrete practice yet; overlaps Core's recovery machinery and Events' record continuity; may be execution support, not guidance | **Untouched.** No migration was practised. The inventory shows where the need lies: a reconstruction needs "a way out of the old arrangement, once" |
| C10 | **Retire or merge** | Consolidate reverse-speccing (foundation) and test-to-system-reconstruction (testing), and drop or soften their numeric targets | The packs may layer them on purpose (relations between artefacts not checked); the scores may serve some users | **Untouched on the merge.** The numeric targets look worse: a second reader left `reverse-speccing` aside because a pass over 50 to 100 tests does not fit a scope of thousands (P13) |
| C11 | **Fold, not introduce** | Route archaeology learnings to Open Packs #140, guarantee and test learnings to #445 and #434 rows 23–24, decision-point needs to #433, Mission Type needs to #412 | Folding into long-open, unassigned issues may lose them; #140 has sat at P2 since April | **Strengthened for #140, #434, #433 and #412; mildly for #445.** Section 4.4 says what each gains |
| C12 | **Defer** | No architectural-remediation Mission Type and no dedicated pack now; reassess after Crossroads and after ADR-0089's lifecycle fields, #433 and #412 land | A linear type with blocking artefacts is expressible today and would give the practice a home; deferral can become indefinite | **Strengthened,** by evidence about the carrier. See 4.2 |
| C13 | **Fix (Core)** | Core's `adversarial-squad` skill names `packs/built-in/procedures/…`; the procedure is in `foundation/procedures/` | Trivial; the skill resolves by id, so the path may be cosmetic | **Untouched.** The path is still named in the skill on the baseline. Not observed to cause a failure |
| C14 | **Adapt** | `adversarial-squad-deployment`, step "Check claims first-hand before a ruling": reproducing a blocker establishes the effect; a cause stated with it needs its own check, a control that changes one thing or a reading of the code it names. Until then it is passed on as a hypothesis. Before a claim leaves the session, someone other than its author opens its primary evidence. Point to `disciplined-defect-diagnosis` for the technique. One line in `analysis-extract-before-interpret`: a cause is an interpretation | A second reading of every claim is costly, and could become a gate or an attestation (DIRECTIVE_056). It should be limited to claims that others will act on. The errors may be one lead's habit, not a gap in guidance: the general rule to check consequential claims at source was already in this undertaking's own brief | New. Three instances in one day (3.3), one of them the costliest error seen here |
| C15 | **Adapt** | `research-citation-discipline`: a statement that something was not found says where, how and at which revision it was searched, and is not reported as "does not exist". It already asks the same of a count | Small enough to be a sentence in a brief. One instance | New. L23 in 3.3. The inventory's own "not found" statements already named their search, which cost little |
| C16 | **Adapt** | `spike-timebox-policy`: before the run, someone other than the author tries to misread the criteria; check that the outcomes exclude each other and that a result can fall outside them; name what is counted; say what to report when a criterion cannot be applied as written. For paired spikes, equal budgets and time spent, reported | Lengthens a procedure whose value is brevity. Reporting both readings, as here, may be remedy enough | New. Three of four experiments (3.4, P8) |
| C17 | **Adapt** | `test-suite-quality-assessment`: an optional question, "would this test serve another implementation?", with a seeded draw, a verdict "keep the sentence, rewrite the act" and one for tests that travel with their module, and feature files in scope. In `delete-the-assertion-not-the-test`, a note that transfer keeps the assertion and the circumstance, not the setup | "A suggestion from one use, not a tested practice" (X-D). One reader classified, with no second rating, and no test was moved to a second implementation. The procedure is maintainers' own and may be the wrong home | New. P14 to P16 |

**Why C14 to C16 are adaptations and not a new artefact.** For each, an
existing artefact already holds the neighbouring rule and would need a few
sentences (3.3, 3.4). A new "establish the cause" tactic would duplicate
`disciplined-defect-diagnosis`. Whether adaptation would have prevented the
errors is not shown: in the first case the lead applied the squad procedure's
step as written.

### 4.2 A dedicated Mission Type or pack

**What a Mission Type can express today** (observation, Charter
[`contracts/packs/schemas/mission-type.schema.json`](https://github.com/open-kitty/spec-kitty-charter/blob/e36af03d06a7ab1821002e1bf691d39cd3f0ad47/contracts/packs/schemas/mission-type.schema.json),
packs contract `0.1.0-rc.4`, and the contract-gap list of the
[experiment definitions](./probes/definitions/), gaps G1 to G15):

- **Expressible:** a linear sequence of steps, each with a role, prompt,
  guidelines, input and output artefacts that may be `blocking`, and substeps
  that delegate to existing procedures and tactics; on-demand steps; and
  `requirement_kinds` (Charter ADR-0092, accepted 20 December). That is enough
  to carry a composition of existing artefacts.
- **Not expressible:** branches and back-edges (G2: accepted in Charter
  ADR-0050, "Decided, not built"; refused by the schema), so no re-assessment
  after an experiment; a condition on a transition (G3); declared decision or
  audit points, so no Architect decision point (Open Packs #433); a binding
  from a Mission Type to its work-unit lifecycle (G1), so a lifecycle and its
  guards cannot be attached to the type's steps; a completion condition
  beyond blocking outputs (G8); the undertaking's own terminal outcomes (G7).
- **Guards.** The contract validates guard files, including asset-backed
  Python ones, and the experiment pack passed with them. But only six
  `builtin:` guards and one runtime exist (G13), nothing can bind a lifecycle
  and its guards to a Mission Type (G1), and no runner for asset-backed guards
  exists (inventory § 4: Charter ADR-0092 decision 7 defers it). In practice a
  Mission Type has no custom guards today.

None of the seven shipped Mission Types declares transitions, guards or a
lifecycle reference (inventory § 4).

**What the merged Core does with step names.** An earlier draft read this on an
unmerged branch and asked for a re-check. It is done, on the baseline
`e7ad884e`, and the carrier turns out less suitable than the contract suggests.

- **Checks come with step names.** [Read]
  [`runtime_bridge_cores.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/runtime/next/runtime_bridge_cores.py),
  `STEP_GUARDS`, has 19 step names as keys, among them `research`, `tasks`,
  `analyze`, `audit`, `design`, `generate`, `validate` and `publish`. "A guard
  applies because the Mission's definition declares its step, never because of
  the Mission Type id: a new id that declares these steps gets exactly these
  guards." So `audit` demands `gap-analysis.md`, `design` demands `plan.md`,
  `validate` demands `audit-report.md` and `publish` demands `release.md`,
  whatever the definition says.
- **This is a recorded decision, not an oversight.** The Operator answered "Key
  guards on step ids" on 20 December, and the Mission's record states the
  consequence: "any definition declaring a step named `validate`, `publish`,
  `audit` or `design` gets those steps' guards"
  ([WP07](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/kitty-specs/core-consumes-only-01MA3P9W/tasks/WP07-closed-world-definitions-and-declared-capabilities.md)).
- **An author cannot see it, and can be stuck by it.** [Run] A type with a step
  named `publish` that does not declare `release.md` stopped there, and stayed
  stopped after the file was written and committed. The same was seen with
  `design` and `plan.md`
  ([surface trace, § 5.2](./evidence/trace-surface-and-intake.md);
  [the lead's check](./probes/lead-checks/)). The reader refuses unknown fields
  and says nothing about reserved step names.
- **Two more names carry meaning.** A step called `implement` turns on the whole
  work-package mode [Run]. A Mission without work packages is refused at
  acceptance unless a step is named `review`: "The recorded runtime declares no
  review step; acceptance refused"
  ([`non_wp_runtime.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/acceptance/non_wp_runtime.py))
  [Run, for the research and retirement definitions]. It must also declare at
  least one blocking file [Read].
- **A declared requirement kind stops the definition.** [Run] The baseline
  refuses five of the six Mission Types in Open Packs v0.3.0, over the one field
  `requirement_kinds`. A remediation type that declared a "guarantee" kind would
  be refused in the same way. Follow-up work on this is under way elsewhere.

A remediation type would naturally have steps such as audit, design, validate
and perhaps publish. On this Core it would inherit another type's file checks,
and could not be accepted without a step of one particular name. The Operator's
instruction treats exactly this as "evidence for Crossroads' assessment of the
surviving execution machinery" and says "Do not introduce further Mission Type
or step-name special cases"
([commission page](./commission.md#the-operators-instruction-on-the-first-findings-as-relayed)).
Choosing step names to avoid the checks, or adding one to satisfy acceptance,
would write the incumbent's vocabulary into the practice. This page does not
propose it. It is the strongest reason in this record to defer a Mission Type.

**The conflict of instrument and subject.** Any Mission Type would be run by
the very Core under assessment. For Crossroads that is a conflict: the
instrument would be the subject.

**What practice showed.** This undertaking itself ran as a Governed Operation
(Op `01MACCRNWXPS3JFGQ6CJFWN1XG`, opened with the released CLI's `dispatch`; its
record is `kitty-ops/01MACCRNWXPS3JFGQ6CJFWN1XG.jsonl` in this repository) with
procedures, not as a Mission: orientation, commissioning by reference,
squad deployment and timeboxed spikes carried it (P1, P2, P4, P5, P8). Its
course was also changed three times by outside decisions: the Architect's
dispositions, the extension and the Operator's instruction. The contract has no
declared decision point for that (#433). The [recorded-use](./evidence/recorded-use.md) and
[journeys](./evidence/journeys.md) evidence points the same way for research
work generally: "Every recorded instance carried its progression in procedures
and dispositions" ([needs, U-10](./needs-and-definition-semantics.md)). A form
of practice that needed no Mission Type here is weak evidence that one is
needed (interpretation).

**The research session's recommendation.** Unchanged in direction, with more
behind it for the Mission Type. Defer a Mission Type and a dedicated pack
(C12). Route findings into the existing Open Packs issues (C11). Reassess when
Crossroads has finished, when ADR-0089's lifecycle fields, #433 (decision
points) and #412 (semantics Core infers from names) have landed, and when it is
settled whether a definition's step names should go on deciding what Core
checks. That last is the Operator's recorded decision, and this page does not
ask to reopen it. The step-name
evidence concerns the Mission Type only; it says nothing against a pack.

**The case for the alternative.** A linear Mission Type with blocking
artefacts and delegating substeps is expressible today. It would give the
practice one findable home, make the composition in C5 runnable, and give
#433 and #412 a concrete second user. A dedicated pack could carry the
tactics, anti-patterns and template proposed in C6 to C8 together, and could
be authored without a Mission Type at all. The step-name checks are a property
of one Core revision, and a type whose steps carry other names is not caught by
them, although acceptance still asks for `review`. Deferral without a date can become
indefinite. As the addendum puts it: "A dedicated pack is a possible outcome,
not a predetermined requirement."

### 4.3 How a proposal should land, if one is made

The inventory's reading of ADR-0009 (interpretation): the addendum's "practise
before formalising" is ADR-0009's steps 3 to 5 applied to remediation, and its
step 6 says where distilled practice goes. ADR-0009 also forbids reading the
pattern as a mandatory phase or a directive. So any Open Packs proposal from
Crossroads would land as tactics, procedures or anti-patterns (advice), not
directives, and only after practice has been observed. Practice has now been
observed once, by one group of agents: enough to say what an adaptation should
address, and not enough to show that it helps. This also fits the Architect's words as relayed: "not a request for a new
methodology, domain model or compulsory assessment framework."

### 4.4 Routing

Proposed authoring work goes to the **Open Packs owners**: the repository's
`.github/CODEOWNERS` at `d62f6a7` assigns every path to one maintainer. None of
the issues below has an assignee. The instrument gap (section 3.2) is a Core
and qualification observation, not an Open Packs one. C13 is Core's. C14 to C17
touch four packs: foundation, planning-analysis, writing and
spec-kitty-internal.

| Issue | What it is | Relation to these findings | What application adds |
|---|---|---|---|
| open-packs #140 | Brownfield investigation skill: layered investigation, inferred-until-validated findings (open, P2, unassigned) | **Fold-in** for capability archaeology; legacy-codebase-triage already defers to it | **Strengthened.** History recipes fail on shallow clones; tracing a journey and a guarantee was improvised; event logs and run records are a further source of evidence (P11, P12, 3.5) |
| open-packs #445 | Common Ground research implications: amend DIRECTIVE_041, 054, 044, 056 and others (open) | **Overlap** with guarantee preservation and liability removal; add evidence, do not duplicate | **Mildly strengthened.** For DIRECTIVE_041: it does not say that tests can end with their mechanism (P16). For DIRECTIVE_056: its relation to DIRECTIVE_043 is worth a cross-reference (2.3). |
| open-packs #434 | 29 needs relocated from Core, "need to weigh, not a commitment"; row 1 points to #140; rows 23–24 on honest tests (open) | **Fold-in** for archaeology and test-asset findings | **Strengthened,** rows 23–24: X-D's planted breaks found one vacuous test and one that watches a call, in eight; and C17 |
| open-packs #433 | Whether a Mission Type can declare decision or audit points (open, research task) | **Direct**: a remediation type needs Architect decision points; Crossroads' practice is evidence for it | **Strengthened,** as a concrete case: three outside decisions changed this undertaking's course while it ran (4.2) |
| open-packs #412 | Mission-type definitions to declare semantics Core infers from names (open) | **Collision**: any new Mission Type depends on its items 3 and 5; propose nothing that pre-empts them | **Strengthened.** 19 step names carry file checks; `implement` and `review` carry more (4.2). The strongest evidence here for declaring such semantics |
| open-packs #443 | Declare `requirement_kinds` on the shipped Mission Types (open) | A "guarantee" requirement kind would fold in here | v0.3.0 declares them on five types (read at the tag), and the baseline refuses all five [Run]. Whether the issue is now closed was not checked |
| open-packs #377 | DIRECTIVE_056: tighten scope, add a non-attestation criterion (open) | Constrains any remediation guidance | Untouched. It limits C14: no attestation that a claim was checked |
| open-packs #427 | The research Mission Type ships templates its graph does not link (open) | Relevant if a remediation type is derived from research | Untouched |

**Caveat.** The issue texts were read through a summarising web fetch on
21 December 2026; quotations from issues are second-hand. They could not be
re-checked for this update, because the repository's issues are not reachable
from this session, so their present state is unknown. Not read: Charter #157 (trust for pack code), Core
#8379 (asset runner), Core #665 and #666 directly, and the second and later
pages of the Open Packs issue list.

**Nothing here is published, and nothing is a release prerequisite.** The
addendum "authorises investigation and recommendations. It does not authorise
publishing new artefacts or introduce additional 4.0.0 release prerequisites."

## For the Architect and the Open Packs owners

- Whether to defer a remediation Mission Type and pack (C12), or to have one
  authored now as a linear composition (the alternative in 4.2).
- Which of C6 to C8 should live in Open Packs and which should stay in
  Wayfinder, given that their sources are Draft or Candidate.
- Which of the small adaptations C14 to C17 are worth making after one
  undertaking, and which should wait for a second.
- Whether the formulation of the term now in Wayfinder's context record is the
  "fuller formulation" meant, so that Common Ground can hold one entry.

## Bias check and limits

From the inventory, kept as written in substance:

- **Toward "gap" and introducing (novelty, and the researcher's role):**
  composition may be under-credited; most needs are reachable by combining
  existing artefacts with a clear reframing.
- **Toward reuse (status quo):** many artefacts were judged "partial" on
  reading alone; practice may show them adequate, or useless.
- **Confirmation:** the addendum's nine areas shaped what was looked for;
  areas it does not name (governance and coordination practices, Hidden
  Treasure § 7's last item) got less attention.

Added for section 3: every entry is a self-report by an agent of the same
model family as the lead, about guidance it chose or was handed. Favourable
entries may reflect familiarity with the guidance's style rather than its
benefit; unfavourable ones may reflect a task the artefact was never written
for. Neither counts as an evaluation. The lead's errors are recorded by the lead,
and only those that somebody caught are there. C14 to C17 follow from the most
recent and most striking events of one day, which is where recency bias would
push; that C12 is strengthened agrees with what this page already recommended,
which is where confirmation bias would.

**Not done.** No artefact was evaluated against an alternative; relations
between artefacts (the doctrine graph's edges) were not checked; the published
catalogue site was not fetched; about 140 artefacts were judged by name;
Charter ADR-0050's later decisions were read only in part. The profile texts RC9
served were not compared with `d62f6a7`. The search for existing artefacts on
cause and on failed searches was a text search of `packs/` at `d62f6a7`,
followed by reading the artefacts it found; differently worded material may have
been missed. For this update, the step table, the acceptance check, the ruling's
text and the `upgrade --dry-run` transcript were read at source. The other
statements about runs rest on the delegates' records.

## Sources

- [Open Packs inventory](./evidence/open-packs-inventory.md) (the findings of sections 1, 2 and 4).
- The lead's [practice log](./probes/practice-log.txt), entries 1–25, and the artefact notes in
  [prior art](./evidence/prior-art.md),
  [orchestration](./evidence/orchestration.md),
  [supplying side](./evidence/supplying-side.md),
  [RC9 journeys](./evidence/rc9-journeys.md),
  [journeys](./evidence/journeys.md),
  [recorded use](./evidence/recorded-use.md),
  [opposed review](./evidence/yardstick-opposed-review.md),
  [X-A](./evidence/x-a-record.md), [X-B](./evidence/x-b-record.md),
  [X-D](./evidence/x-d-record.md) and the four traces of the merged Core
  ([surface](./evidence/trace-surface-and-intake.md),
  [progression](./evidence/trace-progression-and-lifecycle.md),
  [state](./evidence/trace-state-events-recovery.md),
  [places](./evidence/trace-places-landing-composition.md)).
- [Capital inventory](./capital-inventory.md), [experiments](./experiments.md) and
  [surviving implementation](./surviving-implementation.md).
- [Experiment definitions and contract gaps](./probes/definitions/).
- Open Packs `d62f6a765c7a60f15ab2d0adab1b1b80b43ce98f`: `packs/*/pack.yaml`;
  artefacts at the paths given in section 1.2.
- Charter `e36af03d06a7ab1821002e1bf691d39cd3f0ad47`: `contracts/packs/schemas/mission-type.schema.json`.
- Core `e7ad884e81fc68688d7131fc9a81c4669f154c2f`: `src/runtime/next/runtime_bridge_cores.py`, `STEP_GUARDS`;
  `src/specify_cli/acceptance/non_wp_runtime.py`; `src/specify_cli/consolidation/preflight.py`, `_enters_lane`;
  the WP07 file of `kitty-specs/core-consumes-only-01MA3P9W/`.
- Wayfinder: [evolutionary assessment](../../handbook/evolutionary-assessment.md),
  [failure patterns](../../handbook/failure-patterns.md),
  [assurance](../../architecture/assurance.md#guarantees-outlive-mechanisms),
  [discover before building](../../handbook/discover-before-building.md),
  [ADR-0009](../../adr/0009-discover-the-operational-capability-before-its-software-realisation.md),
  [Hidden Treasure commission](../../context/architect-direction-2026-12-11-hidden-treasure.md),
  [Common Ground](../common-ground/README.md),
  [research programme](../../plans/research-programme.md).
