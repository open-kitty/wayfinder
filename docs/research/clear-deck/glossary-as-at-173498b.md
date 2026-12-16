---
title: Glossary as at 173498b
description: Historical copy of the Wayfinder glossary as it stood at revision 173498b, before Operation Clear Deck rewrote it. Kept for its examples and earlier wordings.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Context
kind: Reference
tags: [research, clear-deck, glossary, historical-record]
related:
  - research
  - context/glossary
  - context/architect-direction-2026-12-11-clear-deck
---

# Glossary as at 173498b

> [!WARNING]
> **Historical record. Not the glossary.** This is the Wayfinder glossary as
> it stood at revision `173498b`, kept as written when
> [Operation Clear Deck](./README.md) rewrote it. It holds what the rewrite
> cut: the examples attached to research terms, the earlier wordings, the
> standing tags and the position of 8 December 2026 on continuity of
> authorisation. Terms are defined in the current
> [glossary](../../context/glossary.md) and nowhere else. Only the links
> were changed: they point to where each page now is, or to the page at
> `173498b` where the section they cite no longer exists.

One meaning for each term these pages use. Each entry gives the definition
first, then how settled it is, then at most one link.

Research terms are not part of any domain's ubiquitous language merely
because they appear here.

| Tag | Means |
|---|---|
| *Confirmed* | The Architect said so. It is not yet in an accepted decision record. |
| *Direction, date* | The Architect gave it as direction on that date. It guides the work. It is not ratification. *Direction, 2026-12-11* marks the "Established architectural direction" of the [reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#2-established-architectural-direction). |
| *Architect's direction, 2026-12-11* | Wording of the Architect's first Untangled Kitty commission of 11 December 2026, or of the design debrief it names as its source. An adviser wrote the debrief and the Architect supplied it. The commission's section 17: "The Architect approves the conceptual direction, not every inferred consequence or potential implementation." Section 2 of the reconciliation commission states the established direction, marked *Direction, 2026-12-11*; statements of the first commission or the debrief that it does not restate keep this mark, and inferred consequences remain unapproved. This settles [UK-52](../untangled-kitty/untangled-kitty-reconciliation.md#uk-52-how-far-the-approval-of-11-december-extends). A *Direction* in the sense above; it is not ratification. |
| *Approved direction (Architect), 2026-12-11* | A direction the commissions of 11 December 2026 say is explicitly approved: Undertaking, its separation from the coordination arrangement, and OCDD's name and principal methodological direction. OCDD's definition is the current working definition given in the commission; the commission does not say the definition is approved. It approves the direction. It is not approval of this page or of an entry's wording under [ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md). |
| *Decision (Architect), 2026-12-11* | What an Undertaking is, as section 1 of the Architect's [baseline instruction](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md#1-architectural-decision-undertaking) of 11 December 2026 decides it. It is not approval of this page or of an entry's wording under ADR-0001. |
| *Endorsed candidate* | The Architect endorsed an adviser's formulation as a candidate. |
| *Candidate* | Proposed, by the founding sources or by an adviser. |
| *Candidate domain concept* | Proposed for a domain's language. Not yet part of it. |
| *General term* | A general architectural or reasoning term, used in its ordinary meaning. |
| *Research vocabulary* | A working term of the research programme. Not domain language. |
| *Research hypothesis* | A proposed explanation under investigation, not a finding. |
| *Candidate pattern*, *Candidate anti-pattern* | A recurring practice or failure proposed for the pattern register. Not established. |
| *Proposed interpretation* | A reading by an adviser or by this page. The entry says whose. |
| *Superseded* | Historical. Kept so that older records can be read. Not for new pages. |
| **Open:** | Not settled. The entry names what is unsettled. |

An entry with no tag follows the [founding sources](../../context/founding-sources.md).
Nothing on this page is ratified.

Terms dated 2026-12-08 come from the Architect's
[Operation Charter Cartography commission](../../context/architect-direction-2026-12-08-charter-cartography.md)
and the knowledge-transfer archive that came with it. The archive is not held
in Wayfinder; it is cited as "transfer archive" with a path relative to its
root. Its Terminology page (`sources/terminology.md`) says "candidate terms
are not ratified domain concepts or established causal findings". Where
sources define a term differently, the entry shows both, and
[Where definitions disagree](#where-definitions-disagree) proposes a
reconciliation for the Architect's review.

Terms dated 2026-12-11 come from the Architect's
[first Untangled Kitty commission](../../context/architect-direction-2026-12-11-untangled-kitty.md), cited as "first commission"
with a section number; the [design debrief](../../context/design-debrief-2026-12-11-untangled-kitty.md) it names, cited as
"debrief"; the
[supplementary commission on OCDD](../../context/architect-direction-2026-12-11-ocdd.md);
and the [reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md),
whose "Established architectural direction" (section 2) is tagged
*Direction, 2026-12-11*. Where these refine one another, the entry gives the
current meaning and the reconciliation commission's wording leads.

The design desiderata (D-01 to D-27), candidate invariants (I-01 to I-08)
and journeys (UJ-01 to UJ-17, with criteria AC-nn.m) are cited by
identifier from the
[acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md),
which holds their wording. Their standing is agreed design direction and
candidate criteria, "not blanket ratification of implementation
consequences". They are not glossary terms. A desideratum D-nn is not the
[open decision](../../plans/open-decisions.md) of the same number.

Each entry gives one current definition. Where an earlier wording differs,
it is not kept in the definition: a short *Provenance* clause names it, and
the fuller wording is under [earlier wordings](#earlier-wordings) or, where
sources still disagree, [where definitions disagree](#where-definitions-disagree).
The source records keep every wording unchanged. Where a change affects how
other pages read, the
[Untangled Kitty reconciliation](../untangled-kitty/untangled-kitty-reconciliation.md#discrepancy-register)
has a register row (`UKR-`) and, where the Architect must decide, a question
(`UK-`). The first commission says of the concepts it lists: "Do not
interpret the conceptual hierarchy as a mandatory persistence hierarchy,
object inheritance hierarchy, aggregate structure or prescribed service
topology."

## Coordination

| Term | Meaning |
|---|---|
| **Mission** | A useful name for a recognisable arrangement that supports coordinated pursuit of an Objective, such as human-led, autonomous or recipe-driven coordination of several Work Packages. "Not necessarily recipe-driven or multi-actor" ([debrief](../../context/design-debrief-2026-12-11-untangled-kitty.md#2-working-vocabulary), section 2). It is not one half of a partition: an arrangement need not be either a Mission or a [Governed Operation](#coordination), and may fit both names or neither. The committed pursuit itself is the [Undertaking](#coordination). *Direction, 2026-12-11* ([reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#mission-and-governed-operation)). **Open:** its precise definition and any governance implications ([UK-01](../untangled-kitty/untangled-kitty-reconciliation.md#uk-01-what-makes-an-arrangement-a-mission)). *Provenance:* until 11 December 2026 Mission named every committed pursuit (confirmed 2026-11-30 and 2026-12-07); in earlier records it reads as Undertaking where the pursuit is meant, and is not replaced mechanically (UKR-01; [earlier wordings](#earlier-wordings)). The founding wording, "an intent pursued under an applicable Mission definition", is with [DA-09](../cartography/questions.md#da-09-mission-type-mission-definition-and-the-founding-wording). |
| **Undertaking** | The pursuit of an Objective within an established scope. The Objective and scope inform appropriate coordination arrangements, required roles and competencies, the allocation of responsibilities, applicable decision authority and operational execution; these arrangements remain subject to contextual governance and organisational authority. An Undertaking is identifiable and referenceable. Its Objective, scope and operational arrangements may evolve through legitimate operations, and authorised actors determine whether to amend an existing Undertaking or establish another. "We do not require a separate commitment ontology, formal identity calculus or elaborate continuity mechanism." *Decision (Architect), 2026-12-11* ([baseline instruction](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md#1-architectural-decision-undertaking), section 1). It is independent of coordination arrangement, Mission Type, workflow, coordinating actor, topology, storage, formality, and the number of actors or Work Packages, and added coordination structure need not change its identity. *Direction, 2026-12-11* ([reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#objective-and-undertaking)). It is a concept, not a required record. *Sufficiently resolved:* its identity and continuity ([UK-53](../untangled-kitty/untangled-kitty-reconciliation.md#uk-53-identity-of-an-undertaking), [UK-54](../untangled-kitty/untangled-kitty-reconciliation.md#uk-54-the-limit-of-not-a-record-or-entity)). **Open:** what is and is not one ([UK-58](../untangled-kitty/untangled-kitty-reconciliation.md#uk-58-what-is-and-is-not-an-undertaking)); who answers for one, and who is authorised to amend or establish one ([UK-57](../untangled-kitty/untangled-kitty-reconciliation.md#uk-57-who-answers-for-an-undertaking)). *Provenance:* "committed pursuit of an Objective" (commissions of 2026-12-11); read as compatible with the decision (*Candidate interpretation*, this page's reading), and the decision requires no model of commitment ([earlier wordings](#earlier-wordings)). The lower-case "undertaking" on earlier pages keeps its ordinary sense (UKR-09). See [undertakings and coordination](../../architecture/domain/undertakings-and-coordination.md). |
| **Project** | A context in which related Objectives and Undertakings are situated. *Architect's direction, 2026-12-11:* "A Project provides a context in which related Objectives and Undertakings are situated." (first commission, section 4). The sources say nothing more. **Open:** how a Project relates to an organisation, a repository, a Goal and the "project" at which the Charter service records an Active Charter ([UK-07](../untangled-kitty/untangled-kitty-reconciliation.md#uk-07-goal-and-project)). The lower-case "project" elsewhere on this page names a scope. |
| **Governed Operation** | A useful name for a recognisable arrangement: direct invocation of work under applicable governance. It is not the opposite of a [Mission](#coordination) and not one half of a partition. *Direction, 2026-12-11* ([reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#mission-and-governed-operation)); the first commission's wording: "A Governed Operation represents direct invocation of work under applicable governance." (section 4). It is a concept, not presumed to be the existing tool's "Op" (UKR-22). *Supported consequence:* the name is used of the arrangement; the first commission's "directly invoked Governed Operations" (section 8) is historical wording, and the directly invoked work is a Work Package. **Open:** its precise definition and any governance implications ([UK-02](../untangled-kitty/untangled-kitty-reconciliation.md#uk-02-governed-operation)). |
| **Objective** | An intended outcome. *Direction, 2026-12-11* ([reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#objective-and-undertaking)). It precedes the Undertaking committed to pursue it. The first commission says "intended, verifiable outcome" (section 4). *Candidate interpretation:* measurable need not mean numerical; a verifiable condition or capability may be the target ([DA-07](../cartography/questions.md#da-07-what-measurable-means)). **Open:** where Objective sits; the [domain architecture](../cartography/reconciliation.md) reads it as established in strategic coordination ([DA-03](../cartography/questions.md#da-03-where-objective-sits)). *Architect's response, 2026-12-07 (not ratified):* "Objective belongs conceptually with strategic intent and coordination." and "This does not yet settle semantic ownership or persistence." *Provenance:* "What is sought." (confirmed 2026-11-30); "A more tangible, measurable target to reach" (confirmed 2026-12-07) (UKR-13; [earlier wordings](#earlier-wordings)). |
| **Goal** | A statement of desired direction. *Confirmed, 2026-12-07.* For example, "a safer workplace" or "write a book about architectural decision-making". A Goal is not an Objective and not an Undertaking. Distinct from the Chain of Accountability's "Goal", which covers both ([correlation](../cartography/chain-of-accountability.md#where-the-vocabularies-differ)). *Provenance:* "A stated aim … not yet allocated to a Mission type." (confirmed 2026-11-30). The 2026-12-07 confirmation settled the earlier open point that goal and objective are two concepts. |
| **Mission Proposal** | A proposed undertaking: an Objective considered for pursuit, without an established commitment to pursue it. *Candidate vocabulary, 2026-12-07.* Not a modelled entity and not a required stage. A declined proposal is not a cancelled undertaking; a deferred proposal is not a suspended one. The definition already said "proposed undertaking"; only the name dates from when Mission meant every committed pursuit. Whether it is renamed is the Architect's ([UK-04](../untangled-kitty/untangled-kitty-reconciliation.md#uk-04-mission-proposal-and-commissioning); [UK-70](../untangled-kitty/untangled-kitty-reconciliation.md#uk-70-homonyms-and-the-compounds-of-mission)). |
| **Commissioning** | Establishing an authorised commitment to pursue an Objective, which establishes an [Undertaking](#coordination). Choosing an arrangement to coordinate it, a Mission or another, is a separate act and may come later. Commissioning and commencement need not coincide. *Candidate vocabulary, 2026-12-07*, restated from "Commitment establishes the undertaking." ([debrief](../../context/design-debrief-2026-12-11-untangled-kitty.md#1-the-operational-context), section 1; UKR-05). *Architect's response, 2026-12-07 (not ratified):* "Commissioning, allocation and acceptance of work are candidate distinct acts." **Open:** who commissions, and how commissioning relates to assignment ([DA-08](../cartography/questions.md#da-08-commissioning-assignment-and-who-commits)); the name, and whether a direct invocation is a commissioning ([UK-04](../untangled-kitty/untangled-kitty-reconciliation.md#uk-04-mission-proposal-and-commissioning), [UK-58](../untangled-kitty/untangled-kitty-reconciliation.md#uk-58-what-is-and-is-not-an-undertaking)). *Provenance:* "Establishing an authorised commitment to undertake a Mission." (2026-12-07). |
| **Mission type** | Reusable coordination knowledge: a reusable approach to organising work, which may inform any arrangement and is not a prerequisite for an Undertaking. Ad hoc approaches, contextual compositions and progressively developed approaches are equally valid. It may be designed in advance or derived from practice, and may deliberately leave discretion. Whether one is available, recommended or required is for applicable governance: "optional unless governance requires it" (debrief). "Repeated use alone does not establish effectiveness, general applicability or normative authority." *Direction, 2026-12-11* ([reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#mission-types-and-reusable-coordination-knowledge); [first commission](../../context/architect-direction-2026-12-11-untangled-kitty.md#7-mission-types-as-reusable-coordination-knowledge), sections 4 and 7). Charter's word is *recipe*; Charter's own [glossary](https://github.com/open-kitty/spec-kitty-charter/blob/main/docs/glossary/charter/README.md) describes Mission types as activated recipes whose steps request roles. "Mission Type" with a capital is the same term. **Open:** how its enforceable parts (lifecycle definitions, guards, assets) are told from its advisory parts, how it relates to Mission definition, and what applies to work with no Mission Type ([UK-05](../untangled-kitty/untangled-kitty-reconciliation.md#uk-05-mission-type-mission-definition-and-work-without-a-recipe); DA-09). *Provenance:* "A reusable definition of how an undertaking may be conducted: Charter's *recipe* … with its lifecycle definitions, guards and assets. It is introduced by configuration." (confirmed 2026-11-30); see [where definitions disagree](#where-definitions-disagree). |
| **Mission definition** | The applicable configuration for coordinated work: lifecycle definitions, transition requirements, guards and assets, as determined by Charter. *Founding sources*, which say "for a Mission"; restated so as not to presume that only arrangements called Missions have one (UKR-07). **Open:** whether work with no Mission Type has one ([UK-05](../untangled-kitty/untangled-kitty-reconciliation.md#uk-05-mission-type-mission-definition-and-work-without-a-recipe)); how running work binds to a revision of its definition ([D-07](https://github.com/open-kitty/wayfinder/blob/173498b/docs/plans/open-decisions.md#d-07-definition-revision-binding)). |
| **Active Charter** | The governance in force for one project. Charter's own glossary records one Active Charter per project, not one per Mission (reported from Charter, not decided here). Governance is live: when a pack is updated, work in flight sees the change. *Confirmed, 2026-12-01* ([the Architect's answers](../../context/architect-interview-2026-12-01.md), answer 5). Being able to reconstruct what applied to earlier work is a complementary capability, with no mechanism chosen; see [Charter](../founding-solution-architecture/charter.md#live-governance-and-historical-provenance). *Direction, 2026-12-08:* "Active Charter and contextual activations determine applicable ways of working, expected adherence and enforcement within a context". "Revision selection is a governance concern"; "Do not assume universal revision pinning or universal immediate adoption." *Reported from Charter* (First Light reconnaissance, 6 Dec, transfer archive, `sources/supporting/operation-first-light-reconnaissance.md` § 0): ADR-0085 makes governance live "unless the active charter pins a version"; the pin is a version label and is not honoured on `main`. *Open (DA-22):* as the Charter service records it, there is one Active Charter per project; that is the service's record, not a settled conceptual cardinality. Cardinality and revision selection stay open; see [Activation](#charter-and-its-content) and [disagreements](#where-definitions-disagree). |
| **Lifecycle** | A configuration-defined state machine that the Mission Engine interprets. State names and phases belong to the definition, never to the engine. Ruling C-25: "Declared lifecycle states and their meanings belong to work definition. The current state of a running Mission belongs semantically to coordination. This does not establish physical data ownership or persistence arrangements." ([response](../../context/architect-response-2026-11-29-strategic-design.md#3-resolution-of-strategic-design-conflicts)) |
| **Reference configuration** | A configuration that serves as a reference, such as the nine-state software work-package lifecycle. It is not an engine property or a universal vocabulary. |
| **Work package** | A coherent unit of intended work, distinct from an execution attempt. Retry, interruption and reassignment need not create a new package. Shared semantics should support direct and elaborate coordination without requiring the package to know the mechanism that coordinates it. Its granularity is not predefined. *Direction, 2026-12-11* ([reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#work-packages-and-attempts)). Responsibility, accountability, allocation, participation, decision authority and actual attempts are distinct, and joint work, two-person controls and offered work challenge a universal single-responsible-individual assumption. Whether and how a package is allocated, and with what cardinality, is open. "Work Package" with capitals is the same term. **Open:** shared properties, lifecycle and allocation cardinalities ([UK-55](../untangled-kitty/untangled-kitty-reconciliation.md#uk-55-shared-work-package-semantics-property-by-property), [UK-64](../untangled-kitty/untangled-kitty-reconciliation.md#uk-64-jointly-held-and-self-selected-work)); what a package delegates its fulfilment to ([UK-06](../untangled-kitty/untangled-kitty-reconciliation.md#uk-06-recursion); [recursive composition](../founding-solution-architecture/coordination-semantics.md#recursive-composition)). See [work packages and execution](../../architecture/domain/work-packages-and-execution.md). *Provenance:* "A unit of work inside a Mission: at base a collection of tasks to carry out" (confirmed 2026-11-29); "a coherent, valuable increment of intended work allocated to a responsible actor" (first commission, section 4) (UKR-14; [earlier wordings](#earlier-wordings)). |
| **Task** | An activity contributing to a Work Package result. *Architect's direction, 2026-12-11:* "A Task represents an activity contributing to a Work Package result." (first commission, section 4). Earlier entries use "tasks" without defining it (UKR-15). |
| **Lane** | An optional grouping of sequential work in an execution arrangement. *Architect's direction, 2026-12-11:* "Optional grouping of sequential work in an execution arrangement." ([debrief](../../context/design-debrief-2026-12-11-untangled-kitty.md#2-working-vocabulary), section 2). "Lanes may represent useful groupings of related sequential work, including parallel arrangements that subsequently converge." "They are not necessarily fundamental units of work identity, contribution ownership, environment lifetime or retirement authority." ([first commission](../../context/architect-direction-2026-12-11-untangled-kitty.md#13-dependencies-contributions-and-execution-arrangements), section 13). Journey UJ-03, work on one shared result, is "an important counterexample to treating lanes as a universal abstraction" ([acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-03--collaborative-work-in-a-shared-environment)). Two other senses appear only in evidence about the existing implementation and are reported, not defined here: a state of a work package in its status model, and a branch or environment ([reconciliation register](../untangled-kitty/untangled-kitty-reconciliation.md#work-execution-and-results), UKR-23). |
| **Campaign** | A name some give to a large undertaking whose work packages each delegate their fulfilment to a further coordinated pursuit; others say meta-Mission or epic. It is not a separate engine entity and not a required layer. The name is presentation. *Confirmed, 2026-11-29*, in words that call those work packages "complete Mission executions"; restated against [Undertaking](#coordination). |
| **Child Mission** | The pursuit to which a work package delegates its fulfilment, however that pursuit is coordinated. Its outcome is evidence for the parent, not its fulfilment. *Founding sources*, which say "A Mission to which a work package delegates its fulfilment"; restated so as not to presume the pursuit is coordinated as a Mission. **Open:** whether it is a further Undertaking with a commitment of its own ([UK-06](../untangled-kitty/untangled-kitty-reconciliation.md#uk-06-recursion); [D-06](https://github.com/open-kitty/wayfinder/blob/173498b/docs/plans/open-decisions.md#d-06-semantic-floor-and-recursive-fulfilment)). |
| **Transition** | A move between lifecycle states, subject to the definition's requirements and guards. |
| **Pending transition execution** | A requested transition whose required actions or evidence are not yet complete. Distinct from lifecycle state. |
| **Guard** (on a transition) | "A condition a transition requires, defined by Charter and evaluated against evidence." This was Wayfinder's own glossary wording until 2026-12-07, written after the founding sources, which name guards without defining them. The general meaning is under [behavioural influence](#behavioural-influence). **Open:** whether this is one case of the general meaning ([DA-17](../cartography/questions.md#da-17-the-two-meanings-of-guard)). *Architect's response, 2026-12-07 (not ratified):* "The earlier transition-guard meaning is a special case of the broader guard concept." |
| **Progression** | The sequence of transitions by which intended work, or its coordination, moves on. The first commission keeps "Mission coordination state" apart from "Work Package progression"; the word covers both. *Founding sources*, restated. Recording progression as events does not by itself make that history complete or an authoritative reconstruction: "A bus or ledger does not establish completeness or authoritative reconstruction." (*Direction, 2026-12-11*, [reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#operational-history-and-evidence)). [INV-03](../founding-solution-architecture/invariants.md#inv-03-progression-is-authoritative-in-the-event-model) still states Mission progression as derivable from "the authoritative event record"; that tension is open ([UK-10](../untangled-kitty/untangled-kitty-reconciliation.md#uk-10-authoritative-history-and-the-five-responsibilities)). *Provenance:* "The authoritative sequence of a Mission's transitions, recorded in the event model." (founding sources). |
| **Fulfilment** | A property of the Undertaking relative to its Objective and applicable acceptance conditions. *Handover direction, 2026-12-07.* "Fulfilment of objective differs from termination of pursuit." ([debrief](../../context/design-debrief-2026-12-11-untangled-kitty.md#8-dependencies-and-contributions), section 8). Candidate invariant I-01: "Termination does not establish fulfilment." ([acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md#candidate-operational-invariants)). Termination is a property of a lifecycle and has several subjects: an Execution Attempt, a Work Package, an arrangement, the pursuit. A terminal state can be unfulfilled, and a delegated pursuit that ends does not automatically establish fulfilment of its parent work package. Completion, acceptance, incorporation, persistence, publication, retirement and continuing dependencies are distinct again, and none is inferred solely from another (*Direction, 2026-12-11*). **Open:** who assesses fulfilment ([DA-10](../cartography/questions.md#da-10-who-assesses-fulfilment); UK-14 in the [retained questions](../untangled-kitty/untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks)). *Provenance:* "Whether a Mission or work package achieved its intent." (before 2026-12-07); "the undertaking" of 2026-12-07 reads as the Undertaking (UKR-18). |
| **Semantic floor** | The smallest set of meanings the engine fixes without knowing any state name. *Candidate* ([D-06](https://github.com/open-kitty/wayfinder/blob/173498b/docs/plans/open-decisions.md#d-06-semantic-floor-and-recursive-fulfilment)). |

## Domains of the problem space

The domains of the [domain architecture](../../architecture/domain/README.md) of
2026-12-07. Each is a concern of the problem space, not a component, service
or bounded context.

| Term | Meaning |
|---|---|
| **Strategic coordination** | The concern of deciding what is worth pursuing: Goals and Objectives, alternatives, priorities, which undertakings to commission, and whether achievement and effects followed. *Confirmed as distinct from operational coordination, 2026-12-07.* It needs no portfolio management system; trackers and planning documents are mechanisms for it. |
| **Operational coordination** | The concern of carrying Undertakings through, under whatever arrangement: progression, decomposition, dependencies, assignments and execution requests, evidence and fulfilment. *Confirmed as distinct from strategic coordination, 2026-12-07.* The first commission also uses the phrase for one Undertaking's arrangement: "the arrangement through which that Undertaking is organised and its progression managed" (section 4). The domain is the concern across all undertakings; an arrangement is one instance of it (UKR-03). The Mission Engine is principally concerned with it (handover, 2026-12-07); whether that responsibility covers every arrangement is open ([UK-03](../untangled-kitty/untangled-kitty-reconciliation.md#uk-03-the-mission-engine-and-the-canvas)). The direction of 2026-12-01 uses the phrase for organising the ecosystem's own work in component trackers, one instance of the concern. |
| **Organisational domain** (organisational and accountability domain) | Establishes, and makes intelligible, who is responsible and accountable for a concern, who may make a particular decision, what authority has been delegated, and where consultation, referral or escalation is appropriate. *Direction, 2026-12-09* ([debrief](../../context/architect-direction-2026-12-09-organisational-domain.md)); first *confirmed* 2026-12-07 as "a fleshed-out representation of the Chain of Accountability". Classified as a **supporting domain** (2026-12-09). Charter expresses the kinds of authority required; this domain establishes who holds them and within which limits. Technical permission, competency, assignment and operational autonomy do not by themselves confer decision authority. Richer than an organisational chart or an access-control model. See [organisational and accountability domain](../../architecture/domain/organisational-domain.md). |
| **Charter domain** | The concern of applicable ways of working, governance and reusable definitions of how work may be conducted. *Candidate name, 2026-12-07.* Distinct from Charter the logical responsibility and from the Charter service. It does not own organisational topology or the allocation of decision rights. |
| **Chain of Accountability** | The Architect's published model of seven components from Goal to Follow-up, contributing to an organisational effect, with capabilities mapped to them as accountable for, influencing or impacted by. A conceptual reference, not a lifecycle. See the [correlation](../cartography/chain-of-accountability.md). |

## Behavioural influence

Four ways in which the conduct of work is influenced. The definitions are the
Architect's, *confirmed 2026-12-07* as distinctions to preserve
([clarification](../../context/architect-direction-2026-12-07-cartography-clarification.md#behavioural-influence)).
They are explained on
[guides, signposts, signals and guards](../cartography/behavioural-influence.md).

| Term | Meaning |
|---|---|
| **Guide** | Knowledge or advice assisting a participant in determining how to conduct work. |
| **Signpost** | A contextual reference directing a participant towards potentially relevant knowledge, resources or courses of action. |
| **Signal** | An indication that something has occurred or that a condition has been observed or measured. A signal does not inherently prescribe a response. It may originate from internal system events, external measurements or human observations. **Open:** how signal relates to fact, observation and evidence ([DA-18](../cartography/questions.md#da-18-where-signposts-and-signals-belong)). |
| **Guard** | A governing mechanism that evaluates signals against established conditions and enforces a prescribed consequence. A guard may prevent an action, require one or condition whether it is permitted, and is not restricted to Mission lifecycle transitions. A guard requiring a consequence need not prescribe the manner of its fulfilment. It may be realised through hooks, builds, checks, branch protection, log analysis engines or human review. An earlier, narrower wording is kept under [Coordination](#coordination). |

## Charter and its content

"Charter" has four senses. Three were already kept apart: the
[Charter domain](#domains-of-the-problem-space), Charter the logical
responsibility, and the Charter service. The fourth, a Charter as a selected
set of ways of working, comes from the direction of 2026-12-08. A page says
which sense it means when that matters. Details are on the
[Charter domain](../../architecture/domain/charter-domain.md) page.

| Term | Meaning |
|---|---|
| **Charter** (the responsibility) | The logical responsibility that determines which guidance and governance apply to a piece of work. In plans, "Charter" also names the repository and service that implement it today (`spec-kitty-charter`); a page says which sense it means when that matters. See [logical architecture](../../architecture/logical-architecture.md). |
| **Charter** (a selected set) | "Deliberately selected and identified ways of working from an offering." *Direction, 2026-12-08.* *Candidate* sense; not ratified. Countable: an organisation or project establishes *a* Charter. Distinct from the offering it is drawn from and from its activation. The commission calls it "Selected Charter". That capitalised form appears in the commission and in the transfer archive's indices only; the archive's source records say "selected Charter" (transfer archive, `sources/wayfinder.md` § Evolutionary decision checkpoint). *Proposed interpretation (this page):* "Selected Charter" names this sense, not a further concept. |
| **Charter Offering**, **Offering** | "Available collection of ways of working, before contextual selection." *Direction, 2026-12-08* ([commission](../../context/architect-direction-2026-12-08-charter-cartography.md#offering-selection-and-activation)). Charter's own glossary: "Everything a project could adopt: the buffet. It is made of Charter Packs". The two agree on content. The 2026-12-08 wording speaks of ways of working, not packs, and places the offering before selection. |
| **Pack** | Charter's term; [Charter's glossary](https://github.com/open-kitty/spec-kitty-charter/blob/main/docs/glossary/charter/README.md) defines it under "Charter Pack": "A distributable bundle of charter components (artifacts and their CRG edges) together with optional activation presets". Wayfinder does not define it separately. |
| **Open Packs** | The repository of published pack sources (`spec-kitty-open-packs`). |
| **Establishment-time selection** | Selecting ways of working from the offering to establish a Charter, for example through an interview. *Direction, 2026-12-08:* distinct from operational selection. |
| **Operational selection** | Selecting applicable Charter material during work, within what is active, "using pathfinding or lightweight optimisation as appropriate". *Direction, 2026-12-08.* Decision support, not authorisation. |
| **Activation**, **contextual activation** | "Establishes applicable ways of working, expected adherence and enforcement within a context." *Direction, 2026-12-08* (transfer archive, `sources/terminology.md`). In the Charter service, activation is a project choosing what is in force from the offering, and the chosen set is the Active Charter; the service stores it as one document. Charter's glossary defines the related terms (activation context, activation preset, activated pack); see [Charter's glossary](https://github.com/open-kitty/spec-kitty-charter/blob/main/docs/glossary/charter/README.md). On which copy is authoritative, see [Charter](../founding-solution-architecture/charter.md#authority-and-local-copies). **Open:** the service sense merges selection and activation; the 2026-12-08 direction separates them. *Proposed reconciliation, for the Architect's review:* selection establishes a Charter; activation makes it apply in a context, with expected adherence and enforcement; the service's activation document records both at project scope. |
| **Doctrine** | *Superseded, 2026-11-30.* The historical name for what Charter distributes. "The historical term doctrine was replaced wholesale by charter" (transfer archive, `sources/actual-projects.md` § Charter — purpose and origins). Some Wayfinder pages from the founding sources still use it. |

## Values and creeds

Terms of the Architect's direction of 2026-12-08 on value-informed selection
([commission](../../context/architect-direction-2026-12-08-charter-cartography.md#values-and-creeds);
transfer archive, `sources/wayfinder.md` § Values, Creeds and relationships).
Each is a *candidate domain concept* of the Charter domain unless marked.
Where the Charter service has a carrier, the entry says so, as reported by
[Rosetta R8](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-rosetta/r8-creeds-values-judgement.md).
Values inform contextual judgement. They do not automatically prohibit
techniques.

| Term | Meaning |
|---|---|
| **Creed** | An expression of values and beliefs held at a level: organisational, project or profile-specific. *Direction, 2026-12-08:* "project/organisational Creeds and per-profile Creeds". The Charter service has a project creed; a profile has an "ethos", which "is not a list of weights" (R8, reported). **Open:** whether a per-profile Creed and an ethos are one concept. |
| **Value** | Something an organisation or repository wants its work to serve, such as maintainability. *Proposed interpretation (this page)*; the sources name values without defining them. *Direction, 2026-12-08:* organisational and repository values. |
| **Value preference** | How much a value is wanted in a context: a signed number in [-1, 1]. *Direction, 2026-12-08.* Signed: a value can be disfavoured as well as favoured. Contextual: it holds for a scope. Distinct from an artefact's impact on the value. |
| **Artefact impact assessment** | How far an offering element deters or enables a value, "from strongly deters to strongly enables". *Direction, 2026-12-08.* In the service, value impacts are a decided concept with no representation (R8 F2). |
| **Relationship between offering elements** | How two offering elements bear on each other. The commission says "supporting, competing and exclusive"; the archive says "tension, mutual support and exclusivity". *Proposed interpretation (this page):* the same three kinds. The service has `tension` (with `reconciles_tension`) only, authored and advisory; nothing carries support or exclusivity (R8 F4). |
| **Neutral**, **unknown** | Neutral: assessed as having no effect. Unknown: not assessed. *Proposed interpretation (the design adviser's "candidate refinements (not ratified)").* The commission asks that the distinction be considered. |
| **Soft tension**, **hard incompatibility** | A soft tension pulls two elements apart but leaves them combinable with judgement. A hard incompatibility rules out having both, or binding governance rules one out. *Proposed interpretation (the design adviser).* |
| **AMMERSE** | A value framework: Agile, Minimal, Maintainable, Environmental, Reachable, Solvable, Extensible. *General term* (external framework). *Direction, 2026-12-08:* the preferred starting value vocabulary, "not an exclusive fixed taxonomy". References kept as the commission asks: [AMMERSE](https://www.ammerse.org/), [AMMERSE impact analysis](https://patterns.sddevelopment.be/practices/ammerse_impact_analysis/), [Sociocracy 3.0 patterns](https://patterns.sociocracy30.org/all.html). |
| **Value-informed selection** | "Decision support using contextual values, creeds, impact assessments and relationships to identify suitable approaches." *Direction, 2026-12-08.* Example: where extensibility is not valued, favour empirical development and fewer speculative abstractions. No algorithm, solver or graph store is chosen. |
| **Interview-assisted establishment** | Establishing a Charter, and its first activation, with an interview that elicits values, intended benefits, constraints and acceptable enforcement cost. *Direction, 2026-12-08* (the Architect endorsed it). Example: trunk-based integration and controlled release authorisation can coexist. |

**How the position on scores changed.** The composition proposal of
2026-12-03 said "Avoid reducing values to a simplistic numerical ranking", and
Wayfinder's composition plans follow it
([Recommendations without scores](../../plans/charter-composition/discovery-and-elicitation.md#recommendations-without-scores)).
The direction of 2026-12-08 adds signed preferences and impact scales, and the
design adviser proposed "direct scoring initially". This changes the
representation, not the principle: "neither a score nor an interview response
constitutes activation authority", and recommendations must remain
intelligible.

## Enforcement and adherence

How strongly guidance binds, and what follows a deviation. *Direction,
2026-12-08* unless marked
([commission](../../context/architect-direction-2026-12-08-charter-cartography.md#proportionate-enforcement)).
"No fixed enforcement taxonomy or algorithm ratified." The kind of each term
is given in its entry.

| Term | Meaning |
|---|---|
| **Desirability** | How much some conduct is wanted. Distinct from obligation and from enforcement. *Direction, 2026-12-08*, candidate domain concept. |
| **Obligation** | Conduct that applicable governance requires. A recommendation remains a recommendation unless governance makes it an obligation. Candidate domain concept. |
| **Contextual applicability** | "Circumstances in which guidance is relevant or binding; distinct from desirability." Candidate domain concept. In the service, applicability "has no single home" (Rosetta R2 F11, reported). |
| **Adherence level**, **expected adherence** | "Expected degree of conformity, distinct from observed conduct and enforcement response." Candidate domain concept. The service's nearest carrier is a directive's `enforcement` field: `required`, `lenient-adherence` or `advisory` (R8 F5, reported). |
| **Observed adherence**, **observed conduct** | What actors actually did. Evidence, not expectation. Candidate domain concept. |
| **Meaningful verification** | Verification that shows the intended benefit or guarantee holds. *Proposed interpretation (this page)*, from the commission's list of distinctions. |
| **Realised benefit** | The benefit a practice actually produced. Procedural compliance is not evidence of it. Candidate domain concept. |
| **Cost of demonstrating adherence** | The effort of showing conformity, as distinct from conforming. Candidate domain concept. |
| **Proportionate enforcement** | "Intervention whose cost and consequences are justified by the importance, applicability and authority of an expectation." *Direction, 2026-12-08*; the wording of this definition is an *Endorsed candidate*. Candidate domain concept. "A deviation from preferred conduct does not automatically warrant blocking progression or retrospective remediation." Example: unsigned commits found after review, where signing is preferred and rewriting history costs more than it protects (commission scenario 3). Counterexample: strict enforcement stays legitimate where the expectation warrants it. The sources give no non-software example. |
| **Enforcement response** | What follows a deviation: no intervention, observation, advice, justification, referral or blocking. "Exploratory categories, not a ratified universal hierarchy." Candidate domain concept. Distinct from the service's `enforcement` field, which is an expected level. |
| **Purpose fidelity** | "Degree to which conduct and verification serve the intended benefit rather than merely demonstrate adherence." *Proposed interpretation (the design adviser).* Candidate domain concept or research vocabulary: not yet decided. |
| **Declared governance**, **interpreted governance**, **technical enforcement**, **observed conduct** | Four things kept apart: what governance says, how actors read it, what mechanisms enforce, and what actually happens. "Technical permission does not confer legitimate authority." Example: a repository ruleset that permits an always-bypass gives a capability, not delegated authority (transfer archive, `sources/wayfinder.md` § Charter — enforcement evidence and research boundary). |
| **External control** | Verification, enforcement or checks provided outside the deliverable, by actors, systems, services or infrastructure. Keep apart: the subject of guidance, the intended guarantee, the evidence provider, the enforcement mechanism, the responsible authority and the actor exercising judgement. Assess existing guarantees before adding mechanisms. Candidate domain concept ([commission](../../context/architect-direction-2026-12-08-charter-cartography.md#external-controls)). |
| **Purpose before proxy** | The Architect's directive: "Engineering practices exist to realise benefits. Observable adherence is not a substitute for those benefits." *Direction, 2026-12-08*, recorded in the [source record](../../context/architect-direction-2026-12-08-purpose-before-proxy.md); its home is Charter's foundation pack, as [`DIRECTIVE_056`](https://github.com/open-kitty/open-packs/blob/f3349a75a4c345549d981d55514cd5baa2a82f6c/packs/foundation/directives/056-purpose-before-proxy.directive.yaml). A working directive, not a domain concept. |

## Evolutionary assessment

How to decide what to do with existing capabilities. Explained on
[evolutionary assessment](../../handbook/evolutionary-assessment.md).

| Term | Meaning |
|---|---|
| **Evolutionary assessment** | "Prospective comparison of retaining, adapting, composing, extracting, replacing, introducing or retiring capabilities and realisations." *General term* (a method). *Direction, 2026-12-08:* "Neither preservation nor replacement is presumed"; starting over remains a legitimate option. |
| **The seven alternatives** | Retain, adapt, compose, extract, replace, introduce, retire. Assessed per capability, comparing future cost, utility, transition risk, preserved guarantees and ongoing liability production. *Direction, 2026-12-08.* See [seven alternatives](../../handbook/evolutionary-assessment.md#seven-alternatives). |
| **Liability production** | "Ongoing generation of maintenance or operational obligations; distinct from accumulated liabilities." *Research vocabulary.* |
| **Accumulated liabilities** | Maintenance or operational obligations already incurred. "Historical cleanup and prevention are independent investment decisions." *Research vocabulary.* |
| **Sunk-cost fallacy** | "Continuing investment because of irrecoverable past expenditure rather than prospective merit." *General term*, with the archive's working meaning quoted. Historical expenditure is sunk; reusable knowledge and capabilities have prospective value. |
| **Recency bias** | "Giving recent evidence disproportionate weight; counter with longitudinal evidence and context, without dismissing genuine recent deterioration." *General term*, with the archive's working meaning quoted. |
| **Novelty bias**, **status-quo bias**, **confirmation bias** | Named in the direction of 2026-12-08, to be considered "symmetrically, without arbitrary numerical penalties". The sources do not define them. *Proposed interpretation (this page), ordinary meanings:* favouring the new because it is new; favouring the existing because it exists; weighing evidence for a held view above evidence against it. See [biases](../../handbook/evolutionary-assessment.md#biases). |
| **Preserve the guarantee** | "Retain intended outcomes and protections, not necessarily their existing mechanism." *Candidate pattern.* From the Architect's maxim "Preserve the guarantee, not the … implementation" (transfer archive, `sources/legacy-remediation.md` § Operating boundary). |
| **Preserve the purpose** | "Retain the benefit of a practice, not necessarily its observable ritual." *Candidate pattern.* |
| **Capability attrition through migration** | "Loss or degradation of usable capability despite apparent preservation or migration of its artefacts." *Research vocabulary.* The sources give no example. |
| **Independent utility** | "A capability supports meaningful work without compulsory integration with neighbouring systems." *Candidate pattern.* A record the Architect endorsed, 2026-12-05: "Independent utility is architectural success". See [interview insights](../../plans/charter-composition/interview-insights.md#2-independent-utility-and-selective-adoption). |

## Execution

| Term | Meaning |
|---|---|
| **Asset** | A Charter-defined executable definition: a prompt, a command or another supported form. |
| **Execution request** | A request for delegated work, mediated through Events. |
| **Outcome** | A correlated report of an execution, with origin and attribution. An outcome is evidence, not authority to advance state. |
| **Execution Attempt** | A particular occurrence of performing intended work, distinct from the Work Package it serves. *Architect's direction, 2026-12-11* ([first commission](../../context/architect-direction-2026-12-11-untangled-kitty.md#9-execution-attempts-and-progression), sections 4 and 9); *Direction, 2026-12-11*. Several attempts may serve one Work Package, and "An interrupted execution attempt does not inherently terminate the intended work." The founding sources used the phrase without defining it (UKR-15). **Open:** where it sits ([UK-30](../untangled-kitty/untangled-kitty-reconciliation.md#uk-30-where-execution-attempt-sits)). |
| **Result** | What execution produces. *Architect's direction, 2026-12-11:* "Results represent the outcomes or contributions produced through execution." (first commission, section 4). The debrief: "Results may be artefacts, findings, decisions or other outcomes." The commission keeps apart "Work completion versus result acceptance" and "Result acceptance versus incorporation". **Open:** how Result, Outcome above and the exploratory [Contribution](#exploratory-not-ratified) relate; the register proposes a reading (UKR-16; [UK-08](../untangled-kitty/untangled-kitty-reconciliation.md#uk-08-result-outcome-contribution-and-acceptance)). |
| **Incorporation** | Named in the direction of 2026-12-11 and not defined there. *Architect's direction, 2026-12-11.* The sources fix what it is distinct from: "Result acceptance versus incorporation." "Incorporation versus retirement permission." (first commission, section 8); "Distinguish persistence, incorporation and publication." (first commission, section 14); "Persistence, incorporation and publication are also distinct." (debrief, section 8). Candidate invariants I-03 and I-04: "Acceptance does not establish incorporation." "Incorporation does not establish permission to retire resources." ([acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md#candidate-operational-invariants)); journey UJ-04 asks that coordination "can express the need for incorporation without prescribing its mechanics" (AC-04.1). The debrief says "integration" once where it says "incorporation" elsewhere; whether they are one concern under two names or two concerns is not stated and is **Open** ([reconciliation register](../untangled-kitty/untangled-kitty-reconciliation.md#dependencies-lifetimes-and-placement), UKR-27). **Open** also: incorporation and reconciliation (both under UK-15 in the [retained questions](../untangled-kitty/untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks)). Compare the exploratory [Consolidation](#exploratory-not-ratified). |
| **Evidence** | What the engine evaluates when it decides on progression, such as execution outcomes and the outcomes of delegated pursuits (child Missions). |
| **Execution provider** | A participant that performs delegated work within its capabilities and authorisation. |
| **Harness** | An environment in which agents or tools execute, such as a coding assistant. |
| **Harness adaptation** | Translating applicable guidance into a harness-native form: capability negotiation, translation, materialisation and validation. *Candidate:* the four activities come from the dossier (section 06), and the advisers' collection records them as an adviser's proposal. |

## Persistence and presentation

| Term | Meaning |
|---|---|
| **Events** | The logical responsibility that holds the authoritative event history, its communication contracts, and the projections and readouts derived from it. In plans, "Events" also names the repository and service that implement it today (`spec-kitty-events`); a page says which sense it means when that matters. See [logical architecture](../../architecture/logical-architecture.md). Event distribution, durable history, current state, reconstruction and the assessment of historical evidence are distinct; holding events does not by itself establish completeness or authoritative reconstruction (*Direction, 2026-12-11*). In what sense the history is authoritative, how complete it must be and how gaps are detected are open ([UK-10](../untangled-kitty/untangled-kitty-reconciliation.md#uk-10-authoritative-history-and-the-five-responsibilities)). |
| **Event model** | The history of progression, its communication contracts, and the projections and readouts derived from it. The founding wording calls it "The authoritative history of progression"; under the direction of 2026-12-11 a recorded history is not by itself complete or authoritative, and which is authoritative is open ([UK-10](../untangled-kitty/untangled-kitty-reconciliation.md#uk-10-authoritative-history-and-the-five-responsibilities)). |
| **Projection, readout** | A view derived from events. Never a competing authoritative state store. |
| **Workspace provider** | An implementation of workspace infrastructure: persistence, isolation, versioning and integration. Git is the reference provider. |
| **Presentation surface** | A place where people or programs see context, intent, progress and decisions and interact with undertakings and their coordination: a CLI, a dashboard, a chat. It chooses terminology and visible hierarchy. |

## Implementations, releases and investigations

| Term | Meaning |
|---|---|
| **Core** | The existing `spec-kitty` implementation. Today it carries several responsibilities at once. It is not a logical responsibility, and architecture pages do not use the name. The "core" in "core subdomain" is an unrelated classification. See [ADR-0004](../../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md). |
| **Legacy** | The 4.0 release line of the existing implementation. "rc9" is its ninth release candidate. See [strategic direction](../../plans/strategic-direction.md). |
| **Successor** | The ecosystem built to the intended architecture, developed on a separate track from Legacy. See the [inception dossier](../../context/inception-dossier.md#10-two-independent-development-tracks). |
| **Catfooding** | Using Spec Kitty to build Spec Kitty. |
| **Operation Rosetta** | Research of 2026-11-30 into what the existing Charter ecosystem can express, where its boundaries are and what it guarantees. It did not run the Charter service. See [Operation Rosetta](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-rosetta/README.md). |
| **Operation First Light** | An assessment of 2026-12-01 that ran the Charter service on its own, without Core. Its record is kept in the Charter repository. See [dated reports](https://github.com/open-kitty/wayfinder/blob/main/docs/research/README.md#dated-reports-not-current-facts). |
| **Operation Dung Heap** | A historical investigation, kept under its name. Its consolidated findings, verification qualifications and supporting evidence are to be incorporated or referenced when made available; none is held here yet, and nothing about it is reconstructed from recollection. |

## People and ways of working

| Term | Meaning |
|---|---|
| **Adviser** | An external assistant that works with the Architect on the design and reviews this work. Advisers are not named in Wayfinder. |
| **The advisers' collection** | The collection prepared by the Architect's advisers and handed over on 2026-12-01. It is not committed here. See the [reconciliation direction](../../context/architect-direction-2026-12-01-reconciliation.md). |
| **Dispatcher** | A coordinating actor: "The coordinating actor maintains the objective, relevant context, allocation decisions, dependencies, progression and synthesis." *Architect's direction, 2026-12-11* ([first commission](../../context/architect-direction-2026-12-11-untangled-kitty.md#10-dispatcher-and-specialist-execution), section 10). An actor, not a session: "Work progression versus actor-session progression" are kept apart (UKR-20). In Wayfinder's own practice the word also names a coordinating agent session for a line of work. |
| **OCDD**, **Objective & Collaboration-Driven Development** | The principal methodology of Wayfinder. *Approved direction (Architect), 2026-12-11:* "The Architect approves Objective & Collaboration-Driven Development (OCDD) as the principal methodology of Wayfinder." ([supplementary commission](../../context/architect-direction-2026-12-11-ocdd.md#1-architectural-and-methodological-decision), section 1). Approved: the name and the principal methodological direction ("The Architect has approved the name and principal methodological direction.", section 10). The definition is the current working definition given in the commission ([section 2](../../context/architect-direction-2026-12-11-ocdd.md#2-definition-and-principles)); the commission does not say the definition is approved: "Objective & Collaboration-Driven Development is an approach to purposeful development in which heterogeneous actors collaborate towards shared objectives, guided by contextual governance, explicit collaboration contracts and delegated decision authority, whilst retaining discretion over the manner of fulfilment." See [methodology](../../context/methodology.md). |
| **Squad** | A small group of reviewing or researching agents. |

## Exploratory (not ratified)

Positions from a design conversation with an adviser, taken from the
advisers' collection, which calls them "exploratory positions, not ratified
definitions". They change no entry above. Questions about them are in the
[design session companion](../../plans/design-sessions.md#session-7-context-boundaries).

| Term | Exploratory position |
|---|---|
| **Mission** (exploratory wording) | An undertaking towards an objective under applicable governance. Its coordination and its operational account are independent of the execution environment. This ground is now the [Undertaking](#coordination)'s. The entry is kept as an exploratory record and is not read as a forerunner (UKR-08). |
| **Workspace** (exploratory) | The context and resources for execution, isolation and collaboration. A Git worktree is one technical realisation of it, not the responsibility itself. Compare "Workspace provider" above. |
| **Contribution** (exploratory) | An identifiable output intended to advance an undertaking, independent of the environment that produced it. To be explored without mandating a first-class entity too early. The first commission uses the word: "Results represent the outcomes or contributions produced through execution." (section 4); the debrief: "Preserve contribution identity and provenance independently of environment" (section 8), a short form of desideratum D-06, contribution independence: "Useful results remain intelligible independently of their production environment." ([acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md#3-design-desiderata)). *Contribution* is also one of the three logical destination roles, with Target and Coordination, which may coincide (*Direction, 2026-12-11*; [placement and lifetimes](../../architecture/domain/placement-and-lifetimes.md)). The entry stays exploratory until the Architect moves it ([UK-08](../untangled-kitty/untangled-kitty-reconciliation.md#uk-08-result-outcome-contribution-and-acceptance)). |
| **Consolidation** (exploratory) | Possibly not one concept. The word may conflate contribution integration, record reconciliation, acceptance evidence, dependency settlement, infrastructure retirement, recovery and Mission finalisation. **Open:** whether a domain-independent consolidation concept exists at all. An adviser's hypothesis: it is domain-specific, and a Mission definition may prescribe integration, selection, reconciliation or another treatment of outputs. A procurement may select one of several valid contributions; a research study may retain contradictory findings. *Architect's direction, 2026-12-11:* "Production, integration, verification, acceptance and retirement are distinguishable concerns, not a universal sequence." (debrief, section 8). See [Incorporation](#execution). |

## Authority and architectural knowledge

| Term | Meaning |
|---|---|
| **Human in Charge** | The principle that humans hold authority over objectives, governance, delegation and architectural decisions. Authority, not a mandatory approval step in every lifecycle. |
| **Architect** | The role that holds architectural decision authority for Wayfinder: the human in charge of its architecture. The holder is listed in `.github/CODEOWNERS`. Defined in [ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md). |
| **Operator** | The one at the wheel: whoever drives the agent sessions and gives the instructions they work on. A position, not an accountability role; it confers no authority by itself. For the Crime Scene work the Architect was the operator and also holds the Architect role. *Architect's clarification, 2026-12-09* ([pull request #22](https://github.com/open-kitty/wayfinder/pull/22#issuecomment-7554478032)). Earlier records use the word, for example the operator's answers Q-01 to Q-08. |
| **Direction** | What the Architect has stated should guide the work. It applies from the moment it is given; an accepted decision record is the durable form that follows ([the Architect's answers](../../context/architect-interview-2026-12-01.md), answer 7). |
| **Intended architecture** | The desired structure and its planned evolution, distinct from observed reality. It is the one scope of Wayfinder ([ADR-0003](../../adr/0003-wayfinder-scope-authority-and-views.md)). |
| **Approved current architecture** | A term of ADR-0001 that ADR-0003 replaced. It now reads as ratified intent: intended architecture that the Architect has approved. |
| **Observed implementation** | Evidence of how the system is built and behaves. It is not a kind of Wayfinder page. Such evidence is kept apart from guidance, under [research evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/README.md#how-this-sits-with-adr-0003), or in the component repositories. |
| **Proposal** | A candidate change awaiting evaluation and explicit approval. |
| **Expectation** | A quality attribute, invariant or acceptance criterion, with a stable identifier, allocated to the responsibilities that must uphold it. |
| **Deviation** | A difference between an approved expectation and observed implementation. Not automatically a defect. |
| **Product Promise** | A documented usage scenario and behavioural expectation, owned outside Wayfinder, often expressed in Gherkin. |
| **Airlock Problem** | The failure in which the person in charge is asked to consent without an intelligible choice, so that a recorded approval proves no informed judgement. *Candidate.* The transfer archive words it differently: "Decision support or approval interaction that produces unintelligible or accidental assent" (`sources/terminology.md`); its account of 2026-11-30 includes "an accidental phone swipe or misregistered approval". *Proposed reconciliation, for the Architect's review:* keep this wording and add accidental assent: an approval that is unintelligible or accidental proves no informed judgement. See [architectural assurance](../../architecture/assurance.md#the-airlock-problem). |

## Strategic design (proposed)

These terms come from the
[strategic domain decomposition proposal](../../context/strategic-domain-proposal.md) of
the Architect and an adviser and from the Architect's terminology rulings of
2026-11-29 ([response](../../context/architect-response-2026-11-29-strategic-design.md#3-resolution-of-strategic-design-conflicts)). Ruling numbers such as C-01 refer to that
response. Concepts the proposal names without defining are on the
[domain language](../founding-solution-architecture/domain-language.md) page, not here.

| Term | Meaning |
|---|---|
| **Architectural view** | A way of representing the intended architecture. There are three so far: domain decomposition, bounded contexts and logical architecture. Ruling C-01 chose "view"; the proposal says "perspectives", a word that keeps its ADR-0001 meaning. |
| **Domain decomposition** | The view of the problem space: "concerns existing independently of implementation." ([proposal, section 1](../../context/strategic-domain-proposal.md#1-purpose-and-perspectives)) |
| **Bounded context** | A semantic boundary: "where particular concepts, rules and models apply." The bounded contexts together form one view. "The seven logical responsibilities are not automatically seven bounded contexts", and ruling C-07 says not to treat the two as interchangeable. ([proposal, section 1](../../context/strategic-domain-proposal.md#1-purpose-and-perspectives)) |
| **Logical architecture** | The view of the solution space: "responsibilities fulfilling those concerns." ([proposal, section 1](../../context/strategic-domain-proposal.md#1-purpose-and-perspectives)) |
| **Subdomain** | A subdivision of collaborative work coordination (ruling C-22). The proposal's subdomains are candidates, "not established bounded contexts"; its section 2 calls the same rows "Candidate domain". ([proposal, section 3](../../context/strategic-domain-proposal.md#3-candidate-domain-responsibilities)) |
| **Supporting domain** | A domain that enables the differentiating capability without being it, and whose capabilities existing arrangements, external systems or human practices may adequately realise. A strategic classification from Domain-Driven Design, used as a proposal and never forced ([ways of working](../../operations/ways-of-working.md#domain-modelling)). *Direction, 2026-12-09*: the organisational and accountability domain is the first of the domains of 2026-12-07 to be classified, as supporting; the others are not classified ([DA-06](../cartography/questions.md#da-06-classifying-the-domains)). The meaning given here is **proposed**, from the debrief's reason for the classification. |
| **Domain concern** | A concern of the problem space, as distinct from a logical solution responsibility (ruling C-19). No further definition is given. |
| **Domain-to-responsibility mapping** | The relationship between problem-space concerns and logical responsibilities (ruling C-06). Its arrows "indicate contributions to addressing a domain, not runtime dependencies or data ownership." ([proposal, section 4](../../context/strategic-domain-proposal.md#4-domain-to-responsibility-mapping)) |
| **Allocation** | Assigning architectural expectations to responsible solution elements (ruling C-06). Ruling C-07 keeps semantic ownership, logical responsibility and concrete component allocation apart. Not to be confused with allocating work to an actor, which the [Work package](#coordination) entry keeps apart from responsibility and participation; the one word has both uses ([UK-70](../untangled-kitty/untangled-kitty-reconciliation.md#uk-70-homonyms-and-the-compounds-of-mission)). **Open:** the verification bindings ([D-05](https://github.com/open-kitty/wayfinder/blob/173498b/docs/plans/open-decisions.md#d-05-allocation-and-verification-bindings)). |
| **Application domain** | The domain of the work being coordinated, such as software development (ruling C-22). "None is intrinsic to collaborative work coordination." ([proposal, section 2](../../context/strategic-domain-proposal.md#2-candidate-domain-map)) |
| **Solution mechanism** | Examples only, no definition: "Git, CLI, harnesses, event buses and services are solution mechanisms". ([proposal, section 2](../../context/strategic-domain-proposal.md#2-candidate-domain-map)) |
| **Bounded context canvas** | A page that describes one bounded context in fixed sections. The proposal gives an instruction, not a definition: "Adapt the DDD Crew canvas with explicit decision authority, exclusions and candidate guarantees." ([proposal, section 5](../../context/strategic-domain-proposal.md#5-wayfinder-bounded-context-canvas)) |

## Research vocabulary

Working vocabulary of the research programme: Operation Legacy, Excavation,
Crime Scene, Independent Lives and the investigation of Charter. Every term
here is *Research vocabulary* unless marked, and none is part of a domain's
language. Wording is from the transfer archive, `sources/terminology.md`,
unless stated. Examples marked "witness account" are from the coordinating
agent's witness account of 8 December (transfer archive,
`sources/supporting/orchestrator-friction-analysis.md`). Mechanisms, evidence
levels and counterexamples are on the
[research programme](../../plans/research-programme.md#mechanisms).

### Complexity and assurance

| Term | Meaning |
|---|---|
| **Essential domain complexity** | "Complexity necessary to fulfil the intended capability." |
| **Inherent technical complexity** | "Complexity arising from genuine infrastructure, concurrency or failure constraints." |
| **Deliberate trade-off** | "Complexity accepted for an identifiable benefit." |
| **Accidental complexity** | "Complexity arising from a chosen realisation rather than the underlying problem; not necessarily removable at reasonable cost." A *general term*, used with that qualification. |
| **Compensatory complexity** | "Mechanisms addressing limitations or side effects of other mechanisms; may be necessary." Not itself an anti-pattern; compare Compensatory Complexity Accumulation below. |
| **Transitional complexity** | "Complexity required while old and new mechanisms coexist." Example: the option B fix for #8009, "Transitional complexity; correctly bounded by the operator" (witness account). |
| **Vestigial complexity** | "Mechanisms retained after their original purpose disappears." Example: a code-quality scanner kept running while its token was broken, "Vestigial while broken" (witness account). |
| **Enforcement complexity** | "Cost and interacting constraints introduced by checking, enforcing, escalating and remediating expectations." Example: "several guards that defend the same guarantee at different layers, each failing closed on its own terms" (witness account). |
| **Proxy-induced complexity** | "Additional constraints or artefacts generated by optimisation of an indicator rather than its intended benefit." |
| **Assurance debt** | "Maintenance obligations and misplaced confidence introduced by the manner in which assurance is established." Marked a candidate term in the source. "Legitimate verification is not debt merely because it costs effort." |
| **Incidental defect** | "Ordinary implementation error, not by itself evidence of architectural inadequacy." |

### Behaviour and governance

| Term | Meaning |
|---|---|
| **Goodhart Agent** | "Optimisation of observable proxies of engineering quality at the expense of their intended purpose." *Candidate anti-pattern*; *research hypothesis*. "Requires evidence connecting conduct to incentive, not merely suspicious code." The Architect's examples, such as proposing a hundred getter and setter tests after adding twenty DTOs to hold coverage, are reported observations. Counterexample: a nightly-only security scan is misplaced enforcement, "not Goodhart" (witness account). |
| **Performative adherence** | "Observable compliance ceremony without demonstrated intended benefit; e.g. retrospectively manufacturing a TDD sequence." The archive also says "performative compliance". The Core investigation reports "retro-ordered red-first: 2 of 122". |
| **Structural ossification** | "Verification of incidental implementation structure that obstructs behaviour-preserving change; genuine architectural contracts are excluded." Example: tests that "encoded git internals rather than behaviour" (witness account). Counterexample: tests that pin an intended architectural boundary. |
| **Disproportionate enforcement** | "Blocking or rework whose cost is unjustified by the importance and applicability of the expectation." Example, reported by the Architect: runs blocked or revised for unsigned commits and model names in commit messages. |
| **Normative closure** | "Effective binding obligations resulting from selection, relationships and applicability; distinct from accessible knowledge." Example, reported from First Light: unrestricted dependency traversal "placed 159 artefacts in force". |
| **Semantic Firewall** | "Escalate the intended guarantee, authority, alternatives and consequences rather than incidental implementation dilemmas." *Candidate pattern.* Example: decide "whether accepted work must remain recoverable after environment removal, not how to reconstruct a lane-tip ref" (transfer archive, `sources/legacy-remediation.md` § Proposed semantic firewall). |

### Enforcement interaction

Source: the witness account and the qualification function's assessment,
8 December. "Candidate research vocabulary, not ratified Charter semantics."

| Term | Meaning |
|---|---|
| **Compliance-induced non-compliance** | "Normal operation generates artefacts violating its own governing expectations, requiring corrective work." Example: the tool creates unsigned commits by default where signing is expected. |
| **Enforcement inversion** | "Lower-consequence deviations receive stricter practical enforcement than consequential violations." *Proposed illustration (this page):* commit-trailer rewrites are enforced while unsigned commits still reach `main`; the witness account records one such pull request as auto-merged. |
| **Assurance invalidation cascade** | "Satisfying one expectation invalidates evidence or authorisation established elsewhere." Example: a guard-driven rewrite changed a head SHA and voided a landing authorisation naming that SHA. |
| **Discretion collapse** | "Recommendations or context-dependent expectations are treated as unconditional obligations." Example: "Agents read 'preferred' as 'blocking'" (witness account). |
| **Continuity of authorisation** | "Validity of an authorisation across explicitly permitted non-material transformations, provided all relevant conditions remain satisfied. Identical trees alone are insufficient." The witness account recommended authorising "a tree or a `range-diff`-equivalent head". **Recorded operational position:** the recorded operational position of 8 December (the qualification function's record): SHA authorisation remains in force pending an explicit policy change; tree equality alone is insufficient. It is not ratified policy, and the reason is not recorded (transfer archive, `sources/legacy-remediation.md` § 8 December — landing and assurance checkpoint). **Open** ([DA-28](../cartography/questions.md#da-28-continuity-of-authorisation)). |
| **Misplaced enforcement** | "A check operates at a boundary or time that fails to protect the intended decision effectively." Example: a security scan that ran only nightly let advisories reach `main` (witness account). |

### Lifetimes

| Term | Meaning |
|---|---|
| **Independent lifetimes** | "Undertaking, environment, contribution, evidence and dependencies may have different validity and retirement conditions; exploratory model, not universal ontology." *Research hypothesis.* See [Independent Lives](https://github.com/open-kitty/wayfinder/blob/main/docs/research/independent-lives/00-synthesis.md). *Architect's direction, 2026-12-11:* "Retain the Independent Lives distinction between undertaking, execution environment, contribution, evidence and dependency lifetimes." "The completion or retirement of one does not automatically justify the retirement of another." ([first commission](../../context/architect-direction-2026-12-11-untangled-kitty.md#14-placement-incorporation-and-independent-lifetimes), section 14). The debrief: "Preserve independent lifetimes of undertaking, environment, contribution, evidence and dependencies." ([debrief](../../context/design-debrief-2026-12-11-untangled-kitty.md#10-placement-and-independent-lifetimes), section 10). Carried as desideratum D-02: "Activities, contributions, resources and assurance can evolve independently." The same source says the model "should be organised around relationships between independently meaningful concerns rather than a single overarching lifecycle" ([acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md#4-independent-lifetimes-and-relationships)). The desiderata are design aids, "not compulsory implementation features or compliance checklists" (debrief, section 11). The commission calls the research "the earlier findings": "Preserve and reconcile the earlier findings concerning independent lifetimes and execution arrangements." ([first commission](../../context/architect-direction-2026-12-11-untangled-kitty.md#13-dependencies-contributions-and-execution-arrangements), section 13). The research standing is unchanged. The commission states continuity of required availability as the intended guarantee; who owes it is **Open** ([UK-11](../untangled-kitty/untangled-kitty-reconciliation.md#uk-11-standing-of-independent-lifetimes-and-dependency-continuity)). See [placement and lifetimes](../../architecture/domain/placement-and-lifetimes.md). |
| **Continuity of required availability** | "Preserve what a legitimate dependent needs; replacement or explicit renegotiation may suffice instead of retaining the original resource." Held in two standings at once: a research hypothesis from Independent Lives, and a candidate guarantee in the Architect's direction, whose owner and obligations still need contractual elaboration (*Direction, 2026-12-11*). *Architect's direction, 2026-12-11:* "The intended guarantee is continuity of required availability, not indefinite retention of every original resource." "Substitution, transfer or explicit renegotiation may satisfy that guarantee." ([first commission](../../context/architect-direction-2026-12-11-untangled-kitty.md#14-placement-incorporation-and-independent-lifetimes), section 14). The debrief: "Earlier Independent Lives findings motivate continuity of required availability, not indefinite retention of original resources." (section 8). Desideratum D-10, dependency continuity: "Required capabilities, information and contributions remain available or are appropriately substituted."; and "a dependency may establish a need for continued availability without requiring preservation of the original execution environment" ([acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md#4-independent-lifetimes-and-relationships)). Recorded as the intended guarantee; no owner is named, the research standing is unchanged, and who owes the availability is **Open** ([UK-11](../untangled-kitty/untangled-kitty-reconciliation.md#uk-11-standing-of-independent-lifetimes-and-dependency-continuity)). |
| **Lifetime conflation** | "Lifetime conflation can produce failures when work, authority, evidence, and dependent obligations move on different schedules" (transfer archive, `index/hypothesis-index.md`). *Research hypothesis* (an adviser's), endorsed for investigation. Independent Lives supports it for one incident family, partly for another, and not as a general explanation. The five-part model fails on procurement, research synthesis and shared editing. |
| **Architectural entanglement** | Not defined in the sources. Operation Legacy's wording only: legitimate responsibilities whose "implementation appears entangled across lifecycle state, lane topology, acceptance cleanup, Git references and consolidation bookkeeping" (transfer archive, `sources/legacy-remediation.md` § Hypothesis). *Research hypothesis.* |
| **Ownership and concurrency problems** | Failures from an ownership boundary (one Mission's landing changed another's records) or from races between writers. A competing explanation to lifetime conflation, not part of it: "These failures need no entanglement." |

### Patterns and anti-patterns

| Term | Meaning |
|---|---|
| **Repair treadmill** | "Hypothesised cycle in which fixes generate constraints and further failures requiring more fixes." *Research hypothesis.* "Independent Lives observed one complete loop in its limited historical window; not established as dominant." |
| **Compensatory Complexity Accumulation** | "Successive corrections address consequences without reducing the generating constraint." *Candidate anti-pattern.* Strongest candidate: the consolidation axes, where each addresses a real incident and "Whether the axes overlap is unknown" (witness account). The architectural-coherence research names a close tendency, [corrective accumulation](https://github.com/open-kitty/wayfinder/blob/main/docs/research/architectural-coherence/README.md#candidate-behavioural-tendencies). *Proposed reconciliation, for the Architect's review:* one phenomenon; "corrective accumulation" names the behavioural tendency, "Compensatory Complexity Accumulation" the anti-pattern. |
| **Constraint Removal Before Compensation** | "Investigate removing or relocating the generating constraint before adding another corrective layer." *Candidate pattern.* Purpose before proxy gives it an operational form. |
| **Content Duplication as Capability Compensation** | "Copying reusable content to compensate for insufficient composition capability." *Candidate anti-pattern.* Example: the First Light C1 specimen, kept as "evidence of forced duplication", not as a maintained pack. |
| **Rewrite Death Spiral** | "Repeated replacement resets accumulated liabilities without changing mechanisms that regenerate them." *Endorsed candidate*, candidate anti-pattern. Rewriting itself is not the anti-pattern. A "candidate causal model, not an observed repeated cycle in Spec Kitty" (transfer archive, `sources/emerging-patterns-and-experiments.md` § Candidate anti-pattern — Rewrite Death Spiral). |
| **Historical Calcification** | The progressive accumulation of constraints, structures, practices and assumptions whose continued applicability is not reassessed enough as the system and its context change: historical arrangements acquire continuing authority merely by being retained, even when their purpose can be served differently or no longer applies. *Direction, 2026-12-11*, to include it ([commission](../../context/architect-direction-2026-12-11-historical-calcification.md)); name and formulation proposed by an adviser. Candidate failure pattern; its causal model is a candidate. Not a claim that every old mechanism is defective: retention is not automatically debt, and historical evidence is not current authorisation. Related to, not a synonym of, structural ossification, compensatory complexity, assurance debt, performative adherence and the Rewrite Death Spiral. See [failure patterns](../../handbook/failure-patterns.md#historical-calcification). |
| **Accommodation Creep** | Special accommodations generate further variation and friction. *Candidate*, named in the [Historical Calcification commission](../../context/architect-direction-2026-12-11-historical-calcification.md); Operation Switchyard supports it only in part. See [failure patterns](../../handbook/failure-patterns.md#not-the-same-as-its-neighbours). |

## Where definitions disagree

Each disagreement is kept in its entry. The reconciliations are proposals,
for the Architect's review. None is settled here.

| Term | How the sources differ | Proposed reconciliation |
|---|---|---|
| Charter | The logical responsibility (Wayfinder) against "selected and identified ways of working" (2026-12-08). | Keep both as named senses: the responsibility and a selected set. |
| Selected Charter | Capitalised only in the commission and the archive's indices; the archive's sources say "selected Charter". | Treat it as the selected-set sense of Charter, not a further concept. |
| Activation | The service merges selection and activation; 2026-12-08 separates them. | Selection establishes a Charter; activation applies it in a context. The service's document records both at project scope. |
| Active Charter | One per project (the service) against "contextual activations" (2026-12-08). | One-per-project is the service's record at project scope. Whether other contexts carry activations stays open. |
| Live governance | "Work in flight sees the change" (2026-12-01); ADR-0085 "live unless the active charter pins a version" (reported); "Do not assume universal revision pinning or universal immediate adoption" (2026-12-08). Composition scenario S6 already keeps adopted guidance until a new adoption. | Liveness is the service's default. Which revision applies to work in flight is a governance decision of the activation. |
| Offering | "The buffet … made of Charter Packs" (the service) against "ways of working, before contextual selection" (2026-12-08). | Same collection; use the 2026-12-08 wording for the concept, the service's for its realisation. |
| Value scores | "Avoid reducing values to a simplistic numerical ranking" (2026-12-03) against signed scales (2026-12-08). | A change of representation, not of principle: no score confers activation authority. |
| Creed and ethos | Per-profile Creeds (2026-12-08) against a profile's "ethos", "not a list of weights" (the service). | Open. Decide whether they are one concept before modelling either. |
| Relationships | Supporting, competing, exclusive (commission); tension, mutual support, exclusivity (archive); `tension` only (the service). | The same three kinds; the service carries one. |
| Adherence level | Expected adherence (2026-12-08) against the service's three-level `enforcement` field, whose "required" has three meanings (R8). | The field is the nearest carrier of expected adherence; enforcement responses are a separate concept. |
| Continuity of authorisation | "Authorise a tree or a `range-diff`-equivalent head" (witness account) against "tree equality alone insufficient" (the qualification function's record, 8 December). | None proposed. The 8 December record is the [recorded operational position](#enforcement-interaction), not ratified policy; the question is open (DA-28). |
| Compensatory Complexity Accumulation | The anti-pattern (archive) against the tendency "corrective accumulation" (research). | One phenomenon, two roles: anti-pattern and tendency. |
| Airlock Problem | Wayfinder omits accidental assent and decision support. | Add accidental assent to Wayfinder's wording. |
| Performative adherence | "Adherence" (Terminology) against "performative compliance" (the 2026-12-08 record). | Use "performative adherence". |
| Doctrine | Superseded by "charter" (2026-11-30); some founding-source pages still use it. | Leave verbatim records unchanged; use "charter" in new pages. |
| Mission type | Configuration with "lifecycle definitions, guards and assets" (2026-11-30) against reusable coordination knowledge that may "prescribe or recommend" and "deliberately permit contextual discretion" (2026-12-11). | The entry leads with the 2026-12-11 meaning. Whether the configuration is part of the recipe or of a Mission definition, and how binding parts are told from advisory ones, stays open (UK-05). The disagreement matters because guards carry guarantees. |
| Governed Operation | The arrangement (first commission, section 4; debrief) against the directly invoked work (first commission, section 8). | Use it of the arrangement and say "directly invoked Work Package" for the work (supported consequence; definition open, UK-02). |
| Allocation | Assigning architectural expectations to solution elements (ruling C-06) against allocating work to an actor (2026-12-11). | Two uses of one word. Say which is meant (UK-70). |
| Event model, Events | "Authoritative" history (founding sources; [INV-03](../founding-solution-architecture/invariants.md#inv-03-progression-is-authoritative-in-the-event-model)) against "A bus or ledger does not establish completeness or authoritative reconstruction" (2026-12-11). | None proposed. The invariant is not changed here; the question is UK-10. |

## Earlier wordings

Wordings that a later direction refined or replaced, kept so that older
records can be read. They have no current authority. Each source record
holds the original. Entries the direction of 11 December did not change are
not listed. One row, Undertaking, records a wording that is read as
compatible with the current one.

| Term | Earlier wording | Date and standing | What changed |
|---|---|---|---|
| Mission | "A particular undertaking in pursuit of an objective." | Confirmed 2026-11-30 | The committed pursuit is now the Undertaking (2026-12-11). |
| Mission | "An undertaking to which we have committed in pursuit of an Objective." It comes into existence through commitment, "not merely through considering possible work". One Objective may motivate several Missions. Research and planning are Missions like any other. | Confirmed 2026-12-07 | As above. Each statement now reads of the Undertaking ([what stays true](https://github.com/open-kitty/wayfinder/blob/173498b/docs/architecture/domain/undertakings-and-coordination.md#what-stays-true)). |
| Mission | "A Mission represents an arrangement supporting coordinated pursuit of an Objective." | Architect's direction, 2026-12-11 (first commission, section 4) | Refined the same day: Mission and Governed Operation are names for recognisable arrangements, not a partition. |
| Undertaking | "An Undertaking represents committed pursuit of an Objective, independent of coordination arrangement, Mission Type, workflow, coordinating actor, topology, storage, formality or number of actors or Work Packages." Also "Commitment establishes the undertaking." (debrief, section 1). | Direction, 2026-12-11 (reconciliation commission, section 2; first commission, section 4) | Decided the same day as "the pursuit of an objective within an established scope". Only the defining phrase changed. Independence from the arrangement still holds as direction. The earlier phrase is read as compatible (*Candidate interpretation*, this page's reading); no commitment ontology is required. |
| Objective | "What is sought." Then "A more tangible, measurable target to reach." Then "An Objective describes an intended, verifiable outcome." | Confirmed 2026-11-30; confirmed 2026-12-07; first commission, 2026-12-11 | "An intended outcome" (reconciliation commission). |
| Goal | "A stated aim … not yet allocated to a Mission type." | Confirmed 2026-11-30 | Goal and Objective are two concepts (2026-12-07). |
| Commissioning | "Establishing an authorised commitment to undertake a Mission." | Candidate vocabulary, 2026-12-07 | Commitment establishes the Undertaking; the arrangement is chosen separately. |
| Mission type | "A reusable definition of how an undertaking may be conducted: Charter's *recipe*, for example software development, research or writing, with its lifecycle definitions, guards and assets. It is introduced by configuration. A Mission is one undertaking, not the reusable definition." | Confirmed 2026-11-30 | Reusable coordination knowledge, not a prerequisite. The configuration question is open (UK-05). |
| Mission definition | "The applicable configuration for a Mission." | Founding sources | Restated for coordinated work generally. |
| Work package | "A unit of work inside a Mission: at base a collection of tasks to carry out. Its granularity is not predefined, and it may delegate fulfilment to another Mission." | Confirmed 2026-11-29 | Not only inside a Mission; defined by coherence, not by its tasks. |
| Work package | "A Work Package represents a coherent, valuable increment of intended work allocated to a responsible actor." | Architect's direction, 2026-12-11 (first commission, section 4) | Refined the same day: the reconciliation commission does not carry the single responsible actor over as universal and leaves allocation cardinalities open (UK-64). |
| Campaign | A large undertaking "whose work packages are complete Mission executions". | Confirmed 2026-11-29 | Restated as delegation to a further pursuit. |
| Child Mission | "A Mission to which a work package delegates its fulfilment." | Founding sources | Restated as the delegated pursuit, however coordinated. |
| Progression | "The authoritative sequence of a Mission's transitions, recorded in the event model." | Founding sources | Covers work and its coordination; recording does not establish authority or completeness. |
| Fulfilment | "Whether a Mission or work package achieved its intent." | Before 2026-12-07 | A property of the Undertaking (2026-12-07). |
| Dispatcher | "A coordinating agent session for a line of work." | Wayfinder's practice | The architectural sense is a coordinating actor (2026-12-11); the practice sense remains. |
