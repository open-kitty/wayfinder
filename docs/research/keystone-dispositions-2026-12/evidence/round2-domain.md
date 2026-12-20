---
okf_version: "0.2"
title: "Keystone dispositions: domain architecture lens, D5 to D9"
description: "Whether D1 to D9 cohere with the intended architecture, and which Wayfinder records D5 to D9 qualify. Evidence."
doc_status: draft
updated: 2026-12-20T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, keystone, clockwork]
related:
  - research
  - research/keystone-dispositions-2026-12
---

# Domain architecture lens — Keystone × Clockwork, D5–D9 (with D1–D9 joint coherence)

*Research evidence, 20 December 2026. The report of one delegate of the
Keystone squad's second round, on D5 to D9 (Domain architecture lens, D5 to D9, profile architect-alphonso), kept as it
was returned, except for the front matter and this note. The delegate was
started by the coordinating session with a written brief and is not
independent of it (same session, same model family); four of the five
delegates also carried their first-round context. Paths under `/home/user`
and `/tmp` are in the research container. The coordinating session's
reading, the claims it checked for itself and the disposition of each
finding are on the [findings page](../README.md), Part II.*


Lens: domain. Profile: `architect-alphonso`.

**Pins.**
- Wayfinder `origin/main` `6a0f91b`, cited as `wf`.
- The D1–D4 synthesis: `research/keystone-d1-d4` `50cfe20`, `docs/research/keystone-dispositions-2026-12/README.md`, cited as `syn`.
- Charter `888043014`.
- Keystone head `9ea4cf53`.
- Handover `hb-unesc.md`, sha256 `6704215e…`, checked.

I worked read-only and wrote only this file.

## 1. Profile loaded and what I applied

- I reloaded `spec-kitty agent profile show architect-alphonso` and `spec-kitty charter context --action research --profile architect-alphonso` (rc9), both from inside `/home/user/wayfinder`.
- **Initialisation:** design and evaluate. No implementation.
- **Primary focus:** component boundaries.
- **Avoidance boundary kept:** I make no assessment of Core's surviving execution machinery. I read no Core code. Clockwork findings appear only as cited evidence.
- **Directives applied:**
  - 001 architectural integrity
  - 003 decision documentation
  - 031 context-aware design
  - 032 conceptual alignment
  - 044 canonical sources
  - 056 purpose before proxy, which takes precedence: keep the guarantee, not the mechanism
- **Directives not applicable to a read-only review:** 041, 043, 051.
- **Tactic:** `dependency-hygiene`, applied to dependencies between domains.
- **Charter context:** catalogue defaults.
- **Labels:** findings are marked **Fact** (I read it myself) or **Interp.** (my reading).
- **D10–D13:** not presumed. That includes D12, combination semantics.

## 2. Findings

### D8 — definition-driven undertaking execution

**F1 [HIGH] D8 turns the state machine from a candidate mechanism into the agreed realisation for Core only. Wayfinder must not read it as the realisation of operational coordination as a whole.**
- **Fact.** `wf:docs/architecture/domain/operational-coordination.md:118`: "A state machine that interprets a lifecycle … [is a] candidate mechanism … They suit some work and are required for none."
- **Fact.** The "Transition authority" section of the same page: "That a state machine is the mechanism stays a candidate realisation; the allocation holds whatever interprets the definition."
- **Fact.** D8, and the handover §1: "Core is to become a non-preconfigured, definition-driven finite state machine executor."
- **Interp.** These are compatible only if the two statements are kept at different levels:
  - Operational coordination remains a domain responsibility. It can be met by a person, an agent or a mechanism (same page, "Purpose and scope").
  - When it is met by Core interpreting a supplied definition, the agreed realisation is a definition-driven FSM.
- **Recommendation:** qualify both statements. The FSM becomes agreed direction for Core's realisation. It is not a requirement on coordination in general. Without that, D8 quietly brings back the "software-development state machine disguised as a generic engine" one level up, as "all coordination is an FSM".

**F2 [HIGH] D8's "Completion: declared fulfilment conditions — executor determines whether fulfilled" collides with a Wayfinder invariant unless it is narrowed.**
- **Fact.** `wf:…/operational-coordination.md`, Responsibilities: "That an arrangement reached its last step does not establish that the Undertaking fulfilled its Objective". This is a Candidate, accepted in principle on 20 December.
- **Fact.** `wf:docs/context/glossary.md`, "fulfilment": "The end of a pursuit does not establish it (I-01)".
- **Fact.** `wf:docs/architecture/domain/information-ownership.md`: "Fulfilment judgement: the accountable party".
- **Interp.** The executor can determine whether the *definition's* completion conditions hold, meaning the arrangement has finished. It cannot determine whether the *Undertaking's Objective* is fulfilled.
- **Recommendation:** in the Wayfinder record of D8, read "fulfilment conditions" as "the arrangement's declared completion conditions". Cite I-01. This is a refinement, not a reconsideration.

**F3 [MEDIUM] D8's executable definitions sharpen the open entry "Recipes and binding governance in Charter". They do not answer it.**
- **Fact.** Wayfinder holds that a Mission Type is "advisory unless governance requires it" (`wf:…/undertakings-and-coordination.md`, "Mission Types").
- **Fact.** `wf:docs/plans/open-decisions.md`, "Recipes and binding governance in Charter", asks whether the two are told apart.
- **Interp.** D8 puts guards and actions inside the definition Charter supplies.
  - Read: once an arrangement chooses to run under a definition, its guards bind *that arrangement*. That is a coordination matter, and a deviation is an authorised override (ADR-0008 §6).
  - A guard binds as *governance* only when established governance requires the recipe or the guard.
- **Recommendation:** record this reading as a Candidate under that entry. Otherwise "advisory recipe" and "executable guard" look like a contradiction.

**F4 [MEDIUM] D8 widens ADR-0008 and roadmap §8 from the Work Package lifecycle to the whole undertaking definition.**
- **Fact.** ADR-0008 §1 (Proposed) and roadmap §8 (`wf:docs/plans/roadmap.md`) speak of Work Package transitions and lifecycles.
- **Fact.** D8 adds steps, progression, actions and completion.
- **Fact.** ADR-0008 §1 already allows "Mission-level progression and Work Package progression need not share an identical state machine".
- **Interp.** The allocation is unchanged. Charter supplies; coordination decides legality; Events records continuity (`wf:…/operational-coordination.md`, "Transition authority", the 18 December table). Only the scope grows.
- **Recommendation:** do not edit Proposed ADR-0008 into a larger record unilaterally. Either extend it on the Architect's instruction, or note D8 as its successor scope.

**F5 [MEDIUM] Roadmap §8's "Engineering capital to keep" presumes preservation, which D8 and the commission forbid deciding now.**
- **Fact.** `wf:docs/plans/roadmap.md:397` reads "Engineering capital to keep: Configurable Mission step sequences; freezing and hashing of the consumed definition; the record's lifecycle-neutral integrity checks".
- **Fact.** Handover D8: "Do not presume restoration of RC9's partial definition-driven layers or preservation of current Core". The commission: "Do not prematurely … commit to preserving incumbent machinery".
- **Recommendation:**
  - Restate the row as guarantees to keep: continuity of the consumed definition (ADR-0007 §5), and record integrity independent of lifecycle.
  - Move the mechanisms to "evidence for the post-Saving Grace assessment".
  - This is supersession by direction. The page is not accepted, so a page edit is enough.

**F6 [LOW] "R-1" is an ambiguous identifier.**
- **Fact.** Roadmap R-1 is the 14 December release-gate ruling (`wf:docs/plans/roadmap.md:431`).
- **Fact.** Handover D8's "roadmap §8 (its R-1)" and Keystone KD8 refer to the governance-transfer research's R-1, "whether the lifecycle transfer … is part of 4.0" (`wf:open-decisions.md`, "ADR-0007's undecided list…"). That entry says "That R-1 is not answered by these".
- **Interp.** D8 answers it: "This is not a new 4.0.0 gate", and remediation "can follow after 4.0.0".
- **Recommendation:**
  - Record the governance-transfer R-1 as answered by D8.
  - Name the undertaking by its §8 title, never "R-1".

**F7 [LOW] D8 and Charter's guard model.**
- **Fact.** Charter ADR-0054 makes a guard "implemented by an executable pack asset", run by the consumer. This is cited as evidence in `wf:open-decisions.md`, "Whether, and how, pack-supplied executable code is trusted".
- **Fact.** D8: "Distinguish declared conditions/actions from implementation … no arbitrary-code execution requirement".
- **Interp.** D8 qualifies ADR-0054. A declared guard may be met by a built-in capability, a person or an external check. Pack-shipped code is one option, not the definition of a guard.
- **Recommendation:** keep the trust entry open. Note that D8 lowers its urgency.

### D6 — statement-level normative force

**F8 [MEDIUM] D6 coheres with Wayfinder's direction. It leaves the entry's real question open, which is right, but must keep the entry's one minimum rule.**
- **Fact.** `wf:open-decisions.md`, "Statement-level normative force": force is "established by whoever adopts"; "an author's conviction is not force". Recommendation: "whichever is taken … an answer says whose statement a force is".
- **Fact.** `wf:…/knowledge-establishment-and-guidance.md`, "Five normative concerns": "authorial recommendation; adopter-established normative force; operational applicability; …".
- **Interp.**
  - D6's first two distinctions *are* Wayfinder's first three concerns.
  - D6's third distinction, **communicative purpose** (instruction, rationale, background, example), is new to Wayfinder. It sits beside "considerations" under suitability ("Seven things kept apart").
  - D6 declines #516 and defers the "what force attaches to" question. That matches the entry's "Decision required now? No".
- **Fact.** In Charter, `enforcement: required | lenient-adherence | advisory` is a token the author writes on a directive (same entry, Evidence).
- **Interp.** Under D6 ("an author labelling an instruction REQUIRED does not establish its authority"), a consultation answer that presents that token as established force breaks D6.
- **Recommendation:**
  - Record D6 as answering the entry's alternatives "not now".
  - Keep "an answer says whose statement a force is" as the one guarantee in force meanwhile.
  - Add *communicative purpose* to the five normative concerns as a distinction, not a field.

**F9 [MEDIUM] D6 refines the D1–D4 synthesis on the preset floor.**
- **Fact.** `syn` §1 and §9 Q1: the preset must-have floor carries a Decided guarantee and must be "replaced" before levels go, with the "floor tightening along lineage".
- **Interp.** The floor is a *publisher's* statement. Keystone K1 says so, and J4 adds that "Publisher authority must not be conflated with adopter authority".
- **Interp.** D6 makes the floor's force depend on the adopter having adopted the pack that carries it. The answer must then say the floor is the publisher's statement taken up by adoption, not the adopter's own decision.
- **Recommendation:** amend `syn` Q1 to read "floor binds through adoption, attributed to its author". This does not decide D12.

### D9 — project-authored governance

**F10 [MEDIUM] D9 answers ADR-0007 release condition 4 in substance. The record's columns need qualifying.**
- **Fact.** `wf:docs/adr/0007-…md`, "Release conditions": "A route for a project's own governance material into Charter | Charter and Core | Not met. Core's project-local pack was refused at registration".
- **Fact.** D9: the ordinary offering, registration and establishment route. "Manual registration and activation of conforming … material is sufficient". No special project-pack representation. No release gate.
- **Fact.** G-11 Q2 splits the work four ways: authoring, facilitating, authorising, and Charter. "No exclusive ownership of elicitation is assigned to Core" (`wf:docs/context/architect-disposition-2026-12-20-g11.md`). G-11 Q5: "Qualified manual installation and registration remain sufficient".
- **Interp.**
  - The route is Charter's ordinary registration plus an author's conforming pack.
  - Core has no part in it beyond consuming the activation. "Charter and Core" therefore becomes "Charter, and the material's author".
  - The refusal ("project-local pack was refused") becomes a *conformity* fact about that material, not a missing route.
  - With D3 there is no "project pack" level to register at.
- **Recommendation:** have the Architect record condition 4 as met by a documented, qualified manual registration journey, consistent with Forward Bearings §3 ("Do not infer an additional release commitment…"). Do not mark it met on own initiative. Under ADR-0001 that is the Architect's call.

**F11 [LOW] D9 also supports ADR-0007 §2 (D-1a).**
- **Fact.** ADR-0007 §2 (D-1a): "No organisational layering, project-over-installation overrides … Duplicate identifiers must produce an intelligible refusal rather than implicit precedence."
- **Interp.** D3 and D9 extend the same principle from Core to Charter: the explicit `overrides`-or-refuse rule from `syn` §3.3.

### D5, D7, and joint coherence

**F12 [MEDIUM] D7 closes the dependency the first round left open.**
- **Fact.** Round 1 (my F5; `syn` §2) said D2 moves "each project must have an unambiguous authoritative governance provider" onto the consumer's project-to-activation binding, "KD7, open".
- **Fact.** D7: "Connection/discovery and credentials belong to consumer configuration … No universal pointer schema".
- **Interp.**
  - The Q4 guarantee is carried by each consumer's own configuration.
  - The research recommendation that the D-3a key belongs to "the pointer schema's owner" (`wf:open-decisions.md`, "ADR-0007's undecided list…") is overtaken. D7 makes "operation requires unavailable input → refuse" the rule and defers any key "until a concrete need".
  - D-3a is answered in behaviour. Its form is deferred.
  - Wayfinder #83 can be marked deferred-by-direction. That is for its owner.

**F13 [LOW] D5 is coherent.**
- **Fact.** The Wayfinder entry "The vocabulary of intellectual relationships": statements "must not collapse into one graph-edge semantic". It recommends "an intellectual relation is never traversed to decide what is adopted or what binds".
- **Interp.** D5's "identity follows semantic meaning" is that principle.
- **Interp.** D5's admission of cycle restrictions "for strict prerequisites and inheritance" fits `syn`'s use of `overrides` as the precedence carrier. A replacement relation warrants acyclicity on semantic grounds.

**F14 [MEDIUM] Joint coherence: D1–D9 are consistent. Terminology is the risk.**
- **Interp.** D8 says "undertaking definition". Wayfinder's glossary has *Undertaking* (the pursuit, an instance) and *Mission Type* (a reusable recipe).
- **Interp.** "Executable undertaking definition" can be read as defining the Undertaking itself. That would contradict "independent of its coordination arrangement" (`wf:glossary.md`, "Undertaking").
- **Recommendation:** map "undertaking definition" in the glossary as follows:
  - a reusable definition, meaning a Mission Type with the lifecycles it references;
  - the recorded consumed definition per Undertaking (ADR-0007 I-1).

  Both are definitions *of an arrangement*.

### Methodological entanglement (handover §5) in Wayfinder's own pages

**F15 [MEDIUM] Wayfinder's domain pages are largely de-entangled, and say so. One term collides.**
- **Fact.** The pages deliberately use non-software examples, such as a book, a safety programme and a packing line. They state:
  - "A Work Package is intended work, not a session, a branch or a record" (`wf:…/work-packages-and-execution.md` front matter);
  - "none is a mandatory stage" for disposition (`wf:glossary.md`, "disposition");
  - "Work Package decomposition is contextual" (`…/work-packages-and-execution.md`, "Decomposition and execution arrangement").
- **Fact.** "Lane" is used in two senses.
  - As a **state**: "nine-lane software-development state machine" (`wf:docs/plans/roadmap.md:382,392`); "global lane taxonomy" (`…/operational-coordination.md:161,170`).
  - As a **grouping** of Work Packages into a sequence: "(a 'lane' in existing practice) is an arrangement" (`…/work-packages-and-execution.md:521`; `wf:docs/architecture/logical-architecture.md:131`).
- **Interp.** Both are incumbent Core vocabulary. Using one word for both carries the tool's model into the reference.
- **Recommendation:**
  - Use "state" (of a lifecycle) and "sequence" or "grouping" (of work).
  - Keep "lane" only in quotations and observed-implementation pages.

**F16 [LOW] Residual software shape in the disposition vocabulary.**
- **Interp.** Contribution, Target and incorporation generalise "change → review → merge into target".
- **Fact.** Contribution is defined broadly: "an artefact, a finding, a decision or another result".
- **Interp.** The Saving Grace counterexample (handover §5: fulfilment as "the demonstrable absence of an engineering liability") fits, but no Wayfinder example shows it.
- **Recommendation:** add a retirement or removal example to Contribution and incorporation. Add a research journey example, using D8's "Publish findings", to the Mission Type page. That way the reference is exercised by contrasting journeys, as handover §5 asks, without a new template.

**F17 [LOW] An honest self-observation, offered as a question rather than a finding.**
- **Fact.** Wayfinder's own record-keeping includes source-record hashes, relay statements and `verified` stamps.
- **Fact.** G-11 Q3 warns that "excessive administrative instructions and historical records" contribute to "performative adherence".
- **Interp.** That apparatus serves ADR-0001's authority traceability, which is a real purpose. Whether its *volume* is proportionate is a fair question for the Architect. I do not recommend a change.

## 3. Where this lens does not apply

- Suitability or salvage of Core's execution machinery: excluded by the commission. I read no Core code.
- Contract shape of definitions (steps, guards, actions) in Charter: the contract lens's.
- Event representation, continuity and concurrency: the execution lens's, and the future undertaking's.
- Representations for D5 and D6 (multigraph, statement identity): Charter's, under ADR-0006.
- Whether Clockwork's archaeology holds at current Core heads: not checked. Per handover §4 limits, I used none of it as a current-defect claim.
- D10–D13: not addressed.

## 4. Records requiring qualification or supersession

| Record | Action | Basis |
|---|---|---|
| `wf:…/operational-coordination.md` "Mechanisms" (l.118) and "Transition authority" last paragraph | Qualify: FSM agreed for Core's realisation only | F1 |
| `wf:…/candidate-realisations.md` (state machine as candidate) | Qualify likewise | F1 |
| `wf:docs/plans/roadmap.md` §8 "Engineering capital to keep" | Supersede by direction: guarantees kept, mechanisms become evidence | F5 |
| `wf:open-decisions.md`, "ADR-0007's undecided list…" | The governance-transfer R-1 is answered by D8. D-3a is answered in behaviour by D7 | F6, F12 |
| `wf:open-decisions.md`, "Statement-level normative force" | D6 answers "not now". The minimum rule stays | F8 |
| `wf:…/knowledge-establishment-and-guidance.md`, "Five normative concerns" | Add communicative purpose | F8 |
| `wf:open-decisions.md`, "Recipes and binding governance in Charter" | Add a Candidate reading for executable guards | F3 |
| `wf:docs/adr/0007-…` release condition 4 | Architect to record it as met by the manual journey. Correct the owner column | F10 |
| `wf:docs/adr/0008-…` (Proposed) | Extend scope on the Architect's instruction only | F4 |
| `wf:glossary.md` "Undertaking" / "Mission Type" / "fulfilment" | Map "undertaking definition"; cite I-01 against D8 "Completion" | F2, F14 |
| `wf:…/work-packages-and-execution.md:521`, `logical-architecture.md:131`, roadmap §8 | Disambiguate "lane" | F15 |
| `syn` §9 Q1 (branch) | Floor binds through adoption, attributed to its author | F9 |
| Charter ADR-0054, as evidence | Guard declaration distinct from pack code | F7 |
| Charter #516, #452, as evidence | #516 deferred by D6. #452's acceptance criteria target the retired synthesiser and are redirected by D9 | F8, F10 |

## 5. Retirement, missing capabilities, questions, follow-up

**Retirement candidates.** All are removals. None needs a replacement.
- the dual sense of "lane" in Wayfinder;
- roadmap §8's mechanism list as "capital to keep";
- the presumption, in ADR-0054 and its readers, that a guard is pack code;
- #452's synthesiser-shaped criteria;
- #516's taxonomy, held.

**Genuine missing capabilities or guarantees.**
- None new for 4.0.0.
- One guarantee to state explicitly: an answer attributes force to whoever established it, and an author's token is never presented as the adopter's decision (F8).

**Questions for architectural judgement.**
- Q1. Is the FSM direction in D8 scoped to Core's realisation, leaving coordination mechanism-neutral (F1)?
- Q2. Is D8's "Completion" the arrangement's completion, with Objective fulfilment left to the accountable party (F2)?
- Q3. Do a definition's guards bind the arrangement that runs it (coordination), rather than act as governance unless established (F3)?
- Q4. May ADR-0007 condition 4 be recorded as met by a qualified manual journey (F10)?
- Q5. Extend Proposed ADR-0008 for D8, or record D8 separately (F4)?

**Recommended follow-up undertakings.** These are named, not commissioned.
1. **Reference de-entanglement pass (Wayfinder, ad hoc or a small Op).**
   - Scope: F14–F16 terminology and contrasting examples. No new concepts.
   - Entry: PR #117 has landed.
2. **Definition semantics discovery (the §8 undertaking, renamed per F6).**
   - Scope: minimum expressive semantics from contrasting journeys: software delivery, research, retirement, migration, documentation.
   - Entry: Saving Grace complete, and the 4.0.0 Charter qualification done. This is handover D8 steps 1–2.
3. **Charter force-attribution check (Charter, an Op).**
   - Scope: confirm that consultation answers attribute the `enforcement` token and the preset floor to their author (F8, F9).
   - Entry: none. Read-only.

## 6. Verdict per decision

- **D5 — accept.** It coheres with "must not collapse into one graph-edge semantic".
- **D6 — accept.** Refine by keeping the attribution rule (F8) and the floor reading (F9).
- **D7 — accept.** It closes round 1's KD7 dependency and D-3a in behaviour (F12).
- **D8 — refine, not reconsider.** Wayfinder's records must be qualified in three ways:
  - scope the FSM to Core's realisation (F1);
  - narrow "Completion" to the arrangement (F2);
  - treat guards as arrangement rules unless established (F3).

  Retire the "capital to keep" presumption (F5).
- **D9 — accept.** Condition 4 is met in substance; the Architect records it (F10).
- **D1–D9 jointly — coherent.** The remaining risk is the vocabulary that carries incumbent methodology: "lane", "undertaking definition", "fulfilment". It is not any conflict of allocation.
