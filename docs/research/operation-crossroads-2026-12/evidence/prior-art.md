---
okf_version: "0.2"
title: "Operation Crossroads, evidence: prior art, standing and a provisional yardstick"
description: "A delegate's recovery of earlier operations that Crossroads builds on, the standing of each finding, and a provisional yardstick. Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, crossroads, prior-art, keystone, clockwork, event-horizon]
related:
  - research/operation-crossroads-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the Operation
> Crossroads research session, on the recovery of prior research (commission section 2) (profile `researcher-robbie`; a top-tier model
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

# Crossroads prep 01: prior art, standing and the yardstick

*Delegate: researcher-robbie (profile loaded with `spec-kitty agent profile show researcher-robbie`,
built-in layer; Wayfinder has no charter, so no charter context applied). Written 21 December 2026.
Wayfinder read at `d01c443` (main). Core Saving Grace records read at `core-sg` `47def1b9`
(branch `feat/core-consumes-only`, in flight, NOT the baseline). Every path below is under
`/home/user/wayfinder/docs/` unless it names another repository. Anchors are GitHub heading slugs
(approximate where a heading has punctuation); a quoted string is given where the slug is unreliable.*

**Labels used here.** *Decided* = the Architect's recorded direction, or an accepted ADR.
*Accepted ADR* = ADR status Accepted. *Proposed* = ADR status Proposed. *Candidate* = marked so by
Wayfinder. *Agreed (relayed)* = direction given through a dispatcher, not confirmed first-hand.
*Operator ruling (Mission)* = given to a Core Mission session; binds that Mission, "not Accepted in
the sense of ADR-0001 until the Architect records it" (SG spec's own words). *Research evidence* =
research page, never direction. [O] observation, [I] my interpretation, [H] hypothesis,
[P] my proposal.

**Rule of standing applied.** ADR-0001 §2: the Architect's stated direction applies from the
moment it is given; only the Architect's recorded act accepts an ADR; a merge approves nothing.
The landing comments on #117, #120 and #123 are posted under the Architect's GitHub account but are
written by the lander agent ("I am landing this PR"); the authority they record is the Operator's
first-hand confirmation in that landing session, not the merge.

---

## 1. Per operation

### 1.1 Operation Saving Grace (Core Mission `core-consumes-only-01MA3P9W`)

**Records.** Wayfinder: `context/architect-direction-2026-12-16-saving-grace-sg6.md` (relayed, second
hand), `context/delegate-response-2026-12-16-saving-grace-sg6.md`, ADR-0007 (Accepted 16 Dec),
`research/governance-responsibility-transfer-2026-12/` (GRT, research evidence; "the proposal" below),
`research/operation-bring-down-the-house/` (BDtH, research evidence). Core: `core-sg:kitty-specs/core-consumes-only-01MA3P9W/`
`spec.md`, `plan.md`, `tasks/WP*.md`, `research/post-spec-squad.md`, `research/pending-planning-notes.md`.

**Its question.** Delete Core's incumbent governance machinery so that Core "consumes only": runs a
Mission only from the definition recorded at creation (ADR-0007 I-1), obtains it from the provider or
explicit supply (D-1a), keeps D-3's three provider situations apart, delivers natively
(`spec.md#intent-summary`). "What is preserved is guarantees, not mechanisms."

**Findings that bear on Crossroads.**

| Finding | Where | Standing |
|---|---|---|
| Out of scope: "the work-package lifecycle transfer (R-1)". C-005 "Lifecycle untouched: the work-package lifecycle stays Core's one configured lifecycle (R-1)" | `spec.md#intent-summary`, `#constraints` | Operator ruling (Mission), relayed: "R-1 (relayed by the dispatcher as the Operator's direction, 2026-12-18): no lifecycle transfer in 4.0" (`spec.md#decisions-recorded`) |
| Deliberately **interim**: FR-016 keeps the one gate binding `in_progress->for_review` → pre-review gate as "a single constant of Core's configured lifecycle … recorded as an interim retention that the lifecycle transfer (R-1) removes" | `spec.md` FR-016; `core-sg:src/specify_cli/review/gate_bindings.py::PRE_REVIEW_GATE_BINDING` (l.44) | Mission decision; [O] present at `47def1b9` |
| FR-013 closed-world reader: any field the executor does not act on is refused (`MISSION_DEFINITION_UNSUPPORTED_FIELD`), including `work_package_lifecycle`, `work_package_moves`, `completes_when` | `spec.md` FR-013, US7; `core-sg:src/runtime/next/mission_definition.py` module docstring | Mission decision; [O] implemented at `47def1b9` (Clockwork found it absent at `059b20c3`) |
| FR-014: capabilities "derived only from what the definition already declares … no table of type ids"; code-producing = a step iterating WPs | `spec.md` FR-014 | Mission decision. [O] `_GUARD_TABLES` no longer found by grep in `core-sg:src/runtime` at `47def1b9`; `kernel/mission_runtime_shape.py::_IMPLEMENT_STEP_ID = "implement"` still there |
| Interim, against FR-014: research requirement kinds (DR, AR, QR) "stay keyed on the `research` Mission Type id … until Core consumes Charter's requirement system (#826)" | `tasks/WP11-documentation-and-stated-losses.md` l.145 | Operator, 20 Dec, relayed in WP |
| Interim, step-specific: "no governance alignment checked" line keyed on the `analyze` step id; "accepting the tension with FR-014" | `spec.md#decisions-recorded`, round 6 | Operator ruling (Mission) |
| At pre-PR review (21 Dec): "Document the remaining type-specific setup behaviour and defaults as explicitly transitional limitations … Qualify the correction with a genuinely unfamiliar, contract-valid Mission Type. No comprehensive redesign of Core's FSM or execution machinery (that assessment follows Saving Grace)" | `spec.md#decisions-recorded`, last block | Operator answer (Mission), first-hand to that session |
| Retired, not replaced: runtime decision inputs (`requires_inputs`, audit steps, RACI, `next --answer`, `orchestrator-api answer-decision`), orchestrator-api major bump; "Do not prescribe the incumbent mechanism as the future solution"; need recorded as open-packs#433 | `spec.md`, ruling (c) | Operator/Architect ruling, relayed verbatim |
| Retired: template override tier (ruling (b)); glossary pipeline (round 7); `dispatch --dry-run/--brief` ("Retire both", 20 Dec, supersedes ruling (a) on those); retrospective opt-out; nine shipped skills | `spec.md#decisions-recorded` | Operator rulings (Mission) |
| Preserved guarantees the Mission names: upgrade from every supported release; authored governance never silently dropped (now: reported by `upgrade`, files untouched, FR-008); in-flight never silently stranded (FR-009/010 stop + salvage with late definition marked); dispatch leaves a trail (FR-015); bound review gate runs (FR-016); every harness gets commands (FR-011) | `spec.md#intent-summary` | Mission spec |
| Governed seam: refuse operations needing provider input when unavailable; `on_unavailable: report` continues with gap stated ("Align with #8334 now", 20 Dec) | FR-017 | Operator ruling (Mission), relayed. **See trap T7: D7 later** |
| Ruling G: "Continue Saving Grace without introducing additional functionality beyond the agreed release commitments" | `spec.md`, Architect's second disposition 19 Dec | Architect's answers of 19 Dec (source record `context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md`) |
| GRT's preserved-guarantee register G-1..G-12 (upgrade audit, governed never silently ungoverned, project keeps authored governance, org required material, served instruction runnable, what was in force reviewable later, transition runs its bound gate, dispatch trail, ungoverned can run, maintainers' practices, establishment by answered questions, narrow fail-closed cases) | `research/governance-responsibility-transfer-2026-12/proposal.md#23-preserved-guarantees-and-their-owners` | Research evidence; several superseded in mechanism (see T9) |
| GRT §2.1 "Stays in Core": `mission_definition.py`, provider seam, recorded definition, "Status, lanes, review bookkeeping, approval bound, consolidation", Op record, gate execution, harness renderers, migration runner | `proposal.md#21-stays-in-core` | Research evidence; framed by incumbent modules (T12) |
| GRT §4.6: three expressions of the mission-type shape in Core, "none taken from the contract"; [P] "one reader" | `proposal.md#4-points-adjudicated` item 6 | Research evidence |
| BDtH: ungoverned Mission ran init→consolidate with 94,208 lines deleted (16/19 steps); governed ran on a Charter source build | `research/operation-bring-down-the-house/README.md` | Research evidence, accepted by the Architect as "a valuable foundation for Operation Saving Grace" (closeout) |

**Stated limits.** GRT: no journey run, Charter not run, squad not independent (`proposal.md#8-limits-and-counterexamples`).
SG spec C-001: governed seam qualified against a contract double; the release gate is A2 separately.
The Mission is in final closeout; the Core branch has one squashed commit here, so history is not
inspectable in this checkout.

**Standing dissent.** GRT [I]: "Three of the blocking guarantees (G-3, G-4, G-5) are blocked on Charter
and Open Packs, not Core." Forward Bearings: "Moves without an owner: the charter interview (D-6)"
(since answered: FB disposition §4, G-11).

**Left for a later assessment.** Explicitly: "No comprehensive redesign of Core's FSM or execution
machinery (that assessment follows Saving Grace)" (21 Dec answer). GRT §7: "after ADR-0008 is decided,
a lifecycle undertaking scoped as a research Mission first". Missing expressive capabilities to be
recorded "in the appropriate existing tracker without prescribing the incumbent implementation".

### 1.2 Operation Clockwork (and its implementation archaeology)

**Records.** `research/operation-clockwork-2026-12/README.md` (first record: scale, recursion, four
external systems), `implementation-archaeology.md` + `execution-traces.md` (second part), `debrief.md`,
`archaeology-debrief.md`, `candidate-relationships.md`, `external-systems.md`, `commission.md`,
`original-commission.md`; `research/clockwork-reference-reconciliation-2026-12.md`. Answers:
`context/architect-answers-2026-12-20-clockwork.md` (relayed, role unsettled by the record itself),
`context/architect-rulings-2026-12-20-outstanding-decisions.md#108--clockwork` (first-hand),
`context/architect-answer-2026-12-20-clockwork-q5.md` (first-hand).

**Its question.** Archaeology: do Core and the Orchestrator "provide a suitable foundation for
definition-driven undertaking execution and higher-level operational coordination"?
(`implementation-archaeology.md#short-answer`). First record: one model across scales, recursion,
"execution instrument", four external systems.

**Findings that bear on Crossroads** (all research evidence; pins rc9 `5876f31f`, main `0a610f50`,
lane `059b20c3`, Orchestrator `55df93b1`).

| Finding | Where |
|---|---|
| "For the first, in part, and less on the Saving Grace lane than in the released RC9. For the second, no, and it is not shown that software is what is missing." | `implementation-archaeology.md#short-answer` |
| WP lifecycle fixed in code, identical at three states, second edge table in Events | `#33-the-lifecycle-one-machine-and-nineteen-other-vocabularies`; `execution-traces.md#the-lifecycle-representations` (L1–L20) |
| RC9 partial definition-driven layers; lane removes most; lane "more fixed than RC9" in some respects; direction of travel "mixed" | `#32-how-a-mission-type-is-loaded-interpreted-and-bound`, `#34-the-hypothesis-of-hard-coding` |
| "Core is a software-development tool with a general sequencer in it" | short answer |
| Reusability table (reusable as is / after separation / tied to incumbent workflow), "read from coupling and not from any attempt at reuse" | `#35-what-survives-saving-grace-and-what-is-reusable`; `execution-traces.md#survivors` |
| Separability checks at the lane: Op without Mission yes; incorporate without Mission no; retire place without incorporation no; coordination fact without Target partly; ask what applies structurally yes | `execution-traces.md#the-five-separability-checks` |
| Ops and Missions are two stores with parallel append code | `execution-traces.md#ops-and-missions` |
| Orchestrator drives one software-dev Mission's WP loop; review "passes" on agent exit code; declares `dangerous_flags=[]` while launching with autonomy flags | `#4-the-orchestrator-as-it-is`; `execution-traces.md#the-orchestrator` |
| "Higher-level coordination has no software foundation today. Whether it needs one is not shown either way." | short answer |
| "An orchestrator's plumbing comes inside its own definitions" (Kestra, Garrison) | `README.md#short-answer` |

**Answers and rulings.** Operator 20 Dec (relayed): delegation "does not intrinsically establish a new
undertaking … Preserve the possibility of recursive composition without imposing it universally"
(answer 2); "Independent status consumers are intended. Preserve the open lifecycle vocabulary … A
presentation contract must not reintroduce incumbent lifecycle semantics as universal constraints"
(answer 3); "Distinguish architectural reference, independent contractual interoperability and
officially supported integrations" (answer 4). Architect first-hand 20 Dec: Q2–Q4 "Accept … in
principle"; #109 "Accept architectural reference as the current standing of all four systems … No
officially supported integration is established"; Q5 "Accept Q5 corrected". Orchestrator: "It is not a
4.x commitment yet" (relayed).

**Stated limits.** "Almost nothing was run"; Events 12.x not read; the lane's base `bd614669` is not
main; two RC9 reproductions only (`execution-traces.md#what-was-not-established`). Handover §4: "Preserve
dissent and avoid using this report as evidence of a current defect without checking current code."

**Standing dissent** (`implementation-archaeology.md#11-dissent-and-what-the-review-changed`, reviewer
`randy-reducer`). Two readings, both kept and not chosen: *harsher* — "Core is a software-development
tool whose few definition-driven layers lived in the governance package and are being deleted; it
should not be looked to as the seed of a general mechanism, and the future undertaking should start
from the definition contract, not from Core"; *kinder* — "rc9 already had most of the parts of a
definition-driven executor … lacking only a declared lane set and edges. On that reading Saving Grace is
removing scaffolding the future undertaking will want back". Further: the yardsticks ("same fundamental
concepts at every granularity", one orchestration model for four kinds of work) were adopted untested;
"reusable" was read from coupling only; listing Core's guards beside contract gaps "frames Charter's
concepts by Core's incumbent implementation". [I] These are precisely Option B's and Option A's best
cases; Crossroads should test both rather than inherit either.

**Left for later.** Archaeology Q1 "Which definition-driven capabilities do we require?" (open);
Q2 the Orchestrator (keep as driver / reference / retire; open); Q3 one record for Op and Mission (open).

### 1.3 Operation Keystone

**Records.** `research/keystone-dispositions-2026-12/README.md` (Parts I–III, sections 1–27; research
draft); `context/architect-disposition-2026-12-20-keystone-d1-d4.md` and `-q1-q4.md` (relayed, "agreed");
`context/architect-handover-2026-12-20-keystone-clockwork.md`;
`context/architect-handover-2026-12-21-keystone-consolidated.md` (confirmed first-hand: "Yes, all
D1–D9, Q1–Q8"); `context/architect-rulings-2026-12-21-keystone-gaps.md` (A–C, confirmed first-hand);
`context/architect-answers-2026-12-21-keystone-reconciliation.md` (answers 1–9, first-hand).

**Its question.** Challenge and reconcile D1–D9 (contract authority, activation, "a pack is a pack",
addressing, relationships, normative force, unavailable governance, definition-driven execution,
project-authored governance), then Q1–Q8 rulings.

**Findings that bear on Crossroads.**

| Finding | Where | Standing |
|---|---|---|
| D8 is consistent with Wayfinder; "The decisive gaps are in Charter's contract, not in Core": no Mission-level transitions, no actions, no declared terminal outcomes; carries CLI commands and software-specific `requires_substantive_spec` | `README.md#13-short-answer-for-d5-to-d9`; `#144-d8-definition-driven-undertaking-execution` | Research evidence (Verified against Charter contract `contract-charter-v0.2.0-rc.6`) |
| Charter's guard schema "fixes a closed list of built-in guards, including `review-approved` and `spec-kitty-pre-review`" — "every executor would have to implement Spec Kitty's review" | same | Research evidence |
| Candidate minimum definition semantics tested against software delivery (rework), research (loop), retirement (external guard, irreversible step): identity, steps, progression, lifecycle, guards, actions, completion | `#144-…` table | Candidate ("a minimum as a ceiling, not a platform") |
| Open Packs' research Mission Type "is authored as the software pipeline, linear and with `requires_substantive_spec: true`" | same | Research evidence (Verified) |
| Higher-level coordination: dispatcher/sessions/landers already carry it; "No orchestration service follows" | same | Recommendation |
| Follow-up undertakings U0–U6: **U3 "Assessment of Core's surviving capability", entry condition "Saving Grace complete; U1 available"**; U1 "Journey-derived definition semantics" (Wayfinder research Mission, entry Q9 answered); U4 definition-driven execution | `#17-recommended-follow-up-undertakings-and-a-sequence` | Recommendation, none commissioned |
| Methodological entanglement "holds at contract level"; test: "a constraint is entanglement if it holds only for one way of working and nothing in the intended semantics needs it" | `#146-…methodological-entanglement-and-adr-0092` | Review squad's disposition ("Accepted as a lens, with a test"); handover §5 calls it "Candidate research" |
| Keystone D7 conflicts with Core's `on_unavailable: report`: it "grants exactly the exemption D7 rules out" | `#13-…` | Research evidence (Verified) |

**Limits.** Charter, Core, Open Packs read at pins in `README.md` front matter; "Core's surviving
machinery was not assessed (section 17)". Squad not independent.

**Dissent.** "No lens recommends reconsidering any of D5 to D9." Part I/II recommendations superseded by
Q1–Q8 carry dated markers (§21).

**Left for later.** Exactly Crossroads' scope: U3 after Saving Grace; Q10, Q11, Q13, Q17 open (see §6).

### 1.4 Operation Event Horizon

**Records.** `research/operation-event-horizon/` (`README.md`, `findings.md`, `experiments.md`,
`consequences.md`, `established-patterns.md`, `commission.md`, `probes/`), research evidence;
`context/architect-disposition-2026-12-17-event-horizon.md` (D-1..D-8, relayed then confirmed);
`context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md` (agreed design, B+C);
`context/architect-rulings-2026-12-17-event-horizon-executable-lifecycles.md` (D-1b, rulings 1–5);
`context/architect-direction-2026-12-18-event-horizon-reconciliation.md` (confirmed: "Confirmed.");
`context/architect-direction-2026-12-18-event-horizon-established-patterns.md`; ADR-0008 (**Proposed**).

**Its question.** "Does the present allocation of transition authority across the ecosystem obstruct
the intended architecture … And is it a mechanism that keeps producing architectural liabilities?"

**Findings.** "The obstruction is real. It is not where the hypothesis puts it": the first refusal is
Core's hard-coded machine ("Unknown lane", "Illegal transition"); a pack-declared lifecycle "never
arrives to be refused"; no Events service on the released path; the lifecycle "written down six times
across four repositories"; one hand-written custom-state row made a Mission unreadable; Mission-level
step sequences are a counterexample (a novel sequence ran unchanged); agents did not manufacture
machinery (`README.md#short-answer`). Pins: Core `23278d89` (4.0.0rc10 unreleased), rc9 CLI, Events
`a03a49ba`, Charter `69540c5f`, Open Packs `bf2d288d` (`findings.md#revisions`).

**Dispositions (Decided, relayed then confirmed):** D-1 lifecycle referenced by Mission Type; D-2 Events
owns record integrity, not legality; D-3 coordination "determines legitimate progression and establishes
fulfilment"; D-4 no universal vocabulary; D-5 override = authorised decision, "A Boolean force flag is
not, in itself, evidence of authority"; D-6 generated synchronised tables **rejected**; D-7 interim
remediation continues, "Avoid introducing additional lifecycle-specific rules or compensating
machinery"; D-8 Core inconsistencies referred to Saving Grace; "Preserve … as engineering capital …
configurable Mission step sequences, definition freezing and hashing, and generic event integrity
capabilities" (now read as guarantees: T5).

**Limits.** Charter not run, no Java run, #331 and Events 13 not assessed, one day, one novel Mission
Type, two agent runs.

**Left for later.** Ruling 5: "concrete progression facts, override representations, and continuity and
projection contracts" deferred to the definition-driven execution undertaking. Record-level semantics
for missing predecessors, duplicates, competing writes, recovery: open. Reconciliation of diverging
records: deferred until Core adopts Events 13.

### 1.5 Operation Clear Bearings

**Record.** `context/architect-commission-2026-12-19-clear-bearings.md` (commission, relayed; "decides
no architectural question"). It produced the restructuring of `plans/open-decisions.md` of 19 Dec. "Clear
Bearings left no consolidated report" (FB README limits); its debrief was not published.

**Bearing on Crossroads.** It reserved four residues for the Architect and Navigator, one being
"continuity of executable undertaking definitions, including referenced lifecycles"; "Reconcile ADR-0008
… but preserve its formal standing until the Architect explicitly accepts the record"; "Core-managed or
composition-managed Charter startup is deferred, not prohibited"; modelling restraint: "The absence of an
elaborate model does not establish the need for one" (`#3-identify-genuine-architectural-residues`,
`#4-respect-modelling-restraint`). Records "G1" and "Second Nature" not found (FB).

### 1.6 Operation Forward Bearings

**Records.** `research/operation-forward-bearings-2026-12/README.md`, `consolidated.md` (v1 after opposed
review, research), `charter-addendum.md`; `context/architect-disposition-2026-12-20-forward-bearings.md`
("Authority: Operator / Architect", relayed, not confirmed in a public record).

**Its question.** Per repository: the few next steps, records to resolve or retire, capabilities not to
lose during remediation.

**Findings.** "No repository needs a new large undertaking"; main risk is "sequencing between Core's cut
and Open Packs/Charter content, not missing software"; preserve list (§3): "Core execution integrity:
status fold and single read door, lanes, consolidation's gate-before-mutate, CAS rollback, approval
stamps, origin freshness, review independence and attribution (adapted)"; standing rule: "every Core
without the lifecycle transfer (R-1) refuses a pack that declares a lifecycle (FR-013, C-005)"; #338,
#339, #340 to fold into one deferred definition-driven lifecycle issue.

**Disposition (bears on Crossroads).** "No large new implementation programme is required. The present
objective remains completing Saving Grace and qualifying Core 4.0.0" (§2); "A confirmed defect that
silently loses user work or authored intellectual material in a supported 4.0.0 consumer journey is a
consequential release defect" (§3); interview retirement may proceed, "Do not retain thousands of lines
of obsolete implementation merely because the successor has not yet been built" (§4); "Reframe them as
one definition-driven lifecycle undertaking against the current Wayfinder direction" (§7); "On review
independence: the shared model family and commissioning session do not by themselves establish that a
review is non-independent" (§9); "Our priority is to complete and qualify the intended architectural
increment, not to introduce additional obligations while removing the incumbent implementation" (§10).

**Dissent preserved.** B5 vs Charter ADR-0065 D3; ADR-0007 condition 1 (Wayfinder "Not met" vs Charter
#804 "met on rc.6"); ADR-0089 status (Accepted vs Proposed: T8); contract-before-pin.

### 1.7 Operation False Dawn

**Record.** `research/operation-false-dawn-2026-12/README.md` + `evidence/source-false-dawn-report.md`
(research evidence; written by a session the report implicates; not independent).

**Question.** Were RC9 and the Mission approach used as the way of working, and was guidance consulted?

**Findings bearing on Crossroads.** Non-use "is primarily a commissioning fact"; compensation concentrates
"at the boundary between an architectural objective and an unblocking task" (#8330, #796 DTO, #8319 index
route, "a third copy of the status-reader rules", retirement guards) (`#1-short-answer`); mechanisms M1–M8
(`#8-deliverable-3-plausible-contributing-mechanisms`); §12.3 Rewrite Death Spiral: "the regenerating
mechanisms are visible in how the replacement itself is being commissioned and coordinated" ([I],
candidate early signal); §12.2 "A citation is evidence of reading only when the reading precedes the
design"; "Whether Missions, if commissioned, would mitigate M1–M4" unresolved.

**Bearing.** For Option B the regenerating mechanisms (accommodation by default, new abstraction to keep
the incumbent alive, governance by relay) are not removed by rewriting; for Option A, the same
mechanisms act on adaptation. Symmetric risk.

### 1.8 Operation Canary

**Records.** `research/operation-canary-2026-12.md` (research and learning, not independent of Canary's
report); `context/architect-direction-2026-12-20-canary-mutation-signal.md` (Operator's direction for
Charter's practice).

**Finding.** "Producing an assurance signal is not using it": signal produced, not interpreted or acted
on; thresholds with large margins cannot surface single gaps; R5's "already covered elsewhere" was
contradicted when the reports were opened. Disposition: "The objective is to improve Charter's
engineering integrity, not its mutation score."

**Bearing [I].** For the verification-asset part of §4 of the commission: a test suite's existence or
green status is not a guarantee kept; ask who reads the signal. Canary's open question "Does the
producing, interpreting and acting distinction belong in guidance?" is open.

### 1.9 Evolutionary assessment guidance

**Records.** `handbook/evolutionary-assessment.md` (the lead has read it); `research/evolutionary-bridge-2026-12/`
(synthesis, debrief, reconciliation; research evidence, Core of 13 Dec); `research/independent-lives/00-synthesis.md`
(research, "not yet reviewed by the Architect"); `plans/research-programme.md` (#mechanisms,
#causal-models, #intervention-horizons).

**Points that bear on Crossroads.**

- Rewrite Death Spiral: "Repeated replacement without changing what regenerates the liabilities";
  **Endorsed candidate** (Architect, 8 Dec); "Candidate causal model, not an observed repeated cycle in
  Spec Kitty"; counterexamples: "Replacement that removes the generating constraint; changed practices;
  economically justified retirement" (`plans/research-programme.md#mechanisms`, `#causal-models`).
- Compensatory Complexity Accumulation; "Constraint Removal Before Compensation", whose operational form
  is in Purpose before proxy: "Before introducing a compensating mechanism, investigate whether the
  generating constraint can be removed, simplified or relocated" (same page).
- Intervention horizons U0–U4; "Prevention and repayment are separate investment decisions"; three
  tracks (qualification function's, not Wayfinder's): prevent / stabilise / "selective simplification
  only where justified" (`#intervention-horizons`).
- Evolutionary Bridge §3: modular extractability held "for kernel and charter only"; one import cycle
  over `mission_runtime`, `runtime` and ~57 `specify_cli` subpackages; "No new extraction" (research,
  Core at 13 Dec; partly obsolete after Saving Grace). §4: transition legality in three copies.
  §5 step 4 proposes one-source/generated tables: **superseded** by EH D-6 (T4).
- Independent Lives: four candidate missing responsibilities (retirement-vs-need, per-Mission path
  ownership, file co-authored by two branches, removal ownership) and five conflation sites (the lane
  branch first) at Core `831a3271` — research, not reviewed by the Architect; useful as pre-baseline
  failure evidence for the WP/worktree area.

### 1.10 Operation Common Ground

**Record.** `research/common-ground/` (catalogue; "Research evidence. Not architecture, not guidance and
not a decision").

**Bearing.** CG-MEC-002 Methodological entanglement and CG-MOD-002 loop: **Candidate**; "being stated in
that record does not make it direction" (`mechanisms-and-models.md#cg-mec-002-methodological-entanglement`).
Counterexamples recorded: RC9 was not wholly fixed; the SG pin's stricter sequencing is "a deliberate
restoration/transition, not proof either of architectural regression or final generality".
CG-PAT-012 Configurable Monolith / "apparent versus actual configurability" (Candidate, name's
evidential basis questioned in README Q4): the register's four separations — "accepting a new definition
from executing it, configuring steps from deriving progression, exposing lifecycle abstractions from
interpreting transitions, and accepting state names from using them throughout the journey" — are a
ready-made test for §5A (`patterns-and-anti-patterns.md#cg-pat-012-the-configurable-monolith`).
Recurring qualifications: "Adoption is not efficacy", "Deleted lines measure removal, not benefit",
"Same-model review is a structured self-check, not independent review" (README `#standing`) — the last
is **qualified** by FB disposition §9 (relationship decides independence, not model family).

### 1.11 Capital-Preserving Remediation and the Agentic Reasoning Scaffold

- **"Capital-Preserving Remediation" is defined nowhere on disk** [O]: no match in Wayfinder, Open
  Packs, Charter, or Core's SG docs/kitty-specs. The addendum is its first use. Nearest material:
  "engineering capital" (EH disposition; roadmap §8), Hidden Treasure ("The capital is real and mostly
  not hidden: it is knowledge and guarantees", `plans/research-programme.md#operation-hidden-treasure`),
  "Preserve the useful guarantee, not the historical mechanism" (handover close). Crossroads should not
  cite it as an established term.
- **Agentic Reasoning Scaffold**: glossary entry (`context/glossary.md`, "Agentic Reasoning Scaffold;
  agentic proxy"); operational variation recommended as practice by **ADR-0009 (Accepted 18 Dec)**:
  seven steps, "Step 7 is a contextual architectural decision … Understanding permits automation; it does
  not oblige it"; "Building software is not a mandatory conclusion"; coordination realised by agents
  "without presupposing compulsory mediation by a dedicated orchestration service". Handover §5 uses it as
  "Candidate research". Handbook page `handbook/discover-before-building.md` is Candidate.

---

## 2. What is decided about the destination (both options must meet it)

### 2.1 The executor (Keystone D8) — Decided, 21 Dec, first-hand

Home: `architecture/domain/operational-coordination.md#definition-driven-execution`.

> "Core should be a non-preconfigured FSM loop defined by the supplied configuration from Charter.
> Clockwork shows that this is not the incumbent implementation. Avoid coupling between systems and
> ensure that current Core does not accidentally take over the successor design. Assess salvageability
> after Saving Grace."

> "Authored undertaking definitions and Charter's published contract carry executable steps,
> progression arrangements, applicable lifecycle semantics (states, transitions, terminal outcomes),
> guards, actions and fulfilment conditions."

> "Core interprets and executes the definition; it must not infer undertaking semantics from hard-coded
> Mission Type, step or state identifiers. Distinguish declared conditions/actions from implementation
> of the corresponding capabilities. Human, agent, deterministic and external execution remain
> legitimate; no arbitrary-code execution requirement or universal workflow language follows."

> "Preserve operational integrity, recorded-definition continuity and relevant governance obligations.
> Avoid introducing compulsory runtime mediation or importing the incumbent design into new services."

Read with answer 4 (21 Dec, first-hand): "The executor judges only the definition's declared completion
conditions; Objective fulfilment stays with the accountable party. 'Undertaking definition' = the
executable definition an arrangement runs (a Mission Type in executable form); a Governed Operation may
need none." And answer 2: ADR-0005 decision 1 "read with D8: for Core's executor a non-preconfigured
definition-driven FSM is the direction; elsewhere coordination stays mechanism-neutral."

The evolutionary sequence (candidate, "not a production commission", "not a new 4.0.0 gate"):
3. "Assess surviving Core capabilities for retention, adaptation, replacement or retirement against
those semantics. **Do not presume restoration of RC9's partial definition-driven layers or preservation
of current Core.**" Step 2 precedes it: "Recover requirements from contrasting real journeys; specify
minimum expressive definition semantics, not an ambitious generic workflow platform."

[I] Note the order: D8 puts journey-derived minimum semantics (step 2; Keystone's U1) **before** the
assessment (step 3; U3). Crossroads is U3; if U1 has not been done, Crossroads' yardstick (§3 below)
is a stand-in and should say so.

### 2.2 Transition authority and Events — Decided (17–18 Dec); ADR-0008 **Proposed**

Home: `architecture/domain/operational-coordination.md#transition-authority`.

- "A component responsible for recording what happened need not decide whether it should have
  happened."
- D-1b: "Mission Types specify or reference executable lifecycle definitions. Operational coordination
  interprets them, including transitions, guards, actions and applicable verification. Charter supplies
  the applicable definition in governed operation. Ungoverned operation supplies a definition explicitly,
  through the same executor boundary."
- "Operational coordination must obtain a sufficiently complete executable definition."
- "State vocabulary belongs to the authored lifecycle definition … Neither Charter, Core nor Events owns
  a mandatory universal lane vocabulary."
- "Acceptance of an event record is not an authorisation to change operational state." A disallowed
  transition "is refused by operational coordination".
- 18 Dec allocation: Operational coordination "Execute undertakings and determine transition legality
  against the supplied executable definitions and applicable authority"; Events "Record attributed facts,
  preserve record integrity and establish consistency of recorded state"; "Events must not independently
  determine whether an operational transition is permitted"; A→B then C→D "is inconsistent unless an
  intervening transition establishes C" (record's question); "Do not introduce a dependency between Events
  and Charter merely to validate transitions."
- Ruled out: "required global lane taxonomy, generated duplicate state machines, runtime Charter lookup
  by Events for legality, or permanent compatibility validator"; and a new deployable service.
- Interim: #331 merged 18 Dec (`298158e4` on Events main), reshaped around removing the rollback
  exemption; "not as the completed realisation of Event Horizon"; Core's forcing of rejections is "an
  interim implementation arrangement, not a ratification of the long-term semantics of force".
- 4.0.0: "Integration with the independently deployed Events services is successor work and does not
  gate 4.0.0. The existing use of the Events library may remain" (A3, 19 Dec; FB disposition §3: "Core
  4.0.0 may continue using Events 12.x").

**ADR-0008 status: Proposed** (`adr/0008-…md#status`, "Proposed."). Its 21 Dec note: D8 "confirms this
draft's substance"; section 7's "dedicated operational module" preference "is qualified by 'If a separate
transition management capability is later useful, consider it on its own merits'"; "Whether this record
is extended for D8, or D8 is recorded apart, is open … the record stays Proposed." The substance is
Decided through the source records; the ADR is not accepted.

### 2.3 Charter consumption — ADR-0007 (Accepted), D1, D7, Q5

- ADR-0007 §1 (D-1): "Mission Types are not intrinsically Core's responsibility. Core's responsibility is
  the operational interpretation, execution and coordination of work." Five responsibilities; Core holds
  4 (operational interpretation and execution) and 5 (native delivery).
- §2 (D-1a): "An ungoverned project can explicitly supply executable Mission Type definitions. A
  definition that is present and valid is available. Duplicate identifiers must produce an intelligible
  refusal rather than implicit precedence. No organisational layering, project-over-installation
  overrides, or embedded offering-resolution machinery. A governed project obtains its applicable
  definition through Charter. It must not silently fall back to local definitions."
- §5 principles: "The identity, revision and provenance of the executable definition consumed by an
  undertaking must remain distinguishable from subsequently applicable governance." "Core does not own
  governance material or its establishment merely because it consumes or distributes that material."
- §6 I-1 (implementation decision, not architecture): record the consumed definition at creation; "not
  a cache of Charter's answer".
- D1 (Decided 21 Dec): "Charter owns and publishes its authoritative technical contract for each
  release. Core and other consumers adopt supported contracts … Where the published contract fails to
  represent intended semantics, correct Charter, not Core's duplicated representations."
- D7 (Decided): table — no provider: "Ordinary ungoverned operation"; unavailable: "Report explicitly;
  never treat it as absence"; "Operation requires unavailable input: Refuse that operation under current
  integration semantics"; "Unrelated operation or recovery: Remain usable". "A pointer locates a
  provider/activation; it does not intrinsically authorise a governance exemption. Core owns operational
  failure handling, not authority to grant exemptions." "A recorded executable definition may permit
  progression without a fresh Charter call if no applicable obligation requires one."
- Q5 (Decided): "Prefer not to allow workarounds and failover mechanics. Their proliferation is grounds
  for inadvertently rebuilding the same provider internally"; narrow temporary adaptation only by
  "demonstrated necessity and utility", retired with the corrected release. Answer 6: Q5 also bounds the
  12 Dec E7-D4 "justified temporary transition mechanisms".
- Q4: "Automatic adoption of guidance does not by itself authorise swapping a running undertaking's
  recorded executable definition; reconcile that separate execution continuity question with Clockwork."

### 2.4 Product composition — ADR-0011 **Proposed**; substance Decided via 19 Dec answers and D-series

- ADR-0011 status: "Proposed. Not accepted." Its substance rests on the 19 Dec dispositions (source
  records) and the handover §1 ("Decided" on `architecture/logical-architecture.md#who-owns-what-in-the-ecosystem`).
- "The spec-kitty repository retains two distinct roles: 1. Developing and distributing the Core
  undertaking-execution capability. 2. Composing and distributing the integrated Spec Kitty product
  offering"; "must not be interpreted as restoring the responsibilities currently being removed from
  Core"; "No compulsory central runtime orchestrator is implied."
- A1 "4.0.0 refers to the Core CLI release"; A2 "Core 4.0.0 must demonstrate: Standalone undertaking
  execution without requiring an active external service. Governed undertaking execution against an
  actual released Charter service. A documented and qualified consumer journey for connecting Core to
  Charter." FB §3: "A pinned, published Charter release candidate is acceptable."
- Commission §8: Crossroads "establishes no additional release prerequisites"; preserve independent
  utility of Charter, Events, Open Packs, Doc Kitty.

### 2.5 Orchestration — ADR-0009 (Accepted 18 Dec)

"Discover the operational capability before committing to its software realisation"; coordination
realised by agents "without presupposing compulsory mediation by a dedicated orchestration service";
"Building software is not a mandatory conclusion." Clockwork answers: four external systems are
"architectural reference"; "No officially supported integration is established" (first-hand, 20 Dec);
Orchestrator "not a 4.x commitment yet" (relayed). Commission: "A dedicated orchestration service is not
a predetermined outcome." Keystone D8 boundary: "D8's executor runs one undertaking's definition, and
coordination across undertakings is another responsibility" (Keystone research, recommendation).

### 2.6 Recursion and delegation

"Delegation of an activity does not intrinsically establish a new undertaking. A separately established
undertaking has its own identity, objective and applicable authority. Preserve the possibility of
recursive composition without imposing it universally" (Operator 20 Dec, relayed; Q2 accepted in
principle first-hand). Reference: "*Candidate*, accepted in principle by the Architect on 20 December
2026" (`architecture/domain/work-packages-and-execution.md#decomposition-and-execution-arrangement`).
D8: "delegating work does not by itself establish another undertaking. Shared expressions and recursive
composition remain legitimate intentions without requiring identical execution realisations at every
scale." "Work Package decomposition is contextual. Do not fix it universally" (ruling 4, 17 Dec).
Who may establish a further Undertaking and how far nesting goes: worklist, open.

### 2.7 Status consumers

"Independent status consumers are intended. Preserve the open lifecycle vocabulary and the
responsibilities established by Event Horizon. A presentation contract must not reintroduce incumbent
lifecycle semantics as universal constraints" (Clockwork answer 3, relayed; Q3 accepted in principle
first-hand). 18 Dec direction: "A community-built UI may independently consume Charter and the event
ledger … Where the UI allows users to initiate operational actions, it invokes an appropriate
operational coordination capability … Do not prescribe a dedicated UI backend, API gateway, orchestration
service or compulsory mediation through Core." Handover §1: "Presentation composes authoritative
information without becoming a second authority."

### 2.8 Existing guarantees — Decided (11 Dec)

"Existing supported guarantees are not silently weakened" and existing behaviour is not ratified
indiscriminately: "to preserve meaningful guarantees, not to sanctify the current implementation"
(`architecture/domain/guarantees.md#existing-supported-guarantees`). Which existing guarantees bind:
Candidate (worklist `plans/open-decisions.md#which-existing-guarantees-are-supported`).

---

## 3. The yardstick

[P] throughout unless marked. A **D** tag marks an item traceable to Decided direction (source given);
**C** = Candidate in Wayfinder; **P** = my proposal. Stated as abilities, not Core modules.

### 3(a) Capabilities a coordination-and-execution realisation is expected to provide

| # | Capability (ability) | Tag and source |
|---|---|---|
| C1 | Obtain a sufficiently complete executable definition: from Charter when governed, from explicit supply when ungoverned, through one executor boundary | D: D-1b; ADR-0007 §2; ADR-0008 §1 (Proposed, substance Decided) |
| C2 | Record the consumed definition's identity, revision and provenance at establishment, keep it distinguishable from later governance, and interpret running work against it | D: ADR-0007 §5; D8 "recorded-definition continuity"; Q4. (Whether an authorised move to a new definition is allowed: open) |
| C3 | Determine the available next moves from declared steps, progression and dependencies, with no behaviour keyed on Mission Type, step or state identifiers | D: D8 table and "must not infer" |
| C4 | Maintain operational state in the definition's own open state vocabulary, at Mission and Work Package level (which need not share one machine) | D: D8; D-1; agreed design further disposition 4 |
| C5 | Evaluate declared guards, or obtain their results, before a transition; refuse a disallowed transition explicitly | D: D8; agreed design. (Whether guards bind the arrangement, closed guard list: open, Q11) |
| C6 | Invoke available execution capabilities for declared actions (human, agent, deterministic, external), never arbitrary pack code by default | D: D8 "no arbitrary-code execution requirement"; pack-code trust open |
| C7 | Judge the definition's declared completion conditions, keeping completion apart from Objective fulfilment | D: answer 4; I-01 |
| C8 | Record an authorised override as an attributed decision with authority, scope, rationale, evidence | D: EH D-5 |
| C9 | Emit attributable progression facts carrying a reference to the executable definition, to a record that checks continuity but not legality | D: agreed design; 18 Dec direction |
| C10 | Refuse unsupported or unexecutable definition content explicitly rather than degrade | C: AS-08, INV-06; SG FR-013 is one realisation |
| C11 | Hold the Undertaking and state intended work as Work Packages that survive interruption, reassignment and further attempts | D: operational coordination responsibilities (`#responsibilities`) |
| C12 | Allocate or offer work; apply the five silence/takeover rules (silence establishes nothing; ending another's attempt is explicit and attributed; late effects refused or conflict) | D: answers 12 Dec (`work-packages-and-execution.md#silence-takeover-and-exclusivity`) |
| C13 | Establish, change and discharge dependencies (ordering and availability), across Undertakings where needed; dependent can tell temporary from permanent | D in part: Clear Deck 2.4 (`#dependencies`) |
| C14 | Decide what follows each ending (resume, reassign, change, abandon); keep outstanding obligations visible after partial success | D: `operational-coordination.md#responsibilities` |
| C15 | Refer decisions coordination may not make; pending referral is not approval | D: same |
| C16 | Delegate a Work Package's fulfilment to a further pursuit; outcome is evidence, not fulfilment; recursive composition possible, not imposed | C (accepted in principle 20 Dec); AS-03 |
| C17 | Record an attempt without a Mission; incorporate without Mission bookkeeping; retire a place without incorporation; write a coordination fact without writing the Target; ask what applies without invoking work | C: five separability checks (reasoning aids, "not a gate") |
| C18 | Consult a governance provider and keep three situations apart; refuse what needs unavailable input; keep unrelated and recovery operations usable; build no shadow resolver or fallback | D: D7, Q5, ADR-0007 §3 |
| C19 | Deliver applicable guidance and authored material natively to the performer's harness, without compulsory mediation | D: ADR-0007 responsibility 5; Native Kitty disposition (not read here in full) |
| C20 | Provide places to work, isolation available not default; custody of contributions; incorporate with intelligible conflicts | C/D mix: `work-packages-and-execution.md#decomposition-and-execution-arrangement`; AS-07 |
| C21 | Recover after interruption: establish what was done and what remains, continue as the same Work Package without duplicated or lost effect | C: AS-04; D: common condition (half-done work discoverable without the performer) |
| C22 | Upgrade and migrate projects and in-flight work across releases without silently losing work or authored material | D: existing guarantees not silently weakened; FB §3 (silent loss = consequential release defect) |
| C23 | Serve independent status consumers without a second status authority or universal lane vocabulary | D in direction: Clockwork answer 3; 18 Dec direction |
| C24 | Operate standalone without any service; operate governed against a released Charter | D: A2 (release scope; Crossroads must not add to it) |

### 3(b) Representative journeys

Each journey names its source, what it stresses, and the D8 concerns it exercises. Six to ten were
asked; nine are proposed [P]. Journeys 1–3 together are the "materially different undertaking
definitions" D8 step 5 and EH further disposition 7 require ("Its qualification must demonstrate
materially different lifecycles, not merely reproduce the existing nine-lane software-development state
machine" — Decided, roadmap §8).

| # | Journey | Sources | Stresses |
|---|---|---|---|
| J1 | **Software delivery Mission, with rework** (specify → implement → review ⟲ → accept → consolidate; several WPs with dependencies, parallel lanes, review gate, approval) | D8 example (illustrative); BDtH init→consolidate; SG SC-002; UJ-02, UJ-04 | C1–C9, C12–C14, C20; the incumbent's home ground. Option A's strongest case |
| J2 | **Research undertaking with a loop** (frame → investigate → challenge ⟲ "more evidence" → publish; contradictory findings both stand; "sufficient" is a judgement) — Crossroads itself, Clockwork and Keystone as recorded real cases | D8 example; Keystone §14.4; UJ-05; Common Ground "research Mission Type copies the software pipeline" | Back-edges, judgement guard, no code, no worktree; Open Packs research type is linear today |
| J3 | **Publishing / novel lifecycle** (pack introduces states draft → editorial_review → published; ungoverned explicit supply and governed via Charter) | AS-11 (**Decided** as illustrative); EH experiments (`field-notes` Mission Type) | Open state vocabulary end to end; record accepts unknown states; consumer projects "published" |
| J4 | **Retirement / remediation** (Saving Grace itself: fulfilment = demonstrable absence of a liability; external guard; irreversible step; stated losses; deletion-first) | Handover §5 ("Saving Grace is a counterexample to compulsory incrementally deployable functionality"); Keystone §14.4 retirement journey; UJ-07 | Irreversible actions, external guard, completion ≠ "feature delivered"; I-04/I-05 |
| J5 | **Governed Op** (one direct request, `spec-kitty dispatch`, record → complete; no Mission, no definition) | Answer 4 ("a Governed Operation may need none"); SG FR-015; UJ-01; separability check 1 | Lightest arrangement; executor must not be required; Op/Mission two stores (Clockwork) |
| J6 | **Documentation undertaking** (mostly linear, editorial review, shared editing, no worktree isolation) | Handover §5 list; Open Packs `documentation` type; UJ-03, UJ-15 | Shared work, isolation optional, non-code "review" |
| J7 | **Migration of an in-flight Mission across the cut** (created by RC9/3.2.7 without recorded definition; upgrade stops; operator salvages with a late definition marked as such, or waits) | SG FR-009/FR-010, US5; open decision "whether work in flight keeps its definition" | Recorded-definition continuity; data continuity; no silent stranding |
| J8 | **Ungoverned use** (no provider; definition explicitly supplied; duplicate refused; incumbent governance files reported, not read) | ADR-0007 §2; SG US1, FR-004/005/008; A2 "standalone" | D-1a; no shadow resolver; no bundled default |
| J9 | **Provider unavailable** (established pointer, Charter down or pointer unreadable: creation and step operations needing input refuse; status, doctor, upgrade, recovery remain usable; recorded definition may allow progression where no obligation needs a fresh call) | D7 table; ADR-0007 §3; SG FR-017; Wayfinder #83 (open issue) | The D7/`on_unavailable: report` tension (T7) |

Optional tenth, if the lead wants interruption covered separately: **J10 interrupted attempt taken over
by another performer** (UJ-08, UJ-17; scenario 4 "An interrupted inspection, completed by someone else"
in `architecture/domain/scenarios.md`), stressing C12, C21 and the common condition.

### 3(c) Required guarantees

| # | Guarantee | Source and standing |
|---|---|---|
| G1 | **Operational integrity** (no transition outside the definition and authority; no lost or duplicated effect) | D8 "Preserve operational integrity" — Decided |
| G2 | **Recorded-definition continuity**: running work interpreted against the definition it was established with; identity, revision, provenance distinguishable; history not silently rewritten | D8; ADR-0007 §5; agreed design "Do not silently rewrite history" — Decided |
| G3 | **Relevant governance obligations** honoured; no exemption granted by a pointer or flag | D8; D7 — Decided |
| G4 | **Data continuity across upgrade**: existing supported upgrade, integrity and recovery guarantees not silently weakened; authored material never silently dropped; in-flight work never silently stranded | Hidden Treasure disposition (Decided); SG spec intent (Mission); FB §3 (Operator/Architect) |
| G5 | **Ending ≠ fulfilment; production ≠ acceptance; acceptance ≠ incorporation; incorporation ≠ permission to retire; retirement ≠ extinguished dependencies; history ≠ present applicability; capability ≠ authority; no silent reversal of independent changes** | I-01..I-08 (`architecture/domain/guarantees.md#semantic-invariants-i-01-to-i-08`), from acceptance material; four guarantees Decided as direction, wording Candidate |
| G6 | **History integrity, continued availability, applicable expectations, protection against silent overwrite**, plus the common condition (half-done work discoverable without the performer) | Decided as direction (Hidden Treasure 3.2; Clear Deck §4); wording Candidate |
| G7 | **Record continuity without legality** in the event record; overrides attributable | EH D-2, D-5; 18 Dec direction — Decided |
| G8 | **Independent audit and attribution**: review independence, approval stamps, actor attribution on status events and Op records | SG ruling (c): "Preserve applicable independent audit and attribution guarantees" (Operator/Architect, relayed); FB §3 preserve list (research) |
| G9 | **Explicit refusal over silent degradation** for unsupported semantics and duplicates | INV-06/AS-08 (Candidate); D-1a duplicate refusal (Accepted ADR) |
| G10 | **Independent utility** of Charter, Events, Open Packs, Doc Kitty; no compulsory mediation | Handover §1 (Decided); commission §8; ADR-0011 §3 (Proposed) |
| G11 | **Human in charge is authority, not a mandatory step**; software executing a transition holds no decision right | INV-12 (Candidate register); agreed design (Decided) |
| G12 | **No silent loss of user work or authored intellectual material** in supported 4.0.0 journeys | FB disposition §3 (Operator/Architect, relayed) — release scope; Crossroads must not turn it into a new prerequisite |

[I] Absent from Decided direction and therefore **not** yardstick items: a universal lane set, a nine-lane
qualification, worktree-per-WP, a particular status store layout, the orchestrator-api verb set, ID
grammars. Each is incumbent shape; measuring Option B against them would import the incumbent.

---

## 4. Claims about Core to re-check on the merged baseline

Format: claim — original citation (state:path::symbol at pin) — at `core-sg 47def1b9` where I spot-checked
(grep only, not traced; NOT the baseline). Pins: rc9 `5876f31f`, main `0a610f50`, lane `059b20c3`,
Events 11.5.0 (`ev11.5`), Orchestrator `55df93b1`. Source: `research/operation-clockwork-2026-12/execution-traces.md`
unless noted.

**Lifecycle**
- [ ] Core `Lane` enum, 11 members, 9 displayed — `status/models.py::Lane`, `NON_DISPLAY_LANES` (all states).
- [ ] 29 unforced edges, State pattern, no Mission Type input; `GuardContext` has no type field — `status/wp_state.py` (`_STATE_MAP`, `allowed_targets`, `guard_for`); `status/models.py` l.~981.
- [ ] Events holds a second edge table and `validate_transition`; Core consults it only to set `force` on backward moves — `tasks_transition_core.py::_wire_contract_allows_force_free` → `ev11.5:status.py::validate_transition`. **Re-check against Events 12.x** (main pins `>=12,<13`; never read) and after #331 merge.
- [ ] Lane names repeated in ~a dozen lists (`_FORWARD_ORDER`, `status_lanes.py`, CLI `_GUARDS` 12 ordered guards in `tasks_transition_core.py::decide_transition`, progress weights).
- [ ] Open Packs `work-package.lifecycle.yaml` read by nothing in Core (L20; Open Packs `780a158`).
- [ ] Pre-review gate: rc9/main via `review/gate_bindings.py::resolve_gate_bindings_for_transition` + DRG; lane constant `PRE_REVIEW_GATE_BINDING` "This retention is interim: the lifecycle transfer (R-1) removes it." — **[O] constant present at 47def1b9 l.44**.
- [ ] Review readiness worktree/commit check for code-producing only: rc9/main `BUILTIN_TYPE_CAPABILITIES`; lane `frozen_definition(...).code_producing()` → `kernel/mission_runtime_shape.py::step_ids_declare_wp_iteration` / `_IMPLEMENT_STEP_ID` — **[O] `_IMPLEMENT_STEP_ID = "implement"` present at 47def1b9**.
- [ ] Dependencies enforced only on `planned→claimed`, `claimed→in_progress`; fail open on `None`.

**Mission Type interpretation**
- [ ] Planner mission-agnostic; lane linearises steps (`to_template()` → `depends_on=[previous]`) — `runtime/next/_internal_runtime/planner.py::plan_next`; `mission_definition.py::MissionDefinition.to_template`.
- [ ] `_WP_ITERATION_STEPS = {implement, review}` — `runtime_bridge_decision_mapping.py` — **[O] present at 47def1b9 l.65**.
- [ ] `_state_to_action` (`implement`→claimable WP+worktree; `review`→for_review; `done`→accept) — `decision.py`.
- [ ] `_GUARD_TABLES` per type id, consulted before the definition's blocking outputs — `runtime_bridge_cores.py::_GUARD_TABLES`, `evaluate_guards_strict` (lane l.~891) — **[O] not found by grep at 47def1b9**; re-check what replaced it.
- [ ] Type branches on `software-dev`: `runtime_bridge.py::_dn_never_rewind_gate` (rc9 813, lane 803), `_front_phase_applies` (rc9 1125, lane 1109), `runtime_bridge_query.py` `family_is_software_dev`; `ANALYZE_STEP_ID` — **[O] `MISSION_TYPE_SOFTWARE_DEV` 5 hits in `src` at 47def1b9**.
- [ ] Default to `software-dev` where no type named — `core/mission_creation_meta.py` l.165; `core/config.py::DEFAULT_MISSION_KEY`; `core/worktree.py::_feature_writer_artifacts` type-id fallback (SG 21 Dec answer: "Remove in closeout").
- [ ] Closed-world reader refuses unknown fields incl. `work_package_lifecycle` (FR-013) — Clockwork found none at lane — **[O] present in `mission_definition.py` docstring at 47def1b9**; verify behaviour.
- [ ] Recorded definition: digest recorded, drift check off for recorded definitions, prompts/blocking outputs re-read from mutable `kitty-specs/<m>/mission-type/` — `_internal_runtime/engine.py` l.254–259 (`existing_template_path`); no pack commit or Charter revision recorded (provenance assigned to #8334).
- [ ] Core doc claim "holds no hardcoded per-type knowledge" — Core `docs/architecture/mission-type-resolution.md` l.43 — false at three states.

**Clockwork's "six things a definition could decide"** (`implementation-archaeology.md#10-questions-reserved-for-the-architect`; evidence, "not a list of things to restore"):

| A definition could decide | Released RC9 | SG lane at `059b20c3` | Re-check on merged baseline |
|---|---|---|---|
| What a step does | Step contracts, as data | The step's name | [ ] |
| The order of steps, beyond a sequence | Authored graph with dependencies | Strict sequence | [ ] |
| Which workflow a Mission follows | Mission selects; project overrides; initial/terminal actions declared | No workflow mechanism | [ ] (override tier retired by ruling (b)) |
| Which check runs on which lifecycle move | One gate bound by pack data via named-handler registry | Same gate, bound by a constant | [ ] |
| Which definition a run in flight uses | Run template frozen and hashed per Mission | Recorded definition only source; digest recorded, not checked against drift | [ ] |
| The lifecycle's states and moves | Fixed in code | Fixed in code | [ ] |

**The two RC9 reproductions** (`execution-traces.md#reproduction-with-the-released-rc9`; [Reproduced] once with installed RC9):
- [ ] **Dependency bypass through `blocked`**: WP02 depends on WP01 (`planned`); `move-task WP02 --to blocked` then `--to in_progress` accepted, `force: False`, `validate-workflow` and `status validate` pass; stopped later at `for_review` ("no implementation commit since claim"). Source: rc9 `src/specify_cli/status/wp_state.py` l.644–656 (`BlockedState` allows `in_progress`, no guard); tests `tests/specify_cli/status/test_wp_state.py` l.700–722, l.657. Filed as **spec-kitty#8382 — [O] open, `status:triage`, 21 Dec**. [O] `BlockedState.allowed_targets` still at `wp_state.py` l.655 on SG branch.
- [ ] **Stale-claim doctor advice**: `status/doctor.py::check_stale_claims` advises "move back to planned"; RC9 refuses `claimed→planned` ("not reachable"). [O] advice text still at `doctor.py` l.257 on SG branch.

**Survivors and seams**
- [ ] Op record reusable without a Mission (`invocation/executor.py::invoke`, `mission_id=None`); Op records committed "on whatever branch is checked out" (`invocation/op_commit_policy.py`).
- [ ] `consolidate` requires a Mission slug (`cli/commands/consolidate.py::_resolve_slug_or_exit`); `archive reclaim` requires archived + "proved landed".
- [ ] Provider seam: at lane `_ask` always `CLIENT_MISSING`; on the merged baseline #8334's client should be present — check step-scoped consultation happens before the run advances (FR-017), and what `on_unavailable: report` does (T7).
- [ ] orchestrator-api verbs named after software-dev steps; contract major bump after ruling (c); Orchestrator calls `merge-mission` (dead code) and declares no dangerous flags (`orch:cli/main.py` l.37–46; `agents/claude.py` l.26).
- [ ] Ops vs Missions: parallel stores (`kitty-ops/*.jsonl` via `kernel.event_log_append`; `status/store.py::append_events_atomic`); meet only in `runtime/next/next_invocation_lifecycle.py`.
- [ ] Survivor sizes (status 21,220; lanes 17,101; coordination 15,802; consolidation 39,995 lines …) — `execution-traces.md#survivors`; "Python lines" physical.
- [ ] Event Horizon: custom state refused ("Unknown lane", also under `--force`); one hand-written custom-state row makes the Mission unreadable (Core `23278d89`, rc9 CLI). Re-run on merged baseline with Events 12.x.
- [ ] Evolutionary Bridge (13 Dec): one import SCC over `mission_runtime`, `runtime`, ~57 `specify_cli` subpackages; `_read_path_resolver` (201 imports) and `core.paths` (341) as real shared kernel — likely changed by SG; re-measure before using.
- [ ] GRT: "three expressions of the mission-type shape in Core, none taken from the contract" (`mission_definition.py` keys vs #8334's `<id>.mission-type.yaml` write-back) — Core `5bac870`.

---

## 5. Traps

**Ambiguous labels.**
- **T1 "R-1" has at least four meanings.** (a) rulings of 12 Dec, release runway: release scope;
  (b) rulings of 14 Dec, roadmap: Core's re-scoped release gate — **its heading superseded** (answer 9,
  21 Dec, first-hand); (c) GRT research R-1: "Is the lifecycle's transfer part of 4.0?"; (d) Saving
  Grace spec's register R-1: the relayed Operator answer to (c), "no lifecycle transfer in 4.0", on
  which C-005 and FR-016 rest. The handover's "Wayfinder roadmap §8 (its R-1, not the similarly named
  Saving Grace register)" is read by Wayfinder as (c) (`plans/roadmap.md` "The label R-1";
  `research/clockwork-reference-reconciliation-2026-12.md#r-1`). [I] (c) and (d) are question and
  answer of the same item; the handover distinguishes them anyway. Always name the register.
- **T2 D-series and Q-series.** D-1..D-11 (BDtH/ADR-0007, hyphenated: D-1, D-1a, D-1b, D-3, D-3a, D-10);
  D-1..D-8 (Event Horizon disposition, 17 Dec); D1..D10 (rulings of 12 Dec); E7-D4 (12 Dec); **D1..D9
  (Keystone, no hyphen)**; KD1..KD15 (Charter's Keystone open decisions; KD11 = stale/Proposed records);
  K1..K16 (Keystone Charter findings); Q1..Q8 (handover rulings, answering Keystone research §9);
  Q9..Q17 (Keystone research §16, partly open); Clockwork README Q1..Q5 (answered 20 Dec) vs archaeology
  Q1..Q3 (open); G-11 Q1..Q7; answers 1..9 (21 Dec); rulings A..C (21 Dec); A1..A3, B4..B6, C7, C8, D9
  (19 Dec answers); ruling G and rulings (a)(b)(c) in SG; GRT G-1..G-12 guarantees vs GRT R-1..R-8;
  FB C1..C4, H1..H4, P1..P4; Common Ground CG-*; UJ-01..17, AS-01..11, INV-01..13, I-01..08, D-01..27
  (design qualities, another "D").
- **T3 Words with two senses.** "lane" = WP lifecycle state and execution-lane worktree group;
  "Operation" (glossary sense vs Cloud Kitty programme; Q5 accepted corrected); "Legacy" (pre-16 Dec
  records: the 4.0 line as a separate track); "instrument" (released CLI vs "execution instrument",
  not a reference term); D8 "fulfilment conditions" = declared *completion* conditions (answer 4);
  "undertaking definition" ≠ Undertaking.

**Superseded or qualified statements a careless reader would still follow** (later record prevails):
- **T4** Evolutionary Bridge §5 step 4: one source for the edge table, "the others are generated or
  parity-tested" → rejected by EH D-6 (17 Dec): generated synchronised copies are not the direction.
- **T5** EH disposition and roadmap §8: "Engineering capital to keep: configurable Mission step
  sequences; freezing and hashing; lifecycle-neutral integrity" → qualified by D8 (21 Dec): "Do not
  presume restoration of RC9's partial definition-driven layers or preservation of current Core"; the
  reference now reads the list "as guarantees, not mechanisms" (roadmap §8; observed-implementation).
- **T6** ADR-0008 §7 "prefer a dedicated operational module" → qualified by D8 "consider it on its own
  merits"; ADR-0008 itself stays **Proposed**. Do not cite it as accepted.
- **T7** SG FR-017 / Operator 20 Dec "Align with #8334 now": `on_unavailable: report` continues governed
  work with the gap stated → **D7** (handover of 20 Dec, consolidated and confirmed first-hand 21 Dec):
  "A pointer … does not intrinsically authorise a governance exemption … Refuse that operation" and Q5;
  Keystone research: `report` "grants exactly the exemption D7 rules out". Both records exist; D7 is
  later and has higher standing (Architect's direction vs Mission ruling). Not reconciled in the SG spec
  as read. Wayfinder #83 still open.
- **T8** SG spec cites Charter ADR-0089 as **Proposed** (C-005, references) → Charter records it
  **Accepted** 18 Dec (`context/architect-direction-2026-12-18-event-horizon-reconciliation.md`, "What
  the recording session checked"; open-decisions). FB left the conflict unresolved.
- **T9** GRT/BDtH mechanisms overtaken: BDtH §5 "must refuse to treat a legacy charter as 'no
  governance'" and GRT G-2 "detect … refuse" → round-4 ruling: report at upgrade only, no refusal;
  GRT §2.1 "glossary pipeline stays in Core" → round 7 retires it; GRT R-4(c) tombstones → consolidated
  migration; GRT R-8(b) "demolition in 4.x" → correction 18 Dec "4.0.0 includes the retirement"; GRT
  §2.1 "`agent profile show/list`" → only thin `show` kept; `dispatch --dry-run/--brief` restored by
  ruling (a) then "Retire both" (20 Dec).
- **T10** "The 4.0 line keeps its own track" (strategic direction) and "Capability before integration,
  while Charter is unwired" (roadmap) → superseded (answer 7, 21 Dec, first-hand); "Wait for Charter"
  refined by A2.
- **T11** `architecture/candidate-realisations.md`: "The event record is the authority for where the
  Mission stands" → read with D8 (21 Dec note): record of decided facts, not authority over legality;
  Charter call not on every progression (D7). `architecture/acceptance-scenarios.md` front matter says
  "ten … AS-01 to AS-10" but the table carries AS-11 (Decided as illustrative). Common Ground's "Same-model
  review is … not independent review" → qualified by FB §9.
- Clockwork's lane statements (`059b20c3`) are about a moving lane "about a third done"; the lane's base
  `bd614669` was not main. SG FR-013/FR-014 work was "still planned" then; it is present now (§4).

**Where earlier research framed the destination by the incumbent** [I]:
- **T12** GRT §2.1 "Stays in Core" lists modules (`status/`, `lanes/`, `consolidation/`) as Core's by
  responsibility 4; FB §3 "preserve … status fold …, lanes, consolidation's gate-before-mutate, CAS
  rollback, approval stamps, origin freshness" names mechanisms. Restate as guarantees before measuring
  Option B against them (else B is graded on reproducing A).
- **T13** Clockwork's six-things table and reusability table take RC9's layers and Core's module
  boundaries as the axes; the opposed reviewer's dissent says so (yardsticks untested; reuse read from
  coupling). The page itself: "not a list of things to restore".
- **T14** Charter's contract bakes incumbent method in: closed guard list with `spec-kitty-pre-review`,
  `review-approved`; `requires_substantive_spec`; CLI commands in `substeps.command`; Open Packs'
  research type copies the software pipeline; Open Packs' lifecycle file "describes core's status
  model" (GRT §4.1). A "definition-driven" Option A or B qualified against today's Open Packs types
  would still exercise one methodology — Common Ground CG-MEC-002's warning.
- **T15** Clockwork reviewer: listing Core's guards beside contract gaps "frames Charter's concepts by
  Core's incumbent implementation" (standing dissent).
- **T16** The commission's own §3 checklist ("Work-package lifecycles", "Repository, workspace and
  worktree management") is phrased in incumbent categories; fine for inventory, not as yardstick.
- **T17** SG FR-014 derives "code-producing" from a step named `implement` — Clockwork: "a weak form of
  declaration"; D8 "must not infer undertaking semantics from hard-coded … step … identifiers". The
  Mission documents it as transitional; do not count it as definition-driven.

---

## 6. Open questions already reserved for the Architect that Crossroads touches

Do not re-ask what is answered; do not presume what is open.

**Answered — do not re-ask.**
- GRT R-1 (lifecycle transfer in 4.0?): answered in substance by D8 — after Saving Grace, "not a new
  4.0.0 gate" (open-decisions `#adr-0007s-undecided-list-and-the-governance-transfer-questions`).
- D-3a / R-3 behaviour: per operation (D7). Who owns a richer continuation-policy key: **deferred** by D7.
- D-6 / R-6 interview: retire in Core; successor is authoring/decision support (FB §4; G-11 Q1–Q6).
- Keystone research Q9: FSM direction scoped to Core's executor, coordination mechanism-neutral,
  Governed Op may need no definition (answers 2 and 4).
- Clockwork README Q1–Q5 (20 Dec); external systems = architectural reference (first-hand).
- Recursion: delegation does not intrinsically establish an Undertaking (accepted in principle).
- Status consumers: independent consumers intended; open vocabulary (accepted in principle).
- ADR-0007 condition 4: read with D9, ordinary registration "meets it in direction" (answer 2).
- Whether Events gates 4.0.0: no (A3); Core may stay on Events 12.x (FB §3).

**Open — touch with care.**
- Clockwork archaeology **Q1** "Which definition-driven capabilities do we require?" (the six-things
  table); **Q2** the Orchestrator: keep as driver, keep as reference, or retire ("not a 4.x commitment
  yet" gives standing for now); **Q3** "Should an Op and a Mission's work be recorded by the same means?"
- Keystone research **Q10** (which minimal terminal outcomes are shared; Charter ADR-0089 Q3), **Q11**
  (do guards bind the arrangement; is the closed built-in guard list part of Charter's contract),
  **Q13** (actions name capabilities, never code, until pack code is decided), **Q15** (must a definition
  declare which steps consume current guidance), **Q17** / KD11 (extend ADR-0008 for D8 or record apart).
- Acceptance of **ADR-0008** and **ADR-0011** (both Proposed).
- **Whether work in flight keeps its definition**: whether an authorised decision may move running work
  to a new definition, and how (`plans/open-decisions.md#whether-work-in-flight-keeps-its-definition`).
- **Pack-supplied executable code trust** (`#whether-and-how-pack-supplied-executable-code-is-trusted`).
- **Representation questions deferred to the future undertaking** (ruling 5): progression fact,
  override, refusal representation; projection semantics; concurrency; record-level semantics for
  missing predecessors, duplicates, competing writes; retirement of incumbent machinery and carry-over
  of logs and readers (`#who-holds-the-legality-of-a-change-of-standing`).
- **Reconciling diverging records of progression**: deferred until Core adopts Events 13
  (`#reconciling-diverging-records-of-progression`; seven questions kept).
- **Which existing guarantees are supported** (Candidate answer recorded; ratifier "not settled").
- **Who answers for an Undertaking and who accepts a result** (Candidate); who may establish a further
  Undertaking and nesting depth (left to solution design / worklist).
- Clear Bearings residue: "continuity of executable undertaking definitions, including referenced
  lifecycles" (Architect and Navigator to discuss).
- Wayfinder #83 (open issue): policy for governed work when provider unavailable — interacts with T7.
- Events services' standing (FB decision 8, "Lower").
- Common Ground README Q4 (Configurable Monolith as an entry name and its evidential basis).

---

## What I did not read or could not check

- Not read in full: `operation-clockwork-2026-12/external-systems.md`, `candidate-relationships.md`,
  both Clockwork commissions; EH `consequences.md`, `experiments.md`, `established-patterns.md`;
  Keystone research Parts I and III beyond the sections cited; Common Ground beyond README and the two
  entries; Independent Lives beyond §1; `handbook/evolutionary-assessment.md` (lead has it);
  `architecture/domain/undertakings-and-coordination.md` beyond headings; `architecture/domain/scenarios.md`
  beyond the journey index; Native Kitty records; the 20 Dec handover (lead has it).
- Core SG branch: spec, plan headings, WP11, planning notes read; code only grepped (five spot checks,
  not traced, not run). The branch is in flight and has a single commit in this checkout.
- Charter's ADR-0089 status read only through Wayfinder's records.
- PR comments on #117/#120/#123 read via API (first 700 characters each); no reviews exist on them.

## Open Packs artefacts used

- `foundation/tactics/analysis/split-brain-authority-detection.tactic.yaml` (Open Packs `d62f6a7`): used
  as a lens for §2 and T7/T12 (who may decide, who may write, which record proves it). Useful for
  framing transition authority vs record continuity; its steps assume distributed-systems epochs and
  fencing tokens, so it fits governance authority only by analogy.
- `foundation/tactics/analysis/reverse-speccing.tactic.yaml`: read, not applied; a candidate for the code
  tracer's verification-asset work (distinguishing tests that specify behaviour from tests that pin
  structure).
- No Open Packs artefact for prior-art recovery or standing classification of earlier findings was
  found (grep for "prior art"/"existing research" in `packs/` returns only unrelated procedures). [P] A
  gap for the addendum: "recover and classify prior research by standing before assessing".
