---
okf_version: "0.2"
title: "Operation Crossroads: the commission, its addendum and the dispositions, as relayed"
description: "The commission of Operation Crossroads, its addendum on remediation practices, and the Architect's dispositions of 21 December 2026, as the dispatcher relayed them."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, commission, crossroads, core, evolutionary-assessment, open-packs]
related:
  - research/operation-crossroads-2026-12
  - context/architect-handover-2026-12-21-keystone-consolidated
  - handbook/evolutionary-assessment
audience:
  - profile: architect
    guidance_text: Your commission, addendum and dispositions as they reached the research session, so that you can check the relay against what you gave.
  - profile: kitty-maintainer
    guidance_text: What the research was asked to do and not to do. It authorises no implementation and adds no release prerequisite.
---

# Operation Crossroads: the commission, its addendum and the dispositions, as relayed

The Custodian Lab dispatcher (`session_01E5wJU8baCXrqRPo7NdkXTY`) created the
research session (`session_01E5wJUA72XhdpTnRPYvHCqw`) on 21 December 2026 with
the commission and the addendum below, described as "verbatim from the
Operator". It relayed the dispositions later the same day by session message.
The research session did not receive any of the three first-hand and has not
compared them with a copy held elsewhere. They are kept here as relayed. This
page is not a source record and carries no authority of its own.

**How they are reproduced.** The wording is unchanged. The layout is adjusted
for Markdown: section titles are set in bold, list markers are made uniform and
blank lines are added between paragraphs.

**Standing.** The dispatcher's message describes the human as "the Operator
(the Architect when ruling on architecture)". The commission gives its own
authority as "Operator / Architect". Under the
[glossary](../../context/glossary.md#responsibility-and-authority), the
Operator's position confers no architectural authority by itself, and this
page does not settle in which role each text was given. It accepts no decision
record and changes no page of the reference.

## The dispatcher's timing instruction

The dispatcher's own words, giving what it calls the Operator's decision:

> Prepare now; assess after landing. Saving Grace (Core Mission core-consumes-only-01MA3P9W, branch feat/core-consumes-only; its session is session_01E5wJUABPU85K6coVE8B8GG) is in final closeout and NOT yet on Core main.
>
> - Do the baseline-independent work now.
> - Start the assessment of Core's implementation (§3–§6 below, as applied to Core) only once Saving Grace has merged to Core main. I'll tell you; you can also check.
> - Read feat/core-consumes-only meanwhile if useful, but the baseline is the merged revision on main.

## The commission

> Operation Crossroads
>
> Commission: Custodian Lab
>
> Authority: Operator / Architect
>
> Commencement: After Operation Saving Grace has landed on main
>
> Nature: Architectural research and evolutionary assessment
>
> **1. Objective**
>
> Determine which parts of the surviving Spec Kitty Core implementation warrant retention, adaptation, extraction, replacement or retirement.
>
> Compare two credible evolutionary paths:
>
> - Option A — Evolution: Adapt the surviving Core implementation towards the intended definition-driven execution and operational coordination architecture.
> - Option B — Selective reconstruction: Build a substantially smaller successor against the established domain and collaboration contracts, selectively recovering valuable implementation, intellectual material and verification assets.
>
> Neither option is presumed preferable.
>
> The assessment concerns prospective engineering value, architectural suitability, risk and opportunity cost. Historical investment is context, not justification for retention.
>
> **2. Preparation**
>
> Consult the current Wayfinder architectural reference and its applicable decisions.
>
> Recover and build upon:
>
> - Operation Saving Grace.
> - Operation Clockwork and its implementation archaeology.
> - Operation Keystone and its latest architectural dispositions.
> - Operation Event Horizon.
> - Operation Clear Bearings and Forward Bearings.
> - Existing evolutionary assessment guidance.
> - Relevant findings from False Dawn and Canary.
>
> Use the actual post-Saving Grace revision of Core as the implementation baseline.
>
> Distinguish the behaviour of released RC9, pre-remediation Core and the surviving implementation wherever consequential.
>
> Commission a research squad using the applicable specialist profiles and research procedures. Ensure the assessment includes credible arguments for both evolutionary paths.
>
> **3. Establish what survives**
>
> Investigate the actual capabilities and guarantees provided by the remaining Core implementation.
>
> Trace representative user journeys through the code rather than relying exclusively on documentation, directory names, class names or test counts.
>
> Account for:
>
> - CLI and native agent interaction capabilities.
> - Undertaking and Mission Type interpretation.
> - Execution and progression machinery.
> - Work-package lifecycles.
> - Work decomposition and dependency management.
> - Operational state and continuity.
> - Charter consumption.
> - Integration with the Events ledger.
> - Repository, workspace and worktree management.
> - Recovery, salvage and migration capabilities.
> - Product composition and distribution.
> - Useful verification and qualification infrastructure.
>
> Identify where genuinely generic capabilities exist and where behaviour remains specialised towards incumbent software-development methodology.
>
> **4. Account for recoverable capital**
>
> Assess intellectual and engineering capital independently of implementation placement.
>
> For each significant capability or asset, establish:
>
> - Its underlying purpose.
> - The guarantees that remain relevant.
> - Evidence of actual utility.
> - Its architectural fit.
> - Dependencies and coupling.
> - Prospective retention and adaptation costs.
> - The feasibility of extracting or independently reusing it.
> - The consequences of retirement.
>
> Consider production code, algorithms, contracts, domain knowledge, user journeys, test fixtures, behavioural tests, documentation and operational experience.
>
> Distinguish valuable verification assets from assertions that merely preserve incumbent implementation structures.
>
> Assign recommended evolutionary dispositions using Wayfinder's existing approach: retain, adapt, compose, extract, replace, introduce or retire.
>
> **5. Investigate three major architectural areas**
>
> **A. Definition-driven execution**
>
> Assess the surviving executor against the intended model of a generic, non-preconfigured execution loop.
>
> Undertaking definitions, steps, actions, guards, applicable governance and lifecycle transitions should be externally supplied according to their respective domain responsibilities.
>
> Investigate whether the existing FSM can economically be evolved towards that model, or whether its assumptions permeate the implementation too extensively.
>
> Use materially different valid undertaking definitions to examine genuine configurability.
>
> **B. Orchestration and coordination**
>
> Reconcile Clockwork's findings with the separate Orchestrator repository and the current architecture.
>
> Distinguish:
>
> - Operational execution.
> - Coordination of multiple performers and undertakings.
> - Delegated fulfilment and recursive undertaking composition.
> - Scheduling, dispatch and dependency management.
> - Agent-mediated coordination using native capabilities.
> - Opportunities for deterministic implementation.
>
> Investigate actual capability needs before selecting technologies.
>
> Existing external research concerning Kestra, Garrison, Muster and Studio may inform the assessment. Distinguish architectural reference, contractual interoperability and officially supported integration.
>
> A dedicated orchestration service is not a predetermined outcome.
>
> **C. Event integration**
>
> Assess Core's surviving interaction with Events against Event Horizon.
>
> Operational coordination decides transition legality. Events records facts and protects record-level integrity and continuity.
>
> Investigate:
>
> - Duplicated state and transition semantics.
> - Event emission and consumption.
> - Projection and reconstruction.
> - Reconciliation and exceptional state corrections.
> - Offline operation and continuity.
> - The value of existing integration machinery.
> - The smallest viable collaboration surface between independently useful systems.
>
> Identify which incumbent integration components can survive and which require redesign or retirement.
>
> **6. Compare the alternatives**
>
> Assess both paths against equivalent capabilities, user journeys and required guarantees.
>
> Consider:
>
> - Architectural coherence and domain autonomy.
> - Implementation effort and remaining uncertainty.
> - Migration and data continuity.
> - Behavioural assurance.
> - Maintenance and operational cost.
> - Time to usable capability.
> - Compatibility and adoption needs.
> - Risk of reproducing historical implementation assumptions.
> - Opportunity cost of maintaining transitional arrangements.
> - Reversibility and incremental delivery opportunities.
>
> Use small, isolated technical experiments where they would materially improve the quality of the decision.
>
> An experimental successor need not reproduce the incumbent system's complete feature set.
>
> Likewise, an adaptation experiment should demonstrate meaningful progress towards the intended architecture, rather than merely showing that the existing system can be modified.
>
> **7. Expected deliverables**
>
> Return a coherent Wayfinder research contribution containing:
>
> 1. An evidence-based description of the post-Saving Grace implementation.
>
> 2. A capability and recoverable-capital inventory.
>
> 3. Recommended evolutionary dispositions for significant assets.
>
> 4. A comparative assessment of Options A and B.
>
> 5. Findings on execution, orchestration and event integration.
>
> 6. Proposed sequencing and bounded qualification experiments.
>
> 7. A reasoned recommendation, including uncertainties and counterarguments.
>
> 8. Architectural decisions requiring the Architect's involvement.
>
> Include appropriate diagrams and references to actual implementation evidence.
>
> Commission architectural scrutiny and an editorial pass before presenting the recommendation.
>
> **8. Scope and authority**
>
> This undertaking establishes a basis for an architectural decision.
>
> Saving Grace's completion and the agreed 4.0.0 qualification journey remain separate from this research. The investigation establishes no additional release prerequisites.
>
> Implementation or architectural replacement requires a subsequent decision.
>
> Preserve the independent utility of Charter, Events, Open Packs and Doc Kitty. The subject of this assessment is primarily the surviving Core implementation and its collaboration with the wider ecosystem, not a proposal to rewrite that ecosystem.
>
> The intended outcome is the recovery and intelligent application of engineering capital, regardless of which implementation ultimately survives.

## The addendum

> Operation Crossroads — Commission addendum
>
> Subject: Reusable architectural remediation practices in Open Packs
>
> In addition to the existing evolutionary assessment, investigate the potential for expressing Capital-Preserving Remediation through reusable Open Packs artefacts.
>
> **1. Recover existing intellectual material**
>
> Before proposing new artefacts, investigate:
>
> - The current Open Packs repository and published catalogue.
> - Applicable Charter artefact contracts.
> - Existing procedures, tactics, templates, profiles, toolguides, skills and Mission Types.
> - Related open issues and ongoing authoring undertakings.
> - Existing architectural and evolutionary assessment guidance in Wayfinder.
>
> Assess the actual contents, intended purpose and applicability of the artefacts, rather than relying on their names.
>
> **2. Assess coverage**
>
> Consider the following areas of practice:
>
> - Capability archaeology.
> - Recovery of intellectual and engineering capital.
> - Comparative evolutionary assessment.
> - Assessment of architectural fitness and prospective value.
> - Preservation of meaningful behavioural guarantees.
> - Identification and removal of liability-producing mechanisms.
> - Selective retirement, extraction and reconstruction.
> - Migration and operational continuity.
> - Qualification of remediated systems.
>
> Determine which needs can already be satisfied through existing material, which warrant amendments or composition, and which represent genuine gaps.
>
> **3. Practise before formalising**
>
> Use the relevant existing artefacts during Crossroads itself.
>
> Record their demonstrated utility, shortcomings, contextual limitations and opportunities for improvement. This constitutes a practical application of the Agentic Reasoning Scaffold.
>
> Consider composing the resulting practices into a reusable architectural-remediation Mission Type or pack if the evidence supports doing so.
>
> A dedicated pack is a possible outcome, not a predetermined requirement.
>
> **4. Deliverables**
>
> Include in the Crossroads research return:
>
> - A referenced inventory of relevant Open Packs artefacts, including pack identifiers and versions.
> - A mapping between remediation needs and existing intellectual material.
> - Observations from actual application.
> - Recommendations to reuse, adapt, compose, introduce or retire relevant material.
> - Justified proposals for any genuinely missing artefacts.
>
> Route proposed authoring work to the Open Packs owners.
>
> Maintain the distinction between architectural research in Wayfinder, constructive operational guidance in Open Packs, contextual establishment through Charter, and execution support through Core.
>
> This addendum authorises investigation and recommendations. It does not authorise publishing new artefacts or introduce additional 4.0.0 release prerequisites.

## The Architect's dispositions of 21 December, as relayed

During preparation the research session sent the dispatcher three notes: that
the commission's order differs from the candidate sequence of Keystone D8,
which puts journey-derived definition semantics before the assessment of Core;
that two records disagreed on what a governed operation does when its provider
is unavailable; and that the term "Capital-Preserving Remediation" was defined
nowhere in the repositories read. It also reported that a Mission driven by the
Orchestrator is refused at acceptance on the released CLI, while Core's guide
called that journey supported
([orchestration](./orchestration.md)).

The dispatcher answered by session message, queued at 14:31 UTC on
21 December 2026, headed "Dispatcher relay. The Architect's dispositions on
your notes (21 Dec, to the dispatcher), verbatim". Two texts in it are quoted
as the Architect's. The remaining three items are the dispatcher's own summary.

**On the sequence (the dispatcher labels it "U1 (option B)"), quoted:**

> Incorporate the substance of U1 into the initial research activity of Crossroads. Recover the actual needs and minimum required definition semantics from representative undertaking journeys before assessing the incumbent executor against them. Use existing Keystone and Clockwork research rather than repeating completed work. The assessment must distinguish: Intended domain semantics. Legitimate specialised behaviour. Incidental implementation assumptions. Actual contractual and operational guarantees. Unresolved requirements. Do not redesign or implement the successor FSM during this assessment.

**On the term, quoted:**

> The interpretation is broadly correct. Capital-Preserving Remediation is a synthesis of existing evolutionary assessment, Hidden Treasure, Capability Archaeology, Preserve the Guarantee and related practices. Its distinguishing emphasis is that the system is not the asset; it is the current arrangement of assets. Recover and evaluate intellectual and engineering capital independently of that arrangement. This includes domain knowledge, contracts, implementation, algorithms, behavioural assurance, data, operational experience and reusable authored material. Apply the existing evolutionary dispositions to individual capabilities and assets: Retain. Adapt. Compose. Extract. Replace. Introduce. Retire. Compare coherent prospective arrangements rather than treating preservation and replacement as mutually exclusive choices. The fuller formulation is recorded in Common Ground. Investigate existing Open Packs material before proposing additional artefacts. This is not a request for a new methodology, domain model or compulsory assessment framework.

**The dispatcher's summary of three further dispositions, in its words:**

> Unavailable provider: 4.0 keeps #8334's behaviour as explicitly transitional; the discrepancy with D7 is recorded. List it as decided, not open.
>
> Orchestrator guide: Saving Grace corrects it in closeout (experimental/unqualified; the acceptance refusal recorded; review independence not weakened). Its future role belongs to your assessment.
>
> Crossroads stays conditional on Saving Grace landing for the Core-touching phase. Your U1 work isn't Core-baseline-dependent, so start it now.

### How the research session read them

These notes are the research session's, not the Architect's.

- **"U1"** is the name Keystone's research gives to journey-derived definition
  semantics
  ([Keystone research, section 17](../keystone-dispositions-2026-12/README.md#17-recommended-follow-up-undertakings-and-a-sequence)).
  The work is on
  [needs and minimum definition semantics](./needs-and-definition-semantics.md).
- **"The fuller formulation is recorded in Common Ground."** Wayfinder's
  [Common Ground catalogue](../common-ground/README.md) does not contain the term. It
  holds the component patterns
  [Preserve the Guarantee](../common-ground/patterns-and-anti-patterns.md#cg-pat-002-preserve-the-guarantee)
  and
  [Capability Archaeology](../common-ground/patterns-and-anti-patterns.md#cg-pat-006-capability-archaeology),
  both Candidate. A formulation was recorded in Wayfinder later the same day, as a
  research candidate for that catalogue: "synthesis of existing evolutionary assessment
  and intellectual-capital recovery. The system is the current arrangement of assets,
  not the asset itself. Preserve valuable domain understanding, contracts,
  implementation, practices and verification guarantees independently from their
  current arrangement. Recover existing Open Packs artefacts before proposing more;
  qualify usefulness against actual journey. No new methodology or bespoke artefact
  kind mandated"
  ([Crossroads and Saving Grace context](../../context/architect-handover-2026-12-21-crossroads-saving-grace.md), section 3,
  which that record marks as research candidates, not guidance).
- **"Compare coherent prospective arrangements rather than treating
  preservation and replacement as mutually exclusive choices."** The comparison
  is therefore made per capability and asset first. Options A and B are read as
  two arrangements of the same dispositions, and mixed arrangements are
  admissible.
- **"Do not redesign or implement the successor FSM during this assessment."**
  One experiment, a small scratch executor over three definitions, had already
  run its first phase when this arrived; the research session disclosed it to
  the dispatcher. It was held to its second, pre-registered phase and its
  notation is reported as evidence of what a definition must be able to say,
  not as a design ([experiments](./experiments.md)).
- **The unavailable provider.** The dispatcher's line is a summary. The Architect's
  disposition itself was recorded in Wayfinder the same day, confirmed first-hand:
  "Retain #8334's qualified behaviour for 4.0.0 as an explicitly transitional
  arrangement. Record the discrepancy against Keystone D7 and link the existing
  Wayfinder decision. Do not claim that continuing under `report` establishes
  governance adherence when required governance information could not be obtained. Do
  not introduce a fallback governance mechanism or additional release prerequisite."
  ([source record](../../context/architect-disposition-2026-12-21-unavailable-provider-transitional.md)).

## The Root Dispatcher's note of 21 December

A further message reached the research session at about 18:25 UTC on 21 December
2026, in its own conversation, headed "Root Dispatcher → Crossroads" and "From:
Wayfinder reconciliation, Op 01MACWECNXWFMSRZ57HXSTW22M". It is reproduced unchanged.

> Wayfinder now records Operation Crossroads on the roadmap (§8, "Operation Crossroads: the yardstick first"), marked Decided. It comes from the Crossroads/Saving Grace handover §1 and §4, confirmed by the Operator.
>
> 1. **U1 opens the work.** Recover needs, and the minimum expressive and execution semantics, from representative journeys before assessing what survives in Core. Historical Core is not the yardstick. ("U1" is K5's label, distinct from the research programme's urgency horizon U1.)
> 2. **Compare both options against the same understanding:** evolutionary adaptation and selective reconstruction. These are candidate steps 2–3 of D8's sequence. It is not a successor FSM design and gives no implementation authority.
> 3. **Crossroads waits for Saving Grace to land.** On 21 Dec, #8393 was open and unmerged at head a277de47. Confirm the landed revision when it lands.
> 4. **Assess the FSM–Events entanglement and what it means for 4.0 readiness,** as recommendations to the Operator. Wayfinder keeps these separate from the agreed 4.0.0 conditions and declares no gate.
> 5. **New Wayfinder direction that bears on the yardstick:**
>    - Work in flight keeps its recorded definition and the lifecycles it references. An authorised move to another definition is possible if integrity is preserved. Mechanisms are deferred; no migration framework or salvage automation.
>    - For executable assets, registration, adoption, trust, authorisation and execution are distinct. The outcomes unavailable, unauthorised, failed and passed are kept apart.
>    - Open for the Architect: who authorises moving running work, and where the consequences of a required guard that cannot run are declared (Keystone research Q11).
> 6. **Recover before proposing:** recover the existing Open Packs procedures, tactics, templates, profiles, toolguides and Mission Types before proposing any.
>
> Standing rule: whenever you need a decision, permission or guidance from the Operator, ask it with AskUserQuestion, never only in prose.

### How the research session read it

These notes are the research session's.

- **Read at its source after it landed.** When the note arrived, Wayfinder `main` was at
  `22d0b7f` and carried none of what the note describes. By 20:45 UTC `main` was at
  `bda2dd1` and did: the
  [roadmap section](../../plans/roadmap.md#operation-crossroads-the-yardstick-first), the
  [Crossroads and Saving Grace context](../../context/architect-handover-2026-12-21-crossroads-saving-grace.md)
  (sections 1 and 4 confirmed first-hand as the Architect's direction) and the
  [rulings on definition continuity, execution trust and API semantics](../../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md)
  (sections 2 to 5 confirmed first-hand). The research session read all three there, and
  the [needs page](./needs-and-definition-semantics.md#11-what-the-review-changed) cites
  them, not the note.
- **Item 4** adds a question to the commission's section 5C: what the entanglement of
  Core's state machine with Events means for readiness of 4.0, as recommendations to the
  Operator, apart from the agreed 4.0.0 conditions.
- **The standing rule** names a tool of the session's harness for putting a question to
  the Operator.

## The commission extension of 21 December, as relayed

The dispatcher relayed a further text by session message, queued at 20:44 UTC on
21 December 2026, headed "A commission EXTENSION from the Operator/Architect, 21 Dec,
'Prepared — execution on hold'. Verbatim". The research session did not receive it
first-hand. The relay ran the text together on few lines; the layout below restores
its headings and lists and changes no word.

> **Operation Crossroads — Commission Extension**
>
> **1. Preconditions**
>
> Extend the existing Operation Crossroads commission with an investigation into the operational viability of the ecosystem following Saving Grace. This investigation must not commence until: Saving Grace (Core #8393) has merged; the relevant follow-up PRs have merged; the latest landed versions of Core, Charter and Open Packs are available for qualification. Identify the outstanding follow-up dependencies with the responsible sessions before proceeding. Do not unnecessarily wait for unrelated development activities.
>
> **2. Establish the investigation baseline**
>
> Use the latest versions available at the time of execution of: Spec Kitty Core; Spec Kitty Charter; Open Packs. Where published releases lag behind the relevant landed implementation, build and install distributable artefacts from explicitly identified revisions. Record the exact component versions, commits, pack versions and contract versions used. The released RC9 instrument may remain in use for coordinating the investigation, but it is not the system being investigated. Keep the qualification environment isolated from existing operational sessions. Avoid editable installations, accidental PATH shadowing and silent substitution of older component versions. If the latest components cannot operate together, that is a finding.
>
> **3. Recover the intended capabilities**
>
> Consult the current consolidated architecture in Wayfinder, particularly the findings and decisions associated with: Saving Grace; Keystone; Clockwork; Event Horizon; Front Door; First Contact; Crossroads and U1; the existing A2 qualification evidence. Consult applicable Open Packs guidance and specialist profiles. Recover the intended consumer needs before assessing the incumbent implementation. Do not derive the requirements exclusively from what Core currently happens to support.
>
> **4. Qualify actual consumer journeys**
>
> Investigate the following representative journeys, using real, bounded undertakings where practical.
>
> - Acquisition and installation: a new consumer can acquire and install the ecosystem.
> - Charter provisioning: governance material can be registered and an activation established.
> - Governance consultation: agents can discover and retrieve applicable guidance for their work context.
> - Governed Op: an agent can commission, perform and conclude a governed operation.
> - Software-development Mission: an undertaking can progress through its supplied definition to acceptance.
> - Unfamiliar Mission Type: Core can execute a definition that does not reproduce its historical software-development methodology.
> - Interruption and recovery: work can be resumed with sufficient continuity.
> - State and awareness: recorded progress can be interpreted without competing semantic authorities.
> - Ungoverned execution: Core remains useful where governance has not been established.
> - Charter unavailability: behaviour is truthful, consistent with the applicable transitional decision, and does not fabricate governance.
> - Fresh dispatcher: a newly commissioned agent can discover and use the ecosystem without extensive operator coaching.
>
> The unfamiliar Mission Type must meaningfully differ from the incumbent software-development model. Changing its identifier alone is insufficient. Adapt the journeys where appropriate, and identify any additional journeys necessary to assess the intended capabilities.
>
> **5. Assess operational reality**
>
> For each journey, establish whether it: works independently; works with legitimate operator involvement; works only through manual compensation or workarounds; is blocked; has not been qualified. Distinguish between missing capabilities, implementation defects, distribution problems, inaccessible guidance, contract mismatches and architectural deficiencies. Successful commands, generated artefacts and passing CI checks are not by themselves evidence of a successful consumer journey. Preserve useful evidence without introducing consultation receipts or additional administrative machinery.
>
> **6. Reconcile with the existing Crossroads assessment**
>
> Use the operational findings to inform the existing assessment of: evolutionary adaptation of the surviving Core implementation; selective reconstruction of its execution capabilities; recovery of valuable intellectual and engineering capital; definition-driven execution; FSM and Events integration; undertaking coordination and orchestration. Both adaptation and reconstruction must be assessed against the same intended capabilities. Identify which implementation assets demonstrably provide value, rather than assuming that existing code deserves preservation.
>
> **7. Dogfooding recommendation**
>
> Assess whether the post-Saving Grace ecosystem is sufficiently usable to begin operating real development and coordination sessions against it. Recommend: which capabilities are ready for immediate internal use; which sessions could reasonably adopt the latest implementation; which deficiencies prevent adoption; which small, coherent remediation undertakings would unlock meaningful additional utility; whether continued reliance on RC9 remains justified. Consider progressive adoption on new commissions rather than indiscriminate migration of all existing sessions.
>
> **8. Expected return**
>
> Provide a consolidated assessment containing: 1. The qualified component composition. 2. An ecosystem capability and readiness map. 3. Observed consumer-journey outcomes. 4. Significant architectural and operational deficiencies. 5. The adaptation-versus-reconstruction recommendation. 6. A prioritised path towards a working ecosystem and 4.0.0. 7. A practical recommendation for internal dogfooding. 8. Outstanding decisions requiring the Architect or Operator. Distinguish proposed release blockers from subsequent improvements. Preserve the existing release allocation unless an observed deficiency warrants reconsideration.
>
> **9. Commission boundaries**
>
> This is an investigation and qualification undertaking. It does not authorise: a successor FSM implementation; a new orchestration service; an Events integration rewrite; compatibility machinery; additional governance mechanisms; bulk remediation or migration of existing sessions. Use existing instruments and guidance wherever appropriate. Challenge their suitability when the evidence warrants it. The objective is to determine what works, what is worth retaining, and the shortest coherent path towards a genuinely useful ecosystem. **We are qualifying a product, not defending an implementation.**

**The dispatcher's own notes on the dependencies**, which it calls not authoritative:

> DISPATCHER NOTES, the follow-up dependencies as I know them (verify them with the responsible sessions; the list is not authoritative):
> - Core #8393, Saving Grace (session_01E5wJUABPU85K6coVE8B8GG; lander session_01E5wJU8tSDcj5XFeug4UgvZ). It lands qualified on Charter rc.6, with an exact-version handshake.
> - Core #8401, the P0 nightly warm-up fix (session_01E5wJU99iUhzagvdTATMeaY). It lands after #8393.
> - The A2 follow-up (session_01E5wJUAKMgvbviGfm2Yk9Ej): Core adopts the Charter rc.7 client, moves the handshake to rc.7 and re-qualifies. Then core#8389 consumes requirement kinds in its own PR. The Operator calls both the minimum for rc10.
> - Charter (session_01E5wJUA2ZtsNhncFvrQmUSa): S1 (built-in pack registers ordinarily) is in implementation; S2 (composition without levels; schema 2.0; drg-fragment) waits for S1; an rc.8 is not yet requested. Open Packs S4 (adopting S2) follows Charter's release. Whether S1/S2 must land before you qualify is a judgment call; the extension says "latest landed", so ask me if it matters.
> - Open Packs v0.3.0 is released (pinned to Charter rc.7; requirement kinds declared; also on ghcr.io).
> - The ten Core P0 reproduction PRs wait until after #8393; they are not dependencies.
> This extension runs on hold until those land. Meanwhile, plan it, fold it into your existing briefs and evidence plan, and report the dependency check to me. Keep the existing Crossroads U1 and Core-assessment work going as before.

### How the research session read it

These notes are the research session's.

- **Two baselines.** The assessment of Core's implementation takes the revision at
  which Saving Grace lands. The extension's qualification takes "the latest versions
  available at the time of execution" of Core, Charter and Open Packs, after the
  follow-up pull requests. The record names both and says what changed between them.
- **On hold.** Nothing in the extension was run before its preconditions held. What
  was done meanwhile is planning
  ([operational viability](./operational-viability.md)).
- **The same yardstick.** The extension's section 3 asks for intended consumer needs
  before the implementation is assessed. That is the
  [needs page](./needs-and-definition-semantics.md), extended by the consumer journeys
  the extension lists.

## The Operator's instruction on the first findings, as relayed

Relayed by the Custodian Lab dispatcher on 21 December 2026 at 21:28 UTC, after the
research session had passed on its first observations of the merged Core. The
dispatcher's framing, then the Operator's words as the dispatcher gave them; the
ellipsis is in the relay.

> The Operator on your first B1 findings (21 Dec): the Core triage session […] files them as Core issues, consolidated by cause, citing your evidence. […] No fixes are commissioned, and nothing becomes an rc10 prerequisite automatically. His instruction to you, verbatim:
>
> "Treat the hard-coded acceptance conditions and step-specific file checks as evidence for Crossroads' assessment of the surviving execution machinery. Do not introduce further Mission Type or step-name special cases. Investigate recorded-definition integrity and execution continuity as substantive guarantees, rather than immediately proposing additional enforcement machinery. … Continue the full Crossroads investigation, including the representative consumer journeys, FSM–Events coupling, operational qualification and the comparison between evolutionary adaptation and selective reconstruction. The findings should inform the eventual RC10 and 4.0.0 scope decisions. They must not prematurely commit us to repairing the surviving implementation. Escalate any immediate data-loss or integrity risks that make experimental dogfooding unsafe. The objective remains to establish what is worth keeping, not to make every surviving component work regardless of its architectural suitability."

### How the research session read it

These notes are the research session's.

- **Findings are evidence, not a repair list.** The observations on the
  [surviving implementation](./surviving-implementation.md) are stated as observations.
  The record proposes no fix for them and no release condition.
- **Two guarantees to examine as such.** That work runs from the definition recorded
  with it, unchanged; and that an undertaking's position survives interruption. The
  record asks what each guarantee is, who relies on it and what holds it today, before
  any mechanism.
- **Escalation.** The session judged one case against the Operator's test, by its own
  run: losing the git-ignored run directory loses a Mission's position silently and
  loses no committed work. It reported that as not making dogfooding unsafe, with a
  working rule for resumed Missions. The run is kept under
  [probes](./probes/lead-checks/).

## The Operator's decision on the qualifying composition, as relayed

Relayed by the Custodian Lab dispatcher on 22 December 2026 at 06:01 UTC, "from Cloud Kitty,
confirmed by the Operator". The research session read the same decision at source in
[Core issue 8410](https://github.com/open-kitty/spec-kitty/issues/8410), opened under the
Operator's account on 21 December.

> Core #8410 (milestone M2) tracks the Core 4.0.0 governed Charter integration qualification. The Operator's decisions: the qualifying Charter release is the RC carrying charter#773 (S1, Charter #843, unreleased; likely rc.8), paired with Open Packs v0.3.0. rc.7 is not the baseline. Placing packs under the configuration root doesn't count as manual registration.
>
> Request: comment on #8410, pointing at any Crossroads operational qualification evidence that applies to the governed consumer journey, naming the exact composition each piece ran on (Charter service, client, Open Packs, platform). Evidence counts only for its composition. Don't start a parallel qualification; your extension's B2 run should use the #773 RC when it exists (Q2 provisioning by real registration). Footer on the comment.

### How the research session read it

These notes are the research session's.

- **It supersedes the session's own proposal** that the qualification would not wait for
  Charter's next changes. [The plan](./operational-viability.md#1-preconditions-checked-at-source)
  says so.
- **The assessment holds almost nothing that counts for that issue.** No Charter service
  was run on any composition. What bears on it is listed for the issue with the
  composition of each piece.
- **Nothing was started.** The extension still waits, now for a published Charter release
  candidate as well as for the two changes on Core.

## The Architect's disposition after Crossroads, as relayed

Relayed by the Custodian Lab dispatcher on 22 December 2026 at 06:22 UTC. This is the
dispatcher's summary, not the Architect's words; the research session has not read the
disposition at source.

> Dispatcher relay. The Architect's disposition after Crossroads (22 Dec): no further comparative executor experiments or parallel implementations. The direction remains definition-driven execution; adaptation or selective reconstruction is chosen where concrete findings warrant. Undertaking I, Charter lifecycle provision, starts now in a new Lab session; it will read your supplying-side page and comparison. Undertaking II, Core's receiving-side investigation, follows once Charter supplies an actual lifecycle contract. Your remaining architectural questions aren't prerequisites. Your extension (the operational qualification) stays as planned.

### How the research session read it

These notes are the research session's.

- **The order is the one this record recommended, taken by the Architect:** the supplying
  side first, the receiving side once there is an actual lifecycle contract to receive.
- **The experiments this record proposed for the receiving side are not to be run as
  proposed.** Q2 and Q4 on [the comparison page](./comparison.md#13-sequencing-and-bounded-experiments)
  were comparative experiments on the executor and are covered by "no further comparative
  executor experiments or parallel implementations". Q1, stating software delivery as a
  definition, is authored material; whether it is wanted, and by whom, is for the two
  undertakings to say.
- **The decisions this record listed for the Architect stay listed and are not
  prerequisites** for either undertaking.
- **Nothing in this record was changed in substance** after the disposition. Notes were
  added where a page would otherwise mislead.
