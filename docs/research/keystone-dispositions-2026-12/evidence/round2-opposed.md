---
okf_version: "0.2"
title: "Keystone dispositions: opposed lens, D5 to D9"
description: "The case against D5 to D9 and the handover's research reading: counterexamples, lost capabilities, ADR-0092. Evidence."
doc_status: draft
updated: 2026-12-20T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, keystone, clockwork]
related:
  - research
  - research/keystone-dispositions-2026-12
---

# Opposed review: Keystone × Clockwork D5–D9, handover §5 and Charter ADR-0092

*Research evidence, 20 December 2026. The report of one delegate of the
Keystone squad's second round, on D5 to D9 (Opposed lens, D5 to D9, profile reviewer-renata), kept as it
was returned, except for the front matter and this note. The delegate was
started by the coordinating session with a written brief and is not
independent of it (same session, same model family); four of the five
delegates also carried their first-round context. Paths under `/home/user`
and `/tmp` are in the research container. The coordinating session's
reading, the claims it checked for itself and the disposition of each
finding are on the [findings page](../README.md), Part II.*


Lens: `opposed`. This is research only. It decides nothing and accepts nothing.

## 1. Profile loaded and what I applied

- **Profile.** I re-ran `spec-kitty agent profile show reviewer-renata` and
  `spec-kitty charter context --action research --profile reviewer-renata` (spec-kitty-cli 4.0.0rc9) in
  `/home/user/wayfinder`.
  - The second command returned the built-in default directive set, with no tactic IDs. No activated set is
    configured.
- **What I applied.**
  - The profile's initialization: I act as a quality gate, not an implementer.
  - Its avoidance boundary: no product decisions and no implementation.
  - Directives 001, 024, 030, 032, 041 and 051.
  - DIRECTIVE_056, Purpose before proxy. For each constraint I ask which guarantee it carries.
  - The tactics reverse-speccing and language-driven-design.
- **Mode.** Explicitly adversarial, as in the first round.
- **Constraints I kept.**
  - I did not assess Core's surviving execution machinery for salvage. I read no Core code for this round.
  - D10–D13 are assumed open.

**Pinned revisions.**

| Source | Revision |
|---|---|
| Wayfinder `origin/main` | `6a0f91b` |
| D1–D4 synthesis, branch `research/keystone-d1-d4` | `675c202` |
| Charter `origin/main` | `c1aa2a3bd` |
| Charter ADR-0092, branch `kitty/mission-requirement-kinds-01MAAC7F` (not on main) | `e579991e6` |
| Open Packs | `7965ea64` |
| Handover | `squad2/hb-unesc.md` |

Charter and Open Packs are cited as **evidence**. "Fact" below means I read it myself.

## 2. Findings

### D5: relationship identity and cardinality

**F1 [MEDIUM] Multiple edges per pair leave the governance walk without a rule for edge attributes and upserts.**

- **Fact.**
  - `charter@c1aa2a3bd:service/packs/.../ActionContextWalk.java:50`: "An entry the `suggests` step lists carries the
    `when` and the `reason` of the edge that reached it." That is one edge.
  - `contracts/charter/paths/packs_packId_relationships.yaml:51`: a PUT "replaced the one already registered in its
    slot, the same unordered pair and pair class".
  - Lines 223–224 of the same file: "A pair holds at most one structural relationship and, beside it, at most one
    tension."
- **Interpretation.**
  - D5's own example holds two edges from A to B, "supports" and "tension", each with its own qualifier.
  - Once that is allowed, the walk must decide two things. Which `when` and `reason` does an entry carry: all of
    them, or one picked deterministically? Is a second `suggests` edge with a different reason a new proposition, or
    a replacement?
  - D5 says identity "follows semantic meaning". It does not say which fields constitute that meaning.
  - D4's rule, one canonical address per resource, needs a stable relationship identity to address. Today the
    address is `(from, to, relation)`, used by the DELETE.
- **Recommendation: refine.**
  - State that relationship identity is at least `(from, to, relation)`.
  - Say whether a qualifier such as `when` takes part in identity.
  - Say that a walk carries every edge that reaches an entry.
  - Do not reconsider D5.

**F2 [LOW] Concession: "one per pair" protects no current invariant.**

- **Fact.**
  - ADR-0027's own Context records that its premise was disproved by a real multigraph pair.
  - Cycle rules are already specific to their relation: `enhances_cycle`, `override_cycle` and
    `specialization_cycle` (`kernel/domain/RefusalCode.java:171–190, 276`).
  - The cascade and the walk use a visited-node guard: ADR-0059 D2, and "each visiting a node at most once" in
    `ActionContextWalk`.
- **Interpretation.** Determinism does not depend on the pair rule. D5 is sound.
- **The risk I name.** Multiplicity of `requires` and `suggests` raises a question for D12, which is open: which
  standing wins when A both requires and suggests B? Do not settle that by side effect.

### D6: statement-level normative force

**F3 [MEDIUM] Charter's published contract already states author-declared force as binding force, which D6 rules out.**

- **Fact.**
  - `contracts/charter/schemas/Directive.yaml:47`: `enforcement` is "the directive's normative force, as its author
    states it … how strictly it binds where it applies".
  - `DirectiveRegistration.yaml:49` says the same: "How strictly the directive binds".
  - Open Packs authors `enforcement: required` 50 times.
- **Interpretation.**
  - D6: "An author labelling an instruction REQUIRED does not establish its authority over a consumer."
  - Holding #516 while leaving this description untouched keeps the conflation D6 rejects, in the one place consumers
    read it.
  - Under D1 this is a Charter contract wording defect.
- **Recommendation: refine.**
  - Reword the token as the author's normative *intent*, which is D6's first bullet. That is a description change,
    not new machinery.
  - The Wayfinder rule then holds: "an answer says whose statement a force is" (`open-decisions.md`, "Statement-level
    normative force").

**F4 [LOW] Concession: no journey on record needs statement-level labels now.**

- **Interpretation.**
  - A consumer tells an example from a binding statement by the artefact's own language and by its established
    standing.
  - The cost falls on authors, who must split outcome from manner across artefacts, as Wayfinder already notes.
- **Recommendation: accept D6.** The revisit trigger is the right one.

### D7: provider discovery and unavailable governance

**F5 [HIGH] "No applicable obligation requires a fresh call" cannot be judged while the provider is unavailable.**

- **Fact.**
  - ADR-0007 §3 (`wayfinder@6a0f91b:docs/adr/0007-*.md:208–221`): continuation "depends on the applicable obligation
    and on the operation".
  - I-1 (line 289) says the recorded definition is "not a cache of Charter's answer".
  - The Risks section (402–403): "If a Mission's recorded definition is ever used to answer what applies today,
    section 3 is broken."
  - ADR-0085 makes governance live.
- **Interpretation.**
  - The only obligations Core can see during an outage are the ones it recorded earlier. Judging "no applicable
    obligation requires one" from the recording is exactly the cache use that ADR-0007 names as its risk.
  - The judgement is only safe if *the definition itself* declares which steps consume current governance. That is a
    D8 definition semantic, not a policy key.
- **Recommendation: refine.**
  - The recorded definition may decide *which moves exist*, which is definition continuity.
  - Whether current guidance is needed is decided by the definition's own declaration, or by default by D-3: "report
    unavailable".
- **What this does not do.** It does not reopen D-3a's richer policy.

**F6 [MEDIUM] Consumer-side configuration loses "one unambiguous authoritative provider per project" across consumers.**

- **Fact.**
  - D7: "Connection/discovery and credentials belong to consumer configuration … No universal pointer schema."
  - Q4 is Decided (`plans/charter-integration-dependencies.md:373`).
  - D-3a's research recommended that the key be "owned by the pointer schema's owner, not Core"
    (`open-decisions.md`, "ADR-0007's undecided list").
- **Interpretation.**
  - This answers journey 5 from my D1–D4 report: an independent consumer is configured on its own and no longer
    parses Core's pointer.
  - The cost is that Core and, say, an MCP harness in the same repository can point at different activations, and
    nothing detects it.
  - This sharpens the D1–D4 synthesis's D2 risk.
- **Recommendation: accept with that risk named.**
  - Supersede D-3a's recommended key owner explicitly.
- **Strands mid-undertaking?** Partly.
  - Fact: ADR-0054 D7 makes the client's `force` the only bypass. D7 defers authorised continuation.
  - A long outage leaves only waiting or recovery. That is consistent with "no blanket gates", so I accept it.

### D8: definition-driven execution

**F7 [HIGH] Charter's packs contract already encodes a software-development, Spec-Kitty-named state machine as executor obligations.**

- **Fact.**
  - `charter@c1aa2a3bd:contracts/packs/schemas/guard.schema.json:77` restricts `builtin:` to a closed enum:
    `transition-context-complete`, `dependency-ready`, `implementation-ready`, `review-approved`, `review-ref` and
    `spec-kitty-pre-review`.
  - ADR-0054 D6: "Core's lane checks are built-in guards … The `builtin:` ids are a closed list, versioned with the
    contract; the client's own code implements them."
  - Open Packs uses five of them (12 occurrences).
- **Interpretation.** This is the handover's "software-development state machine disguised as a generic engine". It
  sits in the *Charter* contract, not in Core, and is exactly the §5 warning that moving the method into Charter does
  not cure it.
  - Any conforming executor must implement Spec Kitty's review semantics to run the foundation definitions.
  - `spec-kitty-pre-review` names a tool.
- **Recommendation: refine D8's minimum.** A definition may only *refer* to a capability. The executor either has it
  or refuses intelligibly, which is ADR-0054's existing "refuses an id it does not know".
  - Candidates for retirement from the contract enum: the method-specific ids `review-approved`, `review-ref`,
    `implementation-ready` and `spec-kitty-pre-review`. They would move to assets or to the executor's own declared
    capabilities.
  - `transition-context-complete` and `dependency-ready` are method-neutral and can stay.
  - This needs no new language.

**F8 [MEDIUM] Is D8 a universal workflow language in disguise? Not yet, but the risk is the D8 table read as a checklist.**

- **Fact.**
  - ADR-0050 (lifecycles as declared state machines) and ADR-0089 already supply states, transitions, guards and
    terminal outcomes.
  - Roadmap §8 (Decided): qualification must show "materially different lifecycles".
- **Interpretation.**
  - A platform appears if "Actions" and "Completion" gain an expression vocabulary of their own.
  - The minimum is three things:
    - declared states, transitions and terminal outcomes;
    - references to guards and actions by identifier, with refusal of unknown ones;
    - the definition's identity and revision on every progression fact.
- **Recommendation: accept, with that minimum stated as a ceiling until two contrasting journeys demand more.**

**F9 [MEDIUM] "Events validates continuity, not legality" leaves legality checkable only after the fact, and only through Core's copy.**

- **Fact.**
  - In the decided Event Horizon design, a progression fact carries "a reference to the executable definition"
    (`open-decisions.md`, "Who holds the legality…").
  - ADR-0085 D2: Charter holds one version per pack, so a superseded definition revision is not retrievable.
  - Keystone K16: reconstruction is "declared, not delivered".
- **Interpretation.**
  - Several writers may record progression: an executor, a human using another tool, Orchestrator. An illegal
    transition is detectable only by re-checking the referenced definition.
  - That definition then survives only in Core's recording (I-1).
  - This couples audit to Core, against "independent system utility".
- **Recommendation: name it as a genuine missing capability.** A definition must stay retrievable by its revision. It
  is post-4.0.0, and it is the same gap as journey 6 and K16. It is not a reason to put legality into Events.

### D9: project-authored governance

**F10 [MEDIUM] Without a synthesiser, teams who cannot author packs have only selection or hand authoring.**

- **Fact.**
  - The G-11 purpose (Decided): establishment "without requiring expertise in the underlying governance
    representation" (`open-decisions.md:232ff`).
  - Charter #452 lists four classes of format failure, even for machine-written project packs: `pack.yaml`, plural
    folders, the fragment format, and qualified references.
  - Q4 (Decided): for existing projects, "project-local material is preserved".
- **Interpretation.** What is lost is bounded, not nil.
  - Selection and deactivation among offerings (A3) need no authoring.
  - Open Packs `pack-authoring` plus pack-doctor is an existing, agent-facilitated instrument.
  - The real gap is existing projects. With no automated migration, "preserved" means migrated by hand or left
    ungoverned.
- **Recommendation: accept D9 with a named risk.**
  - Close #452 against the retired synthesiser and reframe it as "a conforming hand-authored project pack registers
    unchanged".
  - That journey qualifies ADR-0007 condition 4.

### Handover §5 and ADR-0092

**F11 [MEDIUM] "Methodological entanglement" is not falsifiable as written.**

- **Fact.** The handover itself calls it a "candidate reinforcing mechanism, not a demonstrated repeated empirical
  cycle".
- **Interpretation.** Without a test it can justify removing any constraint, including ones that carry guarantees.
- **Proposed test.** A constraint is entangled when both of these hold:
  - (a) the guarantee it protects cannot be stated without naming the method;
  - (b) a contrasting journey (research, retirement, migration) is forced into the method or fails because of it.

  Applied this way, F7 qualifies.
- **Recommendation: refine §5 with this test before it is used as a retirement argument.**

**F12 [MEDIUM] The §5 critique is only partly fair to ADR-0092.**

- **Fact (ADR-0092 at `e579991e6`).**
  - Decision 4: one ID format, `[<mission-slug>#]<PREFIX>-<digits>[<suffix>]`, "the same for every kind and every
    mission type".
  - Decision 3: absent means *no* kinds.
  - Decision 2: `gated` means "every ID of the kind must map to planned work, or planning does not finalize".
  - Decision 7: checking a specification stays Core's.
- **Interpretation.**
  - **The format protects a real guarantee** under test (a). A non-preconfigured executor (D8) can recognise and
    trace references *without type-specific parsers*. One grammar is what keeps it generic.
  - The format is also opt-in per mission type. A type with no kinds carries no grammar.
  - So §5's "universal ID grammar" fits the incumbent template better than this ADR. ADR-0092 itself *removes*
    entanglement: kinds move out of Core, and there is no default set.
  - **Where the critique does land:**
    - `<digits>` forbids non-numeric identifiers, which a research or analysis journey might prefer. Under test (b)
      this is unproven.
    - `gated`'s "planned work" and "planning does not finalize" assume a planning phase and Work Packages. ADR-0092's
      own Risks admit "`gated` assumes planned work exists", while ADR-0089 makes Work Packages optional.
    - That gate is a completion condition held in Core code, beside D8's guard concept rather than inside it.
- **Recommendation: keep ADR-0092 decision 4.**
  - Record the guarantee it serves.
  - Reconcile `coverage: gated` with D8, as a declared guard of the definition once ADR-0089's lifecycle exists. This
    is ADR-0092's deferred alternative B.
  - Leave `<digits>` to be challenged by a contrasting journey.

## 3. Where my lens does not apply

- **D5's retirement of the pair rule is well founded** (F2).
- **D6's hold on #516 costs nothing** (F4).
- **D8's allocation restates the Decided Event Horizon design.** "Continuity, not legality" is not new.
- **D9's scope for 4.0.0 matches G-11 Q5.** It adds no gate.
- **I did not test Clockwork's findings against current Core.** The commission forbids it.

## 4. Records requiring qualification or supersession

| Record | Wayfinder or evidence | Why |
|---|---|---|
| `open-decisions.md`, "ADR-0007's undecided list" | Wayfinder | D-3a's recommended key owner, "the pointer schema's owner", is superseded by D7's "no universal pointer schema". D-3a's form is answered as per operation, derived from the operation's need |
| ADR-0007 §3 and Risks | Wayfinder | Needs a pointer note: D7's recorded-definition permission is bounded by I-1 (F5) |
| ADR-0007, Release conditions, condition 4 | Wayfinder | Reread as "a conforming hand-authored pack registers" (D9) |
| `open-decisions.md`, "Establishment by interview" | Wayfinder | Add D9's "no resurrection as a prerequisite" |
| `open-decisions.md`, "Statement-level normative force" | Wayfinder | Add D6. The decision "before force is represented beyond today's tokens" stands, with today's token qualified as intent (F3) |
| `open-decisions.md`, "The vocabulary of intellectual relationships" | Wayfinder | D5 settles cardinality; the vocabulary stays open |
| ADR-0008 | Wayfinder, Proposed | D8 restates it. Its standing is D11's, which is open |
| ADR-0027 D1, ADR-0045 D5, `relationships.yaml:51, 223` | Charter, evidence | Retire the pair slot (D5) |
| ADR-0054 D6, `guard.schema.json:77` | Charter, evidence | Method-specific `builtin:` ids (F7) |
| `Directive.yaml:47`, `DirectiveRegistration.yaml:49` | Charter, evidence | Force wording (F3) |
| #516 | Charter, evidence | Hold, per D6 |
| #452 | Charter, evidence | Reframe, per D9 |
| #808 | Charter, evidence | Delete the constraint rather than validate it (D5) |
| ADR-0092 D2 (`gated`) and D4 | Charter, evidence | Reconcile with D8 and §5 (F12) |

## 5. Retirement candidates, missing capabilities, questions and follow-ups

**Retirement candidates.**

- The one-per-pair slot, and its upsert-by-slot semantics.
- Method-specific `builtin:` guard ids in the contract enum.
- Open Packs' own pair check, if one survives (K9; I found none at `7965ea64`).
- #452's synthesiser acceptance criteria.

**Genuine missing capabilities.**

- A definition retrievable by its revision, for after-the-fact legality and audit (F9; the same gap as journey 6 and
  K16).
- A way for a definition to declare that a step consumes current governance (F5).

**Questions for architectural judgement.**

1. What constitutes relationship identity (F1)?
2. Do `when` and the reason take part in it?
3. Is the closed `builtin:` list part of Charter's contract, or a capability each executor declares (F7)?
4. Does D7's consumer-side configuration accept several authoritative providers per project across consumers (F6)?
5. Is `<digits>` in ADR-0092's format a guarantee, or a prescription (F12)?

**Recommended follow-up undertakings.** None is commissioned here.

- **(a) "Definition minimum, contrasting journeys".**
  - Entry conditions: Saving Grace's result is available, and ADR-0089's lifecycle representation exists.
  - Scope: specify F8's minimum against two contrasting definitions, for example software delivery and a retirement
    like Saving Grace. Classify each `builtin:` id against F11's test.
- **(b) Charter contract wording Op.**
  - Entry condition: the D1–D4 contract sequence is under way.
  - Scope: F3's force wording and the relationship identity (F1), in the same breaking 0.x minor as K4.
- **(c) A qualification run, folded into the existing governed journey rather than run as a new undertaking.**
  - Entry condition: none beyond the existing journey.
  - Scope: a hand-authored project pack is registered and activated, which qualifies D9 and ADR-0007 condition 4.

## 6. Verdict

| Decision | Verdict | Reason |
|---|---|---|
| D5 | **Accept, and refine** | Relationship identity and the walk's edge attributes (F1) |
| D6 | **Accept, and refine** | Charter's contract already states author force as binding force (F3) |
| D7 | **Refine** | The recorded-definition permission must not become the cache that ADR-0007 forbids (F5). The loss of a single provider per project across consumers is accepted as a named risk (F6) |
| D8 | **Accept, and refine** | State a minimum as a ceiling. The strongest counterexample is in Charter: method-specific guards fixed in its packs contract (F7). Legality audit needs definitions retrievable by revision (F9) |
| D9 | **Accept with a named risk** | Existing projects' local material (F10) |
| §5 | **Refine** | It needs a falsifiable test (F11). Under that test, ADR-0092's single ID format protects a real guarantee, and its `gated` coverage is the part worth reconciling (F12) |

I recommend outright reconsideration of none of them.
