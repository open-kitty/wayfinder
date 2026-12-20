---
okf_version: "0.2"
title: Open questions survey, squad reports
description: "The four squad members' reports behind the open-questions survey of December 2026, kept as written. Evidence."
doc_status: draft
updated: 2026-12-20T00:00:00Z
type: Context
kind: Reference
tags: [research, open-questions, squad]
related:
  - research
---

# Open questions survey: squad reports

*Kept as written, 19 December 2026. The four reports the
[survey](./README.md) synthesises. Each is one lens; the survey's
adjudication of their disagreements prevails over any single report.
Headings are shifted one level down; paths to the members' scratch
worktrees are replaced with a placeholder. Line numbers are at `ee2beb5`.*

## researcher-robbie

## Robbie — lens: RECENT ADDITIONS (PRs #74, #80, #81, #84–#88), registration check

Worktree pinned at `ee2beb5`. Every line number below comes from `grep -n` / `sed -n` in that worktree. The clone is shallow: the history starts at `680ea89`, part of #84, so #84's own diff could not be isolated. I therefore read its files as they stand now. "Register" means `docs/plans/open-decisions.md`.

### Consequence first (summary)

1. The reconciliation-event research (#85) returned 7 constraint questions and a list of design alternatives to the Architect "before commissioning implementation". **None of it is in the register, and no architecture page links it.** It also holds an accepted interim risk that the record silently sets aside a concurrent approval.
2. **ADR-0010 is Accepted, but it still carries five "Open questions for the Architect".** None is registered. One of them (is the macOS JVM journey release-gating?) is a live divergence between Charter and Events.
3. #74: the Architect is "leaning" toward the Charter service loading the foundation pack. **That contradicts a Decided allocation**, and the research says an amendment is needed. Nothing is registered. The Architect's 18 December answers on the transfer have no context source record.
4. **The register and the roadmap are stale about the lifecycle contract representation.** Charter ADR-0089 is recorded as Accepted in a Wayfinder context record, yet both still say "Open … Open Packs issue 412 … not verified".
5. Several smaller residues are unregistered:
   - the NFR-001 re-examination;
   - the ADR-0008 revise-before-accept call;
   - R-1/R-5/R-6/R-7 of the transfer;
   - guards attaching to transitions;
   - Open Packs referrals from the senses-of-skill research.

---

#### [SEVERITY: high] Reconciliation-event research: seven Architect questions and the design alternatives are unregistered
- Kind: registration-gap
- Where:
  - docs/context/architect-direction-2026-12-18-reconciliation-research.md:79 and :81
  - docs/research/reconciliation-event-2026-12/README.md:668–749 (§6 alternatives) and :751–790 (§7 questions)
  - register: `grep -n -i 'reconcil\|diverg\|fork\|Events 13\|contested\|merge driver'` finds no entry for this research
  - `grep -rn reconciliation-event docs` outside the research folder finds only the research hub, the changelog and the context README
- The question: the Architect directed "return the design alternatives for consideration before commissioning implementation" (:81). §7 puts seven questions to the Architect:
  1. which consequential decisions may be set aside without trace (partly answered for the interim only);
  2. whether a fold-chosen provisional state may stand;
  3. one record or two;
  4. who validates the authority of a resolution;
  5. which arrangement declares convergence across clones;
  6. the trigger for reopening;
  7. scope (S1/S2/S3).
- Why it matters: the Architect's guarantee is "convergence does not come at the expense of silently discarding a consequential decision" (context :79). The interim accepts the opposite risk: "Record the risk as accepted for the interim in #85, and keep the design question open for when Core moves to Events 13" (context :89; README :761, :785). The observed implementation also records that "both Java folds drop a row that does not continue the lane with no log", and that only Core's merge-driver path checks for forks (docs/architecture/observed-implementation.md:110–116). The trigger "Core moves to Events 13" has no home where anyone will see it fire. The architecture page's open question on "competing writes" (docs/architecture/domain/decisions-and-operational-history.md:466–481) does not point to this research, which answers it most directly.
- What it blocks or affects:
  - any commission of reconciliation or override work;
  - the register row "Record-level semantics for … competing writes" (register :903);
  - ADR-0008's deferred override representation (alternative C4);
  - the move of Core's pin to Events 13.
- Suggested next step: register it as a sub-entry under "Who holds the legality of a change of standing" (register :839). The entry should carry Q2–Q7 and the reopening trigger, and link the operational-history page. The Architect decides Q1 (the residue) through Q7.
- Registered in open-decisions.md? no

#### [SEVERITY: high] ADR-0010 is Accepted with five open questions to the Architect, none registered; one is a live release divergence
- Kind: registration-gap; stale/inconsistent
- Where:
  - docs/adr/0010-a-qualified-jvm-journey-on-every-supported-os-native-distribution-optional.md:24–33 (Accepted, 2026-12-19)
  - :210–237 ("Open questions for the Architect" 1–5)
  - :113–116 and :131–133 (the "Generalisation" paragraphs under decisions 1 and 3)
  - register: `grep -n '0010\|native distribution\|JVM'` returns nothing
- The questions:
  - Q1: what makes a journey "adequately qualified";
  - Q2: does decision 3 apply to every Java service or to Charter only;
  - Q3: name the supported OSes here, or leave them to each component;
  - Q4: Core ADR 2026-10-22-1 D-5 still says "native first" until it is amended;
  - Q5: "Is macOS's JVM journey release-gating?" Charter: "Keep macOS, not gating" (docs/context/architect-direction-2026-12-18-native-distribution.md:262–266). Events #353, as relayed, makes it gating. The ADR "does not choose between them" (:235–237).
- Why it matters: the acceptance "accept it. this reply counts as ratification" (:31) leaves it unclear whether Q2 and Q3 were settled by accepting the generalisations. The record keeps listing them as open. Decision 2 lets a release proceed without native only "when the documented alternative consumer journey has been adequately qualified" (:120–123). With "qualified" undefined (:175–176, Q1), that release condition rests on each component's own judgement. Q5 means the ecosystem guarantee "every supported OS" means different things in two components today.
- What it blocks or affects:
  - Charter and Events release gating;
  - Charter ADR-0090 and Events ADR-0009, which are to cite this record;
  - the stale Core D-5 (Q4).
- Suggested next step: the Architect decides Q1, Q2, Q3 and Q5, or records that acceptance settled Q2 and Q3; register them. Q4 is an Operator/Core follow-up to track.
- Registered in open-decisions.md? no

#### [SEVERITY: high] Default foundation-pack installer: the Architect's "leaning" conflicts with a Decided allocation, and the answers have no source record
- Kind: open-question; registration-gap
- Where:
  - docs/research/governance-responsibility-transfer-2026-12/proposal.md:550–558 (answer 2: "I am leaning on charter loads foundation pack by default …"; "needs the Architect's amendment. That is outside this research")
  - Decided text: docs/architecture/candidate-realisations.md:357 ("Only the foundational pack is registered by default", placed with the aggregator)
  - proposal.md:566 ("not Accepted in the sense of ADR-0001 until the Architect records them"; the same section also says they were confirmed at landing)
  - `ls docs/context | grep 2026-12-1[789]` shows no responsibility-transfer record
- The question: is default registration of the foundation pack done by the Charter service itself, or by the aggregator (product composition, the Decided placement)? If the service, the Decided composition must be amended.
- Why it matters: it decides whether a bare Charter service is neutral (D-10; Charter ADR-0086, cited at proposal.md:483–487) or self-seeding. It also places an installer that "nothing does today" (:489–491). The Architect's 18 December answers on this transfer are recorded only inside a research page, unlike every other ruling of 17–19 December. These answers are:
  - "Commit to rc9 → 4.0.0";
  - "Wait for Charter";
  - in-flight Missions;
  - "re-authored, not salvaged".
- What it blocks or affects:
  - the Charter release and installer design;
  - the product-composition responsibility (D3 of Native Kitty);
  - Core 4.0.0 sequencing ("Wait for Charter", :560–563).
- Suggested next step: an Architect decision on the placement, then an amendment of the candidate-realisations text if needed, and register it. Record the 18 December answers as a context source record.
- Registered in open-decisions.md? no (`grep -n 'installer\|foundation(al)? pack'` finds only Q8 at :796, which is the earlier Decided "registering establishes nothing")

#### [SEVERITY: medium] Register and roadmap misstate the contract-representation precondition: Charter ADR-0089 is Accepted
- Kind: stale/inconsistent (register entry misstates the source)
- Where:
  - register :901 ("Open. Relayed as in hand in Open Packs issue 412 … not verified here")
  - docs/plans/roadmap.md:372 ("**Open**; relayed as being worked in Open Packs issue 412 … not verified by this page")
  - versus docs/context/architect-direction-2026-12-18-event-horizon-reconciliation.md:187–190 ("Charter's ADR-0089 … is *Accepted*, decided on 18 December 2026, at … `1c208edb`", checked by the recording session)
  - and docs/context/architect-rulings-2026-12-17-event-horizon-executable-lifecycles.md:120–126 (read as Proposed on PR 798)
- The question: what is left open now that Charter has accepted that "the mission type references its work-package lifecycle"? The Open Packs side, or the L-1 to L-7 items not covered by ADR-0089?
- Why it matters: this is the named precondition ("Nothing can be definition-driven until it exists") of the future undertaking (roadmap §8). A reader of the worklist will think the precondition is wholly unmet and unverified.
- What it blocks or affects: the sequencing of the definition-driven transition undertaking with Saving Grace; R-1 of the transfer (proposal.md:325).
- Suggested next step: register it, meaning update the row and the roadmap's "Depends on" to the verified Charter state, and state what remains (Open Packs #412, L-items).
- Registered in open-decisions.md? yes, but stale (:901)

#### [SEVERITY: medium] Which definition revision binds work in flight: the 18 December direction and D-1b are not carried into the open entry
- Kind: registration-gap (cross-link) / undermodelled
- Where:
  - docs/context/architect-direction-2026-12-18-event-horizon-reconciliation.md:110 ("Distinguish the definition under which an undertaking was executed from governance currently applicable to its ongoing execution")
  - taken up only for interfaces at docs/architecture/logical-architecture.md:264–268
  - the open entry "Recipes and binding governance in Charter", register :620–651 ("whether work in flight keeps the recipe revision it started with"), cites neither the 18 December direction nor D-1b
  - candidate-realisations.md:453 points to that entry
- Why it matters: since D-1b, a Work Package lifecycle is an executable definition that a Mission Type references. Whether a lifecycle revision binds running Work Packages is now a coordination-legality question, not only a recipe question. The Architect's sentence implies the two can differ during "ongoing execution". The reference only applies it to what a UI displays.
- What it blocks or affects:
  - definition-driven transition execution;
  - reconstruction of the governance that applied;
  - the transfer's in-flight Mission answer ("Warn the operator, do not proceed…", proposal.md:470–472).
- Suggested next step: register it, meaning amend the entry to cite the 18 December direction and D-1b and name the lifecycle case. The Architect decides.
- Registered in open-decisions.md? partly (:620–651, pre-dates and omits the new sources)

#### [SEVERITY: medium] NFR-001 re-examination: "Establish which guarantees are actually desirable in the intended architecture"
- Kind: registration-gap
- Where:
  - docs/context/architect-direction-2026-12-18-native-distribution.md:178–192
  - ADR-0010 :103 and :169–174 ("Whether start time matters depends on the requirement that replaces it")
  - `grep -rn NFR-001 docs/plans docs/architecture` returns nothing
- The question: the operator asked for three things:
  - distinguish "cold startup, operational readiness and request-response latency";
  - establish which guarantees are desirable now that "Core no longer installs, launches or manages Charter";
  - "Reconcile or retire" requirements whose premises no longer hold.
- Why it matters: the measured jar start leaves under 1 s of margin against 5 s (ADR-0010 :169–170). Whether that matters, and whether the ecosystem owes a latency or readiness guarantee for a service endpoint, is an architectural quality attribute with no home in the reference.
- What it blocks or affects: Charter's NFR-001 and the "qualified" definition (ADR-0010 Q1); any later native revisit (decision 4).
- Suggested next step: research (quality attributes of a consumed service endpoint), then an Architect decision; register it.
- Registered in open-decisions.md? no

#### [SEVERITY: medium] ADR-0008: the revise-before-acceptance call, and a "listed on the worklist" claim the worklist does not meet
- Kind: open-question; stale/inconsistent
- Where:
  - docs/adr/0008-…:33 (Proposed)
  - :102–103 ("Whether the record is revised to carry this before acceptance is the Architect's to say")
  - :389 ("Whether state-transition management is ever extracted from Core")
  - :392–393 ("They are listed on the worklist")
  - register table :899–911 has no row for extraction from Core (`grep -n 'extracted from Core'` returns nothing)
  - register :913–915 says only "proposed … not accepted"
- Why it matters: ADR-0008 gathers the decided direction of 17–18 December. It stays Proposed, with a pending Architect choice (revise first, or accept with the note). Other records argue from that standing: transfer R-1 says "ADR-0008 is Proposed" (proposal.md:325). ADR-0010, filed later, was accepted at once.
- What it blocks or affects: the standing of the lifecycle direction as one record; R-1.
- Suggested next step: an Architect decision (revise or accept). Register the decision and the missing "extraction from Core" item.
- Registered in open-decisions.md? partly (status noted at :913–915; the decision itself and item :389 no)

#### [SEVERITY: medium] Responsibility transfer R-1, R-5, R-6 and R-7 are unanswered and unregistered (R-3 is tracked by #83)
- Kind: registration-gap
- Where:
  - docs/research/governance-responsibility-transfer-2026-12/proposal.md:321–332
  - the Architect's answers :458–475 and :538–563 cover migrations, in-flight Missions, authored governance, the software-dev source, the version, the installer and governed 4.0.0, but not R-1, R-5, R-6 or R-7
- The questions:
  - R-1: is the lifecycle transfer part of 4.0? (The §9.5 table marks it "Separate … No" at :524, which is the session's view, not a ruling.)
  - R-5: a governed project offline;
  - R-6: who owns establishment by interview: Charter, Open Packs or nobody;
  - R-7: profiles and dispatch with no provider.
- Why it matters: R-6 is an allocation of responsibility between components. It is architectural, not Core-internal, and the register's interview material (:560–577) concerns the interview's character, not its owner after Core's synthesizer goes.
- What it blocks or affects: what 4.0.0 contains; who carries establishment after the cut.
- Suggested next step: an Architect decision on R-1 and R-6; register R-6 at least. R-5 and R-7 may be Core's.
- Registered in open-decisions.md? no (R-3 → issue #83)

#### [SEVERITY: low] "Guards attach to transitions": operator-confirmed direction not carried into the reference
- Kind: registration-gap
- Where:
  - docs/context/architect-rulings-2026-12-17-event-horizon-executable-lifecycles.md:109–126 (operator confirmed "yes"; departs from L-2's "`add_guards` moves with them")
  - `grep -rn 'attach to (the )?transitions' docs/architecture docs/plans docs/adr` returns nothing
- Why it matters: this is where guards live in an executable definition. operational-coordination.md:151 and ADR-0008 :146 say only "transitions, guards, actions".
- Suggested next step: register it, or state it on operational coordination with its source.
- Registered in open-decisions.md? no

#### [SEVERITY: low] Senses of "skill": residues outside the registered Charter #807 and Core referral
- Kind: registration-gap (minor)
- Where:
  - docs/context/architect-answers-2026-12-19-senses-of-skill.md:71–73 ("Coordinate with the relationships investigation where the findings genuinely intersect")
  - docs/research/senses-of-skill-2026-12/README.md:171–173, :203–204, :165–170
  - register :1047–1063
- The residues:
  1. "The relationships investigation" is not identified anywhere; `grep -rn 'relationships investigation'` finds only the answer itself. It is presumably the register entry "The vocabulary of intellectual relationships" (:1292), which is unverified.
  2. The referral to Open Packs (its glossary entry `skill`, the retired `spec-kitty.<command>` naming) is not in the register's residue. Only Charter #807 and Core are named (:1058–1063).
  3. Product-operation guidance delivered as skills is what Charter calls a toolguide. This links to Front Door design §8 item 9 (toolguide ownership); "toolguide" appears in no glossary, architecture or plans page I grepped.
- Also: the register's Front Door table (:1007–1013) lists five rows. "The senses of skill" (:1047) sits inside that section but outside the table, and came from #88.
- Suggested next step: register it, meaning name the investigation and add the Open Packs referral. Toolguide ownership is for the Operator/Open Packs.
- Registered in open-decisions.md? partly

#### [SEVERITY: low] #80 release-build questions: Q3 overtaken by ADR-0010, Q1/Q2 remain (issue #82)
- Kind: stale/inconsistent; open-question (Operator/research)
- Where:
  - docs/research/release-build-margin-2026-12.md:70–76 (Q1 margin), :101–105 (Q2 "cache off": property or proxy), :147–154 (Q3)
  - :167–170 (limit: "not recorded in a source record", whereas it now is, at docs/context/architect-direction-2026-12-18-native-distribution.md:64)
  - native-distribution README :232–247 (Q3 answered in substance; "Whether one [ADR-0001 approval] is needed remains #80's open point", which ADR-0010's acceptance now settles)
- Why it matters: Q2 is a textbook purpose-before-proxy question ("which property should a release build guarantee?"). It is unregistered by design, since it is ecosystem release practice, and tracked only in issue #82. Issue #82 likely still carries a Q3 that ADR-0010 answers.
- Suggested next step: the Operator updates #82, and decides whether the release-input property belongs in Wayfinder.
- Registered in open-decisions.md? no (issue #82)

#### [SEVERITY: low] Front Door / trial E: Operator questions and an untested premise
- Kind: open-question (Operator, research)
- Where:
  - docs/research/operation-front-door-2026-12/design.md:287–336 (§8 items 4–6, 8, 9, kept on the design page by the register's choice, register :998–1000)
  - evidence/trial-e-2026-12-19.md:100 ("Whether to file them with Core is the operator's question"), :111–114 and :125
- The open points:
  - Item 6, the DIRECTIVE_053 versus Cloud Kitty standing-orientation divergence, does not lapse with the Receptionist.
  - Trial E did not test whether a contributor finds Wayfinder when an objective turns on architectural intent. That is Wayfinder's own reach, and it is untested.
- Suggested next step: Operator decisions (file the Core findings; the DIRECTIVE_053 divergence); research (the reach trial).
- Registered in open-decisions.md? no (by stated choice)

#### [SEVERITY: low] Native distribution: nothing has been run on a Mac or on Apple Silicon
- Kind: open-question (research)
- Where: docs/research/native-distribution-2026-12/README.md:230 ("None of this has been run on a Mac") and :592–593 (an Apple Silicon measurement proposed, not commissioned)
- Why it matters: ADR-0010 demands per-platform evidence (:180–182), and Charter's macOS journey is non-gating. The consumer lens's Homebrew/`JAVA_HOME` findings are unverified.
- Suggested next step: research, if the Operator wants macOS qualified.
- Registered in open-decisions.md? no

### Opposed lens, conceded
- Front Door referrals 1, 2, 3, 4 and 5, and senses-of-skill S1–S3, are properly registered with standing and sources (register :1003–1086).
- The Event Horizon record-level questions are registered, with links to the questions on the operational-history page (register :899–911; decisions-and-operational-history.md:466–481).
- Most native-distribution constraint questions were answered or made moot by the Operator (README :95–120).
- R-3 is tracked by issue #83.

### Verdict
The recent PRs are good at keeping questions on their own pages, but the single worklist has not kept up.

Two clusters of Architect-facing questions are absent from the register:
- the seven reconciliation-event questions, which carry an accepted risk against an explicit Architect guarantee;
- the five open questions of an already-Accepted ADR-0010.

In addition:
- one Decided allocation (the foundation-pack installer) is under pressure from an unrecorded Architect "leaning";
- one register row and the roadmap misstate a precondition that a Wayfinder context record has already verified as met on Charter's side.

### Applied
- Profile `researcher-robbie` (DIRECTIVE_003); charter context `--action research`.
- Applied: DIRECTIVE_056 Purpose before proxy (used for the guarantee-versus-mechanism reading of #80 Q2 and of the reconciliation guarantee), "evidence is never intended architecture", and the AGENTS.md rule not to mark anything accepted.
- Read-only; no dispatch run.

### Could not verify
- #84's diff: the clone is shallow from `680ea89`, so files were read as they stand.
- Issue texts #82 and #83 beyond the brief's one-liners.
- Events #353, Charter ADR-0089/0090 and Open Packs #412 at source; I relied on Wayfinder's records of them.
- Whether the "relationships investigation" is register entry :1292.

## architect-alphonso

## Squad report: alphonso (architect-alphonso), lens: underrepresented / undermodelled domains

Worktree: (the member's worktree) at `ee2beb5`. Read-only; nothing edited, no dispatch.
All paths are relative to `docs/` unless noted. Line numbers come from `grep -n` / `sed -n` in this worktree.

### Coverage picture (quantified)

Domain pages in `architecture/domain/`: 10,635 lines in total.

| Area | Lines | Last `updated:` | Depth |
|---|---|---|---|
| Charter and ways of working (charter-domain 1051, knowledge-establishment 1579, guidance-collaborations 1037, contextual-governance 471) | 4,138 (39%) | 12-14 to 12-16 | Deep: rules, lifecycles, scenarios, 7 collaborations with sequence diagrams |
| Operational history / Events (decisions-and-operational-history 646, information-ownership 485, plus the worklist table at plans/open-decisions.md:895-912) | 1,131 | 12-18 | Deep, and current after #84 |
| Work Packages / Undertakings / placement / guarantees | 1,899 | 12-12 to 12-17 | Deep |
| Organisational domain | 554 | 12-17 | Medium. No acceptance scenario |
| Strategic coordination | 200 | 12-14 | Thin. Recognised, not commissioned |
| Work context | 169 | 12-12 | Thin |
| Collaborative execution | 168 | 12-16 | Thin. The substance is in work-packages-and-execution |
| Operational awareness / presentation | 143 | **12-11** | Thin, and older than the 18 Dec UI direction |
| Distribution, packaging, product composition, provisioning | 0 (no page) | — | Absent. ADR-0010 is accepted and cited nowhere in architecture/ or plans/ |
| Security, secrets, trust, privacy | 0 (no page) | — | Absent |

Term counts in architecture/ + architecture/domain/ + adr/ + plans/:
- "secret": 0. "authenticat": 0. "privacy|personal data": 0. "tenan": 0 (one false hit, "maintenance").
- "secur": 5. "observab": 9 (QA-07 sense only).
- research/ by contrast: secret 42, authenticat 57, observab 378.

Acceptance scenarios (architecture/acceptance-scenarios.md:34-45) per logical responsibility:
- Coordinating work: 7.
- Establishing what applies, Custody, Operational record: 3 each.
- Awareness/presentation: 2.
- Delivering guidance, Performing work: 1 each.
- **Establishing who may decide, Answering for an Undertaking, Providing places to work: 0.**
- AS-10's responsibilities are "Not yet drawn up" (:44).

The quality-attribute register has 13 entries, QA-01 to QA-13 (architecture/quality-attributes.md:48-174). It has **no security, performance, availability or portability attribute**. Yet assurance.md:101-102 names "Performance: a benchmark" and "Security: a negative permission test" as kinds of verification.

---

#### [SEVERITY: high] Distribution, packaging and product composition: an accepted ADR with no home in the reference
- Kind: undermodelled-domain + registration-gap + stale/inconsistent
- Where:
  - adr/0010-a-qualified-jvm-journey-on-every-supported-os-native-distribution-optional.md:117, :175, :183, :103-104
  - plans/open-decisions.md:1988
  - architecture/logical-architecture.md:386, :395
  - plans/roadmap.md:331, :343
- The gap:
  - ADR-0010 was accepted on 19 Dec. It is cited from no page in architecture/ or plans/: grep for "0010", "qualified JVM" and "native distribution" finds nothing there.
  - The worklist still lists "Packaging and deployment" as left to solution design (open-decisions.md:1988), with no pointer to the decided guarantee.
  - *Product composition* ("convenient acquisition, configuration and use of capabilities together", logical-architecture.md:386) is a Decided responsibility (D3). In the page's own words, "two of the three have no row of their own there" (:395).
  - No domain page, scenario, QA or invariant covers acquiring, provisioning, supported platforms or qualification.
  - ADR-0010 leaves four things open, and none is registered:
    - "'Qualified' is not yet defined at ecosystem level" (:175);
    - which OSes "the ecosystem supports" "is not fixed here" (:117);
    - NFR-001 is to be revisited (:103-104);
    - the stale Core D-5 "native first" (:183).
- Why it matters: the roadmap needs "a published offering baseline … for qualification" (roadmap.md:331). With no ecosystem definition of "qualified", each component judges its own (ADR-0010:175-176). "Supported on this OS" is the guarantee ADR-0010 exists to protect, and it has no acceptance criterion.
- What it blocks: qualification of the Charter and Events releases and of the integrated baseline (roadmap step 2→5); Core reconciling D-5.
- Suggested next step: register the four ADR-0010 residues on the worklist; Architect decision on the meaning of "qualified" and on supported platforms; give product composition and provisioning a short section in the reference.
- Registered in open-decisions.md? no. Only the generic "Packaging and deployment" (:1988).

#### [SEVERITY: high] Service runtime guarantees (startup, readiness, latency, availability): requested by the operator, absent from the QA register, unregistered
- Kind: undermodelled-domain + registration-gap
- Where:
  - context/architect-direction-2026-12-18-native-distribution.md:177-184
  - adr/0010-*.md:103-104, :170-173
  - architecture/quality-attributes.md:48-174 (13 QAs, none on performance or availability)
  - architecture/assurance.md:101
- The gap: the direction asks to "Distinguish cold startup, operational readiness and request-response latency. Establish which guarantees are actually desirable in the intended architecture." No QA, invariant or worklist entry holds this. ADR-0010's negative consequence ("under 1 s of margin against NFR-001's 5 s") rests on a requirement the operator has questioned.
- Why it matters:
  - The JVM journey is now the default (ADR-0010 decision 1). Whether that is acceptable depends on a guarantee nobody has stated.
  - The operator forbids "optimisations or compensatory machinery merely to satisfy a requirement inherited from a previous deployment model". Without a stated guarantee, implementers cannot tell compensatory machinery from a legitimate requirement.
- What it blocks: closing NFR-001 in Charter; ADR-0010's risk analysis; any availability claim made to consumers (ADR-0007 D-3 at adr/0007-*.md:208-227 covers provider unavailability behaviour but states no availability expectation).
- Suggested next step: register it; Architect decision on which runtime qualities are architectural (a QA entry or entries), so that numbers stay with components.
- Registered in open-decisions.md? no.

#### [SEVERITY: medium] Inconsistent statement on who starts Charter: "Core-managed startup" vs "Core no longer … manages Charter"
- Kind: stale/inconsistent
- Where:
  - architecture/domain/charter-domain.md:270-272
  - plans/open-decisions.md:320-321
  - plans/strategic-direction.md:101
  - versus adr/0010-*.md:100-101 and context/architect-direction-2026-12-18-native-distribution.md:181-182
- The gap: the reference says, as Decided on 12 Dec, "Core-managed startup may remain a supported deployment arrangement". The direction of 18 Dec, quoted in the context section of ADR-0010, says "Core no longer installs, launches or manages Charter. It consumes an available service endpoint."
- Why it matters: provisioning (product composition / environment provisioning) has no owner on the page, and a reader finds two answers. The 18 Dec words are the operator's, relayed. ADR-0010 quotes them as context, not as a decision, so whether they supersede the 12 Dec allowance is not settled.
- What it blocks: who provisions the Charter service in the first increment (roadmap.md:343: "The aggregating product acquires the components, provisions the service").
- Suggested next step: Architect decision (supersede or scope to Charter-in-Core only), then reconcile the three pages.
- Registered in open-decisions.md? no.

#### [SEVERITY: medium] Security, secrets and trust: no domain treatment, and no QA
- Kind: undermodelled-domain
- Where:
  - plans/open-decisions.md:610 ("the design of authority and of security" left as "still substantive work", for Charter only)
  - plans/open-decisions.md:689-711 (identity: "Retain and say so")
  - plans/open-decisions.md:1996 ("Where technical permissions are allocated", left to solution design)
  - architecture/domain/contextual-governance.md:140 (technical permission defined)
  - architecture/domain/guarantees.md:197-212 (history integrity against a witness)
  - architecture/assurance.md:102
- The gap: zero mentions of secrets, authentication or privacy in architecture/, adr/ or plans/. Identity and decision authority are registered (:689), and so are technical-permission allocation and "security" for Charter. No page models any of these:
  - **the trust of offerings.** Open Packs "publishes and distributes intellectual offerings independently" (roadmap.md:341-342), yet nothing says on what basis a Charter activation trusts a pack it did not author. The only treatment is B3-4, "registration of additional offerings must not silently alter established governance" (open-decisions.md:599-604), which concerns precedence, not provenance.
  - **credentials and secrets** held by agent performers and harness assets. Only a pack example, "directive-050-credential-handling", appears (guidance-collaborations.md:966).
  - **adversarial tampering** with the operational record. History integrity is designed against divergence and loss, with a "count or chained digest" named as one witness (guarantees.md:211), and no threat is stated.
- Why it matters: "A negative permission test" is listed as how a security claim is verified (assurance.md:102), but the reference states no security claim to verify. The first increment delivers third-party offerings as guidance to agents.
- What it blocks: nothing in the current ADR queue. It becomes blocking before any remote, multi-party or community-UI deployment: the 18 Dec "community-built UI" direction at logical-architecture.md:203-221 reads the ledger and Charter directly, with no stated access model.
- Suggested next step: research (threat model at the level of meaning: trust in offerings, secrets in delivery, record integrity against adversaries), then Architect decision on whether security becomes a QA.
- Registered in open-decisions.md? partly (identity :683; Charter security :610; permissions :1996). The trust of offerings and secrets: no.

#### [SEVERITY: medium] Migration of operational authority from the incumbent: decided as a principle, not modelled
- Kind: undermodelled-domain
- Where:
  - architecture/logical-architecture.md:645-652 ("current authority remains in effect until an authorised transition establishes its successor")
  - plans/roadmap.md:333 (step 4, "Existing projects are carried over")
  - plans/open-decisions.md:792 (Q4: "each project must have an unambiguous authoritative governance provider")
  - plans/open-decisions.md:907 (retiring the incumbent machinery and carrying over logs: "Open; the future undertaking's")
- The gap: the transition is named in three places. No page models what a transition of authority must preserve:
  - which guarantees must hold across it;
  - how "unambiguous provider" holds during a temporary arrangement;
  - how history written under the old authority is read under the new one. The decisions-and-operational-history.md:480 "historical recovery" covers migration seeds only.
- Why it matters: roadmap step 4 ends the transition. The domain model has the concepts it needs (a successor, continued availability, two definitions kept apart), but nothing assembles them into the transition's guarantee.
- What it blocks: step 4; Events' move away from forced repairs and migration seeds.
- Suggested next step: a worked collaboration "transfer of operational authority" in the style of information-ownership.md:390 (recovery by a successor), at the level of meaning.
- Registered in open-decisions.md? partly (:907 for Events only).

#### [SEVERITY: medium] Contract evolution and compatibility: a named tension with no model; Events semantic contract still "not yet described"
- Kind: undermodelled-domain + stale/inconsistent
- Where:
  - architecture/quality-attributes.md:191-192 ("Independent releases depend on how contracts evolve")
  - plans/open-decisions.md:611 ("the integration contract and its compatibility commitment")
  - architecture/logical-architecture.md:654-662
  - plans/open-decisions.md:738-740
  - architecture/domain/collaboration-catalogue.md:102-135 ("may vary" only)
- The gap: semantic contracts carry purpose, authority and what "may vary", but nothing on versioning, deprecation or coexistence of contract revisions. Charter content evolution is modelled; inter-component contract evolution is not. The worklist entry "The contracts Core adapts to" (:716-767) still asks "Who describes the Events contract, and what makes it sufficiently described". It does not mention ADR-0008 (Proposed), or the record semantics #84 added to decisions-and-operational-history and the catalogue.
- Why it matters: ADR-0004/0005 make Core's Events obligation depend on "sufficiently described". That threshold is undefined, so the obligation cannot be discharged.
- What it blocks: Events integration (already deferred); the compatibility commitment of the first Charter integration.
- Suggested next step: Architect decision on what "sufficiently described" means; refresh the entry at :716 against ADR-0008.
- Registered in open-decisions.md? yes (:716, :611), and stale relative to #84.

#### [SEVERITY: medium] #85 reconciliation research: seven Architect constraint questions not on the worklist
- Kind: registration-gap
- Where:
  - research/reconciliation-event-2026-12/README.md:751-790
  - plans/open-decisions.md:1935-1937 ("The separated arrangement is unobserved")
- The gap: questions 1-7 are each marked "(Architect)":
  - consequential decisions set aside without trace;
  - a provisional fold-chosen state;
  - one record or two;
  - who validates authority;
  - which arrangement declares convergence;
  - the reopen trigger;
  - scope.
  No file in plans/ or architecture/ links to the research (grep "reconciliation-event" finds nothing). Q1 was "Answered for the interim" (:761-766) and stays "open for the move to Events 13".
- Why it matters: divergence across clones is the domain the worklist calls unobserved. These questions are its content.
- What it blocks: Events 13; the K1-K3 choice (:771).
- Suggested next step: register.
- Registered in open-decisions.md? no.

#### [SEVERITY: medium] Acceptance scenarios: three responsibilities unexercised, and the page is internally stale
- Kind: undermodelled-domain + stale/inconsistent
- Where: architecture/acceptance-scenarios.md:26, :28, :39, :42, :44, :45
- The gap:
  - "Establishing who may decide", "Answering for an Undertaking" and "Providing places to work" appear in no scenario.
  - AS-10's responsibilities are "Not yet drawn up".
  - The page says "This page holds ten, AS-01 to AS-10" (:26) and "All ten are Candidate" (:28), but it holds AS-11 (:45).
  - The responsibility names it uses predate the ten-row table: "Presentation and interaction" (:39), "Adapting guidance to the performer" (:42), "operational record and awareness".
- Why it matters: the organisational domain (554 lines) and accountability for an Undertaking are the subject of open decisions (:121, :683, :1596) with no observable acceptance criterion. The page is dated 12-17 and missed the 12-16 renaming.
- What it blocks: review of those open decisions against behaviour.
- Suggested next step: register; draft AS entries for the three responsibilities (documentation work, no decision needed).
- Registered in open-decisions.md? no.

#### [SEVERITY: medium] Human interaction surfaces / operational awareness: the thinnest concern, and older than the UI direction
- Kind: undermodelled-domain + stale/inconsistent
- Where:
  - architecture/domain/operational-awareness.md:5 (`updated: 2026-12-11`), 143 lines
  - architecture/logical-architecture.md:203-293
  - plans/open-decisions.md:1016-1035
- The gap: the 18 Dec direction that "A community-built UI may independently consume Charter and the event ledger" is modelled on logical-architecture.md:203-293 and nowhere on the awareness page. That page has no link to it, and no account of entering or resuming work.
  - The Front Door orientation concept and "Entering and resuming" are registered (:1016, :1028).
  - With the Receptionist lapsed on 19 Dec (:1002-1005), no human entry surface is modelled other than a derived view.
  - Putting choices to people (the Airlock Problem) has candidate properties at assurance.md:242-262, and AS-10 has no responsibilities drawn up.
- Why it matters: presentation is where Human in Charge (INV-12) is exercised, and it has the least model.
- What it blocks: nothing ADR-level. It affects the first community UI and the "Entering and resuming" decision.
- Suggested next step: refresh the page against the 18 Dec direction; the Front Door referrals stand.
- Registered in open-decisions.md? partly (:1016, :1028).

#### [SEVERITY: low] Privacy and retention of the operational record
- Kind: undermodelled-domain
- Where:
  - architecture/domain/placement-and-lifetimes.md:266-300 (retirement and deletion of contributions)
  - architecture/domain/guarantees.md:197-199
- The gap: deletion is modelled for contributions and resources, not for record entries. History integrity treats a missing entry as a detectable fault. A record that attributes acts to named people (and to agents with prompt content) has no stated retention or redaction semantics. Zero privacy mentions.
- Why it matters: it is a latent conflict between history integrity and erasure. It is cheap to settle at the level of meaning now.
- What it blocks: nothing current.
- Suggested next step: register as a question.
- Registered in open-decisions.md? no.

#### [SEVERITY: low] Multi-tenancy and cross-organisational work
- Kind: undermodelled-domain (conceded in part)
- Where: architecture/domain/contextual-governance.md:62-65
- The gap: there is no treatment of several organisations sharing work or a service. Sources outside the organisation ("law, a contract or a client") are registered as part of how contexts combine.
- Why it matters: the domain is deliberately organisation-neutral. Tenancy is mostly solution design.
- What it blocks: nothing current.
- Suggested next step: none now.
- Registered in open-decisions.md? partly (via :191).

#### [SEVERITY: low] Providing places to work / environment provisioning: no page
- Kind: undermodelled-domain
- Where:
  - architecture/domain/README.md:130-135 ("retained")
  - architecture/logical-architecture.md:384, :396-398
  - architecture/domain/placement-and-lifetimes.md (lifetimes only)
- The gap: about 13 mentions across the reference. No scenario.
- Why it matters: workspaces are a major part of the incumbent, but the meaning is thin and adequately bounded ("Nothing about the work").
- What it blocks: nothing.
- Suggested next step: none, beyond an AS entry.
- Registered in open-decisions.md? no.

#### [SEVERITY: low] Strategic and higher-level coordination: thin by decision
- Kind: already-settled (opposed lens)
- Where:
  - architecture/domain/strategic-coordination.md (200 lines)
  - architecture/domain/README.md:281-311
  - plans/open-decisions.md:1782, :1204 ("the rest can wait for a case")
- The gap: thin, but "recognised, not commissioned" is Decided, and the matter is registered as waiting for a case. Not a gap to act on.
- Registered in open-decisions.md? yes (:1782).

#### [already-settled, opposed lens] Charter and Events/history are not undermodelled
- Charter's concerns take 39% of the domain lines. Charter doctrine kinds (directive, tactic, paradigm, procedure, profile) are mapped on knowledge-establishment-and-guidance.md, and Role is registered (:1123).
- The Events/history domain was refreshed on 12-18, with an eight-row open table (open-decisions.md:895-912).
- The imbalance is the finding: depth follows where the Ops went, not consequence for the first implementation.

### Check against the reference's own lists
- "What the design does not yet answer" (open-decisions.md:1929-1956) names unexercised collaborations, the separated arrangement and the absence of a separability measure. It omits:
  - distribution and qualification;
  - runtime guarantees;
  - security and trust;
  - migration of authority;
  - contract evolution.
- "Left to solution design" (:1958-2002) still lists "Packaging and deployment" (:1988). It is now partly decided by ADR-0010 and needs a pointer.

### Verdict
The reference is deep where the recent Ops went: Charter, governance and the Events/history record. It is thin, absent or stale exactly where the next milestones need it:
- **Distribution and qualification** (ADR-0010 accepted, its four residues unregistered).
- **Runtime guarantees** (operator-requested, no QA).
- **Who provisions services** (inconsistent).
- Then security and trust, migration of authority, and contract evolution.

The two high items block release qualification and the integrated baseline. The rest are registration and modelling gaps that do not block an open ADR today.

**Lenses and directives applied:**
- Profile architect-alphonso: directives 001, 003, 031, 032, 041, 043, 044, 051.
- Charter context for the research action.
- DIRECTIVE_056 (purpose before proxy): coverage judged against guarantees, not page counts alone.
- DDD and C4 incremental detail as the coverage frame.

### What I could not verify
- Whether Charter, Events or Core component records already cite ADR-0010 or define "qualified": these are other repositories, not read.
- Whether issue #83 (the policy owner when the governance provider is unavailable) belongs with the ADR-0007 D-3 text. I only noted that the worklist has no entry for it.
- Open Packs issue 412, the Charter L-1 to L-7 items, and the Charter doctrine set itself: not read.
- The research/ trees were sampled by grep counts only, apart from the reconciliation README sections cited.

## reviewer-renata

## Renata: open questions outside the register, and the register's integrity

Lens: open questions scattered outside `docs/plans/open-decisions.md` (the "one worklist"), and register integrity (staleness, broken anchors, contradictions, parallel lists). Worktree at `ee2beb5`. Every citation is `path:line` in that worktree and was read in context. Ordered by consequence.

Profile `reviewer-renata` loaded (directives 001, 024, 030, 032, 041, 051; tactics reverse-speccing, language-driven-design). `spec-kitty charter context --action review --json` returned "Charter file not found at `.kittify/charter/charter.yaml`", so no project charter context was loaded; the built-in directive catalogue was available. I applied DIRECTIVE_001 (one authority per question), DIRECTIVE_003 (decision documentation) and Purpose before proxy (DIRECTIVE_056, per AGENTS.md). I judged the register by whether a reader finds every live decision there, not by whether each page has a "registered" link.

---

#### [SEVERITY: high] An accepted ADR names eight open decisions from Bring Down the House, and none is on the worklist
- Kind: registration-gap
- Where: `docs/adr/0007-core-executes-work-and-consumes-established-governance.md:410-418` ("Not decided here … D-3a (whether continue-or-refuse is stated per project or per operation), D-4 to D-9 and D-11"); the questions themselves are at `docs/research/operation-bring-down-the-house/findings.md:598-603` and `extension.md:524-532`. The register has no D-3a (grep finds nothing), and nothing about where establishment by interview and synthesis lives, a migration version floor, profiles shipped without a provider, or Charter's contract version.
- The questions: D-3a, what Core does when the governance provider cannot be asked (per project or per operation). D-4, who offers a prepared arrangement. D-5, how the client reaches Core's distribution. D-6, "Is establishment by interview and synthesis wanted, and where?", with the recommendation "Not in Core". D-7, old migrations. D-8, pack instructions that name `spec-kitty charter …`. D-9, profiles when there is no provider. D-11, Charter's contract version.
- Why it matters: D-6 is a homelessness problem. Charter is ruled deterministic and does no interviewing (`open-decisions.md:313-321`). The Architect ruled "Preserve and broaden synthesis as an intellectual authoring capability" (N2, `open-decisions.md:537-538`). The research recommends taking it out of Core (`findings.md:600`). If all three hold, a ruled capability has no owner. D-3a is the substance of open issue #83. Only D-1b was carried across, at `open-decisions.md:884-896`.
- What it blocks: the Saving Grace removal steps (`findings.md:561-563`, about 78,000 source lines), the 4.0.0 release note on profiles, and the migration strategy.
- Suggested next step: register it, as one entry with an index row per D-n. D-6 needs an Architect decision. D-5 and D-7 may be marked for the maintainers.
- Registered in open-decisions.md? no

#### [SEVERITY: high] Does running work keep the definition it started with? The register says "Decision required", an accepted ADR has already fixed it, and a plan says the opposite
- Kind: stale/inconsistent
- Where:
  - (a) `docs/plans/open-decisions.md:627-630`: "Decision required … whether work in flight keeps the recipe revision it started with". The recommendation at `:639-641` is that "Running work stays on the recipe revision it began with".
  - (b) `docs/adr/0007-…md:289`, Accepted on 16 December, I-1: "Record the consumed executable definition at Mission creation and use that recorded input for subsequent operational interpretation". It also says (`:282-284`) that this is "not architecture". First relayed at `docs/context/architect-direction-2026-12-16-saving-grace-sg6.md:76`.
  - (c) `docs/plans/charter-integration-dependencies.md:106` and `:291`: "Work in flight sees the change" / "Direction given (answer 5): it sees the change". This comes from `docs/context/architect-interview-2026-12-01.md:31`.
  - (d) `docs/architecture/domain/charter-domain.md:860-886`: "Do not assume universal revision pinning or universal immediate adoption" (Decided 8 December), and it defers to the register.
- Why it matters: Saving Grace is implementing I-1. That settles the register's open question in practice, under a label that says it is not architecture. Meanwhile a plan still states the 1 December reading, which 8 December qualified. A reader gets three answers. The register entry also predates D-1b (`context/architect-rulings-2026-12-17-…:78`: "Mission Types specify or reference executable lifecycle definitions") and cites neither D-1b nor I-1.
- What it blocks: reconstructing the governance that applied to earlier work, the wording of INV-02 (`open-decisions.md:650-651`), and Charter's collaboration contracts.
- Suggested next step: an Architect decision on whether I-1 answers the entry. Either way, reconcile `charter-integration-dependencies.md:106,291` and make the register entry cite I-1 and D-1b.
- Registered in open-decisions.md? yes (`:620-654`), but stale.

#### [SEVERITY: high] What a read says when governance cannot be read: the roadmap points to the register for it, and the register does not hold it
- Kind: registration-gap
- Where:
  - `docs/plans/roadmap.md:229-232`, among the obligations to settle "before the compatibility commitment": "what a read says when part of the offering cannot be read (*Parallax*: the service refuses the whole answer, Core skips the file; neither is the standard)".
  - `docs/plans/roadmap.md:272` lists "where the policy for unreadable governance is held" and "what a performer's own declaration of its circumstances may do", with the pointer `[worklist](./open-decisions.md#charter-matters-left-open-on-12-december-2026)`.
  - The source is `docs/research/operation-parallax-2026-12/synthesis.md:407-410`, rows 2, 4 and 5, needed "Before the compatibility commitment" and "Before consultation".
  - The register has no "unreadable" or "cannot be read" anywhere (grep). The target section (`open-decisions.md:311-618`) does not contain it.
- Why it matters: the guarantee "never silently truncate … or misrepresent incomplete information as complete" is Decided (`charter-domain.md:403`). How it holds when a pack is damaged is open, and today two components behave differently. The pointer makes it look registered when it is not.
- What it blocks: the compatibility commitment and the first increment's consultation path.
- Suggested next step: register it, possibly with Parallax rows 4 and 7. Then fix the roadmap pointer.
- Registered in open-decisions.md? no. The pointer to it is false.

#### [SEVERITY: medium] The roadmap's "Undecided" table is a parallel worklist, and some of its items have no home
- Kind: registration-gap / parallel list
- Where: `docs/plans/roadmap.md:262-277`.
  - Row 270, "Whose is the order in which an asset is selected?", is held in a research page (Evolutionary Bridge reconciliation, section C).
  - Rows 269 and 273, project-specific material and "The contents of a starter Charter", are held at "The domain-model discussion". No page, section or entry has that name: grep finds it only in the ruling (`context/architect-rulings-2026-12-14-roadmap-and-integration.md:96`) and in quotations of it.
  - Row 276, the root checkout, is held "Core".
  - The register mentions these only inside a quotation of R-5 (`open-decisions.md:809-814`, "Specific ownership decisions remain open for the domain-model discussion"), with no alternatives and nothing on what depends on them.
- Why it matters: the starter Charter is the product default that Q8 relies on (`open-decisions.md:796`). Asset selection order is needed by the activation increment (`roadmap.md:270`). A reader who trusts "the one worklist" (`open-decisions.md:29-30`) misses both.
- Suggested next step: register each one, or state explicitly that they belong to a named owner (Core, Open Packs). Give "the domain-model discussion" a home or stop citing it as a location.
- Registered in open-decisions.md? Only inside a quotation; no entries.

#### [SEVERITY: medium] The register still lists the initial integration responsibility as open, two days after it was ruled, and says the COBOL scenario is undescribed when it is described
- Kind: stale/inconsistent
- Where:
  - `docs/plans/open-decisions.md:332-333` ("Left open … Selection of the initial integration responsibility and transitional activation arrangement") and `:393` (D-L "This is the direction's 'initial integration responsibility …'").
  - Against them, the same page at `:794-795`: Q3 decides the first increment and Q4 the transition arrangement. Also `charter-integration-dependencies.md:287` ("**Decided** at closeout") and `:336` ("ruled for the initial integration: the Core command line").
  - `open-decisions.md:343-345` says the COBOL-to-Java scenario "is not yet described in the reference". It is described at `docs/architecture/domain/knowledge-establishment-and-guidance.md:1395-1410` and `docs/architecture/domain/guidance-collaborations.md:902-913`.
- Why it matters: the register contradicts itself across about 450 lines, and the most-read open section shows a decided item as open.
- Suggested next step: register it, that is, annotate both bullets in place, as was done for D-1b.
- Registered in open-decisions.md? yes, stale.

#### [SEVERITY: medium] "D-14" points at a section that no longer holds the question
- Kind: stale/inconsistent (broken pointer)
- Where: `open-decisions.md:833-834` ("the first dedicated non-software consumer, which [D-14](#left-to-solution-design) still leaves open"); likewise `roadmap.md:134-135`, `strategic-direction.md:325-326` and `charter-integration-dependencies.md:287,336`. The target section, `open-decisions.md:1958-2002`, has no item about a first consumer. Its one related line (`:1969-1973`) says "The first increment is no longer among them". The question survives only as a verbatim bullet at `:334`, with no alternatives and nothing on what depends on it.
- Why it matters: the composition experiment and any non-software consumer journey depend on it, yet it cannot be found where five pages send the reader.
- Suggested next step: register it as an entry, or add it to "Left to solution design".
- Registered in open-decisions.md? Only as a quoted bullet at `:334`.

#### [SEVERITY: medium] Decided and lapsed entries sit in the open sections, against the register's own rule
- Kind: register integrity
- Where: the rule is at `open-decisions.md:35-37`: "What is decided is not repeated as a question". Breaches:
  - "Who holds the legality of a change of standing" (`:839`, **Decided** 17 December) sits under "Can wait for solution design" (`:309`). The roadmap strikes it through at `roadmap.md:275`.
  - Under the Front Door heading, "The senses of 'skill'" (`:1047`, **Decided** 19 December) and "The home and standing of the commissioning practice" (`:1074`, **Decided**), and two lapsed entries (`:1037`, `:1065`).
  - "The senses of 'skill'" is not one of Front Door's referrals and is missing from its index table (`:1009-1014`).
- Why it matters: anyone counting the open load from headings overcounts by at least five. Residues inside decided entries (for example "Still open" at `:898-909`) are easy to miss because they sit under a "Decided" banner.
- Suggested next step: register it, that is, restructure: move each decided entry under "Decided in direction, with a residue", and keep only the residue as the open item.
- Registered in open-decisions.md? n/a (structure).

#### [SEVERITY: medium] strategic-design-conflicts.md still says nine uncertainties are open; some are overtaken, and one is defined nowhere
- Kind: parallel list / stale
- Where:
  - `docs/plans/strategic-design-conflicts.md:77-81` (updated 2026-12-07): "The Architect retained all nine as open design questions".
  - C-12 (`:123-127`), "The glossary's 'Mission' names Charter and the engine", is no longer true: `docs/context/glossary.md:80` defines Mission as "The arrangement of Mission-based coordination …" without either.
  - C-09 (`:97-106`), how "progression" relates to the authoritative record, is answered by the 17 December disposition (`open-decisions.md:842-847`).
  - C-23 (`:139-143`) is effectively answered by glossary usage (`glossary.md:412`, "pending transition execution").
  - The "four ownership distinctions" (semantic ownership, decision authority, information stewardship, physical persistence; `:84-89`; also `handbook/evolutionary-assessment.md:328-330`) are defined nowhere in `docs/architecture/`: grep for "information stewardship" returns nothing.
  - `docs/plans/README.md:49-54` admits these lists were "checked against it for duplicates only, not triaged entry by entry".
- Why it matters: a second "open" list that has drifted. The ownership distinctions underlie R-5's "specific ownership decisions" and C-08/C-09.
- Suggested next step: register the ownership distinctions, or rule them unnecessary. Mark C-09, C-12 and C-23 overtaken.
- Registered in open-decisions.md? no

#### [SEVERITY: medium] The questions Living Blueprint was asked to return ended up only in the handbook
- Kind: registration-gap
- Where: the commission asks to "Return … any consequential unresolved architectural questions" (`docs/context/architect-commission-2026-12-18-living-blueprint.md:159`). The result is at `docs/handbook/discover-before-building.md:443-457`: what the coordination needs behind the relay burden require (UCap-10, telling a named addressee; UCap-11, durable coordination history; "Whether events would serve"), and where ecosystem-wide step-6 knowledge is kept. The register has no UCap-10, UCap-11, relay or ADR-0009 (grep).
- Why it matters: notification and durable coordination history are architectural, and the delegate asked for them to be investigated before any mechanism is chosen. Left in the handbook, they will be settled by whatever mechanism ships first.
- Suggested next step: register it; the first question at least. Research through the provisional realisation, as directed.
- Registered in open-decisions.md? no

#### [SEVERITY: low] The discussion agenda, item C1, presents superseded Charter decisions as current
- Kind: stale/inconsistent
- Where: `docs/plans/discussion-agenda.md:131-133` lists ADR-0050 d18 and ADR-0053 d19 `submachine` as "Decision … (Accepted)". Open question 1 (`:141-144`) asks what a Mission's lifecycle is. Against these: D-1b (`context/architect-rulings-2026-12-17-…:78`) and L-2, "`submachine` is replaced outright" (`:101`, relayed; Charter ADR-0089 *Proposed*, `:120-126`). `charter-integration-dependencies.md:302-308` still routes C1 to C8 to the agenda as live deferred work.
- Why it matters: anyone working from the agenda takes a construct now being replaced as accepted.
- Suggested next step: annotate C1. No new register entry is needed: the representation question is already at `open-decisions.md:900`.
- Registered in open-decisions.md? yes, in substance (`:900`); the agenda page is stale.

#### [SEVERITY: low] The Events half of "The contracts Core adapts to" does not reflect the 17–18 December direction
- Kind: stale
- Where: `open-decisions.md:741-743` asks "Who describes the Events contract, and what makes it sufficiently described", with sources from 11–14 December only. Since then, `context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md:106-108` says Events protects its record contract (form, identity, attribution, provenance, ordering, continuity) and not legality, and proposed ADR-0008 collects the direction (`open-decisions.md:913-915`).
- Suggested next step: add a cross-reference to the legality entry. The question stays open.
- Registered in open-decisions.md? yes; it lacks the cross-reference.

#### [SEVERITY: low] A handbook open question that is already answered
- Kind: stale
- Where: `docs/handbook/evolutionary-assessment.md:335-336` asks whether "CLI plus modulith packager/distribution" remains a candidate target. Closeout Q6 (`open-decisions.md:795`) and `architecture/candidate-realisations.md:339-359` give the intended product composition.
- Suggested next step: none beyond an annotation.
- Registered in open-decisions.md? n/a

#### [SEVERITY: low] Broken anchors into the roadmap after it was renumbered
- Kind: stale (broken links)
- Where:
  - `docs/plans/charter-integration-dependencies.md:81` and `docs/research/founding-solution-architecture/charter.md:131` link to `roadmap.md#now-charter-usable-on-its-own`.
  - `docs/research/cartography/capabilities-and-realisations.md:138,292` link to `#the-order-of-work`; the heading is now "The earlier order of work", `roadmap.md:434`.
  - `docs/handbook/evolutionary-assessment.md:288` links to `#how-this-relates-to-the-earlier-provisional-sequence`.
  - The checker found no broken anchors inside `open-decisions.md` itself, and none to it.
- Suggested next step: none beyond fixing the links. Issue #17/#18 (navigation check) would catch these.
- Registered? n/a

#### Conceded (my lens does not find a defect)
- The UK and DA catalogues do not diverge. The register says it replaces them (`open-decisions.md:2047-2058`). Outside `research/` they appear only in changelogs, historical context records, and methodology UK-40 to UK-51, which are deliberately kept off the architectural worklist (`context/methodology.md:687-694`).
- The open questions in standing-orientation (`research/standing-orientation-2026-12/README.md:327-335`) and Clean Sweep (`research/operation-clean-sweep-2026-12/README.md:319-333`) are operational, not architectural. Leaving them off the register is correct.
- The question of whether a running Mission's definition may change (`context/architect-direction-2026-12-01-wayfinder-and-charter.md:97`) is registered (`open-decisions.md:627-630`). Its problem is staleness, covered in the second finding.
- The residues of the 14 December Compass direction (`context/architect-direction-2026-12-14-cartographers-compass.md:566-582`) all map onto referrals 1 to 11 (`open-decisions.md:1190-1204`). The interview mechanism (`:226`) is covered as representations V-A, I-A, C5, CR-6 and I8 (`open-decisions.md:574-577`). Where the interview lives is the D-6 gap in the first finding.
- The eleven undecided points in `research/activation-authority-records.md:192-204` are partly covered by "Who maintains local copies …" (`open-decisions.md:1985`) and D-13 settled. I did not trace them item by item.

### Verdict
The register is better kept than most, but it is not the one worklist it claims to be:
- At least four consequential open matters are missing: the Bring Down the House decisions in ADR-0007, the unreadable-governance policy, the starter Charter and asset-order ownership, and the Living Blueprint coordination needs.
- One entry is overtaken in practice by an accepted ADR (I-1), while a plan states the opposite.
- Its own "decided is not repeated" rule is breached in at least five places.

The biggest risk is that the roadmap and dependencies pages hold live questions (some pointing at the register, which does not hold them), so the register is not the only source a reader needs. The quickest gains:
1. One entry for the ADR-0007 "Not decided here" list.
2. Reconcile the work-in-flight entry with I-1.
3. Move decided entries out of the open sections.

### What I could not verify
- Whether Saving Grace has already implemented I-1, or decided D-4 to D-9, in Core. I did not read Core.
- Charter ADR-0089 and the Open Packs comment behind L-1 to L-7. They are relayed and unverified even in Wayfinder.
- My anchor check used a GitHub/Starlight-style slugger approximation. Possible false negatives: headings with unusual punctuation.
- I traced the Parallax decision agenda rows 2, 4, 5 and 7 against the register by keyword only. Row 7 (exceptions) may be fully covered by referral 7 (`open-decisions.md:1650`).
- The recent PRs (#74 to #88) are out of my lens except where they touch register structure.

## randy-reducer

## Randy (randy-reducer, OPPOSED LENS): what is already settled, immaterial or duplicated

Worktree `(the member's worktree)` at `ee2beb5`. Read-only. All line numbers are from this worktree; every settling quotation was read at the cited line.

**How to read this report.** My lens argues against each open item: that it is already settled, that it blocks nothing, or that it duplicates another entry. Where the argument fails I say so in one line. "Overturned by" names the evidence that would defeat my position. Severity is the cost of leaving the worklist as it is: a stale "open" that misleads work counts high, and a cosmetic duplicate counts low.

Abbreviations: OD = `docs/plans/open-decisions.md`.

---

### A. Already settled, but the worklist still shows them as open

#### [SEVERITY: high] "Ownership on the line between Core and Charter" is settled by ADR-0007, and OD was not updated
- Kind: already-settled (opposed lens)
- Where: OD:809-813 ("Specific ownership decisions remain open for the domain-model discussion"); settled by `docs/adr/0007-core-executes-work-and-consumes-established-governance.md:136-159`. ADR-0007 was Accepted on 16 December and allocates five responsibilities: Core gets "operational interpretation and execution" and "native delivery". At 166-174 it says where definitions come from. The governance-transfer answers of 18 December fill in the installer and in-flight cases (`docs/research/governance-responsibility-transfer-2026-12/proposal.md:465-480`, confirmed by the Architect at landing of PR #74).
- The question: OD still lists Core/Charter ownership as open "for the domain-model discussion". That discussion ended in an Accepted ADR two days later. OD cites ADR-0007 only for D-1b (OD:886).
- Why it matters: a reader of the one worklist would reopen an allocation the Architect has accepted.
- What it blocks: nothing. That is the point: it is dead weight.
- Suggested next step: register it, i.e. move the item to "Settled earlier" with ADR-0007 as the settling record, keeping only ADR-0007's own "Not decided here" residue (`adr/0007:410-418`).
- Overturned by: an ownership question at the Core/Charter line that ADR-0007's five responsibilities do not cover. Q5's split of registration, ownership and mutability (OD:793) may be such a residue.
- Registered in open-decisions.md? yes (OD:809), as open.

#### [SEVERITY: high] D-L and "the initial integration responsibility and transitional activation arrangement" are settled by closeout Q3/Q4 and ADR-0007
- Kind: already-settled (opposed lens)
- Where: OD:332-333 and OD:393 (D-L: "does authority move once, by responsibility, or by kind?", where the pages assume "Nothing"). Settled by:
  - closeout Q3, which defines the first increment (OD:791);
  - closeout Q4, `docs/context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md`, section 4: "each project must have an unambiguous authoritative governance provider", "Do not establish indefinite parallel implementations or competing governance authorities for the same project". That answers the question per project;
  - E7-D4, which retires proxy/shadow (OD:507-510);
  - ADR-0007 §3, which governs the provider situations (`adr/0007:210-218`).
- The question: OD:456-457 says the relayed direction "gives their direction and settles neither". Q4 was written later and does settle the shape: authority moves per project, once, and nothing runs in parallel.
- Why it matters: it is listed as a pending integration decision when the integration is already under way on the Q4 terms (governance-transfer proposal §9.5, deletion first).
- Suggested next step: Architect decision, as a one-line confirmation that Q4 answers D-L; then remove it.
- Overturned by: a case where one project needs different providers for different kinds of governance at the same time. Q4's "unambiguous provider" would then be too coarse.
- Registered? yes (OD:332, OD:393).

#### [SEVERITY: high] The pre-disposition half of "Who holds the legality" and the leakage alternatives are superseded text that still says "Decision required"
- Kind: already-settled (opposed lens)
- Where:
  - OD:917-966 keeps the 13 December entry "for its reasoning", including **"Decision required."** at OD:933 and three alternatives at OD:944-954. It is settled by OD:841-881 and by `context/architect-disposition-2026-12-17-event-horizon.md:60-66`. D-2: "Events does not independently determine the legality … Distinguish the admissibility of a record from the legitimacy of the operation it describes". D-3: "Operational coordination … determines legitimate progression".
  - The same applies to the leakage entry's "last two" items and their three alternatives (OD:1489-1493, OD:1505-1529, "Recommendation. None on the last two"). The second alternative there (OD:1512-1516) is exactly what D-2/D-3 and `context/architect-direction-2026-12-18-event-horizon-reconciliation.md:84,93,97` chose.
- Why it matters: a live "Decision required" heading and "Recommendation: none" on a decided matter are the main way the worklist overstates its openness.
- Suggested next step: register it. Collapse both into pointers to OD:841, and leave the reasoning in git history (the page already does this for D-01 to D-16, OD:2055-2057).
- Overturned by: nothing in the record. These are pure dead weight.
- Registered? yes, as open text.

#### [SEVERITY: high] #80's three questions and native-distribution's six constraint questions are answered by ADR-0010 and the 18 December direction, and neither is registered
- Kind: already-settled (opposed lens)
- Where:
  - `docs/research/release-build-margin-2026-12.md:57-75` (Q1 margin), `:77-105` (Q2 cache), `:132-155` (Q3 macOS);
  - `docs/research/native-distribution-2026-12/README.md:541-575` (questions 1-6).
- What settles them:
  - **#80 Q3 and native-distribution question 1** ("Must a macOS user run without Java?"). "Option C" (`context/architect-direction-2026-12-18-native-distribution.md:88`). "native macOS GraalVM distribution is not a release requirement" (:97-98). Charter retires native entirely (:130-164). macOS keeps the jar, "Keep macOS, not gating" (:262). ADR-0010 is **Accepted** (`adr/0010:23-34`), decisions 1-2 (:109-124).
  - **#80 Q1** (margin), as far as native is concerned. "Do not invest additional engineering effort in … native-build timeout optimisation" (direction :112-114). The native leg that hit the limit no longer exists for Charter.
  - **#80 Q1/Q2, "who owns it: component or ecosystem practice?"** (release-build-margin :75, :105). ADR-0010 decision 5 says "how its JVM journey is qualified" and "how its release machinery changes" are "mechanics, not guarantees, and they stay with the component" (`adr/0010:138-143`).
  - **native-distribution questions 3, 5 and 6.** Publishing without a target is ADR-0010 D2 (:121-123). "When" is answered by "now" (Option C). Signing falls under "Do not invest … native signing, notarisation" (direction :113).
  - **native-distribution question 4** (the Events macOS lock) is conditional on "If a macOS native write service ships". Under Option C it is moot unless Events chooses native. That is a component mechanic (ADR-0010 D5).
- Why it matters: issue #82 and two research pages read as open while the Architect has accepted the guarantee and delegated the mechanics.
- Suggested next step: none in OD. Close or re-scope #82 with a pointer to ADR-0010 D5.
- Concessions:
  - #80 Q2's *property-versus-mechanism* point ("every release input built in-run or verified against a pin") is not addressed by ADR-0010. It survives as a Charter-local ADR-0079 matter, not a Wayfinder one.
  - The margin question in general ("any release build with a timeout", release-build-margin :159-160) also survives. It has no first consumer now that native is gone.
- Overturned by: a JVM release build that hits its timeout. That would be a first consumer for the margin question.
- Registered? no (neither research page appears in OD; grep for `0010`, `native-distribution` and `release-build` in OD returns nothing).

#### [SEVERITY: medium] ADR-0010's own five open questions are mostly answered inside ADR-0010 or its source record
- Kind: already-settled (opposed lens)
- Where: `adr/0010:210-237`.
  - Q3 "Supported OSes: named here or left to each component?" is answered by its own decision 1: "Each component's record states its platforms" (:116-117).
  - Q1 "What makes a JVM journey adequately qualified" is answered by decision 5: "how its JVM journey is qualified" is a component mechanic (:142). The consequence line (:175-176) concedes "each component judges its own qualification" until defined. Nothing requires the definition.
  - Q5 (macOS gating) follows from Q1. The two components are allowed to differ under D5. Charter's choice is on record ("Keep macOS, not gating", direction :262).
  - Q4 (Core D-5 "native first") is Core's own amendment, "Core cites it too" (direction :238). It is an action for Core, not a decision for Wayfinder.
  - Q2 (decision 3 for every service or only Charter): **concede**. It is a genuine scope question that the Architect accepted without answering.
- Suggested next step: Architect decision on Q2 only. Register Q1/Q5 as "component's, per D5".
- Overturned by: the Architect saying "qualified" must be an ecosystem-level definition. That would turn D5's delegation into a gap.
- Registered? no.

#### [SEVERITY: medium] The senses of "skill" are decided, and the residue belongs to Charter and Core
- Kind: already-settled (opposed lens)
- Where: OD:1047-1063, "Decided" with S1-S3; the source is `context/architect-answers-2026-12-19-senses-of-skill.md`, sections S1, S2 and S3 (headings at :43, :51, :60). The research questions are at `docs/research/senses-of-skill-2026-12/README.md:206-215`.
- The question: the entry sits under a "Referred" heading, and its only residue is spec-kitty-charter#807 and a referral to Core (OD:1057-1062), both owned by other repositories.
- Suggested next step: register it. Move it to "Settled earlier"; record the #807 and Core referral as outward actions, not open decisions.
- Overturned by: a Wayfinder-side constraint that #807 needs from the Architect (for example the `builtin:`/`cli:spec-kitty` rationale turning out to be architectural).
- Registered? yes (OD:1047), as decided but filed under "Referred".

#### [SEVERITY: medium] Front Door referrals 3, 4 and 5 have lapsed or been decided, and 1 and 2 have been answered in substance
- Kind: already-settled (opposed lens)
- Where: OD:1008-1014 (the table) and OD:1016-1085.
  - Referrals 3 and 4 are "Lapsed" (OD:1012-1013, :1043-1045, :1071-1072).
  - Referral 5 is "Decided" (OD:1076-1085). Its only residue is Open Packs #425's review.
  - Referral 2, "entering and resuming", is answered: "Recovering an existing undertaking is a separate concern, covered by rehydration" (`context/architect-answers-2026-12-18-front-door.md:72-73`). That is the distinction the referral asks to record.
  - Referral 1, orientation as a concept, has had its need tested: "The absence of a demonstrated need is a legitimate outcome" (`…front-door.md:81`). Trial E found "No difficulty appeared that a Receptionist would have resolved" (`research/operation-front-door-2026-12/evidence/trial-e-2026-12-19.md`, Findings). The modelling-restraint direction says "avoid introducing entities … solely to achieve conceptual completeness" (`context/architect-direction-2026-12-11-untangled-kitty-baseline.md:71`). A glossary sense row is not an architectural decision.
- Front Door design questions 4-6, 8 and 9 (`research/operation-front-door-2026-12/design.md:302-335`) are about the Receptionist, which lapsed, or belong to other owners (Core, doctrine, Open Packs). OD already excludes them (OD:999-1000).
- Suggested next step: register it. Drop the whole "Referred by Operation Front Door" section and keep one line: "orientation: glossary sense row, the Curator's call".
- Overturned by: a trial whose objective turns on architectural intent and shows contributors failing to find Wayfinder. Trial E names this as untested (Limits).
- Registered? yes, as a five-row referral table.

#### [SEVERITY: medium] Decision-point semantics: the third alternative and the admissibility question are already ruled
- Kind: already-settled (opposed lens)
- Where: OD:1539-1546 ("Whether a recorded decision by an actor without the authority is admissible as an event") and the alternative "Authority verified at admission" (OD:1584-1587).
- What settles it:
  - D-2: "Distinguish the admissibility of a record from the legitimacy of the operation it describes" (`context/architect-disposition-2026-12-17-event-horizon.md:62`);
  - "Events must not independently determine…" (`…event-horizon-reconciliation.md:84`);
  - "recording a decision is not granting authority" (OD:1534).
- What remains is the naming clash ("Decision Moment V1") and the representation of referral and exception records. Both are deferred by OD's own text: "Before the Events integration is taken up" (OD:1589-1590), and Events integration "remains deferred" (OD:778-779).
- Suggested next step: register it. Strike the admissibility question and keep the representation residue under the future Events undertaking.
- Overturned by: nothing for admissibility. The residue needs Events integration to be commissioned.
- Registered? yes (OD:1531).

#### [SEVERITY: medium] The representation rows in the legality table are deferred by Architect ruling, not open
- Kind: already-settled (opposed lens)
- Where: OD:903-905 and OD:907 (record-level semantics, progression/override/refusal representation, projection semantics, retirement of the incumbent), all marked "Open". Ruling 5 (`context/architect-rulings-2026-12-17-event-horizon-executable-lifecycles.md:57`): "Deferred to the definition-driven execution undertaking … concrete progression facts, override representations, and continuity and projection contracts". OD itself says they are "not left for anyone to settle piecemeal" (OD:894-895).
- Further:
  - Row 905 (projection) is narrowed by `…event-horizon-reconciliation.md:107,118`.
  - Row 909 (the rejection edge) is "a property of one lifecycle definition, not of the record" (OD:909). Under D-1 and D-4 (`disposition-2026-12-17:64-70`, no universal vocabulary) it is authored content, not architecture.
- Suggested next step: register it. Re-label these rows "Deferred by ruling 5 to the future undertaking", so the table does not read as seven live decisions.
- Concessions:
  - Row 906 (concurrency and delivery) is not named in ruling 5. It probably sits with "continuity contracts", but that is not certain.
  - Row 901 (lifecycle representation) is genuinely open, and is relayed as being in hand in Open Packs #412.
- Registered? yes.

#### [SEVERITY: medium] "What an assurance claim establishes": "Retain and say so" is what B2-1 and B2-2 already ruled
- Kind: already-settled (opposed lens)
- Where: OD:683-714. The recommendation is "Retain and say so now" (OD:707). The B2 rulings (`context/architect-rulings-2026-12-12-b2-b3.md:63,65`) say: "Do not claim isolation … where it is not implemented. Document the actual trust boundary." "Plain scoped bearer tokens are proportionate … No OAuth or identity-provider infrastructure is required." The third alternative, an authority model, needs the organisational capability, which is "recognised and not commissioned" (OD:1598-1601; `architecture/domain/organisational-domain.md:449-450`).
- Concession: B2 rules on Charter's own access, not on approver identity in work records. The analogy is strong, but it is not a ruling on that point.
- Suggested next step: Architect decision, as a one-line confirmation that B2's posture extends to assurance records.
- Overturned by: a consumer who needs verified approver identity (for example a regulated non-software consumer).
- Registered? yes (OD:683).

#### [SEVERITY: low] The reconciliation event's seven constraint questions are parked by the Architect's own selection
- Kind: already-settled (opposed lens)
- Where: `docs/research/reconciliation-event-2026-12/README.md:751-790`.
  - Q6 ("When to reopen") is answered by the selected option: "keep the design question open for when Core moves to Events 13. No new work." (`context/architect-direction-2026-12-18-reconciliation-research.md:89`).
  - Q7 (scope): "Do not generalise the implementation prematurely" (:77), together with ADR-0009 step 7 (`adr/0009:126-127`).
  - Q4 (who validates authority) is constrained by "The event ledger must not acquire responsibility for selecting the operationally correct outcome" (:75). The fold does not adjudicate, which leaves coordination.
  - Q5 (which arrangement declares convergence) duplicates OD "What operational history is authoritative for" (OD:263-271, "the arrangement names the witness") and "The separated arrangement is unobserved" (OD:1938-1940).
  - "Do not block Saving Grace or the current release sequence" (:83).
- Suggested next step: none until Core moves to Events 13. If it is registered at all, register it as one deferred line with that trigger.
- Concession: Q2 (may consumers act on a fold-chosen state) and Q3 (one record or two) are real and unanswered. They have no consumer before the trigger.
- Registered? no.

---

### B. Blocks nothing real: drop or mark deferred

#### [SEVERITY: medium] "Candidate answer recorded": six entries that the page itself says wait for a first consumer
- Kind: immaterial (opposed lens)
- Where: OD:115-119: "the decision is the Architect's to take when a first consumer depends on it". This covers six entries: OD:121, 155, 191, 227, 254 and 281.
- The argument:
  - None names a current consumer.
  - The first increment is Charter establishment and consultation (Q3, OD:791), and the 14 December referrals say none of what remains "holds up the first increment" (OD:1184-1186).
  - "No open decision holds up remediation or release work" (OD:41-43).
- Suggested next step: none. Keep them as Candidate, but present them as a backlog rather than as decisions.
- Concession: "How expectations from several contexts combine" (OD:191) is met by the establishment increment as soon as a starter arrangement is chosen. J2 ("Prefer explicit adoption", OD:545-548) and Q8 (OD:796) nearly settle its "what applies where nothing was selected" point, but not formally.
- Registered? yes.

#### [SEVERITY: medium] "Approval in Wayfinder beyond ADR-0001" is being answered by practice, but through a ruling that has no source record
- Kind: already-settled (opposed lens), with an honest exception
- Where: OD:968-990, which says "Every page of the reference is a draft. When the Architect begins to approve…" (OD:983-985). The Architect has begun:
  - ADR-0009 was Accepted with a `verified` stamp entered by the session on in-session confirmation (`context/architect-commission-2026-12-18-living-blueprint.md:214-232`);
  - ADR-0010 was Accepted the same way (`adr/0010:23-34`).
  - The unit (one record) and the act (a recorded in-session confirmation) are thus in use.
- Exception against my lens: ADR-0010 cites "the Architect's ruling of 18 December 2026, the lander's recorded confirmation is sufficient for ADR-0001 §2" (`adr/0010:33-34`). No source record in `docs/context/` holds that ruling (grep for "sufficient for ADR-0001" finds only ADR-0010). So the practice exists, but its authority is uncited. That is a **stale/inconsistent** finding, and the entry should stay open until the ruling is recorded.
- Suggested next step: register it. Record the 18 December ruling as a source record. Then OD's first and fourth points shrink to "per record, by recorded confirmation".
- Registered? yes (OD:968).

#### [SEVERITY: low] Open Door referrals 2 and 4 are not for now, or not for Wayfinder
- Kind: immaterial (opposed lens)
- Where:
  - Referral 2, role as a dimension: "When a consumer states a role with no profile; not now" (OD:1102, :1134-1135).
  - Referral 4: "For Open Packs" (OD:1104, :1165-1167). Its root, what a starter arrangement contains, is "already an open design question" under Q8 (OD:1163-1164).
  - Referral 1 recommends "conditions only, until a case needs" (OD:1120-1121): that is the status quo, and nothing needs deciding.
- Suggested next step: none, or route referral 4 to Open Packs as an issue there.
- Concession: referral 4's observation (a minimal preset tells an actor outside a recipe "nothing applies", OD:1153-1156) is a real usability defect. It is simply not Wayfinder's.
- Registered? yes.

#### [SEVERITY: low] The 14 December referrals 4, 4a (first two), 6, 8, 9, 10 and 11 are by their own text "not now", "a confirmation" or "about words"
- Kind: immaterial (opposed lens)
- Where:
  - Referral 4: "A confirmation of the reading … is enough. Any change of wording is Charter's" (OD:1435-1437).
  - Referral 4a, first two: "The first two are small and are about words" (OD:1501).
  - Referral 6: "Before any organisational capability is designed; not now" (OD:1200). That capability is not commissioned (`organisational-domain.md:449-450`).
  - Referrals 8 and 9: "Before a Creed is represented; not now" (OD:1202, :1734, :1778). The closeout already settled the reach of "mandatory" (OD:1772-1776).
  - Referral 10: "waits for the cartography and for a case" (OD:1816-1817).
  - Referral 11: "Only confirmation of the reading on actors" (OD:1873).
- Suggested next step: Architect decision, as one batch confirmation of 4 and 11, the only two that ask for anything now. Mark the rest deferred.
- Concession: referrals 1-3 (principle identity, relationship vocabulary, statement-level force) are the ones Charter's D.1 will meet (OD:1188-1189, :1274-1277). They are genuinely consequential, and I do not argue them away.
- Registered? yes.

#### [SEVERITY: low] "The default placement of coordination records" is a product decision that OD places outside the reference
- Kind: immaterial (opposed lens)
- Where: OD:655-681: "The default is a separate product decision" (:659); "Recommendation. None: the evidence does not choose" (:675); "release and support policy, which is outside this reference" (:678-679). Placement roles are logical, and both arrangements are supported (ADR-0005 Decision 4; OD:2013). Under ADR-0003, Wayfinder states guarantees, not product defaults (`adr/0003:85`, `:93-97`).
- Suggested next step: Operator decision, as a product decision recorded where the product records them.
- Overturned by: a guarantee that differs by default (for example if the separated arrangement could not meet history integrity). It is unobserved (OD:1938).
- Registered? yes.

---

### C. Duplicates: merge

#### [SEVERITY: medium] The same matters appear in three lists, one of which says "needs no architectural decision"
- Kind: already-settled (opposed lens), stale/inconsistent
- Where:
  - "Values, creeds and scores" under Left to solution design (OD:1992, under the heading "none needs an architectural decision first", OD:1960-1961) against referrals 8 and 9 and V-A/V-C (OD:1693, OD:1739, OD:517-518). V-A/V-C are explicitly "awaiting a revised conceptual assessment".
  - "How a role that a recipe asks for is bound to a holder" (OD:1990) against Open Door referral 2 (OD:1123) and leakage "Roles" (OD:1483-1485).
  - "Recursion and delegated fulfilment" (OD:1965-1968) against "nested Undertakings and delegated fulfilment" (OD:1952) against "delegated fulfilment" in the dependents of the accountable-party entry (OD:150).
  - "Objectives above Undertakings" (OD:1951) against referral 10 (OD:1782).
  - "Storage other than version control" (OD:1953) against UJ-14 (OD:1999-2000).
  - "Delivery into a native form is unexercised" (OD:1946-1950) against Front Door referral 4 (OD:1065-1072).
  - "What the actor does while waiting" (OD:1688-1691, which already says it is "not reopened here") against Refusal/lapse (OD:55-58).
  - D-C (OD:330) against statement-level force (OD:1355, where :1379-1380 says "This is the matter … left open on 12 December as D-C").
  - Open Door referral 3 (OD:1137) against statement-level force (OD:1147-1148, "decide with").
- Why it matters: the values/creeds pair is a real contradiction. The same matter is both "Architect" and "no architectural decision needed". The rest is counting the same item two or three times, which inflates the apparent openness.
- Suggested next step: register it. Keep each matter once, with the others as links. Resolve the values/creeds standing.
- Registered? yes, several times.

#### [SEVERITY: medium] "What the rulings of 14 December leave open" is an index of items held elsewhere
- Kind: already-settled (opposed lens)
- Where: OD:803-820 lists three items:
  - **the baseline**, the same matter as the Charter half of "The contracts Core adapts to" (OD:738-740, "where that contract is described") and narrowed by Q7 (OD:795);
  - **Core/Charter ownership**, settled by ADR-0007 (see A1);
  - **the domain proposals**, which the entry itself says "is under referred on 14 December 2026" (OD:820).
- Suggested next step: register it. Merge the baseline into "The contracts Core adapts to" and delete the rest.
- Registered? yes.

#### [SEVERITY: low] "A home for custody" is an experiment the Architect assigned, not a decision waiting
- Kind: already-settled (opposed lens)
- Where: OD:81-84: the answer of 12 December "leaves the question open for the first implementation to test". It is also recorded as settled at OD:2026 ("Both readings … stay Candidate, for the first implementation to test"). That makes it a duplicate of itself in two sections.
- Suggested next step: register it under "Settled earlier" only, with the test list.
- Registered? yes, twice.

---

### D. Items I could not argue away (concessions)

- **Recipes and binding governance (OD:620-653).** Partly narrowed:
  - the consumed definition stays distinguishable (`adr/0007:264-266`; `disposition-2026-12-17:66`, "Preserve the distinction between historical execution definitions and subsequently applicable governance");
  - N3 separates revision availability and adoption (OD:539-541);
  - enforcement is the consumer's (OD:646-648).
  - But "does running work stay on the recipe revision it began with" is still unanswered (`architecture/domain/guidance-collaborations.md:755-756`), and ADR-0007 executes those definitions.
  - **Concede: open and consequential.**
- **The contracts Core adapts to (OD:716-767), Charter half.** Whether the Charter service's design *is* the intended contract is unanswered, and First Contact depends on it. **Concede.**
- **Refusal and lapse residues (OD:55-58).** There is no consumer, but "how irreversible work is protected where nothing enforces exclusivity" is a guarantee question, not a mechanism. **Concede as low-urgency but real.**
- **Governance-provider unavailability (issue #83; proposal R-3, `proposal.md:327`).**
  - My strongest case is that ADR-0007 §3 already says "Whether an operation continues or refuses depends on the applicable obligation and on the operation" (`adr/0007:214`, and the delegate's confirmation at :226-228). That reads as per operation.
  - But ADR-0007's own "Not decided here" reserves D-3a explicitly (`adr/0007:416-417`).
  - **Concede: open, though the direction is implied.**
- **Principle identity, relationship vocabulary, statement-level force (OD:1228-1399).** **Concede: consequential**, because they come before Charter's D.1.
- **ADR-0008 is Proposed** (OD:913-915; `adr/0008` Status). Its substance is ruled (disposition D-1 to D-8, agreed design, D-1b), so acceptance is a formality, not an open architectural question. *Stated, not counted as a finding.*

---

### E. Against the premise that Wayfinder has "undermodelled domains"

Most apparent gaps are deliberate exclusions or deferrals, each with a ruling:

| Apparent gap | Why it is deliberate | Cite |
|---|---|---|
| Release engineering, CI, build topology, runners and timeouts (release-build-margin :29-31 "Wayfinder is silent") | Scope is intended guarantees, not implementations. ADR-0010 states the guarantee and assigns the mechanics to components. "Release and support policy … outside this reference" | `adr/0003:85,93-97`; `adr/0010:138-143`; OD:678-679 |
| Organisational authority, identity and delegation | "recognises a prospective capability. It does not commission a new service". "Broader organisational intelligence … outside the present scope". B2: no IdP is required | `organisational-domain.md:449-450`; `context/architect-direction-2026-12-09-organisational-domain.md:93`; `b2-b3.md:65` |
| Higher-level, portfolio and initiative coordination | "recognised and not commissioned, and it adds no box … until that cartography is done" | `architecture/domain/README.md:278-283` |
| Value realisation, rollout and follow-up | "Do not introduce a Value Realisation domain merely because these concerns lack an exclusive home" | `context/architect-response-2026-12-07-cartography-and-independent-lives.md:80` |
| Core, supporting or generic classification | "Defer Core/Supporting classifications" | same record :70; OD:2001-2002 |
| Orientation and onboarding as a domain | "The absence of a demonstrated need is a legitimate outcome" | `context/architect-answers-2026-12-18-front-door.md:81` |
| Reconciliation as a general capability | "Do not generalise the implementation prematurely" | `…reconciliation-research.md:77` |
| Entities and lifecycles for completeness | "avoid introducing entities, lifecycle mechanisms or governance machinery solely to achieve conceptual completeness" | `…untangled-kitty-baseline.md:71`; `domain/README.md:338-340` |
| Any software realisation before practice | ADR-0009: discover first; "Building software is not a mandatory conclusion"; step 7 is contextual | `adr/0009:111-138` |
| Technical contracts, identifiers, packaging and permissions | "Design choices … none needs an architectural decision first" | OD:1958-2002 |

**Where the premise survives (concession).**
1. **Lifecycle representation and the record of progression.** The domain is ruled but its contract is deferred. It is "undermodelled" by decision, but it is on the critical path of the future undertaking.
2. **Non-software consumers.** "Selection of the first dedicated non-software consumer" is open (OD:334). OD:833-834 points it at "D-14 under Left to solution design", **but that list has no such entry** (OD:1963-2002). The roadmap repeats the pointer (`roadmap.md:134-135`). That is a broken registration, not a deliberate exclusion.
3. **Value and creed representation.** The domain is recognised, and the representation contradicts itself between "Architect" and "solution design" (section C).

---

### Verdict

- The worklist overstates its openness. At least:
  - three sections are settled but still read as open: Core/Charter ownership (ADR-0007), D-L (Q4) and the pre-disposition legality text;
  - two sections are lapsed or decided but filed under "Referred": Front Door and the senses of skill;
  - nine matters are counted two or three times.
- Two recent bodies of research carry questions that the Architect has since answered or delegated (#80 and native distribution, through ADR-0010 D5 and Option C). The reconciliation event's questions are parked by its own trigger. None needs a new decision now. They need pointers.
- A mechanical reduction would remove roughly a quarter of OD's open entries without changing any decision. A reviewer can check this by comparing each item against the settling text cited above.
- What remains is genuinely consequential:
  - recipe revision in flight;
  - the Charter contract's standing;
  - principle identity, relationships and force (before D.1);
  - lifecycle representation;
  - #83 (D-3a);
  - ADR-0010's scope question;
  - the uncited approval ruling of 18 December;
  - the broken D-14 pointer.

### Lenses and directives applied

- Profile `randy-reducer` (`spec-kitty agent profile show randy-reducer`). Directives 001, 024 (locality: route residues to their owning repositories), 025, 030, 034 and 041.
- Tactics: semantic-compression boundary mapping (what must not change is the decided text), redundancy discovery, semantic consolidation, dead-weight elimination, and equivalence verification (each "settled" claim is paired with its settling quote).
- Also DIRECTIVE_056 (purpose before proxy: a question counts as open only if a guarantee depends on it). ADR-0001 (no approvals claimed or recommended as already given).
- `spec-kitty charter context --action review --json` returned mode "missing": Wayfinder has no `.kittify` charter, deliberately (front-door answers §5). Directives were taken from the profile.

### What I could not verify

- The "Architect's ruling of 18 December 2026" cited in `adr/0010:33-34`: no source record found.
- Whether Events #353 makes macOS gating (relayed only, `adr/0010:232-233`).
- Open Packs #412, Charter #807 and Charter's ADR-0079 amendment: not read. Statements about them are OD's or the research pages'.
- Trial E's full transcript: only the findings were read.
- Whether ruling 5's "continuity contracts" covers OD row 906 (concurrency and delivery).
