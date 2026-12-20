---
okf_version: "0.2"
title: "Keystone dispositions: contract and consumer lens, D5 to D9"
description: "What the Charter contract says and lacks for D7 to D9: unavailability, executable definitions, statement force, project packs. Evidence."
doc_status: draft
updated: 2026-12-20T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, keystone, clockwork]
related:
  - research
  - research/keystone-dispositions-2026-12
---

# Contract and consumer semantics lens — Keystone × Clockwork D5–D9

*Research evidence, 20 December 2026. The report of one delegate of the
Keystone squad's second round, on D5 to D9 (Contract and consumer lens, D5 to D9, profile paula-patterns), kept as it
was returned, except for the front matter and this note. The delegate was
started by the coordinating session with a written brief and is not
independent of it (same session, same model family); four of the five
delegates also carried their first-round context. Paths under `/home/user`
and `/tmp` are in the research container. The coordinating session's
reading, the claims it checked for itself and the disposition of each
finding are on the [findings page](../README.md), Part II.*


Lens: contract. Profile: `paula-patterns` (squad-delegate mode). Read-only; this file is the only write. It builds on the
first-round report (`squad/contract/report.md`) and on the D1–D4 synthesis
(`wayfinder@675c202:docs/research/keystone-dispositions-2026-12/README.md`, PR #117).

## 1. Profile loaded and what I applied

- **Profile reloaded** in `/home/user/wayfinder` with `spec-kitty agent profile show paula-patterns` and `spec-kitty charter context --action research --profile paula-patterns`.
- **Initialization:** squad-delegate mode, answering directly from my lens without the scout swarm. I separate what must ship now from a follow-up issue with non-goals, and I patch nothing.
- **Directives:**
  - DIRECTIVE_001: name the owning boundary before recommending.
  - DIRECTIVE_056, *Purpose before proxy*: keep the guarantee, not the mechanism.
- **Tactics:**
  - `anti-corruption-layer`: where a consumer compensates for the contract.
  - `review-intent-and-risk-first`.
- **Commission constraints honoured:**
  - I make no salvage, reuse or retirement judgement on Core's execution machinery. Core code was read only to check what is hard-coded or keyed.
  - I design no workflow language or framework.
  - I assume nothing of D10–D13.

Pins:

| Repository | Commit |
|---|---|
| Charter `origin/main` | `c1aa2a3bd` (contract version `0.2.0-SNAPSHOT`) |
| Open Packs main | `7965ea64` |
| Core main | `754771487d` (evidence) |
| Wayfinder `origin/main` | `6a0f91b` |

Issues were fetched read-only to `squad2/contract/gh/`: Wayfinder #83 and Charter #452, #516, #808 and #338–#340.

## 2. Findings

### D7: provider discovery and unavailable governance

**C1 [MEDIUM] D7 decides what ADR-0007 left open (D-3a), and the record should say so** (Interpretation, on Fact).
- Location: `wayfinder@6a0f91b:docs/adr/0007-core-executes-work-and-consumes-established-governance.md:208-230,410-417`.
- Fact: ADR-0007 D-3 has three rows. Its unavailable row says "Whether an operation continues or refuses depends on the applicable obligation and on the operation". D-3a, which asks whether continue-or-refuse is stated per project or per operation, is listed "Not decided here".
- D7's five rows keep D-3's three and split the unavailable case into "Operation requires unavailable input → refuse" and "Unrelated operation or recovery → remain usable".
- D7 also says: "Missing policy and explicit refusal are equivalent … Defer richer authorised continuation policy".
- Reading: D7 answers D-3a **per operation, with no project-level policy for now**. It also answers #83's question ("who owns the policy?"): no one, yet. Continuation without governance is deferred, and neither Core nor the pointer may grant it.
- The table is consistent with D-3 and adds no gate.
- Recommendation: qualify ADR-0007 §3 and "Not decided here" with D7, and close #83 with that answer. Do not open a Charter issue for an unavailability policy key.

**C2 [HIGH] Core carries a governance exemption keyed in the pointer, which D7 excludes** (Fact, evidence only).
- Location: `spec-kitty@754771487d:src/specify_cli/core/governance_provider.py:16-20,45,85-87,153-158,250-257`.
- Fact: the pointer `.kittify/charter/charter-service.json` carries `on_unavailable: refuse | report`, defaulting to `refuse`. Under `report`, "an operation that hands work to a performer continues" with a stated gap. The help text tells the user to set `"on_unavailable": "report"`.
- #83 records that First Contact never writes this key; it was originated by Core.
- D7: "A pointer locates a provider/activation; it does not intrinsically authorise a governance exemption. Core owns operational failure handling, not authority to grant exemptions."
- Recommendation: this belongs to Core's owners and Saving Grace, not to this squad, and is not an execution-machinery assessment. Record as a D7 consequence that `report` has no standing until an authorised continuation policy exists. The contract needs nothing for this.

**C3 [MEDIUM] What the contract must say, and what stays consumer configuration** (Interpretation, on Fact).
- Fact: the contract has no pointer, endpoint discovery or unavailability semantics. Core finds the endpoint by `SPEC_KITTY_CHARTER_URL` and a credential path (`charter_provider.py:45,155,204`).
- The contract does carry three things.
  - **Activation identity:** `/activations/{activationId}`.
  - **Revision and fingerprints:** `revision`, `governanceFingerprint`, `ETag` and `Charter-Source-Fingerprint`, which a consumer records with a definition (`charter_provider.py:290-375`).
  - **Refusals versus faults:** refusal codes against 5xx.
- That is the full D7 split. Charter owns activation identity, the interface and the meaning of established governance. Endpoint, credential and "which activation this workspace uses" stay consumer configuration (First Contact's convention for Core).
- **The one contract duty D7 implies:** a consumer must be able to tell three cases apart:
  - "nothing applies", an authoritative empty answer;
  - "refused";
  - "could not answer", meaning a fault, unreachability, or an answer outside the contract.

  The contract already supports this. Core's provider distinguishes `NothingApplies`, `_Refused` and `_NoAnswer` with named codes (`charter_provider.py:152-194,232-246`).
- Remaining hygiene is K6, already recorded: refusal status in `x-refusal` that generators ignore, and the 403 `Problem` versus `CharterRefusal` asymmetry. It strains "explicit report, never absence" for non-Core consumers, and it is not new.
- Recommendation: no pointer schema in Charter, which agrees with D7's "no universal pointer schema". K13's first half is resolved: the pointer is consumer configuration and its unavailability key is not Charter's.

**C4 [MEDIUM] `Charter-Worktree` contradicts Charter's own ADR-0086 and D7** (Fact).
- Locations:
  - `spec-kitty-charter@c1aa2a3bd:contracts/charter/headers/CharterWorktree.yaml`: "The opaque id of the worktree the service serves … On every response", required.
  - `docs/adr/0086-the-deployer-decides-how-the-charter-service-runs.md`, decision 2: "Nothing in the service or its contract may assume that it was started that way" (per worktree). Its context adds: "Nothing in it reads a worktree."
- The first round raised this as a question (synthesis line 376, 527). ADR-0086 answers it: the header's meaning is a per-worktree deployment assumption that Charter has already ruled out.
- D7 puts connection identity in consumer configuration.
- Recommendation: in the K4/K7 breaking 0.x minor, either retire the header or redefine it as an opaque **service-instance** identity with no worktree meaning. Charter decides, and this costs no prerequisite.

**C5 [LOW] Progressing without a fresh call depends on a recorded definition, which today means Core's record** (Interpretation).
- D7: "A recorded executable definition may permit progression without a fresh Charter call if no applicable obligation requires one."
- Fact: the contract supplies what such a record needs to be continuous: the revision, the fingerprints and a two-read consistency check (`getEffectiveMissionType` "two reads at one source fingerprint").
- It supplies no per-step marker saying "this step obliges fresh consultation", and none should be invented now.
- Reading: under D7's per-operation rule, consultation operations require the input and progression over a recorded definition does not. That suffices without new contract fields.
- Recommendation: none now. Revisit only if a journey shows an obligation that must be re-consulted mid-undertaking.

### D8 as a contract question

**C6 [HIGH, not a 4.0.0 gate] The published contract cannot express what D8 says definitions carry** (Fact).

Read against D8's six rows:

- **Steps: partly carried.**
  - `schemas/MissionType.yaml` and `MissionStep.yaml` carry the steps in stored order with an `onDemand` flag.
  - Each step carries `role`, `modelTier`, prompt, guidelines, expected input and output artefacts, and substeps.
- **Progression: not carried.**
  - There are no Mission-level transitions, dependencies or back-edges, only "stored order".
  - The authoring contract has none either: `contracts/packs/schemas/mission-type.schema.json` has top-level properties `schema_version, id, title, description, content, requires_substantive_spec, path_conventions, expected_output_artifacts, steps, on_demand_steps`.
  - ADR-0089 states it: "`mission-type.schema.json` has no `transitions`, `submachine` or `add_guards`".
  - ADR-0050's "declared state machine (explicit transitions, guards, emit actions)" is therefore accepted but not realised in either contract.
- **Lifecycle: authored, not served.**
  - `contracts/packs/schemas/lifecycle.schema.json` has `initial, states, transitions`, and Open Packs authors `packs/foundation/lifecycles/work-package.lifecycle.yaml`.
  - `lifecycle` is not a served or activatable kind (`ArtifactKindToken`, `ActivatableKind` enums). No read exists.
  - ADR-0089's context (L-6): "The service serves no read of a lifecycle, a guard or a mission type with its lifecycle, so a governed executor cannot obtain the definition from Charter."
- **Guards: authored, not served.**
  - `guard.schema.json` exists (`interface, implemented_by, config_schema, limits, on_indeterminate`), and five foundation guards are authored.
  - `guard` is not a served kind. Only `add_guards` appears once in the charter contract.
- **Actions: carried only as opaque consumer CLI strings.**
  - `MissionSubstep.command` is "The command the substep runs, as stored".
  - Fact: the Open Packs foundation `software-dev.mission-type.yaml` stores `spec-kitty charter context --action specify --json`, `spec-kitty agent mission finalize-tasks` and `Write spec.md in kitty-specs/{mission_slug}/`. There are 9, 5 and 5 `spec-kitty` invocations across the three foundation mission types.
- **Completion: not carried.**
  - Only `expectedOutputArtifacts`. ADR-0089's `completes_when` (decision 5) is not in either contract (0 matches on main).

**What a consumer needs beyond the contract (Interpretation, from evidence).**
- Clockwork found that Core "obtains … worktrees and gates only by naming a step `implement`" (`wayfinder@6a0f91b:docs/research/operation-clockwork-2026-12/implementation-archaeology.md:90,284,306`).
- On Core main, `code_producing` is a built-in default per mission type (`src/charter/activation/mission_type_profiles.py:401-407`). It appears in neither contract.
- A non-Core executor cannot learn from Charter which steps produce code, which steps move a Work Package, when a step is complete, or which guard applies to which edge.

**Candidate contract gaps.** These are named, not designed. They are exactly ADR-0089 L-1, L-2 and L-6 (Accepted 2026-12-18) plus actions:
- G1. A read of `lifecycle` and `guard`, for authored and effective scope.
- G2. A mission-type representation that embeds or links its Work Package lifecycle and the steps' declared moves and completion (ADR-0089 decision 11).
- G3. Mission-level progression beyond stored order, only if contrasting journeys need it. The research example in the handover ("More evidence" back to Investigate) suggests they will.
- G4. An action representation that separates **what is declared** from **the capability that performs it**. D8 asks this ("distinguish declared conditions/actions from implementation"), and today's opaque `command` conflates them with one consumer's CLI. ADR-0091 (Proposed: a skill wrapper "names a consumer command … described and not executed") is one candidate realisation, not a recommendation.

**Recommendation.** Do not add fields now. Sequence G1–G4 behind D8 step 2 (minimum expressive semantics from contrasting journeys) and ADR-0089's own contract work. Qualify the result per roadmap §8: materially different lifecycles, not the nine-lane machine reproduced. This also fills the D1–D4 synthesis's F4: the mission-keyed `/mission-types/{mt}/actions/{a}/…` tree should be re-homed when G2 lands, not before.

**C7 [MEDIUM] Software-development method is fixed in the contract schema** (Fact; Interpretation as entanglement).
- `MissionType.requiresSubstantiveSpec` is a **required** boolean.
- `MissionPathConventions` declares members `workspace` and `tests`; foundation's software-dev declares `src/`, `tests/`, `contracts/` and `docs/`.
- Substep `command` carries Core CLI invocations (C6).
- These are the handover §5 pattern, a way of working embedded in the published representation. They are harmless as optional descriptive data, and entangling when required or interpreted.
- Recommendation: when G2 is specified, review these as candidates for removal from the required core of the mission type. Note them now; do not act before D8 step 2. Open Packs should not add more CLI strings to mission types in the meantime.

**C8 [LOW] ADR-0089 and Charter #338 disagree on lane names** (Fact).
- ADR-0089 decision 9: "A lifecycle's state ids and event names are the authored definition's own".
- ADR-0089 also records: "Charter #338: its 'status events keep the lane names' line contradicts decision 9".
- #338–#340 are closed Core-side issues.
- Recommendation: Keystone K13's second half (the executable meaning of step ids) is answered by D8 together with ADR-0089. Close K13 as resolved in direction and open in realisation (G1–G4).

### D6 and #516

**C9 [MEDIUM] The contract already separates authored intent from established authority; #516 is not needed** (Fact).
- Authored intent: `schemas/Directive.yaml` `enforcement` is "The directive's normative force, as its author states it (required, lenient-adherence, advisory) … Charter passes the token through as authored and judges no outcome."
- Established authority: `EffectiveArtifactRead.required` is "True when a governing preset requires it or a pack locks it", alongside `state`, `satisfiedBy` and `reason`.
- Applicability: per-item marks in consultation; "an inapplicable item stays in force".
- Communicative purpose, at artefact level:
  - `intent`, `considerations` and `explicitAllowances` on directives;
  - `notes` on tactics and procedures;
  - `examples` on directives, as distinct material.
- This is D6's three-way distinction at artefact granularity, already published.
- #516 (`gh/c516.json`) asks for a per-statement five-tag vocabulary "carried through charter reads", to feed Core's action-packet compiler.
- Recommendation: per D6 and Keystone K17, reconsider #516: close it or hold it, with a pointer to D6. The compiler is presentation, so it is Core's.

**C10 [LOW] One word, two meanings: `required`** (Fact; Interpretation as risk).
- The authored `enforcement` token `required` is the author's claim.
- The effective boolean `required` is the adopter's establishment.
- D6: "An author labelling an instruction REQUIRED does not establish its authority over a consumer." A consumer reading `enforcement: required` can mistake it for established force.
- Recommendation: make the descriptions cross-reference each other in the next contract minor (documentation only). Renaming is Charter's choice and not urgent.
- Separately, the 14 December direction lets an adopter establish practice "as recommended, expected by default or mandatory" (`open-decisions.md:1803-1813`). The contract establishes only the boolean `required` plus selection. Whether graded *established* force is needed is a question for the open decision "Statement-level normative force", not for #516.

### D9 and #452

**C11 [MEDIUM] The contract already offers the ordinary route; #452's acceptance criterion targets the retired synthesiser** (Fact).
- The route consists of:
  - `registerPackFromArchive` (`PUT /packs/{packId}`) and `registerPackFromSource` (`/packs`), with status at `/pack-registrations/{id}`;
  - `createActivation`, `replaceActivation`, selections and presets;
  - authoring validation by `contracts/packs` schemas, as refusal codes (`pack_reference_unqualified`, etc.).
- #452's sole acceptance criterion is "A freshly synthesized `.kittify/charter-packs` registers through `POST /packs` unchanged". Its four defects are the synthesiser's non-conformance: no `pack.yaml`, the wrong graph format, an extra key, and unqualified references.
- Recommendation: reframe #452 as "a conforming, independently authored project pack registers and is activated through the ordinary operations, demonstrated once on the governed journey". Otherwise close it as superseded by D9. No translation at the seam, which D1 also excludes.

**C12 [MEDIUM] Wayfinder ADR-0007 condition 4 reads "Not met" for a reason D9 removes** (Fact).
- Location: `wayfinder@6a0f91b:…/0007-…md:367`. The row reads "Core's project-local pack was refused at registration".
- Under D9, Core's synthesised pack is not the route. A conforming pack through `registerPackFromArchive` is.
- Recommendation: qualify the condition to read "a conforming project-authored pack registered and activated through Charter's ordinary operations". Whether it is met is evidence to collect, not assume; I found no record of a demonstration.
- The level, precedence and project-pack interplay is D3's (first-round F5 and the provisioning lens).

### D5 (outside my focus; contract note only)

**C13 [LOW]** The contract represents relationships as `/packs/{p}/relationships` and per-artefact `references`. If D5 admits several relationships per pair, the contract needs a relationship identity beyond the (source, target) slot, in addition to the internal slot predicate.
- Recommendation: carry this into #808's redirect. The domain and provisioning lenses own the substance.

## 3. Where my lens does not apply

- Whether Core's work-package machine, the guard runner or the recorded definition should be kept: deferred by commission until Saving Grace.
- Whether relationship multiplicity is meaningful (D5): domain lens.
- Whether `report` was ever authorised: Core and Saving Grace records. I state only D7's consequence.
- I did not run any client or service. Every claim rests on contract text, ADRs and source reading.
- §4 and §5 of the handover are research interpretations. I use C7's entanglement framing as an interpretation, not as a requirement.

## 4. Records requiring qualification or supersession

**Wayfinder (intended architecture):**
- ADR-0007 §3 and "Not decided here": D-3a answered by D7, per operation, with continuation policy deferred.
- ADR-0007 release condition 4: reworded under D9 (C12).
- #83: answered by D7 and closable after review.
- `open-decisions.md`:
  - "ADR-0007's undecided list" (D-3a);
  - "Statement-level normative force": D6 narrows it, and graded established force remains open (C10).
- Roadmap §8 "Depends on": G1–G4 name the contract work ADR-0089 L-6 already accepts.
- The D1–D4 synthesis (PR #117), lines 376 and 527: `Charter-Worktree` goes from a question to answered by ADR-0086 and D7 (C4). F4's re-homing of the mission-keyed tree is sequenced with G2.

**Charter (evidence; Charter decides):**
- ADR-0011 decision 2's header meaning, to be reconciled with ADR-0086 (C4).
- ADR-0050: the declared state machine is accepted but unrealised in both contracts. Its realisation is ADR-0089's.
- #516: reconsider (C9). #452: reframe or close (C11). #338: lane-name line (C8).
- Keystone K13: resolved in direction. K17 (#516): disposed by D6.

**Open Packs (evidence):**
- Foundation mission types' `spec-kitty` substep commands and `kitty-specs/` paths (C6, C7), for review under D8 step 2.

## 5. Retirement candidates, missing capabilities, questions, follow-ups

**Retirement candidates (contract surface only):**
- `Charter-Worktree` in its worktree meaning (C4).
- The `on_unavailable: report` pointer key, as a governance exemption. This is Core's to decide; noted as a D7 conflict.
- #516's five-tag vocabulary.
- #452's synthesiser criterion.
- Later, after D8 step 2: required `requiresSubstantiveSpec` and CLI strings as the representation of actions.

**Genuine missing capabilities:**
- G1–G4 (C6): reads of lifecycle and guard, a mission type embedding or linking its lifecycle with moves and completion, progression beyond order if journeys need it, and actions separated from their implementation.
- These are what make D8's "Core interprets the supplied definition" possible for any executor. Today a non-Core executor cannot obtain a runnable definition from Charter.

**Consumer journeys without Core** (ordinary registration, distinct activations, contextual consultation, direct access):
- **Govern work: coherent with strains already recorded.**
  - Register a conforming pack, create two activations, consult `/activations/{a}/context` with `env` facets, and read artefacts.
  - Strains: K4 collisions, a built-in pack with no readable `/packs/{id}`, and no facet-discovery read.
  - Endpoint, credential and activation id come from the consumer's own configuration, as D7 intends.
- **Execute an undertaking from Charter's definition: impossible today** (C6), by contract omission, not by Core.

**Questions for architectural judgement:**
1. Does D7's "remain usable" for recovery need any contract support, or is it purely Core's? I read it as Core's.
2. Should mission-level progression (G3) be required of every mission type, or optional like ADR-0089's lifecycle reference?
3. Is graded established force, beyond `required` plus selection, wanted (C10)?
4. Do `requiresSubstantiveSpec` and `pathConventions` belong in the shared mission-type core, or in a software-development pack's own extension?

**Recommended follow-up undertakings (not commissioned):**
- **Charter "executable definition reads".**
  - Scope: G1, G2 and G4 per ADR-0089 L-6, plus G3 if journeys require it.
  - Non-goals: a workflow language, guard execution in Charter, and any 4.0.0 gate.
  - Entry: Saving Grace complete; D8 step 2's contrasting journeys (at least software delivery and research) yield the minimum semantics.
- **Charter contract hygiene in the K4/K7 breaking minor.**
  - Scope: the `Charter-Worktree` reconciliation (C4) and the `required` cross-references (C10).
  - Entry: D4 addressing settled.
- **Open Packs definition audit.**
  - Scope: classify substep commands, path conventions and `requires_substantive_spec` as method versus semantics.
  - Entry: D8 step 2. Non-goal: rewriting packs before G2 exists.
- **Wayfinder record reconciliation.**
  - Scope: ADR-0007 §3, condition 4, and #83 per C1 and C12.
  - Entry: Architect review of this contribution.

## 6. Verdicts

| Decision | Verdict | Grounds |
|---|---|---|
| **D5** | Accept (outside focus) | One contract consequence: relationship identity beyond the slot (C13). |
| **D6** | Accept | The published contract already separates authored intent (`enforcement`) from established authority (`required`, `state`) and applicability. Refinement: disambiguate the two `required`s and keep graded established force as an open question. #516 should be reconsidered. |
| **D7** | Accept, with refinement | It answers ADR-0007 D-3a (per operation, no policy yet) and #83. The contract needs no pointer or unavailability schema. Refine by recording that Core's `on_unavailable: report` is a governance exemption D7 excludes, and that `Charter-Worktree` conflicts with ADR-0086 and D7. |
| **D8** | Accept | The contract evidence supports it strongly. Today neither the authoring nor the service contract carries progression, lifecycle, guards, completion or non-CLI actions, so the executor *must* supply semantics from step names. That is the coupling D8 removes. ADR-0089 already accepts the contract direction (L-6); the gaps are G1–G4, after Saving Grace. |
| **D9** | Accept | The ordinary registration and activation route exists in the contract. Refine by reframing #452 and ADR-0007 condition 4 around a conforming pack, and by collecting evidence that it has been done once. |

I recommend no reconsideration of any decision.
