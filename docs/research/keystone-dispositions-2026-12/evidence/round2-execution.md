---
okf_version: "0.2"
title: "Keystone dispositions: execution and coordination lens, D5 to D9"
description: "D8's minimum definition semantics against three contrasting journeys, Events under D8, coordination, and assurance that carries method. Evidence."
doc_status: draft
updated: 2026-12-20T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, keystone, clockwork]
related:
  - research
  - research/keystone-dispositions-2026-12
---

# Execution and coordination lens: Keystone × Clockwork D8 and handover §5

*Research evidence, 20 December 2026. The report of one delegate of the
Keystone squad's second round, on D5 to D9 (Execution and coordination lens, D5 to D9, profile planner-priti), kept as it
was returned, except for the front matter and this note. The delegate was
started by the coordinating session with a written brief and is not
independent of it (same session, same model family); four of the five
delegates also carried their first-round context. Paths under `/home/user`
and `/tmp` are in the research container. The coordinating session's
reading, the claims it checked for itself and the disposition of each
finding are on the [findings page](../README.md), Part II.*


*Lens `execution`, profile `planner-priti`. Read-only. 20 December 2026. Candidate findings for the synthesis; nothing here is decided.*

**Pins.** Wayfinder `origin/main` `6a0f91b`, D1–D4 branch `research/keystone-d1-d4` `50cfe20`; Charter `main` `888043014` (local) / `c1aa2a3bd` (`origin/main`), ADR-0092 on `kitty/mission-requirement-kinds-01MAAC7F` `e579991e6`; Open Packs `7965ea64`. **I did not read Core's code.** Core statements are Clockwork's recorded findings, or come from Charter's own context sections, and are cited as evidence.

## 1. Profile loaded, and what I applied

- **Profile and context.** I ran `spec-kitty agent profile show planner-priti` and `spec-kitty charter context --action research --profile planner-priti` (4.0.0rc9) inside the Wayfinder checkout.
- **What I applied:**
  - the profile's initialization (decompose, sequence, find risks early; do not make architectural decisions);
  - its avoidance boundary (no implementation, no architecture design), so semantics below are *candidate*;
  - DIRECTIVE_003 (decisions traceable to records);
  - DIRECTIVE_053 (unit of work first, applied to the follow-ups in §5 of this report);
  - DIRECTIVE_056 (purpose before proxy);
  - the procedure `adversarial-squad-deployment` (this lens, with an opposed lens elsewhere). No tactics are bound.
- **A §5 data point the instrument itself gave.** The context reported "Template set not selected in charter; fallback 'software-dev-default' applied". It resolved 14 software paradigms (git-flow, trunk-based, BDD and others) and the directive `USE_MUTATION_TESTING_TO_VALIDATE_TEST_QUALITY` for a planner doing research in a documentation repository. *Fact* (my run). This is RC9 evidence, not current Core.

## 2. Findings

### A. What Wayfinder already intends, and where D8 agrees or conflicts

1. **[INFO] wayfinder@6a0f91b:docs/adr/0008-…md:201 and Charter@888043014:docs/adr/0089-…md.** *Fact.* ADR-0008 (Proposed) and the 17 December rulings already decide most of D8 for the **Work Package lifecycle**:
   - executable definitions (D-1b);
   - coordination decides transitions;
   - Events records them;
   - open state vocabulary;
   - declared terminal outcomes;
   - an override is an authorised decision.

   Charter ADR-0089 (Accepted 18 Dec) carries the reference, `work_package_moves`, `completes_when` and guards attached to transitions. **D8 generalises from the WP lifecycle to the whole undertaking definition**: steps, Mission-level progression, actions and completion. *Interpretation:* this is an extension, not a contradiction. **Recommendation:** treat D8 as the scope of the future undertaking ADR-0008 §8 names. Do not open a parallel record.
2. **[MAJOR] wayfinder@6a0f91b:docs/plans/roadmap.md:374–397.**
   - *Fact.* §8 is titled "definition-driven **transition** execution", and its "What it is for" names Work Package transitions only.
   - *Fact.* Its row "Engineering capital to keep" (configurable step sequences, frozen and hashed definition, lifecycle-neutral integrity checks) comes from the 17 Dec research disposition.
   - *Interpretation.* D8 says "Do not presume restoration of RC9's partial definition-driven layers or preservation of current Core", and assess only after Saving Grace. The row conflicts with that if it is read as mechanisms to keep.
   - **Recommendation:** qualify §8, do not rewrite it:
     - widen its scope to undertaking execution per D8;
     - read "engineering capital" as *guarantees to preserve* (recorded-definition continuity, lifecycle-neutral record integrity), not as code to keep;
     - say that "Sequencing: with Saving Grace" is now specified by D8 as *after* Saving Grace.

   Whether the 17 Dec "keep" yields to D8's "do not presume" is the **Architect's to say** (Q-E1).
3. **[MINOR] wayfinder@6a0f91b:docs/plans/roadmap.md:431 and the handover §D8, last paragraph.** *Fact.* The handover says "roadmap §8 (its R-1, not the similarly named Saving Grace register)". The roadmap's R-1 is the 14 December ratification of Core #8039's re-scoped **release gate**. §8 itself has no R-1. Saving Grace's R-1 is "no lifecycle transfer in 4.0" (the Clockwork archaeology debrief). *Interpretation:* the intended reading is probably "R-1 = legacy qualification and successor integration are distinct undertakings, so D8 is no 4.0.0 gate". **Recommendation:** in the source record, name the register under P5.2 (the Q5 answer) and ask the Operator to confirm the reading. Do not guess it.
4. **[MAJOR] wayfinder@6a0f91b:docs/architecture/domain/operational-coordination.md:118 and undertakings-and-coordination.md.**
   - *Fact.* The domain says a state machine interpreting a lifecycle is a candidate mechanism that is "required for none".
   - *Fact.* It is Decided that a Mission Type is not a prerequisite and that a Governed Operation needs no recipe.
   - *Interpretation.* D8's "Core is to become a non-preconfigured FSM executor" is direction for **Core's realisation**. It does not say that every undertaking must be given a definition. Read the other way, it would contradict Decided text, and Ops would need definitions.
   - **Recommendation:** refine D8's wording: "where an undertaking is coordinated through a supplied definition, Core interprets it". An Op stays definition-free.
5. **[MINOR] Charter@888043014:docs/adr/0089-…md, decision 3.** *Fact.* Mission-level progression and one instance per Work Package run side by side (statechart-like). *Interpretation:* "FSM loop" undersells this. One definition yields several concurrent machine instances, so the executor maintains instances, not one state. This is a refinement of wording only.
6. **[INFO] wayfinder@6a0f91b:docs/research/operation-clockwork-2026-12/implementation-archaeology.md §3.3–3.4, §10 Q1.** *Fact, recorded evidence.*
   - The WP lifecycle is fixed in code at all three pins, and Events holds a second edge table.
   - Behaviour is bound by the step name `implement`.
   - Q1 lists six things a definition could decide. It is explicitly "not a list to restore".
   - The Operator's disposition: "Assess which definition-driven capabilities we actually require".

   **Recommendation:** make Clockwork Q1, ADR-0089 open questions 2 to 4, and ADR-0008's "Not decided here" the agenda of **one** requirements undertaking (U1 below), not three.

### B. Candidate minimum definition semantics (two contrasting undertakings, one executor)

Three journeys are used:
- **S**, software development: specify, then implement, then review, with rework, then complete.
- **R**, architectural research: frame, then investigate, then challenge, with a loop back for more evidence, then publish.
- **T**, retirement: retire a responsibility from one component once another has qualified its replacement. This is Clockwork scenario 4. Its distinctive parts are an irreversible step, a guard on an external fact, and the terminal outcomes "retired" and "withdrawn".

All of the below is *Candidate*. "Carried" means it is in Charter's **published** pack schema at `888043014` (*Fact*, read from `contracts/packs/schemas/*.schema.json`). "Decided-not-built" means an accepted Charter ADR whose schema work is not done.

| Element | Why it is needed (S/R/T) | Must NOT include | Charter contract | Open Packs |
|---|---|---|---|---|
| **Definition identity** (id, revision, digest) | Work in flight keeps its definition; facts reference it (ADR-0007 §5, ADR-0008 §3) | Cache of current governance; compatibility translation | Pack id/version; digest is a Core recording | n/a |
| **Steps**: id, purpose, role, expected inputs and outputs | All three need named activities. The executor facilitates; it does not infer | Behaviour keyed on a step id (`implement` gives worktrees); tool commands as the practice; mandatory stages | **Carried**: `steps`, `role`, expected in/out artefacts with `blocking`. Also `substeps.command`, `path_conventions.tests`, `model_tier` (see §C) | Authors S (`software-dev`), R (`research`), documentation and others |
| **Progression**: initial, permitted next moves including back-edges, dependencies between WPs | S needs rework; R needs the "more evidence" loop; T needs an ordering against another undertaking's outcome | Universal stage list; scheduling, concurrency, retry and timeout policy; cross-undertaking orchestration | **Not carried.** List order only (ADR-0044 d4); ADR-0050 d8–11 `transitions` accepted, absent from the schema. WP dependencies are not declared | Research is authored **linear** (scoping, methodology, gathering, synthesis, output, accept, retrospect). R's loop cannot be expressed |
| **Lifecycle**: states as open ids, transitions with events, initial, terminal states **with a declared outcome** | WP standing (S); a claim's standing (R: open, challenged, sustained, withdrawn); T's irreversible "retired" | Global lane enum; a liveness rule; a declared bypass or `force` (an override is an authorised decision outside the definition) | **Carried**: `lifecycle` kind (initial, states, terminal flag, transitions, guards). Terminal *outcome* not carried (ADR-0089 Q3 open). Mission → lifecycle reference decided-not-built | Authors one lifecycle, `work-package`: Core's nine lanes, for S |
| **Guards**: a named condition on a transition, with config, blocking, and an indeterminate policy | S: review approved. R: a challenge answered. T: replacement qualified (external evidence) or a human decision | The implementation (kept apart by `implemented_by`); who holds authority (organisational domain); Events evaluating it; an expression language | **Carried**: `guard` kind (`implemented_by`, `interface`, `on_indeterminate`, limits); guards on lifecycle transitions. Asset runner and trust (#157, #340) open | Authors five guards, all S-specific |
| **Actions**: what entering a state or step, or taking a transition, entails, as a **named capability request** (isolated workspace, performer request, emit fact) | S needs a workspace; R needs a performer brief; T needs an irreversible external act requested with attribution | Arbitrary code as a requirement; a workflow script; a transport. The executor must refuse intelligibly a capability it lacks (D7's refusal semantics) | **Not carried.** ADR-0050 d15–16 (`on_enter`/`on_exit`/`on_transition`, emit; code behind #157) are not in the schema. The step-name binding substitutes for it (Clockwork) | None |
| **Completion**: a step's completion condition; the undertaking's ending; what counts as evidence of fulfilment | S: all WPs done. R: "sufficient" is a judgement. T: retired, or withdrawn unfulfilled | Treating ending as fulfilment (I-01); mandatory numerical thresholds; deployable increments; a universal acceptance stage | `completes_when` decided-not-built (ADR-0089 d5); `requires_substantive_spec`; blocking outputs; `requirement_kinds` (ADR-0092, branch) | Software-dev and research both set `requires_substantive_spec: true` |

**Read-off** (*Interpretation*).
- **Charter's contract today carries enough for S's work-package half.** It cannot express R's loop or T's external guard plus irreversible action, both of which need progression and actions.
- **The decisive gaps are Charter's, not Core's:**
  - Mission-level transitions;
  - actions as capability requests;
  - declared terminal outcomes;
  - the built ADR-0089 fields.

  This is D1 applied: correct Charter, not Core's representations.
- **Open Packs owns the remedy for R.** A research definition with a challenge loop and its own claim lifecycle is authoring work, once the contract can carry it.

### C. Events under D8: continuity, not legality

*Interpretation, from ADR-0008 §3, the 18 Dec direction and D8.*
- **What Events must do:**
  - record attributable progression facts carrying open state ids and a reference to the definition revision;
  - keep record integrity: form, identity, ordering, correlation;
  - apply the record's own continuity semantics to missing predecessors, duplicates, competing writes and recovery;
  - record an override as an attributed decision;
  - supply facts to projections and UIs.
- **What Events must not do:**
  - hold an edge table;
  - evaluate guards;
  - decide whether a backward move is "forced". *Fact* (Clockwork §3.3): today Events' table does decide this;
  - consult Charter;
  - own a lane vocabulary;
  - compute next moves;
  - be mandatory for coordinated work (ADR-0006 D2).
- **A usable test:** *if a rule would change when the definition changes, it is legality and is not Events'.*
- **Record-definition drift** (digest checks) is coordination's to detect, not Events'.

### D. Higher-level coordination

- **What already does the work.** *Fact, recorded evidence* (Living Blueprint §3; ADR-0009 Accepted): a dispatcher, one session per undertaking, and per-repository landers carry decomposition, concurrency, monitoring, sequencing, referral and landing. They use harness tools, guidance and operator relays. No events and no service are involved.
- **What the software covers.** *Fact* (Clockwork debriefs):
  - the Orchestrator drives one software Mission and "is not a 4.x commitment yet";
  - Kestra-class tools bring their own definitions;
  - no software carries scenarios 3 to 5.
- **Why no orchestration service follows.** *Interpretation:*
  1. ADR-0009 step 7 is a contextual decision, and the stable reasoning paths are not yet known. False Dawn, relay burden and omissions are still producing learning.
  2. A service would add the runtime mediation D8 and the commission exclude.
  3. D8's executor runs *one* undertaking's definition. Cross-undertaking coordination is a different responsibility, and putting it into the executor would bring the service back.

  Recursive composition stays legitimate: a coordinating undertaking may itself have a definition. Delegation does not establish an undertaking.
- **Recommendation:** durable realisation of stable paths goes to Open Packs procedures first (the internal `landing-contributor-prs`, `semi-auto-delivery`, `mission-wrap-up-sequence`, named in standing orientation and not read here). Software comes later, if ever.

### E. Assurance mechanisms that appear to preserve historical methodology (§5)

Each row is evidence, then interpretation. "Keep" means a valuable practice; "reconsider" means a contextual prescription.

1. **open-packs@7965ea64:packs/foundation/missions/software-dev/templates/spec-template.md:20,93,94.**
   - *Fact:* user stories "Deployed independently", measurable NFR thresholds, delivery label and no-op mark on every row.
   - *Interpretation:* valid content for a software recipe. The functional/quality/constraint distinctions and non-vacuity are **keep**. Universal use or tool enforcement is **reconsider**.
2. **open-packs@7965ea64:packs/foundation/missions/research/research.mission-type.yaml:23,60** and `templates/research-spec-template.md`.
   - *Fact:* `requires_substantive_spec: true`; a spec, a plan and `kitty-specs/` paths; seven linear steps; MUST-level CSV registers and a citation format.
   - *Interpretation:* research cast as the software pipeline. **Reconsider.**
3. **Charter@888043014:contracts/packs/schemas/mission-type.schema.json:110,213,362.**
   - *Fact:* the contract fields `substeps.command`, `path_conventions.tests` and `requires_substantive_spec`. Open Packs fills `command` with `spec-kitty charter context --action …`.
   - *Interpretation:* "tool-specific CLI commands as the definition of practice" has entered the **contract**, not only the content. **Reconsider** in U2.
4. **RC9's governance defaults.** *Fact* (§1 above): the fallback is `software-dev-default`. *Interpretation:* "absent means a software default", which Charter ADR-0089 d2 and ADR-0092 d3 reject. Evidence only.
5. **The Orchestrator's review verdict on an exit code, and Muster's static gate.** *Fact, recorded* (Clockwork). *Interpretation:* assurance by proxy. It is performative adherence, not methodology as such.
6. **The Open Packs WP lifecycle and its five guards.** *Fact:* Core's nine lanes, including `spec-kitty-pre-review`. *Interpretation:* legitimate as S's configuration (ADR-0089 d2: absent means none). Entanglement would come only if it became the default for R or documentation.
7. **Wayfinder.** *Interpretation:*
   - **keep**: §8's qualification ("materially different lifecycles", AS-11), the Work Package page's "no mandatory review stage", and evidence by path and commit;
   - **no Wayfinder mechanism found to reconsider**.

### F. Charter ADR-0092, the universal requirement ID format (relayed request)

1. **Where it stands.** *Fact.*
   - ADR-0092 is Accepted (20 Dec) on branch `kitty/mission-requirement-kinds-01MAAC7F` `e579991e6`. It is **not on Charter `origin/main` `c1aa2a3bd`**.
   - Decision 4: one format `[<mission-slug>#]<PREFIX>-<digits>[<suffix>]` for every kind and type, stated once in the packs contract README. Its dated note already flags reconciliation against §5.
   - Decision 3: absent means **no** kinds, not a default.
   - Decision 7: checking stays Core's interpretation.
   - `coverage: gated` means "must map to planned work".
2. **What it preserves.** *Interpretation.*
   - It moves type-blind kinds out of Core into the definition (D8-aligned and anti-entanglement).
   - It makes kinds optional.
   - It gives traceable references a recognisable syntax.

   That is the **"traceability and meaningful references"** practice §5 says to keep.
3. **What is historical, residually:**
   - The format binds every type that opts in, and cannot vary without a contract change.
   - `PREFIX-digits` presumes enumerable atomic requirements. That does not fit concerns such as "keep the author's voice" (Wayfinder's Work Package page), or a research question.
   - `gated` presumes planning into Work Packages, as the ADR's own risk admits.
   - Universality is a parser's convenience promoted to the practice, a mild proxy.
4. **Reconciliation without reopening.**
   - Wayfinder records a reading: the format is the contract syntax *for types that declare requirement kinds*. It is not a requirement that undertakings carry numbered requirements.
   - U1's journeys test that R and documentation run governed with **no** `requirement_kinds`, and that Core's flip honours "absent means none".
   - If a journey needs another reference form, an **additive** Charter decision follows (a per-kind pattern, or `gated` re-expressed as a declared completion condition), on evidence.

   ADR-0092 proceeds as ruled.

## 3. Where this lens does not apply

D3 and D4 (no execution consequence beyond D1–D4's synthesis). D5 and D6, except that a guard condition's normative force is not statement-level classification. D7 beyond its refusal semantics, which I reuse for missing capabilities. I make **no** assessment of Core's surviving machinery.

## 4. Records requiring qualification or supersession

- **Wayfinder:**
  - roadmap §8: scope, "engineering capital", sequencing (A2);
  - ADR-0008 (Proposed): a pointer that D8 widens its future-undertaking scope (Architect's call; no edit to the Accepted ADR-0007);
  - operational-coordination's Mechanisms paragraph: a note that D8 concerns Core's realisation (A4);
  - the open decision "Whether work in flight keeps its definition", which D8 bears on;
  - R-1 naming in the new source record (A3).
- **Charter (evidence for its owners):**
  - ADR-0050 d8–11 and d15–16 accepted but not in the schema;
  - ADR-0089's follow-ups unbuilt;
  - ADR-0092 d4 flagged (§F);
  - `substeps.command`, `path_conventions` and `requires_substantive_spec` for §5 review.
- **Open Packs:** the research mission type and template (§E2).

## 5. Retirement candidates, missing capabilities, questions, follow-ups

**Retirement candidates** (contract and content only, no Core machinery):
- `substeps.command` as a contract field, after actions-as-capabilities exist;
- "list order is the only order" as semantics, kept only as authoring shorthand;
- the software-shaped research template's MUSTs, as foundation defaults.

**Genuine missing capabilities** (no new subsystem): Mission-level transitions in the contract; declared actions as capability requests; declared terminal outcomes; WP dependency declarations; a progression-fact and override representation (ruling 5, deferred).

**Questions for the Architect:**
- **Q-E1.** Does D8's "do not presume preservation" supersede §8's "engineering capital to keep", read as guarantees?
- **Q-E2.** Is an undertaking definition optional, so that Ops run without one? (Recommended: yes.)
- **Q-E3.** Which R-1 does the handover mean?
- **Q-E4.** Terminal outcome vocabulary (ADR-0089 Q3): the minimal shared set (complete/abandoned; fulfilled/ended-unfulfilled), and who records it.
- **Q-E5.** Do actions name capabilities and never code, until #157?

**Follow-up undertakings** (not commissioned; none is a 4.0.0 gate):
- **U0, Wayfinder reconciliation** (an Op, inside PR #117's extension).
  - *Entry:* Architect review.
  - *Content:* §4's Wayfinder items.
- **U1, journey-derived definition semantics** (a Wayfinder research Mission). It absorbs Clockwork Q1, ADR-0089 Q2–Q4, ADR-0008's undecided list, the §5 audit and the ADR-0092 test. It does not overlap with them.
  - *Entry:* the Architect answers Q-E2. It reads Core only as recorded evidence.
  - *Timing:* the handover's candidate order puts it after Saving Grace. Because it assesses no machinery, it could start earlier. Starting early is the Architect's choice.
- **U2, contract and content reconciliation** (a Charter Mission plus Open Packs work).
  - *Entry:* U1's semantics reviewed; Keystone's D1–D4 phase 2/3 minor in hand (to share a breaking 0.x release).
  - *Content:* the gaps in §B; Open Packs authors R with a loop, plus T or documentation.
- **U3, assessment of Core's surviving capability** (Clockwork/Core).
  - *Entry:* **Saving Grace complete**, U1 available.
- **U4, definition-driven execution and its qualification** (roadmap §8).
  - *Entry:* U2 released; U3 disposed.
  - *Qualification:* S, R and T through one executor, with no step-id special cases.
  - *Jointly:* the Events retirement of its edge table.
- **U5, the Events progression-record contract** (Events).
  - *Entry:* U1's fact and definition-reference needs.
  - *Timing:* design in parallel with U2, realise with U4.
- **U6, ADR-0009 practice for higher-level coordination.** Ongoing, no entry condition. It distils into Open Packs procedures. No service.

**Sequence:** U0, then U1 (U6 throughout), then U2 with U5 design, then [Saving Grace done], then U3, then U4 with U5.

## 6. Verdicts

- **D8: accept, refined.**
  - It concerns Core's realisation; definitions stay optional.
  - The executor maintains several instances.
  - Read "engineering capital" as guarantees.
  - Actions name capabilities.
  - Completion separates ending from fulfilment.
- **Handover §5** (research interpretation): **accept as a lens.** The evidence (§E) supports it at contract level, not only content.
- **ADR-0092:** proceed as ruled. It is **mostly preservation**; the universal format is a residual prescription to qualify, not to reopen.
- **D1:** confirmed by this lens. The gaps are Charter's to correct.
