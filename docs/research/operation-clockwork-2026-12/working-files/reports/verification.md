# Verification report: Operation Clockwork record (README.md, external-systems.md, commission.md frontmatter and framing)

> **Working file, kept 21 December 2026 as written and not corrected.**
> Not reference. Where it differs from the pages of Operation
> Clockwork, the pages hold. See the [folder README](../README.md).

Reviewer: reviewer-renata profile loaded (`spec-kitty profiles show reviewer-renata`). Read-only; nothing in any repository was edited. Wayfinder working tree = main at cda6c10 (confirmed `git rev-parse cda6c10` = origin/main tip). Method: every double-quoted passage was extracted by script from the two long pages, normalised (line wraps, Markdown emphasis and link syntax, curly quotes) and searched case-sensitively past the first character in all of Wayfinder docs/**, the dispositions page, the Forward Bearings README/consolidated, and the Keystone note; external quotations were checked by hand against the clones with the cited lines.

## 0. Headline

No fabricated passage and no wrong commit hash was found. Every other quoted passage (about 100 distinct, plus the external ones) is verbatim. Findings that need correction (details in sections 2 to 5):

1. ALTERED (README s7, D8 row): "different execution instruments under one model" is presented in quotation marks; the commission says "through different execution instruments, under one conceptual model".
2. ALTERED (README s4.3, text after the four-row table): "use it without inheriting its semantics"; the commission says "without inheriting its workflow semantics".
3. ALTERED / NOT FOUND (external-systems, Muster, four-efforts table, False Dawn row): "a check that passes for the wrong reason" is not in Muster as written. Nearest: "making the check appear to pass for the wrong reason" (tests/a2a/auth-negative.test.ts:289) and "fails for the wrong reason" (kitty-specs/control-exit-semantics-01M8QDXZ/contracts/control-outcome.md:6). The row also gives no path:line.
4. ATTRIBUTION (README s4.1): "Scale changes the need, not the concern." is quoted exactly, but it is the domain hub's own bullet heading (architecture/domain/README.md:298), not wording of the 14 December direction; the direction's wording is "has a greater need for shared oversight, coordination, delegation and alignment" (context/architect-direction-2026-12-14-cartographers-compass.md:453). The hub marks the recognition Decided but gives this sentence no mark of its own.
5. STANDING (external-systems, Studio option 3 and Studio "It consumes..." area): the logical architecture's "it is not a new responsibility" and "Nothing is prescribed in between" are the page's *Candidate* reading (logical-architecture.md:209-220; operational-coordination.md:207-210 "are **Candidate**"), but the record states them as "The logical architecture holds that ..." with no mark. Only the 18 December sentence is Decided.
6. STANDING (README s4.2): the "Instances" and "Yes, and the domain wants it" lines lean on "Missions are recursive in intent", which is a Historical record (29 November, pre-reconciliation page, frontmatter tag historical-record). The row "May it be circular? ... Yes, and the domain wants it" presents it as present-tense domain intent; the current form (INV-08) is Candidate and says nothing on circular definitions.
7. FACT (README s5 table, Muster row; s5 "Two things about the set" [Verified]): "Published under Garrison's package scope" is not established. Only `package.json:2` name `@garrison-hq/muster` was read; external-systems "What was not established" says the package registry was not checked. "Share an origin" is an inference from a package scope, labelled [Verified].
8. FACT (external-systems, Muster): cited `examples/skprofile/agent-profile.schema.yaml:17,68,327` for "`context-sources`": line 68 is `agent_context_sources`; `context-sources` is at 327 (17 = `$id` spec-kitty.dev, correct). RC9 file has neither name.
9. INTERNAL (README s2): heading "What the dispatcher confirmed" sits over text that says "No answer had arrived". Heading overstates; commission.md links to it as "What came back".
10. INTERNAL (external-systems, Muster four-efforts table): the fourth effort is named "The Agentic Reasoning Scaffold (ADR-0009)", but the addendum (commission.md:83) says "the Agentic Learning Scaffold"; the dispatcher's "ADR-0009 (Agentic Reasoning Scaffold)" is a different input line (commission.md:107). The record silently equates them; README s2 asks the dispatcher only about ADR-0009.
11. SOURCE NOT IN RECORD (external-systems, Muster table, Second Nature row, and "What was not established"): "as the dispatcher describes that effort (practice by habit, not enforcement)" and "the dispatcher's one-line description of it": commission.md (as relayed) contains no description of Second Nature, only its name (line 82). Either another message exists that is not recorded, or the description is the session's.
12. NOT LOCATED (README s4.2, last bullet of Definitions): "The only text on one definition referring to another across packs is a Charter proposal recorded as relayed and unverified." I could not find that text in Wayfinder docs (searched: across packs, another pack, definitions refer, unverified). Needs a citation.
13. MINOR STANDING (README s4.4): the two Living Blueprint quotations ("The operator is the single point of relay and of consent"; "There is no durable coordination record ...") are labelled [Relayed] in their source (operation-living-blueprint-2026-12/README.md:193-195); the record gives them no label.
14. MINOR (README s4.2 "Unanswered since 1 December"): the design-sessions page (plans/design-sessions.md:27 banner "A record from before the reconciliation of 11 December") says only "The questions below stay as asked" (line 371). "Unanswered" is the record's inference, not the page's statement.
15. MINOR (README s8 Q3): 'The cartography of higher-level coordination "waits for ... a case that exercises it"'. Source (plans/open-decisions.md:2153): "Decision required now? No. It waits for the cartography and for a case that exercises it." The subject is the decision, and it waits for the cartography as well as a case; the record's sentence makes the cartography the thing that waits.
16. MINOR (README s10): "Not confirmed in a public record" is verbatim in the dispositions source-record header (context/architect-disposition-2026-12-20-forward-bearings.md, Standing note). The Forward Bearings research record says "Neither is confirmed in a public record" (README.md:200-201), about the dispositions and the 19 December answers; README s10 attaches the phrase to "the dispositions ... and the Forward Bearings record" jointly. The phrase is not used of the research record itself.

Everything else checked passes. Constraints (section 4) all pass.

## 1. Quotations checked

Result key: EXACT = verbatim within the allowed tolerances (also case-sensitive after the first character). "SRC/" = the extra sources I extracted to /tmp/claude-0/s/050426965370/scratchpad/w/src/ (disp.md = dispositions of 20 December on origin/research/operation-forward-bearings; fb-README.md and fb-consolidated.md = Forward Bearings; keystone.md = Keystone note at 64f2002da). Paths are relative to /home/user/wayfinder/docs/ unless SRC/. Where a generic phrase occurs on several pages only the first two hits are shown (the cited page is among the hits in every case I checked by hand: see section 2). Single-word entries (Missing, Instrument, supported, ...) are term mentions in scare quotes, not quoted passages.

| File | Section | First 8 words | Result | Source path:line |
|---|---|---|---|---|
| READ | 1. The commission and the unit of work | Clockwork | EXACT | research/README.md:81; changelog/README.md:16 |
| READ | 1. The commission and the unit of work | No activated directive set configured; using built-in catalog | EXACT | research/hidden-treasure/existing-capabilities-governance-and-events.md:166; research/operation-rosetta/probes/r4/ml1.json:1773 (+2) |
| READ | 1. The commission and the unit of work | Template set not selected in charter; fallback 'software-dev-default' | EXACT | research/operation-rosetta/probes/publishing/ctx-copyedit.json:10; research/operation-rosetta/probes/publishing/ctx-copyedit-firstload.txt:24 (+5) |
| READ | 2. The question as researched | Operation Clockwork | EXACT | research/README.md:81; changelog/README.md:16 |
| READ | 2. The question as researched | a research or documentation undertaking of this repository | EXACT | context/glossary.md:457 |
| READ | What the dispatcher confirmed | Discover the operational capability before its software realisation | EXACT | adr/0009-discover-the-operational-capability-before-its-software-realisation.md:2; adr/README.md:29 |
| READ | 3. Method, evidence standing and indep | the shared model family and commissioning session do | EXACT | SRC/fb-README.md:162; SRC/disp.md:220 |
| READ | 3. Method, evidence standing and indep | assess the actual relationship of the reviewer to | EXACT | SRC/fb-README.md:164; SRC/disp.md:220 |
| READ | 4.1 One model already spans the scales | Direct governed invocation and more elaborate coordination arrangements | EXACT | architecture/domain/work-packages-and-execution.md:58 |
| READ | 4.1 One model already spans the scales | of the number of actors or Work Packages | EXACT | architecture/domain/undertakings-and-coordination.md:77 |
| READ | 4.1 One model already spans the scales | Its size is not predefined. | EXACT | context/glossary.md:86 |
| READ | 4.1 One model already spans the scales | Objective, Undertaking and Work Package are then three | EXACT | architecture/domain/undertakings-and-coordination.md:93 |
| READ | 4.1 One model already spans the scales | Scale changes the need, not the concern. | EXACT | architecture/domain/README.md:298 |
| READ | 4.1 One model already spans the scales | are independently variable characteristics of an arrangement | EXACT | architecture/domain/undertakings-and-coordination.md:202 |
| READ | 4.1 One model already spans the scales | Heavy orchestration can be administratively light. | EXACT | research/untangled-kitty/untangled-kitty-reconciliation.md:130; architecture/domain/undertakings-and-coordination.md:221 (+1) |
| READ | 4.1 One model already spans the scales | One Objective may motivate several Undertakings | EXACT | research/untangled-kitty/untangled-kitty-reconciliation.md:583; architecture/domain/undertakings-and-coordination.md:86 |
| READ | 4.1 One model already spans the scales | is decided here | EXACT | architecture/domain/operational-coordination.md:195; architecture/domain/strategic-coordination.md:175 |
| READ | 4.1 One model already spans the scales | A Work Package may delegate its fulfilment to | EXACT | architecture/invariants.md:186 |
| READ | 4.1 One model already spans the scales | There is no special entity, nesting depth or | EXACT | architecture/invariants.md:188 |
| READ | 4.1 One model already spans the scales | is evidence for the delegating Work Package. It | EXACT | architecture/invariants.md:189 |
| READ | 4.1 One model already spans the scales | an additional problem-space concern | EXACT | plans/open-decisions.md:2122; architecture/domain/strategic-coordination.md:89 (+3) |
| READ | 4.1 One model already spans the scales | Do not assume a fixed goal-to-Mission mapping or | EXACT | architecture/domain/README.md:295; context/architect-direction-2026-12-14-cartographers-compass.md:447 |
| READ | 4.1 One model already spans the scales | Recursive composition and independently progressing undertakings are preserved. | EXACT | architecture/domain/README.md:296 |
| READ | 4.1 One model already spans the scales | terminology, information ownership, commissioning semantics and oversight mechanisms | EXACT | plans/open-decisions.md:2138; architecture/domain/README.md:307 (+1) |
| READ | 4.1 One model already spans the scales | Coordination establishes no follow-on Undertaking | EXACT | architecture/domain/operational-coordination.md:231 |
| READ | 4.1 One model already spans the scales | one definition-driven lifecycle undertaking | EXACT | SRC/disp.md:188; SRC/keystone.md:722 |
| READ | 4.1 One model already spans the scales | Missing | EXACT | plans/open-decisions.md:154; plans/research-programme.md:68 (+173) |
| READ | 4.1 One model already spans the scales | Objectives above Undertakings | EXACT | plans/open-decisions.md:2149; research/first-assembly/5-synthesis.md:256 (+1) |
| READ | 4.1 One model already spans the scales | Objectives above Undertakings; nested Undertakings and delegated fulfilment | EXACT | plans/open-decisions.md:2302; research/first-assembly/5-synthesis.md:1050 |
| READ | 4.2 Two kinds of recursion, kept apart | Missions are recursive in intent | EXACT | research/founding-solution-architecture/coordination-semantics.md:232 |
| READ | 4.2 Two kinds of recursion, kept apart | The recursive mechanics are identical at every level. | EXACT | research/founding-solution-architecture/coordination-semantics.md:239 |
| READ | 4.2 Two kinds of recursion, kept apart | is not in a source record | EXACT | architecture/invariants.md:182 |
| READ | 4.2 Two kinds of recursion, kept apart | How the outcome is weighed, and how cycles | EXACT | architecture/acceptance-scenarios.md:62 |
| READ | 4.2 Two kinds of recursion, kept apart | How many parents may a child have, and | EXACT | plans/design-sessions.md:386 |
| READ | 4.2 Two kinds of recursion, kept apart | Mission Types specify or reference executable lifecycle definitions. | EXACT | plans/open-decisions.md:181; research/governance-responsibility-transfer-2026-12/proposal.md:325 (+3) |
| READ | 4.2 Two kinds of recursion, kept apart | Lifecycle definitions may constitute independently reusable intellectual material. | EXACT | adr/0008-operational-coordination-decides-transitions-and-events-records-them.md:182; architecture/candidate-realisations.md:128 (+1) |
| READ | 4.2 Two kinds of recursion, kept apart | Operational coordination must obtain a sufficiently complete executable | EXACT | adr/0008-operational-coordination-decides-transitions-and-events-records-them.md:188; architecture/domain/operational-coordination.md:156 (+1) |
| READ | 4.2 Two kinds of recursion, kept apart | composed from several | EXACT | architecture/domain/charter-domain.md:564; architecture/domain/undertakings-and-coordination.md:238 |
| READ | 4.2 Two kinds of recursion, kept apart | must obtain a sufficiently complete executable definition | EXACT | adr/0008-operational-coordination-decides-transitions-and-events-records-them.md:188; architecture/domain/operational-coordination.md:157 (+1) |
| READ | 4.2 Two kinds of recursion, kept apart | Capability is not authority. Being able to start | EXACT | handbook/delegating-to-specialists.md:72; architecture/domain/work-packages-and-execution.md:553 |
| READ | 4.2 Two kinds of recursion, kept apart | Mission-level progression and Work Package progression | EXACT | adr/0008-operational-coordination-decides-transitions-and-events-records-them.md:183; architecture/candidate-realisations.md:129 (+1) |
| READ | 4.2 Two kinds of recursion, kept apart | no special entity | EXACT | research/founding-solution-architecture/coordination-semantics.md:297; research/operation-rosetta/r1-governance-topology.md:205 (+4) |
| READ | 4.2 Two kinds of recursion, kept apart | A Work Package may be fulfilled through a | EXACT | research/operation-parallax-2026-12/b-adversarial-review.md:796; architecture/domain/operational-coordination.md:89 (+1) |
| READ | 4.2 Two kinds of recursion, kept apart | whether a Work Package fulfilled through a further | EXACT | plans/open-decisions.md:2316 |
| READ | 4.2 Two kinds of recursion, kept apart | An Undertaking requires a commitment to an Objective. | EXACT | research/untangled-kitty/untangled-kitty-critical-review.md:964 |
| READ | 4.2 Two kinds of recursion, kept apart | A dispatcher that hands the whole of an | EXACT | handbook/delegating-to-specialists.md:122; architecture/domain/work-packages-and-execution.md:559 |
| READ | 4.3 "Execution instrument" is not a te | Instrument | EXACT | research/README.md:81; research/architectural-coherence/e-delegation-and-experience.md:213 (+60) |
| READ | 4.3 "Execution instrument" is not a te | governs how work is done in that environment, | EXACT | context/glossary.md:164 |
| READ | 4.3 "Execution instrument" is not a te | Whatever provides a capability: software, an existing arrangement, | EXACT | context/glossary.md:377 |
| READ | 4.3 "Execution instrument" is not a te | State machines are candidate mechanisms for operational coordination, | EXACT | adr/0005-problem-space-direction-and-authority-over-meanings.md:110; context/architect-disposition-2026-12-11-hidden-treasure.md:59 |
| READ | 4.3 "Execution instrument" is not a te | Existing tools, external services, human practices, configuration and | EXACT | architecture/domain/README.md:418 |
| READ | 4.3 "Execution instrument" is not a te | Who works where, and how many at once, | EXACT | architecture/domain/placement-and-lifetimes.md:87 |
| READ | 4.3 "Execution instrument" is not a te | Existing tools, external services … are equally legitimate | EXACT | architecture/domain/README.md:418 |
| READ | 4.3 "Execution instrument" is not a te | is decided here | EXACT | architecture/domain/operational-coordination.md:195; architecture/domain/strategic-coordination.md:175 |
| READ | 4.3 "Execution instrument" is not a te | against the definition and the authority that apply | EXACT | architecture/domain/operational-coordination.md:195 |
| READ | 4.3 "Execution instrument" is not a te | State vocabulary belongs to the authored lifecycle definition | EXACT | adr/0008-operational-coordination-decides-transitions-and-events-records-them.md:221; architecture/domain/operational-coordination.md:159 (+1) |
| READ | 4.3 "Execution instrument" is not a te | What a performer reports is evidence. It is | EXACT | architecture/domain/operational-coordination.md:104 |
| READ | 4.3 "Execution instrument" is not a te | The Charter service is authoritative | EXACT | plans/charter-integration-dependencies.md:234; plans/open-decisions.md:2385 (+11) |
| READ | 4.3 "Execution instrument" is not a te | without presupposing compulsory mediation by a dedicated orchestration | EXACT | adr/0009-discover-the-operational-capability-before-its-software-realisation.md:143; context/architect-commission-2026-12-18-living-blueprint.md:90 |
| READ | 4.3 "Execution instrument" is not a te | a component owns | EXACT | README.md:80; plans/open-decisions.md:1204 (+18) |
| READ | 4.4 What the reference does not say | An actor, not a session. | EXACT | research/clear-deck/glossary-as-at-173498b.md:297; context/glossary.md:163 |
| READ | 4.4 What the reference does not say | The operator is the single point of relay | EXACT | research/operation-living-blueprint-2026-12/README.md:193; handbook/discover-before-building.md:326 |
| READ | 4.4 What the reference does not say | There is no durable coordination record beyond pull | EXACT | research/operation-living-blueprint-2026-12/README.md:194 |
| READ | 4.4 What the reference does not say | The actual coordination needs are to be investigated | EXACT | research/operation-living-blueprint-2026-12/README.md:221 |
| READ | 4.4 What the reference does not say | Responsibilities must earn their existence through the work | EXACT | architecture/logical-architecture.md:97; context/architect-disposition-2026-12-11-clear-deck.md:145 |
| READ | 4.5 A worked case: this Operation | stays responsible for it; the specialist performs an | EXACT | handbook/delegating-to-specialists.md:123; architecture/domain/work-packages-and-execution.md:560 |
| READ | 4.5 A worked case: this Operation | how a performer organises its own activity inside | EXACT | research/first-assembly/1-governed-operation.md:137; architecture/domain/work-packages-and-execution.md:156 |
| READ | 5. The four external systems, in short | A community-built UI may independently consume Charter and | EXACT | architecture/logical-architecture.md:209; context/architect-direction-2026-12-18-event-horizon-reconciliation.md:101 |
| READ | 6. Implications for the domain model | no special entity per organisational level | EXACT | research/founding-solution-architecture/coordination-semantics.md:297; research/operation-rosetta/r1-governance-topology.md:205 (+2) |
| READ | 6. Implications for the domain model | Do not assume … mandatory hierarchical decomposition | EXACT | architecture/domain/README.md:295; context/architect-direction-2026-12-14-cartographers-compass.md:264 |
| READ | 7. Reconciliation with Operation Keyst | with named acyclicity rules | EXACT | SRC/keystone.md:354 |
| READ | 7. Reconciliation with Operation Keyst | what every non-Core consumer must learn outside the | EXACT | SRC/keystone.md:627 |
| READ | 7. Reconciliation with Operation Keyst | unpublished Core conventions | EXACT | SRC/keystone.md:287 |
| READ | 7. Reconciliation with Operation Keyst | imply work packages, lanes and the commit gate | EXACT | SRC/keystone.md:288 |
| READ | 7. Reconciliation with Operation Keyst | Not confirmed in a public record | EXACT | adr/0011-product-composition-provisioning-and-the-core-4-0-0-boundary.md:41; adr/0010-a-qualified-jvm-journey-on-every-supported-os-native-distribution-optional.md:48 (+9) |
| READ | 7. Reconciliation with Operation Keyst | No large new implementation programme is required. | EXACT | SRC/fb-README.md:92; SRC/disp.md:90 |
| READ | 7. Reconciliation with Operation Keyst | The present objective remains completing Saving Grace and | EXACT | SRC/disp.md:92 |
| READ | 7. Reconciliation with Operation Keyst | The proposed fixes to shipped-artefact qualification should be | EXACT | SRC/fb-README.md:94; SRC/disp.md:208 |
| READ | 7. Reconciliation with Operation Keyst | Do not introduce a compulsory Charter activation merely | EXACT | SRC/disp.md:216 |
| READ | 7. Reconciliation with Operation Keyst | Reframe them as one definition-driven lifecycle undertaking against | EXACT | SRC/disp.md:188 |
| READ | 7. Reconciliation with Operation Keyst | one environment, about two days and one coordinating | EXACT | research/operation-living-blueprint-2026-12/README.md:256 |
| READ | 8. Open questions for the Architect | Recursion and delegated fulfilment | EXACT | plans/open-decisions.md:2316 |
| READ | 8. Open questions for the Architect | waits for … a case that exercises it | EXACT | plans/open-decisions.md:2153 |
| READ | 8. Open questions for the Architect | a sufficiently complete executable definition | EXACT | plans/roadmap.md:391; adr/0008-operational-coordination-decides-transitions-and-events-records-them.md:188 (+2) |
| READ | 8. Open questions for the Architect | Charter and the event ledger | EXACT | adr/0008-operational-coordination-decides-transitions-and-events-records-them.md:92; architecture/logical-architecture.md:210 (+3) |
| READ | 8. Open questions for the Architect | Operation | EXACT | README.md:43; plans/discussion-agenda.md:8 (+414) |
| READ | 8. Open questions for the Architect | a research or documentation undertaking of this repository | EXACT | context/glossary.md:457 |
| READ | 10. Limits | Not confirmed in a public record | EXACT | adr/0011-product-composition-provisioning-and-the-core-4-0-0-boundary.md:41; adr/0010-a-qualified-jvm-journey-on-every-supported-os-native-distribution-optional.md:48 (+9) |
| READ | 10. Limits | Research for discussion, not a decision. | EXACT | SRC/keystone.md:24 |
| exte | Using it without inheriting its workfl | generated duplicate state machines | EXACT | plans/open-decisions.md:167; research/operation-event-horizon/consequences.md:57 (+3) |
| exte | Options | interpret and execute transitions | EXACT | adr/0008-operational-coordination-decides-transitions-and-events-records-them.md:193; architecture/domain/operational-coordination.md:138 (+1) |
| exte | Options | the authored lifecycle definition | EXACT | plans/open-decisions.md:165; adr/0008-operational-coordination-decides-transitions-and-events-records-them.md:221 (+3) |
| exte | Studio | Studio | EXACT | research/README.md:81 |
| exte | The separation the addendum describes | the UI allows users to initiate operational actions | EXACT | architecture/logical-architecture.md:271; context/architect-direction-2026-12-18-event-horizon-reconciliation.md:114 |
| exte | The separation the addendum describes | Mission Status | EXACT | research/first-assembly/1-governed-operation.md:463; research/operation-event-horizon/probes/agent-trials.md:40 (+14) |
| exte | What model a consumer would inherit | Neither Charter, Core nor Events owns a mandatory | EXACT | adr/0008-operational-coordination-decides-transitions-and-events-records-them.md:223; architecture/domain/operational-coordination.md:160 (+1) |
| exte | What model a consumer would inherit | open identifiers rather than a mandatory global lane | EXACT | adr/0008-operational-coordination-decides-transitions-and-events-records-them.md:226; architecture/domain/operational-coordination.md:139 (+2) |
| exte | Options | A community-built UI may independently consume Charter and | EXACT | architecture/logical-architecture.md:209; context/architect-direction-2026-12-18-event-horizon-reconciliation.md:101 |
| exte | Options | Supported | EXACT | plans/charter-integration-dependencies.md:92; plans/open-decisions.md:199 (+163) |
| exte | Options | is not a new responsibility | EXACT | architecture/logical-architecture.md:218 |

Quotations with no Wayfinder/Forward Bearings/Keystone source (relayed commission, external sources, own phrases):

| File | Section | First 8 words | Result | Source path:line |
|---|---|---|---|---|
| README | Short answer; s2 | Composed recursively / How the intended domain describes and executes ... | EXACT (edge capital) | commission.md:58-61 (relayed text; checked only for agreement with commission.md, not against origin) |
| README | Short answer, s4.3, s6 | Execution instrument / execution instrument | EXACT | commission.md:67 "possible optional execution instrument" |
| README | s2 | ADR-0009 (Agentic Reasoning Scaffold) | EXACT | commission.md:107; see inconsistency 10 |
| README | s4.2 | separates recursively composing undertaking instances from recursively invoking executable definitions | EXACT | commission.md:70-72 |
| README | s4.2 | may be intentional and terminating | EXACT | kestra-core FlowService.java:884-892 (see external table) |
| README | s4.2 | a definition referring to a definition | own phrase, not a quotation of a source | none needed |
| README | s4.2 | research the sub-question | illustrative string, no source claimed | none |
| README | s4.3 | use it without inheriting its semantics | ALTERED | commission.md:67-68: "without inheriting its workflow semantics" |
| README | s4.5 | Is 'Mission or work package' a property of the work, or of the point of view? | EXACT (nested quote style only) | plans/design-sessions.md:169 (question 1.2) |
| README | s5, s8 | supported external instrument | EXACT | commission.md:91 |
| README | s7 | different execution instruments under one model | ALTERED | commission.md:60-61 "through different execution instruments, under one conceptual model"; not in Keystone |
| README | s1 | No activated directive set configured; using built-in catalog default | EXACT (prefix; source continues "(38 directives).") | `spec-kitty charter context --action research` Diagnostics line |
| README | s1 | Template set not selected in charter; fallback 'software-dev-default' applied. | EXACT | same command output |
| external | Nesting | allows nested workflows but forbids recursive references | EXACT | commission.md:69-70 |
| external | Nesting | Recursive flows are not supported. A flow cannot call itself ... fan-out. | EXACT | kestra-docs src/contents/docs/05.workflow-components/10.subflows/index.md:25 (cited :26, within tolerance) |
| external | Nesting | Recursive call to flow | EXACT | kestra-core core/.../validations/validator/FlowValidator.java:96 |
| external | Nesting | Cyclic flow dependency detected: %s. Saving this flow would create an execution loop. | EXACT | core/.../services/FlowService.java:931 |
| external | Nesting | Only edges that fire unconditionally are counted | EXACT | FlowService.java:884 (javadoc 880-892) |
| external | Nesting | may be intentional and terminating, and this cannot decide whether the condition ever goes false | EXACT | FlowService.java:886-888 |
| external | Nesting | Each `Subflow` task or Flow trigger in a chain adds one level of depth ... with a warning | EXACT | 08.architecture/02.server-components/01.executor/index.md:97 |
| external | Using it | The Executor is the only component that creates or updates executions. | EXACT | executor/index.md:31 |
| external | Using it | The waiting execution is stored in the database and survives restarts. | EXACT | 05.workflow-components/23.approvals/index.md:141 |
| external | Using it | ensuring each job runs at least once | EXACT | 10.administrator-guide/server-lifecycle/index.md:44 |
| external | Using it | could our domain use it without inheriting its workflow semantics | EXACT | commission.md:67-68 |
| external | Garrison | event-driven orchestrator for AI agent subprocesses | EXACT | garrison README.md:24 (cited `README.md`) |
| external | Garrison | Built alongside other work by one person. Production use at your own risk. | EXACT | README.md:40-41 |
| external | Garrison | The specs are reusable; the code is not particularly abstracted for reuse. | EXACT | RATIONALE.md:250 |
| external | Garrison table | thesis, not yet validated | EXACT | RATIONALE.md:68 (the "Note (post-M2.3)" at :70 says the thesis status stands) |
| external | Garrison | Independent performer lifetimes | EXACT (capital edge) | commission.md:74-75 |
| external | Garrison | FORBIDDEN by construction ... coordination happens through Postgres + MemPalace | EXACT | ARCHITECTURE.md:118-120 |
| external | Muster | a conformance harness for the agent-file stack | EXACT | muster README.md:10-11 |
| external | Muster | schema conformance against a SHA-pinned upstream schema; ... (static-only) | EXACT | README.md:48 |
| external | Muster | No network, no flakiness, same bytes every time | EXACT | blog/muster-1.0.0.md:35 |
| external | Muster | Never a compulsory gate | EXACT (capital edge) | commission.md:84 |
| external | Muster table | a check that passes for the wrong reason | ALTERED / NOT FOUND | see headline 3 |
| external | Studio | Import the existing code base | EXACT | `git log` of studio (single root commit 485ba73, no parent) |
| external | Studio | Shared Spec Kitty mission screens (Lit web components) for the dashboard and Kitty Desktop. | EXACT | README.md:3 (cited 1-3) |
| external | Studio | No I/O: no fetch, XHR, WebSocket, Tauri API or browser storage. Hosts own fetching, routing and refresh. | EXACT | README.md:61 |
| external | Studio | Inline eslint-disable comments are ignored (noInlineConfig), so there is no in-source escape hatch. | EXACT | eslint.no-io.config.mjs:12 and :174 |
| external | Studio | any write path | EXACT as a fragment | packages/mission-shell/README.md:184 and kitty-specs/mission-shell-01M50D2J/spec.md:30,269 (C-008: the *shell's* scope boundary; the record says "the contract it reads ... is out of its scope", a slight shift) |
| external | Studio | based on the charter and the doctrine packs loaded | EXACT | kitty-specs/missions-and-pipeline-screens-01M40SKZ/spec.md:404-405 (cited 405-411) |
| external | Studio | so the later dynamic pipeline needs no screen change | EXACT | eslint.data-driven.config.mjs:2 |
| external | Studio | must not dictate our undertaking model | EXACT | commission.md:88 |

## 2. Standing

Checked and matching the source's own mark: s4.1 bullets (WPE:57-59 Decided; undertakings-and-coordination:70-77 Decided, Decision 1; glossary:86 Decided; "three meanings of one act" unmarked page text; table row 1 Decided: undertakings-and-coordination:196-202 section opens "**Decided**"; row 2 Candidate: :86; row 3 Candidate INV-08, invariants.md:179 and "left to solution design" :184 plus plans/open-decisions.md:2316-2318); higher-level coordination recognised on 14 December Decided (domain README:282-283); s4.2 D-1b, D-1, "must obtain a sufficiently complete executable definition" Decided (op-coord:126-160); AS-03 Candidate (acceptance-scenarios.md:28 "All ten are Candidate"); dispatcher sentence Candidate (WPE:561); "composed from several" page text inside a Decided section (undertakings-and-coordination:235-239); s4.3 table: "is decided here" / "against the definition and the authority that apply" Decided (op-coord:195-196, 180 Decided clarification); state vocabulary Decided (op-coord:155-157); INV-03 is Decided (invariants.md:109); ADR-0009 is Accepted (adr 0009 Status, doc_status active on main) and the record says only "recommends" / "provisionally": fine; ADR-0005 quote; UCap-20 "Missing" (capabilities-and-realisations.md:107); "execution instrument" does not occur (`git grep -i "execution instrument" cda6c10` returns nothing); "Instrument" in the Operator sense (glossary:164; ways-of-working:294).

Mismatches (in addition to headline items 4, 5, 6, 13, 14, 15):

| Record text | Source's own standing | Correction |
|---|---|---|
| s4.1 "The one sentence on scale. 'Scale changes the need, not the concern.' (On the domain hub, from the direction of 14 December 2026.)" | Hub bullet heading, page text; the direction (cartographers-compass.md:451-453) has the scaling scenario but not this sentence | Say "the domain hub's summary of" the direction, and mark it page text |
| s4.2 Instances bullet 1 / Definitions table "Yes, and the domain wants it" | Historical record (coordination-semantics.md tags historical-record; confirmed 29 Nov) | Say "the earlier, confirmed form" (the record does in the bullet) and avoid "the domain wants it" or cite INV-08 Candidate |
| external Studio "The logical architecture holds that an interface 'is not a new responsibility' and prescribes nothing between" | Candidate (logical-architecture.md:209-212, op-coord:207-210) | add "(Candidate)" |
| s4.4 Living Blueprint lines | [Relayed] in source | add "relayed" |

s4.4 absence claims (no statement on scheduling/activation, capacity, durable state, performer lifetime; "execution instrument"): confirmed for scheduling and capacity (grep of architecture, adr, handbook, plans; only unrelated uses). Caveat on claim 7: the reference does carry lifetimes of places, undertakings and contributions ("Things that end separately", placement-and-lifetimes.md:204-218) and the phrase "independent lifetimes" (placement-and-lifetimes.md:113, candidate-realisations.md:299); none concerns performers, so the claim stands as worded. The delegate's search terms are not committed, so the full list of ten could not be reproduced; I spot-checked 1, 3, 4, 5, 7 only.

README s7 Keystone D1 to D13 (keystone.md:615-630): rows D1, D2, D4, D5, D7, D8, D12, D13 describe the decision as Keystone words it (D1 drops the word "Charter" in "intended Charter contract", D12 drops "Wayfinder's candidate combination rules" in favour of "how expectations from several contexts combine": paraphrases, not quotations, and faithful). Quoted fragments "with named acyclicity rules" (D5), "what every non-Core consumer must learn outside the contract" (D7 why-column), "unpublished Core conventions" and "imply work packages, lanes and the commit gate" (K13, keystone.md:287-288; source reads "Step ids imply ...") are EXACT. "D3, D6, D9, D10, D11 None found" is the record's judgement. "One label to raise": Keystone D8 reads "R-1: ..." with "Wayfinder roadmap §8" (keystone.md:628); roadmap.md:428 R-1 is "Ratify Core #8039's re-scoped release gate" and roadmap.md:371 section 8 is "A future undertaking: definition-driven transition execution"; Forward Bearings consolidated.md:92 "the lifecycle transfer (R-1)": all confirmed. Keystone's own "Research for discussion, not a decision." confirmed (keystone.md:24). Keystone head `64f2002da` and file path confirmed.

README s4.3 table "Because" cells: each quote EXACT; marks: row 2 **Decided** correct; row 3 **Decided** correct (op-coord:155-157); rows with INV-03 (Decided in source), "Charter service is authoritative" (several Wayfinder pages incl. adr/0006:76, direction of 1 December), ADR-0009 quote (adr 0009:143-145) and "a component owns" (plans/open-decisions.md:2327-2329, "Technical contracts ... A component owns them" under Left to solution design) carry no mark in the record, which is acceptable under the table's own "reasoning aid" framing. "keeps its own state names" row quotes a Decided passage and says Decided.

Dispositions of 20 December (disp.md): all seven quoted passages EXACT; sections cited (9 for independence, 2, 8, 9, 7) correct. "one definition-driven lifecycle undertaking": the dispositions say it of #338-#340 (s7); README s4.1 uses it as an example of a "larger effort"; fine.

## 3. Factual claims

All re-verified unless listed under "could not check".

| Claim | Result |
|---|---|
| Pinned revisions (5 hashes and dates) | All five hashes and commit dates match `git log -1`: kestra docs 78519d72... 2026-12-18; kestra cdbbec35... 2026-12-18; garrison 6f21ab1b... 2026-06-13; muster 06df647a... 2026-12-07; studio 485ba73b... 2026-12-07 |
| "Clockwork" not in Wayfinder main tree, any case | Confirmed (`git grep -il clockwork cda6c10` empty); also empty on all 23 remote branches, on Open Packs main + the 3 named branches, Charter main + 2 named branches (local clones) |
| "22 other remote branches" | 24 lines in `git branch -r` = HEAD alias + main + 22 others. Correct. The six PR heads (93, 96, 97, 100, 101, 102) are all open PRs per `gh api` and their branches exist |
| Open Packs main 780a158; Charter main 2a2fba2; Keystone head 64f2002da | Confirmed |
| Op id file exists | kitty-ops/01MA9GECEV600GF20GQ9K382WN.jsonl present (untracked), profile architect-alphonso, started 2026-12-20T10:37:33Z |
| CLI 4.0.0rc9 | Confirmed (`spec-kitty --version`) |
| Muster package name | `@garrison-hq/muster` at package.json:2 confirmed; "published" not established (headline 7) |
| Muster Apache-2.0, built with Spec Kitty 3.2.5 | LICENSE Apache; .kittify/metadata.yaml:6 `version: 3.2.5` |
| Muster pinned to two commits in code; no override | schema.ts:55,60 (two commits ebfbaddd..., c425bc18...), :69-75 throws on unknown commit or digest |
| RC9 schema differs from Muster's | RC9 file 7,946 bytes; `$id` https://spec-kitty.ai/...; no `context-sources` (nor `agent_context_sources`). Muster copy: `$id` spec-kitty.dev (line 17), `context-sources` (327), 9,518 bytes. Line 68 mislabelled (headline 8) |
| Studio: one commit; "studio" absent from tracked files | HEAD is a root commit (no parent) "Import the existing code base"; `git grep -il studio` and `git ls-files | grep -ic studio` both 0. Note the clone is shallow (all five clones are), so "one commit" holds for the default-branch tip only (no parent object), not for other refs |
| Studio licence conflict | README.md:640-642 AGPL-3.0-or-later; LICENSE Apache; package.json:4 and Cargo.toml:7 Apache-2.0. Confirmed |
| Studio contract lists | 9 lanes (StatusLane.yaml), 5 phases (MissionPhase.yaml), 5 lifecycle statuses (LifecycleStatus.yaml), 2 review verdicts (ReviewVerdict.yaml). PIN.json: spec-kitty sha 805e122d..., committerDate 2026-10-08. Confirmed |
| Garrison AGPL-3.0; docs CC-BY-4.0; one fresh process per run; bypassPermissions | LICENSE GNU AGPL v3; LICENSE-DOCS "Attribution 4.0 International"; spawn.go:1026 `--no-session-persistence`, :1032 `bypassPermissions`; migration line 111 trigger with pg_notify. "about two months": migrations 2026-04-21 to HEAD 2026-06-13 |
| Kestra source lines | All cited lines hold the content (section 1 table); Apache-2.0 LICENSE; 18 states listed in 17.states/index.md:21-38 |
| Delegate-cited Kestra doc paths | All 13 cited doc paths and ExecutableUtils.java exist; contents of the [Delegate] items not re-read |
| PR #51 | Exists, merged 2026-12-14, title "Replace adviser designations and remove the unrecorded positioning reference" |
| Absolute links | f84231d... is the tip of origin/research/operation-forward-bearings and holds docs/context/architect-disposition-2026-12-20-forward-bearings.md; both `blob/main/...` pages exist on origin/main (coordination-semantics.md has "## Recursive composition" at line 225) |
| "Open pull requests ... ", "unmerged branch" | research/operation-forward-bearings is not an ancestor of origin/main |

Could not check: contents of the [Delegate] items beyond the spot checks above (Kestra flow/execution definitions, Garrison supervisor behaviour, Muster rubric tags, Studio intents table); "the Op's routing advice named a model" and the briefs/delegate conduct (self-attested); that Keystone "predates the addendum"; issues and pull requests of the four GitHub repositories "by GitHub's search" (GraphQL blocked; REST only, I did not run searches); other branches of Open Packs/Charter (local clones hold only the named ones); `kestra.io` reachability; the 7 December and 11 December dispatcher context for the Second Nature description (headline 11).

## 4. Constraints

All pass:
- `doc_status: draft` on README.md, external-systems.md, commission.md (and debrief.md); no page marked active; no `verified:` key anywhere; no ADR marked Accepted by this change (the only "Accepted" word is in the commission's quoted instruction, and the word "accepted" in README line 43 and the D12 row); working-tree diff outside the new directory touches only docs/changelog/README.md, docs/research/README.md, site/src/navigation.mjs, plus new changelog page and the Op file.
- No model identifier or model name in the three files. The words "Claude Code" (external-systems:204, a product description of Garrison) and the file name `m2_1_claude_invocation.sql` (external-systems:221) are not model names; "model" appears only in the general sense, and "Op's routing advice named a model" (README:142) names none. If the rule is read as "no Anthropic product tokens" those two would need a look.
- No personal names. Designations use "[the navigator]" (precedent: operation-event-horizon/commission.md:29,125) and "the Architect"/"the Operator". Profile ids (architect-alphonso, researcher-robbie) are profile names. Nothing from Git metadata (author names) appears.
- Relative links: all 55 resolve to existing files; every #fragment resolves to a heading by GitHub-style slug (script; includes `#43-execution-instrument-is-not-a-term-of-the-reference`, `#what-the-dispatcher-confirmed`, `#what-was-not-established`, `#session-6-recursion`, `#left-to-solution-design`, `#inv-08-...`).
- Absolute github.com/open-kitty/wayfinder links: the three blob links verified (section 3); the PR link verified.
- No recommendation presented as an accepted decision: README s5 and s6 say "no recommendation"/"none is proposed for decision"; the Options tables use "Sound", "Hard to sustain", "Excluded by the addendum" as assessments inside tables headed "No row below is a recommendation". Low-level tension: "Sound"/"Hard to sustain" read as verdicts. Not a constraint breach.

## 5. Internal consistency

- Cross-references: "section 4.3", "section 4.2", "section 4.5", "section 9", "section 7", "question Q2", "question Q10", "C3", "C4", "C7 ... section 4.3" all point at what they say. "the first tension below" (s4.2, "Capability is not authority" bullet) is ambiguous: the next paragraph is titled "A tension already in the reference" and there is also the earlier third bullet that states a tension; suggest "the tension below".
- Counts: "22 other remote branches" correct; "six delegates" = inventory + four researchers + opposed reviewer (s3 table) correct; "six pieces of work" matches; "Four corrections" = four bullets and four table rows; seven Garrison aspects = seven addendum aspects; "Four of them [dispositions]" = four bullets; Q1 to Q10 = ten; 18 Kestra states ("about eighteen") correct; "four things" the dispatcher was asked = four listed; "three hand-downs" matches three bullet acts (Operator to Lab, dispatcher to session, session to delegates). "three sharper distinctions" (Short answer) is not mapped to three bullets: five bullets precede the corrections list; suggest naming them.
- Short answer vs body: "none of the four ... is a candidate implementation of any responsibility of ours": s5 table relationship 3 reads Hard to sustain / Hard to sustain / Excluded / Hard to sustain: consistent. "Nothing found here calls for a decision before Core 4.0.0": consistent with Q intro. "The reference has statements on the first three and is silent on the fourth": consistent with s4.3 and s4.4 (caveat above).
- Section 9 "Dissent" is "Pending", yet the README frontmatter/related and s3 table already refer to "the opposed reviewer"; s9 must be completed before the record is ready. s4.3 and s10 refer to "the review report" as a working file.
- README s5 "Where the addendum's description needed correcting" for Studio "Its intents are interface requests, not operational actions": supported by [Delegate] only.
