# Opposed review: "Operation Clockwork: implementation archaeology of Core and the Orchestrator"

> **Working file, kept 21 December 2026 as written and not corrected.**
> Not reference. Where it differs from the pages of Operation
> Clockwork, the pages hold. See the [folder README](../README.md).

Reviewer: opposed lens, one delegate. Target: Wayfinder working tree, branch
`research/operation-clockwork-archaeology-2026-12`, untracked
`docs/research/operation-clockwork-2026-12/implementation-archaeology.md` (main
target) and `execution-traces.md`. Read only. Nothing from the examined checkouts
was installed, imported or run.

## Commissioning and lens

- **Procedure.** Open Packs `packs/foundation/procedures/adversarial-squad-deployment.procedure.yaml`
  (open-packs `780a158`), followed as a delegate: profile self-loaded, structured
  findings, cited evidence, concessions stated.
- **Profile loaded.** `spec-kitty profiles show randy-reducer` (RC9, in
  `/home/user/wayfinder`). Role implementer; primary focus "behavior-preserving
  reduction of duplicated, dead, or over-expanded implementation paths"; avoidance
  boundary "feature expansion, speculative rewrites ... unverified deletion"; mode
  defaults boundary, reduction, equivalence.
- **Declared bias.** Towards reduction and consolidation. It drives three things
  here, and each is flagged with **(bias)** where it applies: (1) the proportion
  findings (cut the page); (2) a pull towards reading existing pieces as
  consolidatable rather than replaceable, which makes me sympathetic to the
  "kinder" conclusion; (3) sympathy for Q7 and the "compose the Op record with the
  status log" row, which I therefore did **not** argue for.
- **Guidance read.** Wayfinder `AGENTS.md`; "Challenge and independent scrutiny"
  in `docs/operations/ways-of-working.md` ("Review findings contribute to
  judgement; they do not ratify anything"). These findings ratify nothing.
- **What I read.** Both pages in full (the evidence page by section); the original
  commission; all five delegate reports; Keystone's note at
  `origin/op/keystone-charter-coherence` (sections 5, 6, 7 "Boundary with Core"
  K11-K13, "What is not a discrepancy", 8, 9 D1-D13, 10); Wayfinder roadmap section
  8, open-decisions headings and the delegated-fulfilment entry, the Operator's
  answers of 20 December, the first record's dissent table, Living Blueprint
  sections 5 and 8. Source spot-checked at the three Core pins and the Orchestrator
  pin (citations below).

Severity: BLOCKING = wrong or misleading as written; SUBSTANTIVE = a conclusion
should change or be qualified; DISSENT = defensible disagreement to record; MINOR.

---

## Findings

### B1. "Leaves the execution machinery almost untouched" is false for the "next" loop the page calls Core's general part — BLOCKING

- **Passage.** Short answer: "Saving Grace removes the governance engine and leaves
  the execution machinery almost untouched." Section 3.1: "The execution packages
  (status, lanes, consolidation, coordination, workspace, mission runtime) change
  by a few lines." Section 3.1 interpretation: "It moves one responsibility out and
  does not redesign execution."
- **Evidence.** `git diff --shortstat 5876f31f 059b20c3 -- src/runtime/next`:
  24 files, +683/−4,772. `runtime_bridge_composition.py` −596 lines,
  `runtime_bridge_io.py` −665, `prompt_builder.py` −347, `runtime_bridge.py` −317;
  `lane:src/runtime/next/_internal_runtime/planner.py` is 157 lines against rc9's
  500. The evidence page records this ("the lane cuts `runtime/next`", +683/−4,772),
  but its own definition of "the execution engine" leaves `runtime/next` out, and
  the assessment's headline inherits the omission. The page's section 3.2 calls the
  planner in `runtime/next` "the general part" of Core.
- **Argument.** The lifecycle is untouched, which is true and well evidenced. The
  sequencing engine is not: Saving Grace deletes the step-contract composition path,
  the step aliases, audit steps, RACI, input-keyed decisions and workflow
  composition (B3), and turns an authored step DAG into a linear chain
  (`MissionDefinition.to_template`). These lived in or depended on `src/charter`, so
  they go with the governance engine. That is "not a redesign of the lifecycle",
  not "execution almost untouched".
- **Instead.** "Saving Grace leaves the work-package lifecycle untouched and cuts
  about 4,800 lines from the 'next' loop, removing much of what was definition-driven
  there along with the governance engine." Drop "almost untouched" from the headline.
- Squad: `[BLOCKING] implementation-archaeology.md::"leaves the execution machinery almost untouched" - runtime/next loses ~4,770 lines rc9→lane (git diff --shortstat) - restate as lifecycle untouched, sequencing engine cut`

### B2. "Evidence against hard-coding: none found" and "away from it for nothing" omit the one definition-driven lifecycle mechanism Core had, which Saving Grace removes — BLOCKING

- **Passage.** Section 3.4 table, Lifecycle semantics, Evidence against: "None found at
  any state." Verdict: "The direction of travel from rc9 to the lane is towards the
  definition for sequencing and away from it for nothing." Section 5: "Are guards read
  from declarations on transitions? ... No. Guards are code, per lane edge and per
  built-in type" (at all three states).
- **Evidence.**
  - rc9 and main bind gates to lifecycle edges **from pack data**:
    `rc9:src/charter/offering/missions/step_contracts.py::GateBinding` ("Binds a
    WP-lane edge (`on_transition`, `"<from_lane>-><to_lane>"`) to a named handler
    resolved by plain dict lookup in the runtime `GATE_REGISTRY`"); the built-in
    pack's `missions/built_in_step_contracts/review.step-contract.yaml` declares
    `gates: - on_transition: "in_progress->for_review" handler: "spec-kitty-pre-review"`;
    `main:src/specify_cli/review/gate_bindings.py::resolve_gate_bindings_for_transition`
    joins them against activated contracts.
  - The lane replaces this with a constant:
    `lane:src/specify_cli/review/gate_bindings.py::PRE_REVIEW_GATE_BINDING`, whose
    docstring says "Before the deleted governance package went, a gate binding was
    declared on a mission step contract ... Core keeps exactly that binding as a
    constant".
  - The lifecycle delegate listed this as evidence against hard-coding ("at rc9/main,
    gate bindings are data on per-type step contracts"); the evidence page repeats it
    (lifecycle section, "Evidence against hard-coding that the report looked for").
    The assessment drops it.
  - Further moves *away* from the definition, rc9 → lane: composition dispatch on a
    data-derived `action_sequence` (deleted); `code_producing` from an authored
    capability with a type-id fallback (rc9) to inference from a step named
    `implement` (lane); authored `depends_on` DAG to a strict sequence; workflow
    composition (B3).
- **Argument.** The binding is small (one edge, fail-open, handler from a closed
  registry) and does not let a definition change lanes or edges. But it is exactly
  the pattern the lifecycle delegate's own hypothesis says a definition-driven
  lifecycle would need ("named guard handlers bound to edges by the definition (as
  the gate binding already does for one edge on rc9/main)"). "None found" is wrong,
  and the Section 5 "No" overstates for rc9 and main. "Away from it for nothing" is
  wrong at least five times over. Saving Grace removes these deliberately (its
  research R-06, R-10; spec FR-016 "interim retention"), so this is not a criticism
  of it, but the page's direction-of-travel claim is a factual error.
- **Instead.** Evidence against, lifecycle: "At rc9 and main, one gate on one edge is
  bound from pack data through a named-handler registry. Nothing lets a definition
  change lanes, edges or guards." Direction of travel: "towards the definition for
  loading and prompts; away from it for edge-gate binding, step actions, step
  dependencies and capability declaration, as the governance package goes." Section 5
  guards row: "rc9, main: one gate bound to one edge by declaration; otherwise code.
  Lane: code."
- Squad: `[BLOCKING] implementation-archaeology.md::"away from it for nothing" - rc9/main declare edge gates in step-contract data (review.step-contract.yaml gates.on_transition); lane replaces with constant - correct 3.4 table, verdict and section 5 guards row`

### B3. A third definition mechanism at rc9 and main was not traced: per-Mission workflow selection — SUBSTANTIVE (bordering BLOCKING for headline (a))

- **Passage.** Short answer: "Since current `main` a Mission can carry its own recorded
  definition". Section 3.2 table, rc9: definitions come from "The built-in pack and
  Python tables".
- **Evidence.** `rc9:src/runtime/next/_internal_runtime/planner.py::compose_template_with_workflow`
  and `main:src/runtime/next/runtime_bridge_io.py::_workflow_runtime_template`: when a
  Mission's `meta.json` carries `workflow_id`, a `WorkflowSequence` is loaded by
  `workflow_registry.get_workflow` from `.kittify/overrides/workflows/<id>.workflow.yaml`
  first, then built-ins (`rc9:src/charter/offering/workflows/software-dev-default.workflow.yaml`,
  with `initial`, `next` and `terminal: true`), and composed onto the template. A
  CLI exists to import such workflows (`rc9:src/specify_cli/cli/commands/workflow.py`,
  writing to `.kittify/overrides/workflows/`). I found no writer of `workflow_id` at
  creation, so selection is by hand. On the lane the runtime no longer calls
  `get_workflow` or `compose_template_with_workflow` (grep), while the `workflow`
  commands remain, so imported workflows would have no runtime effect there. The
  Mission Type delegate said it did not trace `_workflow_runtime_template` "past its
  signature"; the page does not mention it. Also: rc9 freezes the run's resolved
  template and its sha256 per Mission (`rc9:.../_internal_runtime/engine.py::_freeze_template`).
- **Argument.** Per-Mission, project-overridable sequence definitions with declared
  initial and terminal actions existed before `main`. Headline (a) still holds in
  substance, but "since current main" understates rc9 and the lane's loss is not
  reported.
- **Instead.** Add the workflow mechanism to sections 3.2 and 3.4 as rc9/main
  evidence against hard-coding of sequencing, removed at the lane; qualify "since
  current main".
- Squad: `[SUBSTANTIVE] execution-traces.md::_workflow_runtime_template - per-Mission workflow_id selection with project overrides at rc9/main, gone from the lane runtime - add to inventory and direction of travel`

### B4. "No revision" and "missing: which definition, at which revision" overstate; provenance is assigned to a pull request the page did not read — BLOCKING

- **Passage.** Section 5: "In part. The type's name; on `main` and the lane a copy. No
  revision, and the copy is mutable". Section 9: "It records no revision and no
  source." Section 8 "Is missing: ... a record of which definition, at which revision,
  a Mission consumed"; "The first two gaps are the subject of the roadmap's future
  undertaking."
- **Evidence.** `lane:src/runtime/next/runtime_bridge_io.py` line 513 records
  `f"{feature_dir / FROZEN_DEFINITION_DIRNAME}#{definition.digest}"`;
  `lane:src/runtime/next/mission_definition.py::_Reader._digest` is a sha256 over the
  files the definition names; every state freezes the run template with
  `template_hash` (`engine.py::_freeze_template`). The Mission Type delegate reported
  all of this, and the page's own section 3.2 table is correctly narrower ("No source
  revision is recorded: no pack commit, no Charter revision"). Saving Grace's
  specification, C-002: "provenance recording of a provider-supplied definition stays
  #8334's; FR-013 accepts its provenance file" (`origin/planning:kitty-specs/core-consumes-only-01MA3P9W/spec.md`).
  Wayfinder's roadmap section 8 already lists "freezing and hashing of the consumed
  definition" as engineering capital to keep. Keystone attributes the recorded
  consumed definition to #8373 (PROSPECTIVE), not to the lane.
- **Argument.** A content revision is recorded; a source revision is not; and source
  provenance is deliberately allocated to an in-flight pull request that neither this
  page nor its delegates read. Saying "no revision" and filing provenance as a gap for
  a future undertaking misplaces it, and section 9 ("At the lane pin the record falls
  short of that") compares the lane with a claim Keystone made about #8373.
- **Instead.** "A content digest is recorded and the run template is frozen and hashed
  at all states; the digest is not checked against drift for recorded definitions
  (`engine.py::existing_template_path`), prompts and outputs are re-read from a mutable
  copy, and source provenance is assigned by Saving Grace to #8334, not read here."
  Remove it from "Is missing" or mark it "assigned elsewhere, not verified".
- Squad: `[BLOCKING] implementation-archaeology.md::"No revision" - lane records sha256 digest (runtime_bridge_io.py "#{definition.digest}"); SG C-002 assigns provenance to #8334 - restate and re-file`

### S1. Saving Grace is judged on its lane-end state for work its plan has not reached — SUBSTANTIVE

- **Passage.** Short answer bullet 2 ("guards for the four built-in types ... follow
  literals in code"); 3.4 ("Saving Grace's specification intends to *refuse* ... that
  refusal was not visible at the lane pin"); section 10 observation 2; headline bullet 4
  ("a governed project cannot create a Mission there yet").
- **Evidence.** The evidence page's own progress table: approved 4, in_progress 1,
  planned 6; "FR-013, FR-014 closed-world definitions, declared capabilities: Not yet;
  WP07 planned". Saving Grace FR-014: "with no table of type ids and no Core-held
  default". The Charter client is on #8334/#8373 by design (Saving Grace C-002;
  Keystone section 5).
- **Argument.** The verdict on Mission Type behaviour "at the lane" is a snapshot of a
  plan roughly a third done, and FR-014 explicitly targets type-id tables. Some of the
  `_GUARD_TABLES` finding may not survive WP07; the refusal is planned, not missing.
  The assessment says "in flight" in section 1, but the headlines and the passed-on
  observations do not carry the qualifier.
- **Instead.** Scope every lane statement as "at the pin, with WP06-WP10 planned"; in
  3.4 and section 10 say "planned in WP07" rather than "not visible"; drop observation 2
  from the list passed to Saving Grace (it is on its own plan).

### S2. Headline (f) argues from the absence of evidence, against a record that measured nothing and recorded a failure a deterministic gate would have prevented — SUBSTANTIVE

- **Passage.** "Higher-level coordination has no software foundation today, and the
  evidence does not show that it needs one. What the Orchestrator does is already done
  in the Cloud Kitty arrangement by agent sessions and the operator".
- **Evidence.** Living Blueprint section 8: "one environment, about two days and one
  coordinating session"; "No coordination capability was measured." Its section 5 records
  that the Lander merged 68 while `docs-build` was queued, "which broke `main`", disposed
  as "Counts against the arrangement as it stood ... A candidate for a deterministic
  realisation". The Orchestrator runs parallel implement/review loops over work packages
  with retries, timeouts and fallbacks (orchestrator report, section 3); the Cloud Kitty
  arrangement coordinates Ops, reviews and landings across repositories. They are not the
  same work.
- **Argument.** "Does not show that it needs one" is true and weak; the page presents it
  as a finding beside "has no software foundation". "Already done" equates two different
  coordination tasks. The commission said "Do not assume that higher-level coordination
  requires a dedicated running service"; it did not ask the research to conclude the
  reverse.
- **Instead.** "Higher-level coordination has no software foundation today. The only
  evidence about doing without one is one short, unmeasured observation that records at
  least one failure a deterministic check would have prevented. Neither need nor
  sufficiency is shown." Replace "already done" with "partly carried, at a different
  grain".

### S3. Q1 and the "Retain in code" alternative reopen a Decided direction — SUBSTANTIVE

- **Passage.** Q1: "or is it to be kept in code as the software-development lifecycle
  beside an interpreter for others?" Section 8 row 1: "*Retain* as the
  software-development lifecycle, in code."
- **Evidence.** Roadmap section 8, **Decided**: "Record a separate future undertaking for
  definition-driven state-transition execution and retirement of the incumbent hard-coded
  machinery"; "what the undertaking retires is a machine that takes no definition, not a
  faithful interpreter of one."
- **Argument.** Keeping the machine in code permanently, beside an interpreter, is the
  option the Architect already ruled against in direction. It may be legitimate to ask
  whether the interim persists, but not as an open fork.
- **Instead.** Reword Q1 to what is open: whether today's machine becomes the first
  definition, and the order of retirement. Label the "Retain" alternative "interim only,
  per the Decided direction".

### S4. Four of seven Architect questions restate open decisions that already exist — SUBSTANTIVE (bias: proportion)

- Q2 is Keystone D8 (the page says so). Q3 is open-decisions "Whether work in flight keeps
  its definition" and the intent sheet's I-10 ("Which revision of a definition binds work
  in flight", left to solution design). Q5's "who may accept" is open-decisions "Who
  answers for an Undertaking and who accepts a result" (candidate answer recorded). Q6 is
  open-decisions "Who holds the legality of a change of standing" and roadmap section 8's
  Candidate reading ("when the coordinating software stops asking the event package's
  validator anything").
- **Instead.** Keep Q4 and Q7 as new; turn Q2, Q3, Q5 and Q6 into "evidence for existing
  decision X" links. That is what the Architect can use.

### S5. Section 6 adds concepts while saying it adds none, and settles a question the first record's review refused to settle — SUBSTANTIVE

- **Passage.** "states it compactly ... and adds no concept"; the "Three relations between
  pursuits" table with a "Who may bring it about" column; "It is an Undertaking of its own
  only where one was separately established".
- **Evidence.** Operator's answer 2 (`docs/context/architect-answers-2026-12-20-clockwork.md`):
  "Delegation of an activity does not intrinsically establish a new undertaking. A
  separately established undertaking has its own identity, objective and applicable
  authority." Open-decisions (left to solution design): "whether a Work Package fulfilled
  through a further pursuit makes that pursuit an Undertaking, a nested arrangement or an
  attempt". The domain page: "A Work Package may be fulfilled through a further
  Undertaking." The first record's dissent table already withdrew "A 'candidate answer' to
  delegated fulfilment" because "It moves the question into an open one, strains the Decided
  definition, and ignored the opposite recorded reading."
- **Argument.** "Does not intrinsically establish" is a negation; "only where ...
  separately established" is a necessary-and-sufficient rule. It drops two of the three
  recorded readings and repeats the withdrawn move. The "who may bring it about" column
  assigns authority (organisational domain material), and "three relations" collides with
  the same Operation's "three relationships" (external systems). "A project is a context"
  is a modelling claim without a cited source.
- **Instead.** Say "restates and arranges"; quote answer 2 verbatim; list the three readings
  open-decisions holds; drop or source the authority column; rename to avoid the collision.

### S6. The Orchestrator is held to a Candidate as though it were an allocation, and not to its own stated intent — SUBSTANTIVE

- **Passage.** Section 4: "It takes three decisions that Wayfinder gives to someone else: an
  acceptance, from a performer's own report ("What a performer reports is evidence. It is
  never authority to move on")". Short answer: "Its substance is not a foundation for
  coordination at other scales."
- **Evidence.** The quoted sentence is in `architecture/domain/operational-coordination.md`
  (draft); section 6 of this page itself labels it **Candidate** (INV-09). The intent sheet
  T-D2: "A source reader cannot hold the Orchestrator to an intended feature list; only to the
  responsibility allocation and the Decided rules", and its verdict "treat Cand and Rel rows as
  reference points, not requirements." The Orchestrator's own intent (README: "Coordinates
  multiple AI agents to autonomously implement and review work packages (WPs) in parallel";
  SECURITY-POSITION: orchestration is "optional") is in the delegate report and absent from the
  assessment.
- **Argument.** The commission does ask whether the Orchestrator is a foundation for
  higher-level coordination, so the question is fair. The verdict should be framed against what
  the tool says it is for: it does what it claims, at the scale it claims, with defects. "Gives
  to someone else" should carry the Candidate standing.
- **Instead.** Add one line of the Orchestrator's own intent; mark the INV-09 comparison
  Candidate; phrase the verdict "built for one Mission's work-package loop, as it says; not a
  foundation for other scales, which it does not claim to be."

### S7. "Autonomy flags that Core's interface bans" misstates the ban — SUBSTANTIVE (security proportion)

- **Passage.** Short answer: "launches agents with autonomy flags that Core's interface bans."
- **Evidence.** `rc9:src/specify_cli/orchestrator_api/envelope.py::BANNED_FLAGS` and
  `parse_and_validate_policy`: a policy whose `dangerous_flags` contains a banned flag is
  rejected ("Banned flags must never appear in orchestrator policy payloads"). Core has no
  reach over a provider's argv. Orchestrator `agents/claude.py` (`--dangerously-skip-permissions`),
  `codex.py` (`--full-auto`), and `--yolo` in five invokers; `cli/main.py` declares
  `dangerous_flags=[]`.
- **Argument.** The defect is a false declaration that Core records and cannot verify; the
  evidence page states this correctly. The headline wording implies a ban was breached. The
  Cloud Kitty comparison it is set beside was not examined for the same question (in what
  permission modes agent sessions run there), so the contrast is asymmetric.
- **Instead.** "declares a policy with no dangerous flags while launching agents with
  autonomy flags; Core records the declaration and cannot check it."

### S8. "Is missing" omits gaps the page itself raises; "nothing not already recorded" does not follow — SUBSTANTIVE

- **Passage.** Section 8: "Is missing: a lifecycle that comes from a definition; a record of
  which definition ...; a client for the provider seam; any carrier for relations between
  Undertakings." "To build: nothing that is not already recorded as future work."
- **Argument.** The page's own Q2 (what a step does: iterate work packages, produce code,
  need a place, all conventions on names) and Q7 (two parallel stores for Ops and Missions)
  are gaps, absent from "Is missing". Q2 is Keystone's open D8, which is not "recorded as
  future work" in the roadmap's sense. Q7 is not recorded anywhere I found. The page also
  omits the step-dependency loss on the lane (authored DAG to strict chain), which Wayfinder's
  "configurable Mission step sequences" capital bears on. Given B4, one of the four listed
  gaps is mis-filed. "Nothing ... not already recorded" is therefore a framing, not a
  conclusion. The closing "found no case for another clock factory" turns the commission's
  constraint into a finding.
- **Instead.** List step semantics, step dependencies and the two stores as missing; say
  which are recorded where; drop the clock-factory line.

### S9. Observations passed to Saving Grace are mis-addressed and contradict section 1 — SUBSTANTIVE

- **Passage.** Section 1: "No message was sent to its session." Section 10: the five
  observations "are passed through the dispatcher without comment to the Saving Grace session".
- **Argument.** Either nothing has been sent (then say "to be passed") or something has (then
  section 1 is wrong). Three of the five concern code Saving Grace does not touch and that is
  identical at rc9 (the `planned → blocked → in_progress` path; the doctor's advice; arguably
  the ledger rewrite is Core-main's), so they belong to Core's maintainers, not to an in-flight
  Mission under "Do not interrupt Saving Grace". One (FR-013) is on Saving Grace's own plan
  (S1). The bypass observation is a [Hypothesis] in the delegate report ("It is an unintended
  bypass; I did not check tests") and appears here as "appears to", unlabelled.
- **Instead.** Route the rc9-era items to Core's tracker through the Operator; label the bypass
  [Hypothesis]; reconcile the two sentences.

### S10. Keystone section: one of four "disagreements" is no disagreement and two are mostly restatement; one comparison is unfair to Keystone — SUBSTANTIVE

- **Evidence and argument.**
  - Item 1: Keystone already scopes `code_producing` to "Saving Grace's lane-a". Not reading it
    back onto rc9 is Keystone's own wording. The real disagreement in the delegate report, that
    "lanes" are not implied by step ids at the FSM level and that `wp_driven` differs from
    `code_producing`, is not carried.
  - Item 2: Keystone's D8 is "do step **and lifecycle** semantics enter the packs and service
    contract?". The work-package lifecycle is already in Keystone's frame. The built-in guard
    chains are a real addition.
  - Item 3 says "No disagreement" and should leave the list.
  - Item 4 (two senses of R-1) is real and well evidenced (roadmap R-1 is the release-gate
    ruling; Saving Grace spec "R-1 ... no lifecycle transfer in 4.0"; Keystone D8 "R-1" citing
    roadmap section 8).
  - The "Definition revision" row compares the lane with Keystone's #8373 claim (B4).
- **Instead.** Two disagreements (R-1 naming; `wp_driven` against `code_producing` and "lanes"),
  one addition (built-in guards evaluated ahead of declarations), the rest as agreement.

### S11. Scenario 3 understates rc9's research path and rests on self-description — SUBSTANTIVE

- **Passage.** "Core's research type gets a step sequence and prompts, and its steps are mapped
  onto software-development templates by aliases at rc9 and `main`." "In practice this Operation
  ran as an Op, with the coordination carried by a session and its delegates."
- **Evidence.** At rc9 the research steps are in the type's `action_sequence`
  (`packs/built-in/missions/mission-steps/research/*/step.yaml`, `in_action_sequence: true`) and
  have their own step contracts (`built_in_step_contracts/research-{scoping,methodology,gathering,synthesis,output}.step-contract.yaml`),
  dispatched through `StepContractExecutor` before any alias applies (Mission Type report, T2
  hop 10). Aliases are the fallback.
- **Argument.** rc9 research was more definition-driven than the scenario says; the lane removes
  that (B2). The second sentence is the author describing its own work, carried in the
  **[Observed]** column; it is [Self-attested] by the page's own labels, and it is circular as
  evidence that agents can carry coordination.
- **Instead.** Correct the rc9 account; mark the last sentence [Self-attested] and keep it out of
  the column-3 reading that follows.

### D1. Headline (b) is mis-scoped rather than too strong — DISSENT

"Holds for lifecycle semantics" is right for lanes, edges and guards. Read with B2 and B3, the
better summary is: Core at rc9 had several partial, definition-driven layers (authored step DAG,
step contracts, per-Mission workflows, one edge-gate binding) sitting around a hard-coded
lifecycle; Saving Grace removes most of those layers with the governance package and keeps the
hard-coded core. "Hard-coding holds in part for Mission Type behaviour" is true at every state but
hides that the lane is, in some respects, *more* hard-coded than rc9.

### D2. Headline (c) is fair to Core and slightly unfair to the planner — DISSENT

"Not a general-purpose execution mechanism" is defensible. But "loses work packages, worktrees and
gates unless it names a step `implement`" also describes a working opt-in: a convention any
definition can satisfy by naming. That is weak declaration, not absence. The rc9 planner module also
carries step literals and a software-dev default (`rc9:.../planner.py` lines 119-139, 200: `"specify"`,
`"discovery"`, `get_workflow("software-dev-default", ...)`), so "It knows no step name" holds for the
traversal and for the lane, not for the rc9 module as a whole (MINOR).

### D3. Headline (d) reads reusability from coupling, not from attempted reuse — DISSENT (bias)

"Little is reusable as it stands" is the delegate's judgement from imports and shape. Section 8 then
lists six things that deserve to survive, plus the gate registry I would add. "Little" and that list do
not sit well together. "Several mechanisms are reusable; few without separation" is closer to the
evidence.

### D4. The commission's own assumptions passed unexamined — DISSENT

The page adopts "the same fundamental concepts" at every granularity and "should not intrinsically
require four different orchestration models" as yardsticks (section 7's interpretation). Neither was
tested. A release operation (irreversible, gate-heavy, time-boxed) and a research undertaking
(divergent, review returns findings) may legitimately need different coordination models even under
shared semantics. The cost of forcing one model is an abstraction tax on the common case (scenario 2,
which the page says Core serves well). Recursive decomposition is wanted "where appropriate"; the
Operator's answer says "without imposing it universally". The page should say the evidence is
consistent with shared *semantics* and silent on whether one *orchestration model* is desirable. It
should also note that Core, a software-development tool, may simply be the wrong place to look for a
general mechanism, which the evidence is fully consistent with.

### D5. Section 9 leans on Charter's model from Core's side — DISSENT

"Clockwork would add a third and a fourth [piece of knowledge no contract owns]: the work-package
lifecycle ... and the guards for built-in types", and "Which of these a definition's 'guard' is meant to
be is not stated on either side". Adding Core's built-in Python guard chains to a list of things a
contract should own, and asking Charter to say which of Core's three notions its "guard" means, frames
Charter's concepts by Core's incumbent implementation. The commission says Clockwork "should not
independently amend Charter's domain model or contracts to accommodate the incumbent Core
implementation". The page amends nothing, but this framing applies the pressure. Better: "Core evaluates
its own checks for built-in types ahead of what a definition declares; that is Core's to retire, not
Charter's to own."

### D6. "Core's own note is wrong about itself" — DISSENT (fairness to maintainers)

The cited note (`main:docs/architecture/mission-type-resolution.md`) says the runtime is
"'semi-prepared for states & transitions as config.' It reads the *resolved* mission type and acts on it
— it holds no hardcoded per-type knowledge." The note describes an intended layering and calls itself
"semi-prepared". "Overstates" is accurate. "Wrong about itself" is a rhetorical flourish in a public
record about another team's document.

### M1. Proportion — MINOR (bias)

About 2,000 lines over two pages. Cut, in the assessment: section 3's tables that repeat the evidence page
(3.2 and 3.3 could be five lines each with links); section 4's eight-aspect table (on the evidence page);
the "Two disclosures" paragraph (move to Limits); Keystone disagreement 3; four questions (S4); the
clock-factory line. In the evidence page: the duplicated discrepancy notes on `runtime/next` counts, kept
once. I estimate the assessment could be about 450 lines with nothing lost. This is the lens most driven by
my bias.

### M2. Deliverables check against the commission — MINOR

| # | Deliverable | Held? |
|---|---|---|
| 1 | Evidence-backed assessment | Yes, with B1, B2 and B4 |
| 2 | Responsibility and capability comparison | Yes; Candidate tests mixed with Decided (see below) |
| 3 | Execution traces with source references | Yes, on the evidence page (four traces and a custom type) |
| 4 | Candidate conceptual model | Thin: a restatement of the first record plus S5 |
| 5 | Scenarios: simple, composite, recursive | Present; "human, agentic, deterministic and externally orchestrated execution" gets one line in scenario 5 |
| 6 | Alternatives | Yes; S3 |
| 7 | Keystone findings | Yes; S10 |
| 8 | Questions for the Architect | Yes; S4 |
| — | Labels | Present and mostly kept; exceptions noted |

Constraints: research only, held; no production implementation, held; no extension of incumbent machinery,
held in words, though the section 8 "Adapt" cells are design sketches (acceptable as labelled Candidate);
no 4.0.0 prerequisites, held; do not interrupt Saving Grace, at risk (S9); RC9 as instrument, held. Commission
section 3 asks "what it intends to provide": not in the assessment (S6).

Section 5 rows that mark Candidate or Relayed sources (UCap-14, INV-08, the Operator's answer 2, I-01) as tests
the implementation "fails" should be visibly separated from the Decided rows, as the intent delegate advised.

---

## Checked and held

- `src/charter` at main is 77,154 Python lines (`find ... -name "*.py" | xargs cat | wc -l`).
- Contract versions: `CONTRACT_VERSION` 1.40.0 at rc9, 2.0.0 at main and the lane (`orchestrator_api/envelope.py`); Orchestrator floor `_MIN_CONTRACT_VERSION = "1.3.0"` (`host/client.py`), no ceiling.
- The Orchestrator is 4,125 source lines.
- Autonomy flags are in the invokers as stated; `BANNED_FLAGS` lists them.
- Core's note at `mission-type-resolution.md` line 43 contains "holds no hardcoded per-type knowledge".
- The work-package lifecycle files have empty diffs across the three states (lifecycle report, consistent with my diffstats for `status`, `consolidation`).
- `GATE_REGISTRY` with one handler for `in_progress->for_review` exists at all three states.
- The two senses of "R-1" (roadmap ruling against Saving Grace's register) are real.
- Keystone's "Lifecycles declared, not run" and "Guards declared, not run" are listed under "What is not a discrepancy", as the page says.
- The Events-row and the two search-based rows disclose their limits in the cell.
- No Forward Bearings finding on the Orchestrator exists (intent sheet grep), as the page says.
- The planner traversal (`plan_next`) is type-agnostic.

## Dissent to record verbatim

The page's account of direction is wrong. Saving Grace does not move Core towards the definition "for sequencing and away from it for nothing". At rc9 and main, one lifecycle gate was bound to its edge by pack data through a named-handler registry; step actions were run from step contracts; a Mission could select a project-overridable workflow; steps carried authored dependencies. The lane removes all four with the governance package. That is a deliberate interim choice of Saving Grace's, and the page should say so rather than report that nothing moved away.

"Execution almost untouched" should not stand in a headline. The "next" loop, which the page itself calls Core's general part, loses about 4,800 lines between rc9 and the lane. The lifecycle is untouched; execution is not.

The definition binding is better than the page says. A content digest is recorded and the run template is frozen and hashed at every state. What is missing is a source revision, which Saving Grace assigns to a pull request this research did not read, and an immutable prompt source. Filing provenance as a gap for a future undertaking misplaces it.

The conclusion that higher-level coordination needs no software rests on a two-day, unmeasured observation whose own record includes a broken main branch that a deterministic check would have prevented. The honest statement is that neither need nor sufficiency is shown.

The model section claims to add nothing and then adds a rule. "Does not intrinsically establish a new undertaking" does not mean "is an Undertaking only where separately established". The first record's review withdrew the same move once; it should not come back as a table row.

Two harsher and kinder readings are both supported, and the page should name them. Harsher: Core is a software-development tool whose few definition-driven layers lived in the governance package and are being deleted; it should not be looked to as the seed of a general mechanism, and the future undertaking should start from the definition contract, not from Core. Kinder: rc9 already had most of the parts of a definition-driven executor (an authored step DAG, step contracts as data, per-Mission workflows with declared terminals, edge gates bound by declaration to registered handlers, frozen and hashed run templates), lacking only a declared lane set and edges. On that reading Saving Grace is removing scaffolding the future undertaking will want back, and that is worth telling the Architect before it lands.

## What I did not check

- Pull requests #8334 and #8373 (provenance and client).
- Events 12.x, which main pins.
- Whether `in_review → done` is projected as an approval anywhere (the Orchestrator acceptance hypothesis).
- The `planned → blocked → in_progress` bypass and the doctor advice, beyond the delegate's citations.
- The literal counts and the 15-test derivation row by row (I checked the guards, provenance, terminal and Orchestrator rows).
- The permission modes Cloud Kitty agent sessions run in.
- `execution-traces.md` line by line; I read its structure and the sections relevant to the findings.
- Whether WP07 will in fact remove `_GUARD_TABLES` (FR-014 says type-id tables; guards may be read differently).

## Independence

I was commissioned and briefed by the author's coordinating session, on a model of the same family, with attack points the author chose. That shapes where I looked: most of my strongest findings (B1-B4) came from following the brief's prompt to search for definition-driven lifecycle evidence, so the brief did not prevent them, but issues outside the nine named areas got less attention. It does not affect the source checks, which anyone can repeat from the cited paths and commits. Disclosure: I briefly wrote a scratch copy of Keystone's note into the reports directory to read it, against the instruction to write only this file, and deleted it; no repository was touched.
