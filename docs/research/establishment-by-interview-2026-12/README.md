---
okf_version: "0.2"
title: Establishing governance with a team, December 2026
description: "The capabilities involved in helping a team establish its ways of working (G-11), lessons from Core defects, an agent probe, and the dispositions of 20 December."
doc_status: draft
updated: 2026-12-20T00:00:00Z
type: Context
kind: Reference
tags: [research, establishment, interview, synthesis, charter, open-packs, agentic-reasoning-scaffold, g-11]
audience:
  - profile: architect
    guidance_text: The capabilities found, the candidate allocations and the questions that need your judgement (section 7).
  - profile: kitty-maintainer
    guidance_text: The acceptance lessons recovered from the Core defects (section 3) and the instrument gaps (section 4).
related:
  - research
  - research/governance-responsibility-transfer-2026-12/proposal
  - research/operation-living-blueprint-2026-12
  - handbook/discover-before-building
  - architecture/domain/guidance-collaborations
  - architecture/domain/knowledge-establishment-and-guidance
  - context/architect-clarification-2026-12-12-ai-assisted-establishment
---

# Establishing governance with a team, December 2026

*Research, 19 December 2026. Evidence and advice. It decides nothing and
allocates nothing. The question it serves is
[Wayfinder issue 92](https://github.com/open-kitty/wayfinder/issues/92).*

> [!NOTE]
> **Answered, 20 December 2026.** The Architect's
> [G-11 dispositions](../../context/architect-disposition-2026-12-20-g11.md)
> (as relayed) answer the seven questions of section 7. Sections 1 to 8
> are kept as written; [section 9](#9-the-dispositions-of-20-december-2026)
> says which of their findings and recommendations the dispositions
> confirm, qualify or set aside, and
> [section 10](#10-issue-40-sorted-for-separate-assessment) sorts issue 40
> for separate assessment.

## 1. Commission, unit of work and method

**Commission.** The Operator's dispatch "Clear Bearings: Operational
Dispositions and Continuation" of 19 December 2026, section 7, relayed by
the Cloud Kitty Root Dispatcher. It asks what capabilities are involved
in helping people formulate, articulate and establish their preferred
ways of working (G-11), and whether an agent can provisionally realise
them. It does not authorise a replacement interview mechanism, and none
was built.

**Unit of work.** A research Op opened with the released instrument
(Spec Kitty 4.0.0rc9, `spec-kitty dispatch --profile researcher-robbie`,
invocation `01MA796ZXC5PW8PZF0FT4S66ZC`).

**Method.** One coordinating session and a squad of five delegates, each
of which loaded a profile:

| Member | Profile | Lens |
|---|---|---|
| A | researcher-robbie | The seven historical Core defects |
| B | analyst-annie | Existing instruments and intellectual material |
| C | architect-alphonso | Intended architecture in Wayfinder |
| D | reviewer-renata | **Opposed**: against the decomposition, the defects' value and the scaffold |
| E | researcher-robbie | A practical probe: an agent doing it with existing instruments |

All five are subagents of the coordinating session. They are distinct
lenses, **not independent corroboration**. The coordinating session
re-checked the load-bearing citations first-hand (marked *re-checked*).

**Pins.** Wayfinder `ee2beb5`; Core (`open-kitty/spec-kitty`)
`dfb06b8`; Charter (`open-kitty/spec-kitty-charter`) `956ec71`; Open
Packs `89c5503`. Code from other repositories is **evidence of incumbent
behaviour, not intended architecture**.

| Label | Means |
|---|---|
| **[Verified]** | Checked first-hand by a squad member or the coordinating session, by the means stated |
| **[Simulated]** | Observed in member E's probe, in which one agent played both the agent and a scripted team |
| **[Interpretation]** | A reading by this research |

## 2. The capabilities and how they relate

**The commission's eight candidate capabilities** are elicitation,
interpretation and synthesis, authoring, evaluation, selection,
establishment, preservation and recovery of supplied answers, and
operational consumption.

**Finding [Interpretation]: they are not eight peers.** They fall into
three kinds of thing, plus one quality.

| Kind | Capabilities | Character |
|---|---|---|
| **One producing activity** | Elicitation, interpretation and synthesis, selection of offerings, authoring of what the offering lacks | Interleaved in one conversation; mostly judgement. The Architect describes the interview as one adaptive act that interprets answers and decides follow-up questions, and that helps the interviewee "develop, challenge and articulate an informed position" ([clarification of 12 December](../../context/architect-clarification-2026-12-12-ai-assisted-establishment.md)) [Verified] |
| **One act of authority** | Evaluation of whether to adopt, and establishment | A decision by the appropriate authority, "independent of whether the participating actor is human, AI-assisted or autonomous" ([knowledge establishment and guidance](../../architecture/domain/knowledge-establishment-and-guidance.md), Decided) [Verified, re-checked] |
| **Deterministic support** | Structural evaluation (validation, consequences, unmet requirements), the offering, the establishment record | Charter's: "knowledge retrieval, graph traversal, explicit calculations, validation, composition and governance records" (same page, Decided) [Verified, re-checked] |
| **A quality, not a capability** | Preservation and recovery of supplied answers | Nothing the team supplied is lost; every statement keeps its provenance (CR-6: direct, interpretation, recommendation, inherited, established) [Verified] |

**Operational consumption is outside G-11.** Core consumes established
governance and does not establish it (ADR-0007, Accepted). It matters
here only as the end-to-end check: the policy the team chose is what a
Mission receives [Interpretation].

**Opposed view, kept.** Member D argues that splitting eight ways invites
one realisation per row, which is the proxy. The table above is the
concession: the useful seams are between the producing activity, the act
of authority and the deterministic support, not between the eight rows.
D also showed that for pack experts the interview was a back-filled
record: Core's own `answers.yaml` says it "Mirrors the activated
catfooding doctrine set; do not edit manually" (Core
`.kittify/charter/interview/answers.yaml` at `5bac870`) [Verified by D].
G-11 is for teams **without** pack expertise, where that does not apply.

**Operational scenarios** found in the evidence:

1. A new team with no pack expertise and no governance (#2808, #3987).
2. A team revisiting its answers later (#4909).
3. A team whose answers refer to material that does not exist yet (#4617).
4. A team with existing guidance to migrate (Open Packs procedure
   `migrate-project-guidance-to-spec-kitty-charter`).
5. Incumbent governance re-authored as project-local packs
   ([proposal §9.7](../governance-responsibility-transfer-2026-12/proposal.md)).

## 3. Lessons recovered from the historical defects

All seven Core issues are open. Each was read with its comments by
member A. They are evidence, not specifications.

| Issue | Guarantee at stake | Mechanism-neutral lesson |
|---|---|---|
| [#2519](https://github.com/open-kitty/spec-kitty/issues/2519) | Input is never lost, and success is never reported on a broken state | Each step leaves governance consistent or refuses loudly; one authority says what is in force |
| [#2521](https://github.com/open-kitty/spec-kitty/issues/2521) | Same answers and context give the same governance, whichever agent runs it | State required inputs and confirm they are present; do not rely on the model remembering to fetch them |
| [#2808](https://github.com/open-kitty/spec-kitty/issues/2808) | The governance in force is the team's own | A guided path from the team's intent to governance it owns; offer a catalogue, never seed one |
| [#3987](https://github.com/open-kitty/spec-kitty/issues/3987) | What the team answered, and what is true of the project, shapes the governance | Do not "collect, report, discard"; show any fallback as a fallback; every remedy names a real action |
| [#4615](https://github.com/open-kitty/spec-kitty/issues/4615) | Reports can be used to verify outcomes | Report from what was established, not from an intermediate computation |
| [#4617](https://github.com/open-kitty/spec-kitty/issues/4617) | Completing the questions produces governance, or says plainly what remains | Carry structured choices through; flag prose that did not become structure; keep unresolved selections with a way to resolve them |
| [#4909](https://github.com/open-kitty/spec-kitty/issues/4909) | Supplied answers are never silently lost | Revisiting updates and does not erase; destructive change is refused or explicit and recoverable; hand edits count as answers |

**Code behind two of them** [Verified, re-checked]:

- Core's compiler takes the selection from `config.activated_*`, "never
  from `interview.selected_*`" (`src/charter/activation/compiler.py:410-416`
  at `dfb06b8`). That is #4617's silent non-landing.
- The interview writer still merges shallowly,
  `{**existing_data, **new_data}` (`src/charter/activation/interview.py:513`).
  That is #4909.

**Cross-cutting [Interpretation].**

1. **The defects sit on the seams, not inside any one part.** They sit
   on answers to synthesis, selection to establishment, and
   establishment to consumption. Each part did its job and nobody owned
   the whole result. G-11 is precisely the end-to-end check from "what
   the team said" to "what a Mission receives".
2. **Three properties transfer to any realisation**, an agent one
   included:
   - what is reported equals what was established;
   - nothing supplied is silently lost;
   - success is never claimed on a broken or partial state.
3. **#2521 argues against a naive agent realisation.** Variance between
   harnesses is already observed.
4. **What does not transfer:** file names, flags, the promote and sync
   steps, and profile-scoped question sets.

**The incumbent never delivered G-11.** #4617 still reproduces on an rc9
build, per its comment of 29 November [Verified by A and D, not
re-run]. The proposal's "the outcome is preserved"
([proposal](../governance-responsibility-transfer-2026-12/proposal.md),
the deletion table) therefore preserves an outcome that did not exist.
The successor is a new capability, not a migration [Interpretation, from
D].

## 4. Existing instruments and intellectual material

| Instrument | Where | Realises |
|---|---|---|
| `/spec-kitty.charter` step prompt: an LLM-led, progressive interview that writes answers and runs `generate` | Open Packs `packs/foundation/missions/software-dev/steps/charter.prompt.md` | Elicitation and selection, partly |
| `charter interview`, `generate`, `activate --preset`, `consistency-check`, `context` | Released rc9 CLI (Core) | Answer capture; local establishment; structural evaluation; consumption |
| Offering, presets, activations, pack dry run, tensions, unadopted requirements, action context | Charter `contracts/charter/openapi.yaml` | Selection support, structural evaluation, establishment record, consumption |
| Node provenance reads | Charter `contracts/charter/scenarios/artifact-node.feature` | Provenance, when authored by hand |
| Interview-as-pack experiment: question bank as a tactic; direct statements, interpretations, recommendations and tenets as separate packs | Charter `scripts/analysis/values/interview-experiment/README.md` | Elicitation material and preservation with existing kinds (experiment) |
| `migrate-project-guidance-to-spec-kitty-charter`; `onboard-external-agent-to-pack` with `doctrine-daphne` | Open Packs `packs/pack-authoring/` | Synthesis and authoring, for pack-literate operators |
| `domain-aware-decision-interview` and interviewing anti-patterns; glossary, example-mapping, event-storming and quality-promise elicitation | Open Packs `packs/planning-analysis/`, foundation, architecture, qa | Elicitation method |
| Charter-composition design material; discover-before-building | Wayfinder `docs/plans/charter-composition/`; `docs/handbook/` | Intellectual material only |

[Verified by B, by reading at the pins and running rc9 in a scratch
project.]

**Gaps [Verified by B and E unless marked].**

- **Fit evaluation: none.** Every evaluator is structural (schema,
  references, tensions, closure). Nothing judges fit against the team's
  stated intent. That is judgement, and correctly not Charter's
  [Interpretation].
- **Answers and reasons: no keeper.**
  - Answers live in a local file that `generate` does not stage.
  - The service holds only the resulting activation.
  - Why each artefact is in force (answer, artefact, reason, rejected
    near-matches) is recorded nowhere. Charter says only
    `reachedBy: selected`.
- **"None" and "decline" cannot be said.** An empty paradigm selection
  becomes all 14, both `git-flow` and `trunk-based` among them.
- **Authority rules and non-directive facts have no home.** Examples: "a
  charter change needs 2 of 3 maintainers", a parse budget.
- **Two pack shapes.** rc9's `charter pack validate` rejects the
  project pack Charter asks for, and Charter refuses the CLI's shape. The
  CLI's built-in directives and the Open Packs foundation differ.
- **No team without pack expertise is served.** Every authoring and
  migration procedure assumes the operator can classify material into
  artefact kinds.

## 5. Practical utility: an agent did it, in simulation

**What member E did.** E played both an agent and a scripted
three-person library team (TDD, small PRs, ADRs for public API changes,
semver, a parse budget, 2-of-3 approval of governance changes). It used
only existing material and instruments.

**What worked [Simulated; tool behaviour Verified by E].**

- The chain from interview to selection, authoring, validation and
  establishment ran by two routes:
  - **The rc9 CLI.** Five foundation directives and three project
    directives reached `charter context --action implement` and
    `--action review`.
  - **A locally built Charter service.** The project pack passed Open
    Packs' schema validation and `pack-doctor`, then went through
    activation, preset and consult.
- Charter's unadopted-requirements report produced a good follow-up
  question mechanically.

**What failed [Verified by E].**

- The released interview cannot take answers non-interactively.
- The answers did not govern without `--narrow-activation`, and
  re-running to narrow reset the free-text answers.
- Unasked-for guidance was served.
- The service and pack-doctor had to be built from source, which took
  about 15 minutes.

**Where judgement fell.** Almost all the human-judgement and
preservation marks fell in the interpretive middle:

- **Fit:** DIRECTIVE_034 is softer than "TDD for every change", and
  DIRECTIVE_024 is not about PR size.
- **Name traps:** DIRECTIVE_048 "Version Governance" is not semver.
- **Thresholds and enforcement.**
- **A deprecation rule the agent added unasked.** It needs the team's
  confirmation.
- **Rules about who decides, mistaken for artefacts:** the 2-of-3 rule.
- **Whether to decline the procedures a directive requires.**
- **Adoption.**

The ends, capturing answers and validating and establishing, were
mechanical. Member E's trace is session-local and not kept with this
record.

**Limits.** One simulated team that never pushed back, misunderstood or
changed its mind. This is evidence that the instruments can carry it,
not that a real team would be well served.

## 6. The Agentic Reasoning Scaffold as a provisional realisation

The scaffold, as relayed, is a temporary, instrumented reasoning layer
under Human-in-Charge oversight. It captures structured traces, extracts
well-understood behaviour into deterministic implementations, and
retires
([Living Blueprint §2](../operation-living-blueprint-2026-12/README.md);
the original artefact is unverified).

**Where it fits [Interpretation, from the probe].**

| Should become deterministic | Should stay agent-assisted intellectual work | Needs human judgement |
|---|---|---|
| Capturing answers; language-scoped selection; building a preset from chosen ids; turning unmet requirements into follow-up questions; validate-then-establish; reading prior answers as defaults | Interviewing; interpreting answers; mapping intent to offerings; spotting near-misses; drafting project-local material | Fit and thresholds; declining; rules about who decides; adoption |

**What to preserve.** Every supplied answer, with who supplied it.
Every interpretation and recommendation kept apart from what was
established (CR-6). For each artefact in force, the answer and reason
that brought it in.

**Opposed lens, kept [Verified by D; interpretation marked].**

- **"Provisional" is a misnomer for the interview itself.**
  - The Architect wants it intelligent and adaptive by intent, and not
    "a fixed questionnaire".
  - ADR-0009 says "retaining the agentic realisation is legitimate".
  - Only lookups and the record would ever be extracted, and those are
    Charter's already [Interpretation].
  - The scaffold is sound as a way to *learn how* to help a team. It
    should not be presented as a stage that will retire.
- **Authority.** The authority for a team's governance is the team. By
  premise it cannot evaluate pack material.
  - The clarification says "Do not infer agreement from the absence of
    an objection" [Verified, re-checked].
  - A non-expert approving agent-authored governance comes close to
    that.
  - Attribution is not comprehension. The act of authority has to be
    designed so a non-expert can really exercise it.
- **Self-governance.** The handbook warns that a provisional
  realisation must not become "a second source of meaning"
  ([discover before building](../../handbook/discover-before-building.md)).
  Establishment produces exactly the material that binds later agents.
- **Reproducibility.** #2521 already shows variance between harnesses.
  No trace format for interviews exists, so the scaffold's extraction
  step has nothing to work from yet.

**Opportunities for provisional agent realisation [Interpretation].**

- An Open Packs procedure or skill, run by any agent in its harness,
  over Charter's offering. It would author project-local packs for what
  the offering lacks and keep a provenance record using existing kinds,
  as the Charter experiment did.
- The three transferable properties from section 3 as its acceptance
  checks.
- Assembled from existing material: the `/spec-kitty.charter` step
  prompt, `domain-aware-decision-interview`, the migration and onboarding
  procedures, and the experiment's provenance packs.
- No new component, framework or artefact kind is needed to try it.
- What it lacks are instrument fixes in their owning domains, listed in
  section 4, not a new mechanism.

## 7. Candidate allocations and questions for the Architect

**What is already Decided [Verified by C, re-checked].**

- The interview "belongs to a consumer, not necessarily Core" (J1,
  [guidance collaborations](../../architecture/domain/guidance-collaborations.md)).
- Charter is deterministic. Reasoning belongs to intelligent consumers,
  and authority to the appropriate authority.
- Core does not establish (ADR-0007).
- An agent may realise a capability, and software is not a mandatory
  conclusion (ADR-0009).
- A question bank is "a useful addition to the intellectual offering",
  and reuse is explored "before introducing a dedicated interview
  subsystem" (clarification of 12 December).

**Candidate allocations [Interpretation].**

| | Allocation | Needs decided |
|---|---|---|
| **A** | **No new component.** Open Packs authors the procedure, skill and question material (R1, R2). Any agent or human conducts it (R4). Charter supplies the offering, consequences and the establishment record. The team establishes (R5). Project findings become project-local packs | Who is accountable for keeping the procedure working; who keeps answers and provenance; Charter recording the decider and basis (G-K3); how a team without expertise finds it |
| **B** | **A, with the first-run journey given to the aggregator**, alongside registering the foundation pack | An amendment: the Decided composition keeps registering and establishing distinct, and the aggregator "does not acquire ownership of the constituent domains" |
| **C** | **A dedicated interview assistant** (a specialist profile or tool) | Evidence from exercising A first; premature under ADR-0009 and the clarification |

Excluded by Decided text: Charter conducting the interview (it reasons,
which G-K12 forbids), and Core hosting establishment (ADR-0007).

**R-6 conflates three things [Interpretation].** R-6 asks who owns
establishment by interview and recommends Open Packs
([proposal](../governance-responsibility-transfer-2026-12/proposal.md),
R-6). The question mixes three different things:

- owning the guidance (Open Packs);
- conducting the interview (any consumer);
- performing establishment (the team, recorded by Charter).

No Architect ruling on R-6 or Bring Down the House D-6 was found
[Verified: searched `docs/context` at `ee2beb5`].

**Questions requiring architectural judgement.**

1. **Restate G-11?** "From answered questions" carries the incumbent
   mechanism, against "not a fixed questionnaire". Candidate wording,
   from member D: *a team without pack expertise reaches established
   governance it recognises as its own, with every statement's
   provenance kept and nothing it supplied lost.*
2. **Split R-6** into guidance, conduct and establishment, and answer
   each?
3. **Answers and reasons.** Who keeps supplied answers and their CR-6
   provenance: the consumer's draft, Charter's record, or authored
   project material? Is recovery of supplied answers a guarantee?
4. **Informed confirmation.** What counts as informed confirmation by a
   team that cannot read pack material, and who holds the authority for
   a project's governance?
5. **Reaching a team.** How does a team without expertise reach the
   capability: the aggregator (B), Core delivering a skill authored
   elsewhere, or a starter preset until then (B4)? Is G-11 required for
   4.0.0, given "wait for Charter"?
6. **Two Charter records that read against Wayfinder's Decided text**
   [Verified, re-checked]:
   - Charter ADR-0020 (`docs/adr/0020-offering-and-activations.md:104`)
     quotes a ruling "Core owns the interview" (20 October 2026), against
     J1 and ADR-0007.
   - Charter ADR-0014 D-4 says "No authored question bank". It is scoped
     to the creed; whether it bears on I-A is unclear.
   Reconcile, or refer to Charter?
7. **Issue #40.** R1–R8 and K-2, on which every allocation above rests,
   are still Candidate.

**Recommendation [Interpretation].** Consider allocation A as the
provisional arrangement. Treat the scaffold as a way to learn, not as a
stage that retires. Fix the named instrument gaps in their owning
domains. Before any allocation is made, settle question 4 with a trial:

- one real non-expert team, assisted by an agent;
- a pack expert compares what was established with the team's stated
  intent;
- the team is asked whether it understood what it approved;
- the same answers are run twice and the two establishments diffed.

## 8. What could not be verified

- No defect was reproduced. Their rc9 behaviour rests on issue comments
  and code reading.
- The probe's team was simulated.
- The probe's Charter service and pack-doctor were built from source at
  `956ec71`. Open Packs' pinned Charter commit `68ec4a5` was not in the
  clone.
- The original `agentic-reasoning-scaffold.md` remains unverified.
- The linked Core pull requests (for example #2805 and #4743) were not
  read.
- The register's draft entry on branch
  `clear-bearings/register-reconciliation` (PR #91) gives about 8,900
  lines for the incumbent interview and synthesis code, and the proposal
  about 12,200. The difference was not traced.
- Cost of an agent realisation: no evidence either way.

## 9. The dispositions of 20 December 2026

*Added 20 December 2026. The answers are the Architect's
[G-11 dispositions](../../context/architect-disposition-2026-12-20-g11.md),
as relayed; this section only maps them onto the research. The register
entry
[establishment by interview and synthesis](../../plans/open-decisions.md#establishment-by-interview-and-synthesis)
carries what is decided.*

**The seven questions of section 7.**

| Question | Disposition | Effect on this research |
|---|---|---|
| 1. Restate G-11 | Q1: accepted, in a mechanism-neutral form: "Enable people and teams to discover, develop, challenge, articulate and establish their intended ways of working in an informed manner." "An interview is an instrument, not a domain concept." | Member D's wording is superseded by the Architect's. The capability "is not restricted to inexperienced teams or initial establishment", so the research's framing around teams *without* pack expertise (sections 2 and 6) is one case, not the scope |
| 2. Split R-6 | Q2: split into four, not three: authoring; facilitating elicitation, discussion and interpretation; authorising adoption; Charter's support for establishment, resolution and distribution | Confirms the direction of allocation A, with "Open Packs and other authors" for authoring and no exclusive owner of elicitation |
| 3. Answers and reasons | Q3: Charter retains established governance and what is needed to understand and resolve it; other material stays in its natural home. No complete conversations, exhaustive ledgers, duplicated decisions or added bookkeeping | Sets aside the research's "no keeper" gap (section 4) and its "what to preserve" list (section 6) as requirements. Kept: the distinction between supplied information, interpretation, recommendation and adoption, and not silently discarding material intended for adoption, which is the transferable lesson of #4909 and #4617 (section 3) |
| 4. Informed confirmation | Q4: the facilitating instrument makes proposals, consequences, alternatives and trade-offs intelligible. "Authority is contextual." No universal approval ritual, comprehension assessment or organisational authority model in Charter; an Organisational domain is deferred | Answers the opposed lens's authority concern (section 6) by placing intelligibility with the instrument. The trial recommended in section 7, which included asking the team whether it understood, is not commissioned and is not taken up |
| 5. Reaching a team; 4.0.0 | Q5: aggregation, native skills, direct Charter use, potential MCP interfaces, starter packs and direct authoring are complementary instruments. "G-11 introduces no additional 4.0.0 release gate" | Allocations A, B and C (section 7) are not alternatives to choose between; B and C are instruments that may or may not be introduced when consumer need appears |
| 6. Charter ADR-0020 and ADR-0014 | Q6: referred to Charter's owners | Referral text is with the Root Dispatcher for routing; Charter's records are not changed from Wayfinder |
| 7. Issue 40 | Q7: not ratified wholesale; propositions to be sorted as settled, superseded, still relevant or no longer useful | [Section 10](#10-issue-40-sorted-for-separate-assessment) |

**Other findings, against the dispositions [Interpretation].**

- **Section 2's grouping** (a producing activity, an act of authority,
  deterministic support) is consistent with Q2's four responsibilities;
  Q2 separates authoring reusable material from facilitating, where the
  research grouped them as one activity.
- **The three transferable properties** of section 3 (reported equals
  established; nothing supplied silently lost; no success claimed on a
  partial state) are not contradicted. The second is now bounded by Q3:
  it concerns material intended for adoption, not a ledger of every
  answer.
- **The instrument gaps** of section 4 other than the answer keeper
  (fit evaluation, "none" and "decline", two pack shapes, no released
  service) are unaffected. Fit evaluation belongs with the facilitating
  instrument under Q4, not with Charter. None is commissioned here.
- **Section 6 on the scaffold** stands as evidence. "No new interview
  implementation is commissioned" (Q6), and Q5 puts the immediate
  priority on "restoring operational utility and retiring incumbent
  architectural liabilities".

## 10. Issue 40, sorted for separate assessment

*Added 20 December 2026, as Q7 asks. This does not ratify issue 40 and
decides nothing: "The Architect and K4 will address the remaining
substantive questions separately." One delegate (architect-alphonso
profile) did the sorting. The coordinating session re-checked the
citations for Q8–Q9 of the closeout, the compass's lines on approval
workflows and revision history, the Clear Deck disposition on the ten
responsibilities, and N3. Only Decided, Accepted or Architect source
records count as settling. Candidate text settles nothing.*

**Records cited.**

- **Compass:** the [direction of 14 December 2026](../../context/architect-direction-2026-12-14-cartographers-compass.md).
- **Closeout:** the [closeout decisions of 14 December 2026](../../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md).
- **Afternoon rulings:** the [rulings of 12 December 2026](../../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md).
- **G-11:** the [dispositions of 20 December 2026](../../context/architect-disposition-2026-12-20-g11.md), as relayed.

| Proposition | Standing | Grounds |
|---|---|---|
| X-37: consequences of a proposed selection, inspectable, not in force | Settled | Closeout Q9 (selected is not established). Compass §9 (Ratified) |
| X-38: approaches that pertain, with their authors' accounts, unranked | Settled | Closeout Q10 (no centralised judgement). Compass: not "an intelligent governance decision engine" |
| X-39: tensions in the authors' words | Settled | Afternoon rulings, V-B and V-D. Compass |
| X-40: reassessment notice to those affected | **Still relevant** | Question 1 below |
| X-42: what pertains to stated circumstances | Settled | Compass §5 (the assistant proposes; Charter represents and resolves) |
| R1: authoring | Settled | ADR-0007, responsibility 1. G-11 Q2 |
| R2: representing and offering | Settled | Compass §9. [Candidate realisations](../../architecture/candidate-realisations.md), product composition (Decided) |
| R3: discovering and assessing | Superseded as a separate responsibility; its substance is settled | Taken into G-11 Q2, "facilitating elicitation, discussion and interpretation" |
| R4: selecting and composing | Settled: selection carries no force. **Still relevant**: relationships a composer adds | Closeout Q9. Question 4 below |
| R5: adopting, and its rename | Settled in substance; the rename is consistent with G-11 Q2 "authorising adoption" (no record rules on the name). "The organisational domain locates that" is superseded by G-11 Q4's deferral. The decider and basis are **still relevant** | Closeout Q8 and Q9. Question 2 below |
| R6: resolving what pertains, deterministically | Settled | Compass §9. Closeout Q12. ADR-0007 |
| R7: keeping history intelligible | **Still relevant** | Question 3 below |
| R8: using what applies during work | Settled | ADR-0007, responsibilities 4 and 5 |
| The R1–R8 mapping to the ten responsibilities | No longer useful | "Neither the original seven nor the revised ten constitute a required decomposition" ([Clear Deck disposition](../../context/architect-disposition-2026-12-11-clear-deck.md)). Later lenses replace it: ADR-0007, the logical architecture and G-11 Q2 |
| K-1: reading the offering | Settled | Closeout. Compass |
| K-2: select, see consequences, adopt, record; with an interview | Settled in its core; **superseded in part** | The organisational-domain locator (G-11 Q4), a request-for-decision step (no universal approval ritual: G-11 Q4; approval workflows are not Charter's: Compass) and the interview drawn as a domain participant (G-11 Q1) |
| K-3: asking what applies | Settled | Compass. Closeout Q13. ADR-0007 §3 |
| K-4: competing binding expectations | Settled for surfacing them; routing is not Charter's | Compass. G-11 Q4 |
| K-5: what applies changes during work | Settled in part (afternoon rulings, N3); notifying is question 1 | — |
| K-6: reading an old decision | **Still relevant**, with R7 | Question 3 below |
| K-7: coordinator and performer use what applies | Settled | ADR-0007. Native Kitty disposition, D4 |

**The substantive questions that remain**, brought forward for the
Architect and [the Architect's delegate].

1. **Notices (X-40, K-5).** Must Charter notify those affected when
   something they rely on changes? Or is it enough that every answer
   carries a revision reference, so a change is seen the next time
   someone asks? Notifying would need Charter to know who selected what.
2. **Recording an adoption (K-2, R5).** Without a universal approval
   ritual or an authority model, what, if anything, must Charter keep
   about who adopted and on what basis? N1 of the afternoon rulings asks
   for "reviewable and attributable governance changes".
3. **History (R7, K-6).** Charter "retains responsibility for … revision
   history" (Compass), and G-11 Q3 rules out exhaustive ledgers. How much
   must be kept for an old reference to be read, or honestly reported as
   unknowable? N3 asks for "retention guarantees" to be investigated.
4. **Relationships a composer adds (R4, X-80).** Do they become part of
   the established governance Charter keeps, or does only the adopter's
   qualification enter Charter?

**Limits.**

- The delegate read the records of 16 to 19 December by search and
  relevant sections, not in full.
- Whether the afternoon rulings of 12 December came before or after
  issue 40 was opened was not established.
- The rename's standing is an interpretation.
