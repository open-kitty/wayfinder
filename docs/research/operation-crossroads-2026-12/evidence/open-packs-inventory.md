---
okf_version: "0.2"
title: "Operation Crossroads, evidence: Open Packs inventory for remediation practices"
description: "A delegate's inventory of Open Packs artefacts against nine areas of remediation practice, with coverage and candidate recommendations. Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, crossroads, open-packs, remediation, inventory]
related:
  - research/operation-crossroads-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the Operation
> Crossroads research session, on the addendum's inventory and mapping (profile `researcher-robbie`; a top-tier model
> of the lead's own model family), 21 December 2026. Its text is unchanged; only the front matter and this note are
> added. The delegate was started by the session's lead with a written brief. It shares
> the lead's harness and brief, not its context or conclusions. It is not independent
> corroboration, and nothing in it is decided.
>
> Paths that begin `/tmp/claude-0/s/766853066813/scratchpad/crossroads/` are the
> research session's scratch space, which no longer exists. What was kept from it is in
> this record: `prep/` and `u1/` records are the pages of this folder, and `definitions/`,
> `x-b/`, `x-c/`, `journeys/` and `u1/mining/` are under [probes](../probes/); transcripts,
> logs and files from directories named `out` are in an archive there, and the traces'
> scratch files in a second. Paths that
> begin `/home/user/` are the session's read-only checkouts of the repositories, at the
> revisions each record names.
>
> **Names replaced.** Wayfinder records name roles, not people. Two account names in this
> record are replaced by roles (the Open Packs owner; another contributor). Nothing else
> was changed.

# Crossroads prep 02 — Open Packs inventory for Capital-Preserving Remediation

Delegate: researcher (profile `researcher-robbie` applied; `doctrine-daphne` read as the
authoring curator's lens for judging artefact kind and overlap). Addendum sections 1, 2 and 4.
Investigation only. Nothing here is a decision, a publication or a release prerequisite.

Revisions read: Wayfinder `d01c443` (branch `research/operation-crossroads`); Open Packs
`d62f6a7`; Charter `e36af03`; Core main `eacde182`; Core Saving Grace branch `47def1b9`
(in flight, not the baseline). Issues read by web fetch on 21 December 2026, through a
summarising fetch tool (so quotations from issues are second-hand: check before citing).

Labels: **[O]** observation at source, **[I]** my interpretation, **[H]** unsourced hypothesis.

---

## 1. Defining statements and their standing

### 1.1 "Capital-Preserving Remediation"

**[O] The phrase does not occur anywhere in Wayfinder at `d01c443`** (`grep -rni
"capital.preserv"` over `docs/`, and `git log --all -S"Capital-Preserving"` over the
branches present: no hits). It does not occur in Open Packs `d62f6a7` or Charter `e36af03`
either. Its first appearance I can find is the addendum itself (relayed, not first-hand).
So there is no definition to quote; there is a body of direction that the phrase appears to
name. The closest defining statements, with standing:

| Statement | Source | Standing |
|---|---|---|
| "The value of an existing asset is not determined by the effort already invested in producing it. Distinguish the value of the underlying knowledge, purpose and guarantees from the value of retaining its current implementation. Conversely, do not recommend replacement merely because an existing implementation is unfamiliar, imperfect or historically complicated." | `docs/context/architect-direction-2026-12-11-hidden-treasure.md` § "7. Preserve and identify valuable capital" | Architect's commission (source record; not a ratification) |
| The nine kinds of capital: "Sound original conceptual models. Useful domain distinctions. Established collaboration semantics. Architectural rationale and historical learning. Proven integrity and recovery mechanisms. Meaningful verification assets. Reusable operational capabilities. Useful interfaces and integration mechanisms. Effective governance and coordination practices." | same, § 7 | same |
| "Preserve intellectual capital and meaningful guarantees, not historical API shape." | `docs/context/design-transfer-2026-12-12-knowledge-composition-and-delegated-judgement.md` (line ~68) | Design transfer (source record) |
| "Preserve the intellectual capital. Remove the obsolete obligations." | `docs/context/architect-commission-2026-12-19-clear-bearings.md` (last line) | Operator commission, relayed |
| "Preserve its intellectual capital, intended capabilities, known limitations and useful examples through existing records and source history … Do not retain thousands of lines of obsolete implementation merely because the successor has not yet been built." | `docs/context/architect-disposition-2026-12-20-forward-bearings.md` § "4. Interview-assisted establishment" | Operator/Architect disposition, relayed |
| "Preserve the guarantee, not the … implementation"; "avoid implementing Wayfinder with a crowbar" | `docs/plans/research-programme.md` § Operation Legacy (transfer archive) | Legacy's purpose, as recorded; Draft page |
| "A guarantee is protected at a stable boundary before the structure behind it is replaced. Tests and checks that are coupled to a mechanism are retired together with that mechanism. A replacement is not required to keep the old internal tests passing unchanged." | `docs/architecture/assurance.md` § "Guarantees outlive mechanisms" | **Decided** in direction ("Preserve the purpose. Reconsider the machinery."); the working rule is **Candidate** |
| "Spent cost is not future value … Historical expenditure is sunk; reusable knowledge and capabilities have prospective value." | `docs/handbook/evolutionary-assessment.md` § Seven alternatives | Architect direction (8 Dec) quoted; page Draft, rest "proposed interpretation" |
| "Engineering capital to keep … *read as guarantees, not mechanisms* (Keystone D8): 'Preserve operational integrity, recorded-definition continuity and relevant governance obligations.'" | `docs/plans/roadmap.md` (line ~481) | Keystone disposition D8 as recorded on the roadmap |

**[I]** Read together: Capital-Preserving Remediation is remediation that (a) recovers
knowledge, purpose, guarantees and reusable assets independently of where they are
implemented, (b) treats spent cost as context, never as a reason to keep, (c) protects
guarantees at stable boundaries and lets mechanism-coupled checks retire with their
mechanism, and (d) removes obsolete obligations rather than compensating for them. The
lead should not quote the phrase as a Wayfinder term; it is the addendum's.

### 1.2 "Agentic Reasoning Scaffold"

| Statement | Source | Standing |
|---|---|---|
| "Open Kitty recommends the following evolutionary approach, the operational variation of the Agentic Reasoning Scaffold, as architectural practice, under the principle 'Discover the operational capability before committing to its software realisation.'" Seven steps: identify the capability; give an agent lightweight guidance; exercise it on actual work; capture observations, interventions, failure modes; refine; "Distil useful operational knowledge into procedures, collaboration contracts, toolguides and decision boundaries"; "Where justified, extract … into deterministic software or establish another durable realisation." | `docs/adr/0009-discover-the-operational-capability-before-its-software-realisation.md` § Decision | **Accepted** 2026-12-18 by the Architect |
| "Step 7 is a contextual architectural decision, 'not a mandatory transition to software or a numerical maturity threshold' … 'Retaining the agentic realisation is legitimate. Understanding permits automation; it does not oblige it.'" and "Recommended practice, not a mandatory development lifecycle. This decision adds no directive, no enforcement mechanism and no mandatory lifecycle phase." | same | Accepted |
| Glossary: "As relayed, the Agentic Reasoning Scaffold (24 February 2026) is a temporary, instrumented reasoning layer that executes ambiguous logic under Human-in-Charge oversight, extracts what is understood into deterministic implementations and is eventually retired." Either name (or "agentic proxy") may be used. | `docs/context/glossary.md` (line ~592) | Glossary; original artefact unverified ("do not commission further archaeology", Living Blueprint confirmation) |
| Handbook page "Discover the capability before building it": the principle and steps quoted from the commission; "Everything else here was written by the session … It stays **Candidate**." Evidence "from one environment over about two days". | `docs/handbook/discover-before-building.md` | Candidate |
| "'Provisional' is a misnomer for the interview itself … The scaffold is sound as a way to *learn how* to help a team. It should not be presented as a stage that will retire." | `docs/research/establishment-by-interview-2026-12/README.md` § 6 "Opposed lens" | Research evidence (Draft) |

**[I] Consequence for this addendum.** ADR-0009 step 6 names *where* distilled practice goes
("procedures, collaboration contracts, toolguides and decision boundaries"), and the
addendum's "practise before formalising" is ADR-0009 steps 3–5 applied to remediation.
ADR-0009 also forbids reading it as a mandatory phase or a directive. Any Open Packs proposal
from Crossroads should therefore land as tactics/procedures (advice), not directives, and
only after the practice is observed (one undertaking is n=1).

### 1.3 Wayfinder's own evolutionary-assessment guidance (what Open Packs would be measured against)

All Draft or Candidate pages except where noted.

- `handbook/evolutionary-assessment.md`: seven distinctions (problem domain → deployed
  service); "a capability need not mean new software"; **seven alternatives** (retain, adapt,
  compose, extract, replace, introduce, retire), "Neither preservation nor replacement is
  presumed"; criteria (prospective utility, transition cost, operational risk, maintenance
  obligations, preserved guarantees, ongoing production of liabilities); "Spent cost is not
  future value"; "Prevention and repayment are separate decisions"; **five biases checked
  symmetrically** (sunk-cost, recency, confirmation, novelty, status quo; the last three
  definitions "proposed here"); counters (longitudinal and stable-subsystem evidence,
  counterexamples, "No arbitrary quantitative penalties"); Rewrite Death Spiral (Architect-
  endorsed candidate anti-pattern).
- `handbook/failure-patterns.md`: Historical Calcification (Architect direction to include;
  causal model candidate); **erosion while structure changes** — facade laundering,
  extraction theatre, shared-kernel dumping, compatibility sediment, duplicated contracts,
  test weakening, mission-local optimisation ("candidates … aids to judgement, not rules for
  contributors"); **three guardrails** (no new erosion; baseline and ratchet; qualified
  extraction: "builds, tests and installs alone, nothing it left behind is depended on in
  reverse, its public interfaces are explicit, a consumer other than its origin uses it, and
  it can be replaced"); "Each guardrail is itself a proxy"; three fidelities; signs to
  recognise; then "consider the seven alternatives". "The direction attaches no census, gate,
  checklist, deletion target or production mechanism to this pattern."
- `plans/research-programme.md`: mechanisms table (entanglement, Compensatory Complexity
  Accumulation, Structural Ossification, Assurance Debt, Repair Treadmill, Rewrite Death
  Spiral …, all hypotheses or working vocabulary); **Constraint Removal Before
  Compensation** ("investigate removing or relocating the generating constraint before adding
  another corrective layer"); intervention horizons U0–U4 and the three tracks ("A prevent
  new liabilities, B stabilise Legacy, C selective simplification only where justified";
  selective simplification asks for "intended guarantee, actual protective value, equivalent
  checks, burden, risk, smallest reversible change and regression evidence"). "These tracks
  are the qualification function's, not Wayfinder's."
- `handbook/discover-before-building.md`: see 1.2.

---

## 2. Referenced inventory

### 2.1 Pack identity (as each `packs/<dir>/pack.yaml` states it at `d62f6a7`)

Identity and version live only in `pack.yaml` (`pack_id` ULID, `pack_version`, `name`,
`pack_level`). `pack-manifest.yaml` carries a `manifest_hash` and per-constituent
`content_hash`es; `packs/<dir>.source.yaml` carries a tree digest; neither restates id or
version **[O]**. Individual artefacts carry no version; an artefact's version is its pack's.
`charter.lock.yaml` pins Charter `service-v0.1.0-rc.7` (commit `40c66b7e…`, packs contract
`contract-packs-v0.1.0-rc.4`), moved by PR #446 (merged as `d62f6a7`).

| Dir | `name` | `pack_id` | `pack_version` | Level | Relevant here |
|---|---|---|---|---|---|
| foundation | foundation | 01M75HSYR9S9KPA372PHGT0EX3 | 3.14.0 | built-in | yes, most |
| planning-analysis | planning-analysis | 01M75PCTEKGDXQW59TGSFQQ9QT | 3.14.0 | built-in | yes |
| architecture | architecture | 01M75PCTDT75M19ZMXHRES4CSJ | 3.14.0 | built-in | yes |
| refactoring | refactoring | 01M75PCTD0V3AFZA9EAXDJ894D | 3.14.0 | built-in | yes |
| testing | testing | 01M75PCTC6HS38NX8HJGT26VTP | 3.14.0 | built-in | yes |
| writing | writing | 01M75HSYS69RYRFPB4WCC5AC9D | 3.14.0 | built-in | marginal |
| built-in | built-in | 01ARWG13C000000000000000FG | 5.14.0 | built-in (distribution pack over the six above, exact pins) | — |
| internal | **spec-kitty-internal** | 01M4P01D5TWB5FKZGNNQG3943R | 5.0.1 | org | yes (Core-team practice; Core no longer loads it, per #434) |
| qa | **quality-assurance** | 01M6MF4FV4AMQF4RC8CY6JNESX | 5.3.1 | org | yes |
| pack-authoring | pack-authoring | 01M75PCTG46SQ9VA5NQF8ZZ2AG | 1.5.2 | org | marginal (guidance migration) |
| event-driven | event-driven | 01M6MF4FV4FEBPHD67V9PECGTD | 4.1.0 | org | no |
| spdd | spdd | 01M6Y9ACNAAD96XPNQS0XWP2FF | 3.2.0 | org | no |
| cave-kitty | cave-kitty | 01M6MF4FV4S40ZJ44AZFDVTH1F | 2.5.1 | org | no |
| python / javascript / java / drupal | as dir | 01M75PCTGWP7QYGK1DGE24WTKC / 01M75PCTHM1FQY6DY3ASNNGREB / 01M75PCTK534T6D38GECDYXYG0 / 01M75PCTJCYC7R2WD6M8KBJ4ZK | 3.0.0 each | org | no |
| go / rust | as dir | 01M75J18RTS91ZFEQBKBHSS4GX / 01M75J18PY5RDV7FM3F8K03PCN | 2.0.0 each | org | no |

Two names differ from their directory (`internal` → `spec-kitty-internal`, `qa` →
`quality-assurance`); cite by `name` and `pack_id`. Published catalogue: the README links
`https://open-kitty.github.io/open-packs/packs/`, generated from `docs/packs/*.md` (not fetched;
`docs/packs/` read on disk). `docs/packs/catalog-proposal.md` is marked "Proposal, not a
materialized catalog"; it has no remediation or legacy pack in it **[O]**.

**Instrument caveat [O].** The RC9 CLI does not serve the whole of `d62f6a7`.
`spec-kitty charter context --include …` resolved `legacy-codebase-triage`,
`forensic-repository-audit`, `refactoring-strangler-fig`, `brownfield-onboarding` and
`semantic-compression-behavioral-boundary-mapping`, but **refused** `rehydrate-an-undertaking`,
`orient-on-entering-work` (both added by #425, Dec 2026) and `project-evolution-postmortem`
(internal pack): "No procedure found for selector". Anything newer than RC9's bundled offering,
and the whole internal pack, must be read at source. Run, not just read.

### 2.2 Artefacts

Applicability scale: **direct** (written for, or applies unchanged to, assessing/remediating a
whole system); **partial** (useful at system level with reframing or as one input);
**narrow** (written for a module, a change, a defect, a test file or a tracker); **name-only**
(the name suggests remediation, the contents do not reach it). Paths are under
`open-packs/packs/`. Pack versions as in 2.1.

| Pack (ver) | Kind | Id | Path | What it actually instructs | Applicability |
|---|---|---|---|---|---|
| planning-analysis 3.14.0 | procedure | legacy-codebase-triage | planning-analysis/procedures/legacy-codebase-triage.procedure.yaml | Entry: brownfield engagement with no trustworthy architectural map, or an audit request. Run forensic audit, intersect churn/bug/complexity, optional strategic-domain overlay, optional security probe, bucket by Eisenhower into fix-this-week / quarter / don't-worry / parallelisable; human review; exit: accepted triage report. Notes: "not the brownfield-investigation skill (#665/#666)". | **partial**: system-wide evidence pass, but its output is a refactoring-investment plan, not dispositions; buckets are urgency, not retain/replace. "Generic subdomains may be candidates for replacement with off-the-shelf alternatives" is the only replacement thought. |
| foundation 3.14.0 | tactic | forensic-repository-audit | foundation/tactics/analysis/forensic-repository-audit.tactic.yaml | git-history recipes: exclusion list, churn, bus factor, bug hotspots, velocity, firefighting, complexity overlay, multi-window refactor-candidate list; report findings as questions, "not a verdict". Strong failure modes (squash-merge, commit-message dependency, rename following). | **partial**: good archaeology input; measures change cost, not capability or guarantee. Squash-merge caveat bites in Core. |
| planning-analysis 3.14.0 | paradigm | brownfield-onboarding | planning-analysis/paradigms/brownfield-onboarding.paradigm.yaml | "Legacy code is the durable record of constraints, edge cases, and prior decisions the team has already paid for"; understand before change; several lenses; "Document and transfer, then refactor"; "Respect without inertia … difficulty alone is not a reason to leave something unchanged." | **partial→direct** as a stance; closest pack statement of capital preservation. But "already paid for" leans toward retention; no counterweight for spent cost or replacement. |
| planning-analysis 3.14.0 | procedure | situational-assessment | planning-analysis/procedures/situational-assessment.procedure.yaml | Before a significant decision: System Context Canvas, stakeholder validation, problem decomposition, pre-design experiments, Lightweight Prestudy with considered approaches and trade-offs. | **partial**: right altitude (whole initiative); generic, no notion of existing assets or dispositions. |
| planning-analysis 3.14.0 | procedure | spike-timebox-policy | planning-analysis/procedures/spike-timebox-policy.procedure.yaml | Written hypothesis, fixed budget, exit criteria (confirm/refute/inconclusive) before start, decide-or-abandon, record. | **direct** for commission §6 "small, isolated technical experiments". |
| planning-analysis 3.14.0 | procedure | domain-aware-decision-interview | planning-analysis/procedures/domain-aware-decision-interview.procedure.yaml | One-question-at-a-time interview against glossary/ADRs/code to resolve a plan's decision tree. | **narrow** (one plan); usable for Architect questions. |
| planning-analysis 3.14.0 | tactic | analysis-extract-before-interpret | planning-analysis/tactics/analysis/analysis-extract-before-interpret.tactic.yaml | Extract verbatim, stop, then interpret separately. | **direct** as evidence discipline (matches Wayfinder's observation/interpretation split). |
| planning-analysis 3.14.0 | anti-patterns | substituting-triage-for-deeper-investigation; treating-triage-as-a-verdict; rationalised-outcome; budgetless-spike | planning-analysis/anti_patterns/ | Triage is a first pass, not a verdict; spikes need exit criteria and a budget. | partial (guard rails for the above) |
| foundation 3.14.0 | tactic | reverse-speccing | foundation/tactics/analysis/reverse-speccing.tactic.yaml | Reconstruct a system from its tests alone (scope "a cohesive module … with 50-100 tests"), compare with ground truth, classify gaps; scoring thresholds (behavioural ≥90% etc.). | **partial**: valuable for "what do Core's tests actually guarantee", but scoped to one module and carries numeric targets (tension with DIRECTIVE_056). Near-duplicate of testing's test-to-system-reconstruction. |
| testing 3.14.0 | tactic | test-to-system-reconstruction | testing/tactics/testing/test-to-system-reconstruction.tactic.yaml | Same dual-agent reconstruction with the same weighted score. | partial; **duplicate** of reverse-speccing |
| foundation 3.14.0 | tactic | dialectic-research | foundation/tactics/analysis/dialectic-research.tactic.yaml | Frame one falsifiable claim; two independent investigators FOR and AGAINST; steelman both; reconcile; record revised position. | **direct** for "credible arguments for both evolutionary paths" and the symmetric bias check. |
| foundation 3.14.0 | tactic | premortem-risk-identification | foundation/tactics/analysis/premortem-risk-identification.tactic.yaml | Assume the plan failed; list, rate, prioritise, mitigate, monitor. | **direct** per option (A and B). |
| foundation 3.14.0 | tactic | safe-to-fail-experiment | foundation/tactics/analysis/safe-to-fail-experiment.tactic.yaml | Hypothesis, timebox, isolate, guardrails, share negative results. Framed for learning/skill development. | partial (pairs with spike-timebox-policy) |
| foundation 3.14.0 | tactic | split-brain-authority-detection | foundation/tactics/analysis/split-brain-authority-detection.tactic.yaml | Runtime distributed-systems detective: define authority scope for a fact, monotonic epochs/fencing tokens, single active authority, external probes, inject disagreement, diff durable vs reported truth. | **partial**: a lens for duplicated transition semantics between Core and Events (commission §5C), but written for nodes/stores/regions, not for design-level authority. |
| foundation 3.14.0 | tactic | product-coherence-review | foundation/tactics/analysis/product-coherence-review.tactic.yaml | Review a Mission plan against creation intent: drift, smallest valuable slice, overbuild, lost scenarios; one recommendation. | **narrow** (a Mission plan); could check Option B's "smaller successor" for overbuild. |
| foundation 3.14.0 | tactic | bounded-context-identification | foundation/tactics/analysis/bounded-context-identification.tactic.yaml | Find language divergence, draw boundaries, define integration, enforce in code. | partial (capability/boundary mapping) |
| foundation 3.14.0 | tactic | problem-decomposition; deepening-opportunity-assessment | foundation/tactics/architecture/ | Decompose a problem into sub-problems; decide whether a shallow module cluster should be deepened (deletion test, real interface, seam legitimacy). | partial / narrow |
| foundation 3.14.0 | tactic | stopping-conditions | foundation/tactics/stopping-conditions.tactic.yaml | Success criteria, warning signals, hard limits "protecting against over-investment and sunk-cost fallacy". | partial: the only pack artefact that names sunk cost; it is about stopping a pursuit, not valuing an asset. |
| foundation 3.14.0 | tactic | frozen-baseline-shrink-only-ratchet ("Frozen-Baseline Growth Cap") | foundation/tactics/frozen-baseline-shrink-only-ratchet.tactic.yaml | Committed baseline count; CI fails on growth; raise only with recorded reason; say how a debt list ends. | **direct** counterpart of Wayfinder's "baseline and ratchet" guardrail (and refined by internal `spec-kitty-ratchet-cost`). |
| foundation 3.14.0 | tactic | canonical-source-unification (+ DIRECTIVE_044, procedure canonical-source-discipline) | foundation/tactics/canonical-source-unification.tactic.yaml | Resolve a split-brain surface by routing all traffic through one canonical surface; refuse parity; gate; retire the copy. | partial: matches "duplicated contracts"; scoped to templates/skills/commands and code surfaces. |
| foundation 3.14.0 | procedure | tech-debt-point-cut-triage | foundation/procedures/tech-debt-point-cut-triage.procedure.yaml | At a Mission's planning point-cut, triage debt in the diff surface: fold or file. | **narrow / name-only** (one Mission's diff surface) |
| foundation 3.14.0 | procedure | durable-fix-investigation (+ DIRECTIVE_052) | foundation/procedures/durable-fix-investigation.procedure.yaml | Before a fix: similar tickets, ground in current code, align with canonical architecture, propose structural remediation, escalate recurring classes. | **narrow** (one defect); its "structural remediation" is a defect-class fix. Embodies Constraint Removal Before Compensation at defect scale. |
| foundation 3.14.0 | procedure | five-paradigm-structural-intervention (+ DIRECTIVE_040, tactic five-paradigm-parallel-debugging) | foundation/procedures/five-paradigm-structural-intervention.procedure.yaml | Recurring bug class → five independent diagnostic paradigms → one structural fix plan, falsified-hypothesis catalogue. | **narrow** (one recurring defect class); the method (independent lenses, falsified-hypothesis catalogue) transfers. |
| foundation 3.14.0 | procedure | defect-class-construction-gate | foundation/procedures/defect-class-construction-gate.procedure.yaml | Close a recurring defect class with a non-vacuous build gate, closed grandfather list, retire the superseded process rule. | narrow; relevant to "removal of liability-producing mechanisms" only at defect-class scale; note Wayfinder: "Each guardrail is itself a proxy". |
| foundation 3.14.0 | procedure | component-boundary-definition (+ DIRECTIVE_001) | foundation/procedures/component-boundary-definition.procedure.yaml | When a change introduces or modifies components: documented inputs/outputs/dependencies, review against existing boundaries, ADR for deviations. | narrow (per change); no extraction-qualification criteria. |
| foundation 3.14.0 | procedure | bounded-context-alignment | foundation/procedures/bounded-context-alignment.procedure.yaml | Keep code/design in its context's language; explicit translation at crossings. | narrow (per change) |
| foundation 3.14.0 | procedure | rehydrate-an-undertaking | foundation/procedures/rehydrate-an-undertaking.procedure.yaml | Resume recorded work: find records, recover purpose and commissioning guidance, done vs remaining, state assumptions, do the next small piece. **Not served by RC9.** | **narrow / name-only** for remediation (resumes an undertaking, not a system); directly useful to Crossroads' own resumption after Saving Grace lands. |
| foundation 3.14.0 | procedure | orient-on-entering-work; commission-by-reference | foundation/procedures/ | Establish undertaking/instruments/authority before acting; delegate by reference, not by retyping. **Not served by RC9.** | execution of the squad, not remediation |
| foundation 3.14.0 | procedure | adversarial-squad-deployment (Core skill `adversarial-squad`) | foundation/procedures/adversarial-squad-deployment.procedure.yaml; Core `src/charter/offering/skills/adversarial-squad/SKILL.md` | Bounded profile-loaded parallel delegates at a point-cut; structured non-fakeable output; synthesis; second opinion on divergence; check claims first-hand; disposition every finding. The Core skill is an alias that loads the procedure; its text names a stale path `packs/built-in/procedures/…` (actual: `foundation/procedures/`). | **direct** for commission §7 "architectural scrutiny"; method, not content. |
| foundation 3.14.0 | procedure | decision-record-keeping (+ tactic adr-drafting-workflow, DIRECTIVE_003) | foundation/procedures/decision-record-keeping.procedure.yaml | Record decisions, alternatives and rationale; link implementations; update superseded guidance. ADR workflow includes a trade-off matrix and premortem. | partial: a vehicle for dispositions; no disposition vocabulary. |
| foundation 3.14.0 | directive | DIRECTIVE_041 Tests as Scaffold, Not Friction (+ paradigm tests-as-scaffold-not-friction) | foundation/directives/041-tests-as-scaffold-not-friction.directive.yaml | Rules a test must meet (fail exactly when the guarded contract is violated); applies to tests touched by a change. | **partial**: the right criterion for separating verification assets from structure-pinning assertions (commission §4), but its scope is "existing tests touched by a change", not a suite-wide disposition. |
| foundation 3.14.0 | directive | DIRECTIVE_056 Purpose Before Proxy | foundation/directives/056-purpose-before-proxy.directive.yaml | "Engineering practices exist to realise benefits. Observable adherence is not a substitute"; prevails over contradicting doctrine; existing integrity protections stay. | **direct** as a constraint on any remediation pack (and on this squad's own use of artefacts). |
| foundation 3.14.0 | tactic | delete-the-assertion-not-the-test | foundation/tactics/testing/delete-the-assertion-not-the-test.tactic.yaml | Remediate a friction test: classify, mine non-obvious coverage, replace wrong/implementation-coupled assertion with a contract-pinned one, reserve deletion for zero unique coverage, record justification. | **narrow** (per test); the classification is what Crossroads needs for "valuable verification assets vs incumbent-structure assertions". It assumes the contract survives; it does not cover a mechanism being retired with its tests. |
| testing 3.14.0 | procedure | development-assist-test-cleanup | testing/procedures/development-assist-test-cleanup.procedure.yaml | At Mission wrap-up, keep/retire/split the Mission's own scaffolding tests (characterisation oracles, parity gates). | narrow (one Mission's tests) |
| testing 3.14.0 | procedure / tactic | mutation-testing-review; mutation-testing-workflow (+ directive use-mutation-testing-to-validate-test-quality) | testing/procedures/, testing/tactics/testing/ | Scope mutants to changed modules; read survivors as questions; score is a signal, not a goal. | narrow (per WP); usable to sample whether a "valuable" suite discriminates. |
| testing 3.14.0 | anti-patterns | asserting-a-refactors-structural-change; retire-coverage-disguised-as-a-duplicate; delete-a-mega-file-wholesale; stubbing-a-new-gate-out-of-an-old-harness | testing/anti_patterns/ | Don't pin restructuring; confirm the standing guard covers before deleting; split by kind. | partial (guard rails for test retirement) |
| — | (gap) | characterisation tests | — | **No dedicated artefact.** "Characterization" appears only as a step inside semantic-compression-behavioral-boundary-mapping ("Build characterization evidence"), disciplined-refactoring-cycle and glossary entries. | gap |
| refactoring 3.14.0 | tactic | refactoring-strangler-fig | refactoring/tactics/refactoring/refactoring-strangler-fig.tactic.yaml | Six one-line steps: identify behaviour, protect it with tests, build new alongside, reroute one caller/module/traffic slice at a time, verify, remove legacy path. | **partial**: the right shape for selective reconstruction, but code-level and thin; nothing on persisted state, coexistence of records, versioned contracts or rollback. |
| refactoring 3.14.0 | anti-pattern | big-bang-rewrite | refactoring/anti_patterns/big-bang-rewrite.anti-pattern.yaml | Single-step cutover "when it is too risky" instead of strangling. | **name-only** relative to Wayfinder's Rewrite Death Spiral: it is about cutover risk, not about an unchanged generating mechanism. Read naively it presumes against Option B. |
| refactoring 3.14.0 | procedure | refactoring | refactoring/procedures/refactoring.procedure.yaml | Smell → tactic → smallest steps → verify behaviour preservation → commit. Exit: "no external behavior has changed." | **narrow** (code structure) |
| refactoring 3.14.0 | paradigm + 6 tactics + profile | semantic-compression; …-behavioral-boundary-mapping, -redundancy-discovery, -dead-weight-elimination, -abstraction-extraction, -semantic-consolidation, -equivalence-verification; profile randy-reducer; Core skill spk-practice-semantic-compression | refactoring/paradigms/, refactoring/tactics/semantic-compression/ | "Behaviour is the fixed point"; map the "behavioral envelope" (sacred behaviour, negotiable internals, evidence gaps), find redundancy, prove dead weight non-observable, consolidate paths behind one owner, verify equivalence with evidence scaled to risk. Skill stop condition: "Protected behavior is unknown." | **partial, and the strongest material for guarantee preservation and liability removal.** Limit: it preserves *all observable behaviour*; capital-preserving remediation preserves *guarantees* and may deliberately drop behaviour and the tests coupled to it (assurance.md). Code-scale. |
| architecture 3.14.0 | tactic | anti-corruption-layer | architecture/tactics/architecture/anti-corruption-layer.tactic.yaml | Translate at a boundary to a legacy/foreign system; route all traffic; test both sides; "Plan for decommissioning or permanence". | partial (coexistence during reconstruction; the only artefact with a decommissioning step) |
| architecture 3.14.0 | tactics | strategic-domain-classification; context-mapping-classification; connascence-analysis; ammerse-impact-analysis; reference-architectural-patterns; bounded-context-canvas-fill | architecture/tactics/analysis/, …/architecture/ | Core/supporting/generic classification "to guide investment … build-vs-buy"; DDD context map; coupling taxonomy; seven-value impact analysis; pattern selection by scoring. | partial: lenses for architectural fitness and prospective value; none takes an existing implementation and asks retain vs replace. |
| architecture 3.14.0 | procedure | event-storming-discovery | architecture/procedures/event-storming-discovery.procedure.yaml | Discover events/commands/aggregates/boundaries from business flows, sources may include "legacy code"; domain-expert validation. | partial (domain recovery) |
| architecture 3.14.0 | profile | architect-alphonso | architecture/agent_profiles/architect-alphonso.agent.yaml | Architecture specialist profile (not opened in detail). | — |
| architecture 3.14.0 | template | user-journey-template | architecture/templates/user-journey-template.md | User-journey template (id keeps `.md`, #379). | partial: commission §3 asks to trace user journeys |
| internal 5.0.1 | procedure | project-evolution-postmortem | internal/procedures/project-evolution-postmortem.procedure.yaml | How a project moved over a window: architecture/roadmap currency, quality, bug trend, contribution distribution, velocity; parallel profile-loaded squads; attribute every figure; accuracy then terminology review. **Not served by RC9.** | **partial**: longitudinal evidence (Wayfinder's recency counter); Spec Kitty-specific; produces a report, not dispositions. |
| internal 5.0.1 | procedure | test-suite-quality-assessment | internal/procedures/test-suite-quality-assessment.procedure.yaml | Static triage ranks every test file without running tests; domain squads read top-ranked files against Test Desiderata; verdict KEEP / FIX / RETIRE (naming the covering guard) / SPLIT; verify each retirement "with a planted break". Python/pytest or Java/JUnit. | **direct** for the verification-asset question at suite scale (the only suite-wide one); internal pack, read at source. |
| internal 5.0.1 | procedure | charter-offering-scenario-extraction | internal/procedures/charter-offering-scenario-extraction.procedure.yaml | Promise-first BDD for the charter offering "ahead of the spec-kitty-charter extraction"; e2e tests read "as evidence, never as a …" spec; the suite "becomes the conformance net that survives the repo split". | **direct as a worked precedent** of guarantee preservation across an extraction; Charter-specific. |
| internal 5.0.1 | tactic | spec-kitty-ratchet-cost; spec-kitty-purpose-before-proxy | internal/tactics/ | Allowlist ratchets are priced debt; drain them; apply 056 in this team. | partial |
| qa 5.3.1 | tactic | qa-promise-elicitation | qa/tactics/qa-promise-elicitation.tactic.yaml | Build a promise set from what the product tells users (docs, help, errors, exit codes); all `candidate` until a named product authority ratifies; "Apply when a product has tests but no independent statement of what they should…" | **direct** for "preservation of meaningful behavioural guarantees": separates what is owed from what tests happen to check. |
| qa 5.3.1 | directive | QA_007 Promise Traceability | qa/directives/qa-007-promise-traceability.directive.yaml | "What the product promises decides what must be verified, not the tests that happen to exist." | direct (principle); scope is promise pages + gating scenarios in a DocKitty tree |
| qa 5.3.1 | procedures | qa-coverage-gap-analysis; qa-go-no-go-readiness-review | qa/procedures/ | Map test basis to tests, decide each gap; ISTQB-style release go/no-go against exit criteria. | partial (qualification) |
| qa 5.3.1 | Mission Type | qa | qa/missions/qa/qa.mission-type.yaml | Seven-step QA lifecycle with templates (test strategy, plan, report, promise page). | partial (qualification of a remediated system) |
| pack-authoring 1.5.2 | procedure | migrate-project-guidance-to-spec-kitty-charter | pack-authoring/procedures/ | Migrate a project's guidance into Charter packs. | **name-only** for "migration and operational continuity" |
| foundation 3.14.0 | Mission Type | research | foundation/missions/research/research.mission-type.yaml | Linear steps scoping → methodology → gathering → synthesis → output → accept (+ on-demand retrospect); source register and evidence log CSVs; substeps delegate to directives/tactics; the source-count and publication guards are Core's, not the pack's (see §4). | **partial**: the nearest Mission Type to an assessment; nothing about existing assets, options or dispositions. |
| foundation 3.14.0 | Mission Type | software-dev; plan | foundation/missions/ | Eight-step delivery; four-step planning. | narrow |
| foundation 3.14.0 | lifecycle; guards | work-package; dependency-ready, implementation-ready, spec-kitty-pre-review, review-approved, review-ref | foundation/lifecycles/, foundation/guards/ | WP state machine (planned … done/canceled) with built-in guards (`implemented_by: builtin:…`). | execution support; no remediation content |
| internal 5.0.1 | skills | semi-auto, land-pr, mission-from-issue, issue-triage, report-debrief | internal/skills/ | Core-team delivery and triage skills. | none for remediation |
| writing 3.14.0 | procedure | documentation-gap-prioritization; styleguide research-citation-discipline | writing/ | Docs gaps; citation discipline. | marginal |

Not opened (judged by listing only): the remaining 63 foundation tactics outside `analysis/`
and `architecture/`, all anti-patterns other than those named, language packs, event-driven,
spdd, cave-kitty, writing missions, toolguides. `kitty-specs/` holds 20 Missions (18
software-dev, 2 documentation), none about remediation or assessment **[O]**; `kitty-ops/`
holds Op logs and research notes on pack content (#255, #264, #265), none about remediation.

---

## 3. Coverage of the nine practice areas

Verdicts are mine **[I]**. "Wayfinder-only" lists guidance with no Open Packs counterpart and
says where I think it belongs.

### 3.1 Capability archaeology
- **Existing:** legacy-codebase-triage + forensic-repository-audit (hotspots, ownership,
  history); brownfield-onboarding (stance); event-storming-discovery; reverse-speccing;
  project-evolution-postmortem (longitudinal).
- **Verdict: needs composition and one amendment.** All existing material locates *change
  cost and risk*; none inventories *capabilities and the user journeys that exercise them*
  (commission §3: "Trace representative user journeys through the code rather than relying
  … on directory names, class names or test counts"). The forensic recipes are exactly the
  proxies the commission warns against when used alone. Open Packs #140 (brownfield
  investigation skill, open since April, P2, unassigned) asks for layered investigation with
  inferred-until-validated findings and is the natural home; legacy-codebase-triage already
  defers to it.
- **Missing:** a capability-tracing tactic (journey → entry point → code path → guarantee
  → evidence), with "read, not run" labelling.

### 3.2 Recovery of intellectual and engineering capital
- **Existing:** brownfield-onboarding ("Document and transfer, then refactor"; "Record why");
  decision-record-keeping; charter-offering-scenario-extraction (as a precedent).
- **Verdict: genuine gap.** Nothing asks Hidden Treasure §7's question: for each asset, its
  purpose, the guarantees still relevant, evidence of utility, fit, coupling, extraction
  feasibility, consequences of retirement — *independently of implementation placement*.
  Wayfinder-only: the nine kinds of capital; "Distinguish the value of the underlying
  knowledge … from the value of retaining its current implementation." **Belongs in Open
  Packs** as constructive guidance (a capital-inventory tactic and template), with the
  Architect's wording as source, once practised.

### 3.3 Comparative evolutionary assessment
- **Existing:** dialectic-research (two-sided), premortem, situational-assessment (considered
  approaches), adr-drafting-workflow (trade-off matrix), stopping-conditions (sunk cost),
  ammerse-impact-analysis, reference-architectural-patterns (scoring).
- **Verdict: compose + genuine gap.** Two-sided method exists; the **seven alternatives,
  the prospective criteria, "spent cost is not future value", prevention vs repayment and
  the five symmetric biases** exist only in Wayfinder. Belongs in Open Packs as a tactic
  (it is method a team applies), but the Wayfinder page is Draft and three bias definitions
  are "proposed": transplanting them would give a candidate the appearance of doctrine.
  Scoring tactics (AMMERSE, pattern scoring) sit uneasily with "No arbitrary quantitative
  penalties".

### 3.4 Architectural fitness and prospective value
- **Existing:** strategic-domain-classification, context-mapping-classification,
  connascence-analysis, deepening-opportunity-assessment, component-boundary-definition,
  DIRECTIVE_001, bounded-context-identification.
- **Verdict: partial — needs composition.** The lenses exist; none evaluates an *existing*
  realisation against an *intended* architecture held elsewhere. Wayfinder's seven
  distinctions (problem domain … deployed service) and "a capability need not mean new
  software" have no pack counterpart; I would **keep them in Wayfinder** (they are
  architectural method and Wayfinder's own reference) and have a pack artefact point to
  "the intended architecture the undertaking names" rather than restate it.

### 3.5 Preservation of meaningful behavioural guarantees
- **Existing:** semantic-compression-behavioral-boundary-mapping (+ equivalence verification),
  qa-promise-elicitation + QA_007, DIRECTIVE_041 and its paradigm, delete-the-assertion-not-the-test,
  test-suite-quality-assessment (internal), charter-offering-scenario-extraction (internal),
  strangler-fig step 2.
- **Verdict: largely satisfied by composition; one amendment.** The pieces are good. The gap
  is the distinction at the centre of Capital-Preserving Remediation: **guarantee vs
  behaviour vs mechanism**. Semantic compression treats all observable behaviour as sacred;
  delete-the-assertion assumes the contract persists; neither covers "tests coupled to a
  mechanism are retired together with that mechanism" (assurance.md, Candidate rule under
  Decided direction). Missing: a dedicated characterisation-testing tactic (only mentioned
  in passing). Amendment candidate: a guarantee-envelope variant of boundary mapping that
  names, per surface, *protected guarantee / negotiable behaviour / mechanism-coupled check
  to retire with it*, with an authority who ratifies the guarantee set (borrowing
  qa-promise-elicitation's ratification step).

### 3.6 Identification and removal of liability-producing mechanisms
- **Existing:** DIRECTIVE_052 + durable-fix-investigation, DIRECTIVE_040 +
  five-paradigm-structural-intervention, defect-class-construction-gate, frozen-baseline
  ratchet (+ ratchet-cost), canonical-source-unification / DIRECTIVE_044, DIRECTIVE_056,
  semantic-compression-dead-weight-elimination.
- **Verdict: partial; scale gap.** Everything here starts from a *defect* or a *split
  surface*. Wayfinder's mechanism vocabulary (Compensatory Complexity Accumulation, Repair
  Treadmill, Structural Ossification, Enforcement Complexity, Historical Calcification) and
  "Constraint Removal Before Compensation" describe system-level generating mechanisms; the
  pack has the defect-scale version only. The causal models should **stay in Wayfinder**
  (they are hypotheses under investigation). The constructive move — "before adding a
  compensating mechanism, look for the generating constraint" — is already in DIRECTIVE_056
  and 052 in substance; Open Packs #445 (Common Ground) proposes amendments to 041, 044,
  054, 056 that would extend this.

### 3.7 Selective retirement, extraction and reconstruction
- **Existing:** refactoring-strangler-fig, anti-corruption-layer, big-bang-rewrite,
  semantic-consolidation, canonical-source-unification ("Confirm the non-canonical copy is
  retired"), development-assist-test-cleanup (retire), defect-class gate ("Retire the
  superseded process rule").
- **Verdict: genuine gap at system scale.** Strangler-fig is six one-line steps at caller
  scale. Missing: Wayfinder's **qualified extraction** criteria and the **erosion family**
  (facade laundering, extraction theatre, shared-kernel dumping, compatibility sediment,
  duplicated contracts, test weakening, mission-local optimisation) — only test weakening
  has partial counterparts (retire-coverage-disguised-as-a-duplicate,
  stubbing-a-new-gate-out-of-an-old-harness). These **belong in Open Packs** as tactics and
  anti-patterns (they are constructive and tool-independent), with Wayfinder's own caveat
  carried over: "aids to judgement, not rules for contributors" and "Each guardrail is itself
  a proxy". big-bang-rewrite needs a counterweight or the Rewrite Death Spiral's framing,
  otherwise it biases toward Option A by name.

### 3.8 Migration and operational continuity
- **Existing:** essentially none. anti-corruption-layer's "Plan for decommissioning or
  permanence"; strangler-fig's rerouting; pack-authoring's guidance migration (name-only);
  split-brain-authority-detection's "migration overlap must not produce" two authorities.
- **Verdict: genuine gap.** No artefact covers continuity of recorded state across a
  replacement (existing Missions, event logs, worktrees), coexistence of old and new readers,
  version/compatibility windows, rollback, or "Accurate refusal text is not recovery"
  (Legacy). **[I]** Part of this is execution support (Core's recovery/migration machinery)
  and record continuity (Events); the constructive guidance — how to plan and evidence a
  continuity-preserving cutover — belongs in Open Packs, but I would not propose it until
  Crossroads has a concrete migration question to practise on.

### 3.9 Qualification of remediated systems
- **Existing:** qa pack (go/no-go, coverage gap, QA_007, qa Mission Type),
  semantic-compression-equivalence-verification, mutation-testing-review,
  test-and-typecheck gate, safe-to-fail/spike for bounded experiments.
- **Verdict: partial; compose.** Missing: qualification *against preserved guarantees and
  the intended architecture* rather than against the incumbent's tests (assurance.md: "A
  replacement is not required to keep the old internal tests passing unchanged"), and the
  commission's point that an adaptation experiment must show "meaningful progress towards
  the intended architecture, rather than merely showing that the existing system can be
  modified". Wayfinder-only: U0–U4 horizons and the three tracks — these are **the
  qualification function's**, not Wayfinder's and not obviously Open Packs'; route a
  question, not an artefact.

### 3.10 Summary

| Area | Verdict |
|---|---|
| Capability archaeology | compose + amend (tracing tactic missing; fold into #140) |
| Capital recovery | **gap** |
| Comparative evolutionary assessment | compose + **gap** (dispositions, criteria, biases) |
| Architectural fitness / prospective value | compose (lenses exist; intent stays in Wayfinder) |
| Guarantee preservation | compose + amend (guarantee vs behaviour vs mechanism; characterisation tests) |
| Liability-producing mechanisms | partial (defect-scale only; #445 in flight) |
| Retirement, extraction, reconstruction | **gap at system scale** (qualified extraction, erosion anti-patterns) |
| Migration and continuity | **gap** |
| Qualification of remediated systems | compose (qa pack) + gap (guarantee-based qualification) |

---

## 4. What a Mission Type can express today (evidence, not a design)

**Contract [O]** — Charter `e36af03`, `contracts/packs/schemas/mission-type.schema.json`
(packs contract `0.1.0-rc.4`, the version Open Packs pins via rc.7):
- Top level (closed, `additionalProperties: false`): `schema_version, id, title, description,
  content, requires_substantive_spec, requirement_kinds, path_conventions,
  expected_output_artifacts, steps, on_demand_steps`.
- `Step`: `id, title, description, role, model_tier, prompt_path, guidelines_path,
  expected_input_artifacts, expected_output_artifacts, substeps`. `Substep`: `id,
  description, command, inputs, delegates_to {kind, candidates}, guidance`.
- Expected artefacts may be `blocking` (ADR-0050 treats blocking expected outputs as the
  structural guard of a step).
- `requirement_kinds` (ADR-0092, **Accepted** 2026-12-20): `{prefix, term, coverage:
  gated|reported|untracked}`; absent means none.
- Separate kinds: `lifecycle` (`initial, states, transitions` with guard refs) and `guard`
  (`interface: guard/1`, `implemented_by: asset:<id>|builtin:<id>`), ADR-0054.

**Accepted in ADRs, not in the schema [O]:** ADR-0050 decision 8 (a step may carry
`transitions` — branches, back-edges; "absent means next") and ADR-0089 (Accepted
2026-12-18: `work_package_lifecycle`, `work_package_moves`, `completes_when`, `add_guards`).
`grep transitions|work_package|completes_when` over the schema: no hits; no
`work_package_lifecycle` anywhere in Charter's code or schemas. ADR-0089 questions 3–5 are
open. Open Packs #412 item 5 (lifecycle executable or descriptive) is "held for a future
definition-driven-execution undertaking".

**Not expressible at all [O]:** declared decision or audit points (Open Packs #433: "The
packs contract's mission-type layout has no such field"; Core 4.0.0 retires its runtime
decision-input mechanism); asset-backed guards in practice (ADR-0092 decision 7: deferred
until a trust decision for pack code, Charter #157, an asset runner, spec-kitty #8379, and a
place to attach a guard to a mission type).

**What the shipped types use [O]:** none of the seven shipped Mission Types (software-dev,
research, plan in foundation; documentation in writing; qa; cave-dev; spdd's enhancement)
declares transitions, guards or a lifecycle reference; none declares `requirement_kinds` yet
(Open Packs #443, open). The research type's "≥3 sources" and "publication_approved" guards
and its `gather_more` back-edge are mentioned in substep `guidance` but **implemented in
Core**: on the Saving Grace branch `47def1b9`, `src/runtime/next/runtime_bridge_cores.py`
`STEP_GUARDS` keys guards on **step ids**, "never because of the Mission Type id: a new id
that declares these steps gets exactly these guards" — e.g. `"audit"` requires
`gap-analysis.md`, `"design"` requires `plan.md`, `"validate"` requires `audit-report.md`,
`"gathering"` requires three `source_documented` events, `"output"` requires `report.md` and
a `publication_approved` gate. On Core main `eacde182` such behaviour is keyed on mission type
or action name (`runtime_bridge.py`, `mission_type == MISSION_TYPE_SOFTWARE_DEV`;
`runtime_bridge_cores.py` `mission_type == "research"`). Read, not run.

**[I] So, is an "architectural-remediation" Mission Type expressible now?**
- Yes, as a **linear sequence of steps** with roles, prompts, guidelines, blocking artefacts
  per step, substeps delegating to existing procedures/tactics, on-demand steps, and
  (contract-side) requirement kinds — e.g. a `gated` kind for guarantees. That is enough to
  carry a composition of existing artefacts.
- It cannot express what the practice most needs: **iteration** (re-assess after an
  experiment; no back-edges in the schema), **branching** between dispositions, **Architect
  decision points** (#433), or **custom guards** (built-ins only). Work Packages, if used,
  would get Core's built-in lifecycle as an interim arrangement, not a declared one.
- Hazards: under Saving Grace's step-id keying, a remediation type that names a step
  `audit`, `design`, `validate`, `output`, `synthesis` or `gathering` silently inherits
  another type's guards; RC9 Core would not check new `requirement_kinds` (Core adoption is
  separate, targeted at 4.0.0); and any Mission Type would be run by the very Core under
  assessment, which is a conflict of instrument and subject for Crossroads itself.
- A **pack** can carry any of this (any pack may hold mission types, procedures, tactics,
  templates, guards, lifecycles; ADR-0050 decision 7 says shipped types stay in foundation
  and topical packs plug in via scope edges or step enhancements). A dedicated pack is
  expressible today; the open question is need, not form.

---

## 5. Related issues and authoring work in flight

Owner: every Open Packs and Charter item below was opened by the Open Packs owner (the one
account named in Open Packs' `CODEOWNERS`) unless stated; none has an assignee. Fetched by web, 21 Dec.

| Item | What it is | State | Collision / fold-in for Crossroads |
|---|---|---|---|
| open-packs #438 | **PR**, not an issue: rewords the AGENTS.md/GEMINI.md "entering work" pointer to `orient-on-entering-work` (Front Door follow-up to #437, #425) | Merged 20 Dec | None directly; shows Front Door procedures are recent and not in RC9 |
| open-packs #443 | Declare `requirement_kinds` on the shipped mission types once ADR-0092's release is available | Open, backlog | A remediation type wanting a "guarantee" kind would fold in here; Core adoption is separate |
| open-packs #446 | **PR**: align packs with Charter rc.7; "No pack needs remediation for rc.7"; disclosed "runs outside an Op" | Merged 21 Dec (`d62f6a7`) | Fixes the baseline of this inventory |
| open-packs #412 | Mission-type definitions to declare semantics Core infers from names (code_producing, substantive spec, content-specific completion checks, documentation type, lifecycle executable?, substep commands) | Open; Clear Bearings comment 19 Dec splits per item | **Direct collision**: any new Mission Type depends on items 3 and 5; propose nothing that pre-empts them |
| open-packs #433 | Investigate whether a Mission Type can declare decision or audit points | Open, research task | **Direct**: a remediation type needs Architect decision points; Crossroads' practice is evidence for #433 |
| open-packs #434 | 29 needs relocated from Core (Clear Bearings), "need to weigh, not a commitment"; row 1 Core #666 "Trustworthy model of an existing codebase" → #140; rows 23–24 honest tests | Open | Archaeology and test-asset findings fold here |
| open-packs #140 | Brownfield investigation skill (layered investigation, interview, inferred-until-validated, hierarchical output); opened by another contributor; transferred from Core 8 Nov | Open, P2, unassigned | **Fold-in target** for capability archaeology rather than a new artefact |
| open-packs #445 | Common Ground research implications: amend 041, 054, 044, 056, cloud-session-dispatch, commission-by-reference, profiles | Open, no comments | **Overlap** with areas 3.5–3.6; Crossroads should add evidence to it, not duplicate |
| open-packs #377 | DIRECTIVE_056: tighten scope, add non-attestation criterion | Open | Constrains any remediation doctrine |
| open-packs #444 / PRs #447, #449 | software-dev prompts contradict rc9 CLI; contracts/ artefact | Open / open PRs | Unrelated, but show the software-dev type is still being corrected |
| open-packs #427 | Research mission type ships templates its graph does not link | Open | Relevant if a remediation type is derived from research |
| charter #826 | Requirement kinds in definitions | Closed 21 Dec via #831 (ADR-0092) | Done contract-side |
| charter #834 | **PR**: Keystone follow-up records; "Each released contract is authoritative for that release" (ADR-0022 D6 replaced) | Merged 21 Dec (`e36af03`) | Bounds which contract a pack Mission Type targets: the released one |
| charter #835 | **PR, draft**: pack reads report `registrationState` registered/modified/unrecorded (ADR-0093) | Open draft | Indirect: provenance of artefacts a squad cites; no collision |
| Wayfinder ADR-0009; research-programme; open-decisions "Decision-point semantics" | Pattern and open questions | Accepted / Draft | Govern how Crossroads' practice may become guidance |

Not read: Charter #157 (pack-code trust), spec-kitty #8379 (asset runner), Charter #434,
open-packs pages 2+ of the issue list (56 further open issues), Core #665/#666 directly. The
issue summaries came through a summarising fetch; quotations should be re-checked before
publication.

---

## 6. Artefacts I recommend the squad actually use (and record how they performed)

1. **dialectic-research** (foundation) — one investigator per option (A, B) on the same
   falsifiable claims; the commission demands credible arguments for both, and it is the
   only pack artefact built against confirmation bias. Watch: whether "reconcile" collapses
   into a midpoint.
2. **premortem-risk-identification** (foundation) — run once per option; cheap, and it
   surfaces transition and migration risks that no other artefact asks about.
3. **semantic-compression-behavioral-boundary-mapping** with **qa-promise-elicitation**
   (refactoring; qa) — for each surviving capability, write the envelope, but replace
   "sacred behaviour" with "guarantee, ratified by whom" and add a column for
   mechanism-coupled checks. Record where the tactic's behaviour-preservation assumption
   misled.
4. **legacy-codebase-triage / forensic-repository-audit** (planning-analysis; foundation) —
   only as the evidence pass, not its Eisenhower buckets; record the squash-merge distortion
   on Core and whether hotspots coincided with the capabilities that matter.
5. **test-suite-quality-assessment** (internal; read at source, RC9 does not serve it) plus
   **delete-the-assertion-not-the-test** — to separate verification assets from
   structure-pinning assertions (commission §4). Sample a domain, do not run it suite-wide.
6. **spike-timebox-policy** with **safe-to-fail-experiment** — for every §6 experiment: hypothesis,
   budget, exit criteria written first (guards against "rationalised outcome").
7. **split-brain-authority-detection** (foundation) — as a lens on §5C (Core and Events both
   holding transition semantics); record whether a runtime-oriented tactic transfers to a
   design-level authority question.
8. **adversarial-squad-deployment** (foundation; Core skill alias) — for the architectural
   scrutiny the commission requires before presenting; note the skill's stale path.
9. **commission-by-reference** and **rehydrate-an-undertaking** (foundation; source only) —
   for briefing delegates and for resuming after Saving Grace lands.
10. **project-evolution-postmortem** (internal; source only) — optional, as the longitudinal
    counterweight to recency (Wayfinder's own caution), if time allows.

Deliberately not recommended: refactoring procedure, tech-debt-point-cut-triage,
durable-fix-investigation, five-paradigm-structural-intervention (defect/change scale),
reverse-speccing's numeric scores (DIRECTIVE_056), big-bang-rewrite as a criterion.

---

## 7. Candidate recommendations (each a candidate; Architect/Open Packs owners decide)

| # | Verb | Candidate | Argument against |
|---|---|---|---|
| C1 | **reuse** | Use dialectic-research, premortem, spike-timebox-policy, safe-to-fail, adversarial-squad-deployment, commission-by-reference unchanged during Crossroads. | Reuse during one undertaking is n=1 and run by agents of one model family; "it worked here" is weak evidence (ADR-0009: adoption is not efficacy). |
| C2 | **adapt** | Generalise boundary mapping into a *guarantee envelope* (guarantee / negotiable behaviour / mechanism-coupled checks retired with the mechanism; named ratifier), as a sibling tactic, leaving semantic compression's behaviour-preserving purpose intact. | Semantic compression is coherent because behaviour is fixed; a sibling may duplicate it. "Guarantees outlive mechanisms" is a Candidate rule; codifying it could harden it. |
| C3 | **adapt** | legacy-codebase-triage: add an optional disposition overlay (seven alternatives) beside the Eisenhower buckets, or a pointer to a disposition tactic. | Changes a coherent refactoring-triage for another purpose; composition (C5) may be cleaner. |
| C4 | **adapt** | refactoring-strangler-fig: add system-scale steps (coexistence boundary, persisted-state continuity, rollback, retirement evidence) and link anti-corruption-layer; give big-bang-rewrite a counterweight ("a rewrite that removes the generating constraint is not this anti-pattern"). | The tactic is deliberately small and code-level; system-scale content may belong in a new procedure. Amending an anti-pattern to admit rewrites may read as endorsing Option B. |
| C5 | **compose** | A procedure "evolutionary-disposition assessment" composing: forensic audit → capability tracing → guarantee envelope + promise elicitation → test-asset triage → dialectic per option → premortem → bounded spikes → disposition record (ADR). Candidate home: planning-analysis or architecture. | Premature: ADR-0009 step 6 comes after practice; Crossroads has not yet run it. A procedure invites checklist adherence (DIRECTIVE_056, discretion collapse). |
| C6 | **introduce** | Tactic for the seven dispositions, prospective criteria, prevention vs repayment, and the five symmetric biases, sourced to Wayfinder's evolutionary-assessment page. | The page is Draft; three bias meanings are "proposed"; Open Packs would carry a candidate as guidance. Could instead stay a Wayfinder handbook page linked from a tactic. |
| C7 | **introduce** | Anti-patterns for the erosion family (facade laundering, extraction theatre, shared-kernel dumping, compatibility sediment, duplicated contracts, mission-local optimisation) and a qualified-extraction tactic. | Wayfinder calls them "aids to judgement, not rules for contributors"; anti-patterns tend to become review gates; "Each guardrail is itself a proxy". |
| C8 | **introduce** | A capital-inventory tactic + template (Hidden Treasure §7's nine kinds; commission §4's eight questions per asset). | It may be one-off to Crossroads; Wayfinder's research record may be the right home until a second undertaking needs it. |
| C9 | **introduce (later)** | Migration and operational-continuity guidance. | No concrete practice yet; overlaps Core's recovery machinery and Events' record continuity; may be execution support, not guidance. |
| C10 | **retire / merge** | Consolidate reverse-speccing (foundation) and test-to-system-reconstruction (testing) into one artefact, and drop or soften their numeric score targets. | The two packs may layer intentionally (DRG edges not checked); scores may serve some users. |
| C11 | **fold, not introduce** | Route archaeology learnings to Open Packs #140, guarantee/test learnings to #445 and #434 rows 23–24, decision-point needs to #433, Mission Type needs to #412. | Folding into long-open, unassigned issues may lose them; #140 has sat at P2 since April. |
| C12 | **defer** | No architectural-remediation Mission Type and no dedicated pack now; reassess after Crossroads and after ADR-0089 transitions/lifecycle, #433 and #412 land. | A linear type with blocking artefacts is expressible today and would give the practice a home; deferral can become indefinite. |
| C13 | **fix (Core)** | Core skill `adversarial-squad` names `packs/built-in/procedures/…`; the procedure is in `foundation/procedures/`. | Trivial; the skill resolves by id, so the path may be cosmetic. |

Route: all Open Packs proposals to the Open Packs owner (per `CODEOWNERS`);
the instrument gap (RC9 not serving newer procedures) is a Core/qualification observation,
not an Open Packs one.

---

## Bias check, limits

- **Toward "gap"/introduce (novelty, and my own role as researcher):** I may under-credit
  composition; most needs are reachable by combining existing artefacts with a clear
  reframing. **Toward reuse (status quo):** I judged many artefacts "partial" on reading
  alone; practice may show they are adequate, or useless. **Confirmation:** the addendum's
  framing (nine areas) shaped what I looked for; areas it does not name (e.g. governance and
  coordination practices, Hidden Treasure §7's last item) got less attention.
- Not done: no artefact was *applied*; DRG edges not checked; the published catalogue site
  not fetched; ~140 artefacts judged by name only (listed in §2.2); Charter ADR-0050's
  later decisions (12–26) read only in part.
