---
title: Architect's answers in the Wayfinder charter discussion
description: Questions put to the Architect from 2026-12-03 on a Spec Kitty charter for Wayfinder, with the answers as given. Recorded from 3 to 5 December 2026; nothing here adopts a charter.
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, charter]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-direction-2026-12-03-charter-proposal
---

# Architect's answers in the Wayfinder charter discussion

The agent session that proposed a charter for Wayfinder (pull request
[#7](https://github.com/open-kitty/wayfinder/pull/7)) is interviewing the
Architect about Wayfinder's intended ways of working. The Architect set the
rules for the discussion
([direction](./architect-direction-2026-12-03-charter-proposal.md), section 5).
These include: "Do not treat agreement with an individual recommendation as
adoption of the entire Charter."

The questions are summarised. The answers are the Architect's words, or the
option the Architect chose. The page is extended as the discussion proceeds.
It is a source record and is not edited to track later decisions. On the Architect's instruction of
7 December 2026 ([pull request #8](https://github.com/open-kitty/wayfinder/pull/8#issuecomment-7492597079)),
advisers' designations are replaced by neutral phrases in square brackets; the
images are kept unchanged. **No charter is adopted by any answer here.**

> [!NOTE]
> **Closed** (note added on 28 December 2026). The last entry is of 5
> December 2026; nothing has been added since.

| # | Date | Question | Answer |
|---|---|---|---|
| 1 | 2026-12-03 | Should `AGENTS.md` point to the charter, or should the charter sit beneath `AGENTS.md`? | "1gebts should point to charter, yes." The agent read this as "`AGENTS.md` should point to the charter"; the Architect confirmed: "you read correctly." |
| 2 | 2026-12-04 | Should Wayfinder have a Spec Kitty charter now: (a) adopt one now, (b) settle the ways of working now and activate later through the Charter service, or (c) keep only `AGENTS.md` and `CONTRIBUTING.md`? | Chosen option (b): "let's go for (b). Even without the CLI, the charter service is usable, correct? If so, agents operating on the wayfarer repository can be directed to read the activated governance/charter packs." |
| 3 | 2026-12-04 | What happens to the `.kittify/` files in PR #7: (a) split them out and keep them as evidence, (b) keep them and merge after ratification, or (c) remove them? | Chosen option (a), in these words: "Preserve the exact proposed configuration as research evidence, outside any operational configuration paths. Retain its provenance and the relevant tool and pack versions. Remove the operational ".kittify/" configuration from PR #7. We are not deferring adoption of these particular files; we are establishing our intended ways of working independently of their technical representation." |
| 4 | 2026-12-04 | Where should the agreed ways of working live until Charter can carry them: (a) a page under `docs/operations/`, ratified with the ADR-0001 act and pointed to by `AGENTS.md`, (b) an ADR, or (c) extensions to `AGENTS.md` and `CONTRIBUTING.md`? | Chosen option (a); see the direction given with answer 4 below. |
| 5 | 2026-12-04 | Evidence kept apart from intent: every claim names its source; a source's statement is kept apart from the conclusion drawn from it; facts are extracted before they are interpreted. Should these apply (a) on every page, (b) not beyond the existing rule to cite and mark evidence, or (c) on research and evidence pages only? | Chosen option (c), research and evidence pages only (the agent's recommendation). |
| 6 | 2026-12-04 | Decisions with their reasons: (a) adopt the shipped general practice with ADR-0003 §6 overriding its tactic, (b) rely on the existing conventions and reference them from the ways-of-working page, or (c) extend existing practice in a named direction without the shipped tactic? | "Option B, with a limited extension from C." See the direction given with answer 6 below. |
| 7 | 2026-12-05 | Testing claims before deciding: (a) list dialectic research, premortem, intent-and-risk-first review and adversarial squads as available methods, used at judgement when consequential, (b) rely on the handbook's challenge step and the `needs:dialectic` label, or (c) expect independent review for agent-authored changes to architectural knowledge pages? | "Option A, with an expectation of proportionate independent scrutiny for consequential architectural work." See the direction given with answer 7 below. |
| 8 | 2026-12-05 | How contributors handle terms: (a) DIRECTIVE_032 as written (state interpretations and wait for confirmation), (b) proportionate: state the interpretation of consequential or ambiguous terms visibly and proceed, ask first only when a misreading would be costly or the term is owned by another component, follow the glossary style, and raise drift rather than fix it silently, or (c) rely on the existing glossary and the rule on component-owned terms? | "Option B." |
| 9 | 2026-12-05 | Domain modelling methods: (a) adopt the DDD paradigm with strategic domain classification and context-mapping classification as available methods, (b) adopt no paradigm, with ADR-0003's views and the handbook governing and the methods available as references, or (c) adopt strategic DDD as shared vocabulary only, excluding tactical patterns, with classifications marked as proposals? | "Option C." See the direction given with answer 9 below. |
| 10 | 2026-12-05 | Writing for a reader: (a) adopt DIRECTIVE_047 and the plain-language styleguide as shipped, including the audience metadata and personas, (b) adopt the practice without the mechanism, or (c) add no prose guidance? | "Option A." See the direction given with answer 10 below. |
| 11 | 2026-12-05 | One home per concept: (a) adopt DIRECTIVE_044 as shipped (canonical tools; consolidate split concepts), (b) keep CONTRIBUTING step 5 and add consolidation, using Wayfinder's own templates with no tool mandate, or (c) keep CONTRIBUTING step 5 only? | "Option B." See the direction given with answer 11 below. |
| 12 | 2026-12-05 | Changes and merges: (a) agents merge only on the Architect's explicit instruction, (b) any authorised human maintainer may instruct a merge, with the Architect's instruction needed only for content carrying an approval marker, or (c) leave merging to the ruleset? | "Option B." See the direction given with answer 12 below. |
| 13 | 2026-12-05 | Governed Ops and Spec Kitty process for agents in Wayfinder: (a) adopt DIRECTIVE_053, (b) require no execution harness, trace work through pull requests and records, and commit no harness records, or (c) leave it unstated? | "Option B, with refinement." See the direction given with answer 13 below. |
| 14 | 2026-12-05 | Signing and attributing agent commits: (a) agent-authored commits identify themselves, with signing optional, (b) adopt DIRECTIVE_029 (agents never sign), (c) require signed commits on `main`, or (d) say nothing? | "Option A, with refinement." See the direction given with answer 14 below. |
| 15 | 2026-12-05 | Participants and roles: how can an agent or newcomer tell who an authorised human maintainer is: (a) repository permissions decide, (b) the repository governance page names them, or (c) the Architect is the only one for now? | "Option B, with refinement." See the direction given with answer 15 below. |

## Direction given with answer 3

> Regarding Charter accessibility:
>
> - Charter should be independently consumable without Core or its CLI.
> - A participant should be able to discover and understand applicable governance without adopting a particular execution harness.
> - AGENTS.md should eventually direct participants towards the applicable Charter.
> - Until that capability is available, retain sufficient repository-local guidance for contributors to work effectively.
>
> A hosted Charter service is a possible deployment arrangement, not a prerequisite for the conceptual design.

## Direction given with answer 4

> Option A.
>
> Establish the agreed ways of working under "docs/operations/", using the existing approval mechanism. AGENTS.md should direct contributors to that page.
>
> This is an independently useful arrangement, not merely a temporary workaround.
>
> Once the Charter service supports accessible guidance consumption and suitable client provisioning, we can compose a Charter that faithfully represents our adopted ways of working.
>
> The existing ratified guidance can serve as a reference case for evaluating Charter's expressiveness, composition capabilities and consumption experience.
>
> Any gaps discovered during that transition should inform Charter's development rather than force Wayfinder to compromise its intended practices.
>
> Once the transition is explicitly approved, the operations page can become a reference to the applicable Charter, avoiding two independently maintained sources of governance.

## Direction given with answer 6

> Option B, with a limited extension from C.
>
> Retain the existing decision-recording conventions and reference them from the ways-of-working page. Do not adopt the shipped tactic or introduce an override for it.
>
> Contributors should exercise judgement within their delegated authority. Material judgement calls, assumptions, deviations and trade-offs should be made visible in the relevant artefact or pull request, where doing so helps others understand, evaluate or maintain the result.
>
> Do not require exhaustive recording of routine decisions or introduce additional administrative artefacts solely for this purpose.
>
> Recording a decision does not confer authority to make it.

## Direction given with answer 7

> Option A, with an expectation of proportionate independent scrutiny for consequential architectural work.
>
> Retain the four methods as available practices, not prescribed procedural steps or an exhaustive catalogue.
>
> Contributors are expected to challenge assumptions, consider counterexamples, seek contradictory evidence, and exercise independent judgement. Select the appropriate methods according to uncertainty, consequences, complexity and the cost of being wrong.
>
> Independent scrutiny is particularly desirable for consequential architectural proposals, interpretations and research conclusions. Routine editorial work does not warrant the same treatment.
>
> Distinguish challenging a proposed decision from verifying that an established decision has been recorded faithfully.
>
> Review findings are contributions to judgement, not acts of ratification. Reviewers may identify concerns, challenge reasoning and suggest alternatives, but do not acquire architectural decision authority through their assignment.
>
> The purpose is intellectual rigour and constructive collaboration, not procedural completion.

## Direction given with answer 9

> Option C.
>
> Adopt strategic Domain-Driven Design as a shared modelling vocabulary and a source of useful modelling techniques, rather than as a prescribed methodology.
>
> Retain the distinction between domain decomposition, bounded contexts and logical architecture established by ADR-0003.
>
> Strategic domain classification and context-mapping patterns are available techniques. Contributors may propose classifications where these aid understanding, but should not force the model into predefined categories or present unratified classifications as established architecture.
>
> Distinguish the classification of subdomains from the identification and design of bounded contexts.
>
> Tactical DDD patterns are outside the scope of this adoption. Their applicability to individual components is a separate design consideration.
>
> Start from the problem. Use the vocabulary and techniques to improve our understanding, not to constrain what we are permitted to discover.
>
> Other modelling approaches remain available where they provide useful complementary perspectives.

## Direction given with answer 10

> Option A.
>
> Adopt audience-oriented writing and the plain-language styleguide, including the audience metadata and persona mechanism.
>
> I see value in making intended audiences machine-readable, both for knowledge consumption and for editorial guidance.
>
> Establish a small, meaningful collection of audience personas reflecting Wayfinder's actual readership. Distinguish audience personas from contributor and agent profiles.
>
> Plain language means writing clearly at the intended reader's level. It does not mean sacrificing precision, removing necessary technical terminology, or assuming every reader is a beginner.
>
> Retain established domain terminology and use the glossary to support understanding.
>
> The purpose of audience metadata is to make knowledge more accessible and useful. Its presence alone is not evidence that a document serves its intended audience.

## Direction given with answer 11

> Option B.
>
> Retain the existing one-authoritative-home principle and encourage contributors to identify and resolve competing sources of authority.
>
> Use established Wayfinder templates where applicable, without mandating a particular tool or CLI.
>
> Distinguish duplication of authority from legitimate representation. Quotations, summaries, source records, indexes, generated projections and audience-specific explanations are not inherently duplicates.
>
> Preserve provenance and historical evidence. Consolidation must not destroy information, erase decision history or silently resolve substantive disagreements.
>
> Where consolidation requires a decision beyond the contributor's delegated authority, raise the matter rather than resolving it unilaterally.

## Direction given with answer 12

> Option B.
>
> Distinguish repository maintenance authority from architectural decision authority.
>
> - Changes to main go through pull requests.
> - Agents may merge on explicit instruction from an authorised human maintainer, recording where that instruction was given.
> - Architectural ratification remains the responsibility of the Architect. Permission to merge does not confer authority to approve architectural content.
> - An authorised maintainer may merge content carrying an architectural approval marker, provided the underlying approval has been explicitly given and recorded by the Architect.
> - Before performing potentially destructive Git operations, understand their intent, scope and consequences. Preserve other contributors' work.
> - Force-pushing with lease is permitted on a contributor's own working branch. Shared branches require explicit coordination and authorisation.
>
> Do not adopt the unrelated mission, consolidation or test-deletion provisions of DIRECTIVE_045.
>
> The purpose is deliberate, accountable repository maintenance without unnecessarily centralising operational decisions in the Architect role.

## Audience personas requested with answer 12

> In addition, persona file for the "Innocent Bystander" uncluded. Add it to the docs content, in the context/audience directory, and / or the local charter ( reference? ). Also include the persona's of the "Software engineer", "architect", and "kitty maintainer".
>
> Do not "LinkedIn"-ify or otherwise corporatize the bystander persona. The slight quirkiness is by design, and intended to make the documentation less dull.

The Innocent Bystander persona was supplied with this message and is kept
unchanged in substance at [`audience/innocent-bystander.md`](./audience/innocent-bystander.md).

## Direction given with answer 13

> Option B, with refinement.
>
> Wayfinder does not prescribe an execution harness or coordination mechanism.
>
> Contributors may use Spec Kitty, other coordination tools, or ordinary manual collaboration according to the nature of the undertaking and their applicable governance.
>
> Require proportionate traceability of contributions, research evidence, substantive decisions and their rationale. Existing pull requests, commits, source records and architectural decision records provide suitable mechanisms.
>
> Distinguish operational execution records from knowledge provenance and decision traceability. Operational records may be maintained by the chosen coordination mechanism without becoming part of Wayfinder's knowledge repository. Relevant evidence may be deliberately incorporated when it serves an architectural or research purpose.
>
> Do not initiate Ops or Missions merely because work is being performed by an agent. Their use should serve a meaningful coordination, governance or execution need.
>
> Do not adopt DIRECTIVE_053.
>
> Wayfinder should remain usable by contributors independently of their chosen execution mechanism, including contributors who use no agentic tooling whatsoever.

## Architectural clarification on the composition findings, 2026-12-05

Given after the interview synthesis was presented.

> Architectural clarification concerning the Charter composition findings:
>
> Charter is deliberately designed as a modular, composable and extensible model. Its constituent artefacts, components, reference graph and relationships are intended to support adaptation rather than require consumers to adopt an offering wholesale.
>
> The layered approach allows built-in, shipped and organisational guidance to be refined, extended, adapted or overridden at more local levels, subject to applicable governance and integrity constraints.
>
> Consequently, the conclusion that partial adoption requires forking should be reconsidered.
>
> Distinguish:
>
> - Forking an upstream pack or independently maintaining its contents.
> - Defining a local override or extension of an inherited artefact.
> - Adapting relationships within the composed reference graph.
> - Selecting applicable components while declining others.
> - Substituting an existing local mechanism that satisfies the intended practice.
>
> Investigate the existing intended composition semantics before concluding that a new capability is required.
>
> The relevant question is whether Charter's current model and resolution mechanisms support the desired adaptation at an appropriate granularity, while preserving provenance, applicable obligations and coherent composition.
>
> Reconcile this with the existing conceptual model, pack layering, derived packs, integrity policies, reference graph relationships and resolution semantics.
>
> Distinguish intended design, representational expressiveness, implemented behaviour and limitations of the current offering's artefact granularity.
>
> Do not assume that limitations in the shipped content imply limitations in Charter's architectural model.
>
> Revise the interview synthesis and associated candidate scenarios and open questions accordingly. Preserve the original finding as research evidence, but qualify its interpretation.
>
> No implementation changes or new architectural decisions are requested.

## Direction given with answer 14

> Question 14 — Option A, with refinement.
>
> Require transparent, proportionate attribution of agent-authored and materially agent-assisted contributions.
>
> - Identify the contributing agent through an appropriate commit trailer.
> - Reference the commissioning request, session, issue or undertaking where available and appropriate to disclose.
> - Respect confidentiality when referencing source material.
> - Do not misrepresent the commissioning human as the author or approver.
> - Signing is optional, provided suitable credentials are available and their use is authorised.
>
> Distinguish authorship, attribution, authentication and authorisation. Neither attribution nor cryptographic signing constitutes architectural ratification.
>
> Do not adopt DIRECTIVE_029 or change the repository ruleset.

## Clarification on [the Architect's delegate], 2026-12-05

> Clarification concerning [the Architect's delegate]
>
> This is the designation of an advisory agent instance assisting the Architect with assessment and evolution of the existing Spec Kitty ecosystem.
>
> It is not a Wayfinder governance role, domain concept, architectural responsibility or software component. Preserve the designation in the source record for provenance, but do not introduce it into the domain glossary.
>
> In general architectural documentation, refer to the relevant ecosystem stewardship responsibilities rather than the individual agent instance.

## Direction given with answer 15

> Question 15 — Option B, with refinement.
>
> Maintain the allocation of repository governance responsibilities in "docs/operations/repository-governance.md". Reference that authoritative home from the ways-of-working page rather than duplicating names or allocations.
>
> Record who is authorised to instruct merges and any applicable limitations on that authority. Keep these allocations consistent with the technical repository permissions.
>
> Do not infer legitimate authority solely from technical permissions.
>
> Distinguish participants, roles, role allocations, delegated responsibilities, decision authority, technical permissions and accountability.
>
> Both human and agent participants may fulfil appropriate roles. However, fulfilling a role does not automatically confer every decision right associated with the wider undertaking.
>
> For Wayfinder, reserve architectural ratification and authorisation of merges to the designated human authorities, as previously agreed.
>
> Agents may perform research, authoring, review, analysis and other entrusted work within the scope of their assignment and applicable governance.
>
> Do not generalise Wayfinder's local allocation of decision rights into an ecosystem-wide prohibition on agents fulfilling roles or exercising explicitly delegated decision authority.
>
> Keep reader personas distinct from participant roles and agent profiles.
>
> Proceed to compose the complete Wayfinder ways-of-working document for review.
>
> The document should read as coherent, actionable guidance for contributors, not as a concatenation of interview answers. Preserve the interview separately as the source of decisions and rationale.
>
> Identify any unresolved choices or inconsistencies rather than silently resolving them during authoring.
>
> Do not activate a Charter, introduce new tooling requirements or treat the draft as ratified before the Architect has reviewed the whole.

## Clarification on participants and authority, 2026-12-05

Given with answer 15, together with three illustrations, transcribed below.

> Additional clarification concerning participants and authority:
>
> Distinguish the authority holder's involvement, the extent of delegated decision authority, operational autonomy, and representation of the authority holder.
>
> An agent directly assisting an authority holder with reasoning, formulation and communication under active oversight participates differently from an independently commissioned agent preparing recommendations or exercising delegated decision rights.
>
> An authority holder may exercise authority with assistance without transferring that authority to the assisting participant.
>
> An agent may communicate an explicitly established human decision on that human's behalf. This must remain distinguishable from the agent's own recommendation, interpretation or independently authorised decision.
>
> Neither operational independence nor close supervision determines the extent of legitimate decision authority.
>
> For Wayfinder, preserve the previously agreed reservation of architectural ratification and merge authorisation to designated human authorities. This does not preclude assisted exercise of those authorities or appropriate delegation of other responsibilities and decisions.
>
> Capture this distinction proportionately in the ways-of-working guidance. Retain the broader implications for governance and collaborative execution as architectural design material for later consideration.
>
> Do not introduce a mandatory autonomy classification, approval workflow or new implementation mechanism as a consequence of this clarification.

### The illustrations

The images are kept unchanged. Their text is transcribed here. They name two
advisory agent instances by designation; in the transcription below the
designations are replaced by neutral phrases in square brackets.

![Modes of participation, part 1](./assets/participation/modes-of-participation-1.jpg)

![Modes of participation, part 2](./assets/participation/modes-of-participation-2.jpg)

**Modes of participation**

| Mode | Description | Example |
|---|---|---|
| Direct exercise of authority | The authority holder makes and communicates the decision personally. | You explicitly ratify an ADR. |
| Assisted exercise of authority | An agent assists with reasoning, formulation and communication under direct human oversight. The human retains the decision. | Our Wayfinder architectural discussions. |
| Delegated preparation | A participant independently prepares recommendations or deliverables for the authority holder's subsequent judgement. | [The Architect's delegate]'s independent ecosystem assessment. |
| Delegated decision-making | A participant exercises explicitly entrusted decision rights within defined boundaries, without requiring approval for every individual decision. | A commissioned agent choosing suitable research methods. |

![Two independent dimensions](./assets/participation/two-independent-dimensions.jpg)

**Two independent dimensions.** A chart with "Authority holder involvement"
(low to high) on the vertical axis and "Delegated decision authority" (none to
broad) on the horizontal axis. It places five points:
- Direct decision: high involvement, no delegated authority.
- "[an adviser] + Architect", assisted decision: high involvement, little delegated
  authority.
- Supervised delegation: fairly high involvement, broad delegated authority.
- Independent recommendation: low involvement, little delegated authority.
- Autonomous delegation: low involvement, broad delegated authority.

Caption: "Illustrative conceptual space, not a quantitative assessment or
maturity model."

## Review of the ways-of-working draft, 2026-12-05

Given after the complete draft of the
[ways of working](../operations/ways-of-working.md) was presented. "Do not
treat this review as ratification."

> The ways-of-working draft is coherent and substantially reflects the interview's intent. Retain its current organisation and approach. No wholesale rewrite is required.
>
> Make the following targeted refinements before presenting the final text for ratification.
>
> Authority and participation
>
> Replace the assertion that governance roles carry authority with wording that distinguishes role fulfilment from explicitly allocated decision rights.
>
> Participation arrangements do not, by themselves, determine who holds authority. Delegation may allocate decision rights; assisted exercise of authority need not transfer them.
>
> Preserve the distinction between authority-holder involvement, delegated authority, operational autonomy and representation.
>
> Attribution
>
> Do not misrepresent the commissioning human as author or approver. However, accurately acknowledge genuine human authorship, co-authorship and explicitly established approval where applicable.
>
> Evidence
>
> Apply evidence discipline according to the nature and significance of the claims being made, rather than solely according to the category of the page containing them.
>
> Preserve the proportionate approach. Pages without evidential claims do not require research apparatus.
>
> Charter composition
>
> Distinguish composing a Charter, approving its governance, operational activation and consuming applicable guidance.
>
> We need not wait for client provisioning or execution-harness integration to investigate whether the existing Charter model can faithfully represent our agreed practices.
>
> The written ways-of-working document remains independently useful and authoritative once ratified. It provides the reference case for subsequent composition and assessment.
>
> Do not introduce a requirement to activate or integrate tooling.
>
> Open items
>
> 1. Preserve the authoritative home for maintainer allocations. Do not invent allocations or infer authority from technical permissions. The Architect will determine who is authorised.
> 2. Update AGENTS.md as part of the ratification change.
> 3. CONTRIBUTING.md should reference the ways-of-working page and retain repository contribution mechanics. Consolidate duplicated substantive practices where appropriate.
> 4. Introduce audience metadata progressively when creating or substantively revising pages. No mandatory retrospective migration.
> 5. Present the three proposed personas for separate review. Their approval is not a prerequisite for ratifying the ways-of-working document.
> 6. Resolve the evidence-practice scope as described above.
>
> Present the resulting complete document for explicit ratification. Identify any remaining substantive uncertainties rather than resolving them by assumption.
>
> Do not treat this review as ratification.
