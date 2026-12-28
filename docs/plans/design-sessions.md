---
title: Design session companion
description: The Architect's way of working, the first session on what a Mission is, and the question catalogue to challenge an emerging model against. Not a questionnaire.
doc_status: deprecated
updated: 2026-12-07T00:00:00Z
type: Plan
kind: Planning
tags: [strategic-design, design-sessions, discussion-companion, candidate]
sidebar:
  order: 3
related:
  - ref: context/architect-response-2026-11-29-strategic-design
    note: Section 5 sets out how the design sessions work and names the first session.
  - ref: context/strategic-domain-proposal
    note: The proposal most questions are drawn from; section 8 names the opening question.
  - plans/open-decisions
  - plans/elaboration-inputs
  - plans/strategic-design-conflicts
  - context/glossary
---

# Design session companion

*Plan.*

> [!NOTE]
> **A record from before the reconciliation of 11 December 2026.** This page
> was written for earlier design sessions and is kept as it was. Identifiers
> such as `D-nn` and `DA-nn`, and phrases such as "seven logical
> responsibilities", refer to the reference as it stood then. The current
> reference starts at the [architecture overview](../architecture/README.md);
> what is undecided is on the one [worklist](./open-decisions.md). This page
> decides nothing.

This page is a companion for the design sessions of the Architect and an adviser
(the external assistant that reviews this work). It holds the first session's
question, the Architect's way of working, and a catalogue of 45 questions,
grouped by session, to challenge an emerging model against. Nothing has to be
answered in order, and one answer may settle several questions. In the
Architect's words: "The question catalogue should serve the design. The
design should not serve the question catalogue."

> **"What exactly is a Mission, independently of the system that coordinates it?"**
>
> The first design session
> ([response](../context/architect-response-2026-11-29-strategic-design.md),
> section 5; [proposal](../context/strategic-domain-proposal.md), section 8).

## How the design is worked

The [design handbook](../handbook/design-sessions.md) describes the working
approach as the Architect stated it on 2026-12-01. The statement below is the Architect's
earlier one.

The Architect's way of working
([response](../context/architect-response-2026-11-29-strategic-design.md),
section 5):

1. Develop a coherent conceptual model through architectural discussion.
2. Explore its implications using concrete examples from different application
   domains.
3. Challenge the emerging model against the question catalogue.
4. Identify contradictions, omissions, and consequential trade-offs.
5. Record decisions and their rationale.
6. Formalise the resulting architectural knowledge.

"A single coherent conceptual decision may resolve several questions across
multiple sessions."

"The seven logical responsibilities remain the candidate architectural baseline.
Their preservation does not require prematurely fixing their semantic
boundaries."

## The first session

**What exactly is a Mission, independently of the system that coordinates it?**

"Explore the concept before introducing implementation mechanisms, persistence
arrangements, service boundaries, or existing Core abstractions." "The resulting
model should inform subsequent discussions of identity, lifecycle, fulfilment,
composition, delegation, authority, and relationships to artefacts."

Examples from different application domains to keep in view: a research study,
a book, a conference, a kitchen renovation, a dinner for eight, a software
increment.

The questions under [What a Mission is](#session-1-what-a-mission-is) are the
nearest material in the catalogue. No later session is scheduled here; the
Architect and an adviser set them.

## The squad-drafted coordination model

A squad drafted a coordination model on a working branch. Its last commit,
`acdcab7`, is kept only as an archival reference labelled as an unadopted
exploratory design; the working branch is not kept
([closeout](../context/architect-response-2026-11-29-closeout.md), section 6). The Architect ruled: "Do not adopt
the independently drafted coordination model as architectural direction. Its
questions and identified concerns may inform the design discussions. Its
unsupported assertions and historical implementation-derived proposals must not
become normative by default. No further independent coordination-model
elaboration is requested at this stage." Some questions below were first
noticed while examining it; none of its answers, terms or rules is carried
here.

## The catalogue

**How to use it.** Each question is asked plainly, with the source text or an
example that raises it, and says what it **bears on**: an
[open decision][od] (D-nn), an [elaboration input][ei] ("input n" is the group
for step n of the earlier model), a candidate subdomain of the
[decomposition][dd], a field of the candidate [Mission Coordination canvas][mc],
or a register entry on the [invariants][inv] and [acceptance scenarios][as]
pages. Where a question carries one of the remaining uncertainties of the
[strategic design account][cf], it names it (C-nn). The group headings keep the
labels of the earlier agenda so that links to them still work; they are topics,
not a schedule. Words are the founding sources' and the proposal's; this page
defines nothing (see the [glossary][gl] and the [domain language][dl] page).
"Dossier 04" is section 04 of the [inception dossier][dos]; "Brief" is the
[inception brief][brf].

### Conceptual decisions that bear on several questions

One answer may settle many questions at once. These clusters are not a
decomposition of the design, only a reading aid.

| A conceptual decision about | Bears on |
|---|---|
| What a Mission is: intent, objective, definition and identity | 1.1, 1.2, 1.4, 1.5, 7.1, P.4 |
| Ending, achieving and fulfilment | 1.3, 2.2, 4.2, 6.4 |
| What a transition is, and what is pending | 3.1, 3.4, 3.6, 6.2 |
| Evidence and outcome | 3.2, 4.1, 4.4, 6.4, 7.2 |
| Authority and delegation | 2.4, 5.1 to 5.5, 6.1, P.2, P.3 |
| Composition and recursion | 1.2, 2.1, 6.2, 6.3, 6.5 |
| Definitions over time | 2.4, 2.5, 4.3, 4.5 |
| Words and boundaries between models | 2.6, 7.1 to 7.6, P.1, P.6 |

**Four distinctions to keep apart.** The Architect asks that discussion
distinguish **semantic ownership**, **decision authority**, **information
stewardship** and **physical persistence**
([closeout](../context/architect-response-2026-11-29-closeout.md), section 2).
They are "candidate conceptual distinctions, not newly ratified architectural
invariants". This page does not define them. When a question asks who "owns" or
"holds" something, it helps to say which of the four is meant.

---

## Session 1: What a Mission is

The glossary says: "Mission: The domain object of coordination: an intent
pursued under an applicable Mission definition." Dossier 02 says Spec Kitty lets
"humans and artificial intelligence collaborate towards shared objectives". The
brief requires that other domains, "research, writing, organisational work, and
personal projects, must be expressible". The glossary defines a Mission through
Charter and the engine; the first session asks for a meaning without them (C-12).

*Added 2026-12-01.* The Architect's clarification of objective, goal, Mission
type and Mission is on
[distinctions](../handbook/distinctions.md#what-the-architect-has-since-clarified).
It answers no question below.

**1.1 Is a Mission the intent itself, or an intent pursued under a definition,
and can the intent change while it stays the same Mission?** "Redo the kitchen"
is an intent long before there is a plan; a wedding moves to another year; a
book's scope halves. Are "intent" and "objective" one concept or two? Dossier 02:
"Humans retain authority over objectives".
*Bears on:* [D-07][d07]; [input 1][ei1]; the boundary between work definition
and work coordination; glossary "Mission".

**1.2 Is "Mission or work package" a property of the work, or of the point of
view?** A chapter is a Mission for its author and a work package of the book.
Dossier 04: "A mission decomposes intent into work packages and tasks". Brief:
recursion "must not require special engine entities for every organisational
level".
*Bears on:* [D-06][d06]; [input 1][ei1]; work coordination; canvas
[Owned concepts][mc-own].

**1.3 Is ending a Mission the same as achieving it, can achieving be partial,
and must every Mission end?** A conference is called off; a study ends with "no
effect"; eighty of a hundred participants are recruited; keeping a garden never
ends. Dossier 08: "Distinguish fulfilment from mere terminality." Dossier 04 puts
terminality in the candidate semantic floor.
*Bears on:* [D-06][d06]; work coordination, work definition; canvas
[Business rules and candidate guarantees][mc-gua].

**1.4 Must the objective be shared?** A personal project has one person. Dossier
02 says "shared objectives"; the brief names "personal projects". Is an
assistant a participant in the domain sense?
*Bears on:* collaborative execution, and its candidate classification as core.

**1.5 What belongs to a Mission: its products, its representations, or only its
record, and what holds its identity?** A book leaves an artefact; a dinner
leaves nothing durable; a study leaves data, a paper and knowledge. The same
Mission may appear as a tracker epic, a folder of files or a board on a wall.
Dossier 06: "Mission planning artefacts are not operational state." Dossier 04:
"External tracker mappings do not define the domain model", and "Keep mission,
work package, execution attempt and session distinct."
*Bears on:* [D-09][d09], [D-10][d10]; [input 1][ei1], [input 4][ei4]; work
context, work coordination, operational awareness; INV-04; canvas
[Explicit exclusions][mc-exc].

---

## Session 2: Lifecycle definitions

**2.1 How many lifecycles does a Mission have, and is it of exactly one kind?**
Shopping and cooking may follow different steps; a study includes writing a
paper; a conference includes catering. Glossary: "Mission type: A Charter-defined
kind of Mission".
*Bears on:* [D-06][d06], [D-07][d07]; work definition; canvas
[Owned concepts][mc-own], [Inbound communication][mc-in].

**2.2 Where do terminality and fulfilment come from, can a terminal state be
left, and is cancellation a concept of the floor?** A published chapter is taken
out of print; a cancelled event is revived. Dossier 04: "Exact dependency
satisfaction, cancellation and child fulfilment semantics remain open." INV-01
forbids engine-owned state names.
*Bears on:* [D-06][d06]; work definition, work coordination; canvas
[Open design questions][mc-odq] (recovery).

**2.3 Is "state" what a definition declares, or where a Mission is now?**
**Ruled** (C-25): "Declared lifecycle states and their meanings belong to work
definition. The current state of a running Mission belongs semantically to
coordination. This does not establish physical data ownership or persistence
arrangements." Kept here because the distinction bears on 3.4, 3.6 and 4.3.
*Bears on:* canvas [Owned concepts][mc-own]; glossary "Lifecycle".

**2.4 What is bound when a definition revision is bound, and when does a
governance change reach running work?** D-07 asks "Whether a running Mission
keeps the definition revision it started with, and how it moves to a newer one."
A person in charge forbids an asset or adds a stop while Missions are running.
*Bears on:* [D-07][d07], [D-08][d08]; work definition, governance; canvas
[Open design questions][mc-odq] (definition versioning).

**2.5 Who notices a definition that cannot work?** A lifecycle with no reachable
end; two work packages that each wait for the other.
*Bears on:* [D-06][d06]; work definition, operational awareness.

**2.6 Where do tasks sit, and how do task and activity relate to work
package?** Dossier 04 decomposes a Mission into work packages "and tasks" and
gives tasks no semantics. The coordination semantics exclude "a predetermined
hierarchy of projects, epics and tasks". The proposal lists "task" and
"activity" under work definition; the glossary has "Work package", which the
proposal does not name (C-11).
*Bears on:* [D-06][d06]; [input 1][ei1]; work definition, work coordination;
glossary "Work package".

---

## Session 3: Coordination semantics

**3.1 How many values does judging a guard have?** A guard that waits for an
editor, a running child or an unfinished dependency: is it "not satisfied", or
not yet decidable? Can something other than the engine judge a guard and report
a verdict?
*Bears on:* [D-06][d06], [D-08][d08]; work coordination, governance; canvas
[Open design questions][mc-odq] (guard evaluation boundaries).

**3.2 Is evidence only what a guard is judged on, and what makes it valid, for
how long?** Dossier 05: "The engine identifies required guards, actions and
evidence", three required things. Last week's approval of an older draft; an
ethics approval that lapses.
*Bears on:* [D-08][d08] (evidence validity); [input 2][ei2]; governance,
collaborative execution; canvas [Inbound communication][mc-in],
[Business rules and candidate guarantees][mc-gua].

**3.3 Between what is a dependency, and who says when it is satisfied?**
"Shopping before cooking." D-06 leaves "dependency satisfaction" open. The
proposal lists "dependency" under work coordination.
*Bears on:* [D-06][d06]; work coordination, work definition.

**3.4 How many transitions may be pending on one Mission or work package, and
what is the concept called?** The glossary says "Pending transition execution";
the canvas says "pending transition" and "pending execution semantics"; the
AS-04 note says "A pending execution" (C-23).
*Bears on:* [D-08][d08] (concurrency); work coordination; canvas
[Owned concepts][mc-own].

**3.5 When two people request a transition of the same Mission or work package
in separate copies of the record, what does "decided" mean?** INV-05:
"Coordination semantics do not change with the workspace storage arrangement."
Dossier 05: the direction "does not prescribe a new broker, queue, daemon or
scheduler". The canvas names "consistent transition decisions" and "no
competing progression authority".
*Bears on:* [D-08][d08], [D-09][d09]; INV-05, AS-06; work coordination, version
management; canvas [Business rules and candidate guarantees][mc-gua].

**3.6 What stages does a transition request pass through, and is a transition
one act?** Can a request be accepted for consideration before it is decided, or
stopped before it is decided? May a definition ask for work after
authorisation, such as a notification? The glossary keeps a pending transition
"Distinct from lifecycle state".
*Bears on:* [D-06][d06], [D-08][d08] (cancellation, durable requests); work
coordination; canvas [Open design questions][mc-odq] (transition atomicity,
pending execution semantics).

---

## Session 4: Execution outcomes

**4.1 Must every execution pass through Events?** The brief says "Execution can
be mediated through Events"; Dossier 05 states it without "can". Must a
person's offline work be reported to count?
*Bears on:* [D-08][d08]; collaborative execution, operational awareness; canvas
[Outbound communication][mc-out].

**4.2 How many kinds of failure are there?** Dossier 05: "Distinguish failed
verification from infrastructure failure." Is an explicit decline ("cannot do
this") a third kind? INV-06 forbids a transition left silently pending.
*Bears on:* [D-08][d08]; AS-08; collaborative execution.

**4.3 After an interruption, what does recovery read, and who decides when an
action cannot safely be repeated?** AS-04: "Pending progression is recovered
from authoritative events after an interruption." A deposit payment may or may
not have gone through. Dossier 02: "human participation in every operation is
not mandatory".
*Bears on:* [D-07][d07], [D-08][d08] (recovery), [D-09][d09]; INV-12, AS-06;
collaborative execution, governance, information persistence; canvas
[Business rules and candidate guarantees][mc-gua] ("recoverable mission
state").

**4.4 What must an outcome contain to count, and what if two reports of one
request differ?** An outcome that says "success" and nothing else.
*Bears on:* [D-08][d08] (evidence validity, duplicate delivery, correlation);
collaborative execution, work coordination, work definition.

**4.5 Does time belong in coordination?** Deadlines, evidence that expires, a
request pending forever.
*Bears on:* [D-06][d06], [D-08][d08]; work coordination, operational awareness.

---

## Session 5: Authority

**5.1 Is a person who does the work an execution provider?** Is a person's
judgement (a decision) different in kind from a person's work?
*Bears on:* [D-08][d08]; collaborative execution, governance; canvas
[Inbound communication][mc-in] ("Execution outcomes", "Authorised
interventions").

**5.2 Where is authority to request checked: when the request is made, when it
is decided, or both?**
*Bears on:* [D-08][d08] (authorisation); governance, work coordination; canvas
[Decision authority][mc-auth].

**5.3 Who places deliberate friction?** Brief: "Preserve deliberate friction
where judgement, safety, or governance requires a stop."
*Bears on:* INV-12; [D-08][d08]; governance; canvas
[Business rules and candidate guarantees][mc-gua].

**5.4 What is an "authorised intervention", and what may it do?** The canvas
lists it as inbound. The proposal's operational awareness names "intervention"
as a concern and "impediment" and "observation" as concepts. INV-09: outcomes
are evidence, not authority.
*Bears on:* [D-08][d08]; governance, work coordination, operational awareness;
canvas [Inbound communication][mc-in].

**5.5 Is "authority" one concept or several, and which part of it does the
Mission Engine hold?** The word names the Architect's approval, human authority
over objectives (INV-12), the canvas's "Decision authority" over progression,
and a component's authority over its contracts. The illustrative mapping draws
governance to the Mission Engine as well as to Charter (C-08).
*Bears on:* governance; canvas [Decision authority][mc-auth].

---

## Session 6: Recursion

*Added 2026-12-01.* What the Architect confirmed about recursion, and an
adviser's candidate interpretation, are on
[coordination semantics](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/coordination-semantics.md#recursive-composition).
The questions below stay as asked.

**6.1 Is delegation one concept or several?** A work package delegates
fulfilment to a child Mission (glossary "Child Mission"); work is delegated to a
provider through an execution request; humans hold authority over delegation
(INV-12). The proposal lists delegation under work coordination and under
governance (C-24).
*Bears on:* [D-06][d06]; work coordination, governance.

**6.2 Where does delegation to a child sit in a transition?** Is the parent's
transition pending for the child's whole life, or does a later transition have a
guard on the child's progression?
*Bears on:* [D-06][d06]; work coordination; canvas
[Open design questions][mc-odq] (recursive delegation).

**6.3 How many parents may a child have, and what governs it?** Two work
packages need the same result. A child study follows a different protocol from
its parent programme.
*Bears on:* [D-06][d06] (cycle prevention), [D-07][d07]; work definition, work
coordination.

**6.4 What passes between a child and its parent when either ends?** Dossier 04
leaves open "how child outcomes become parent evidence". A parent is called off
while a child runs.
*Bears on:* [D-06][d06]; INV-09; work coordination, operational awareness;
canvas [Inbound communication][mc-in].

**6.5 Where do restrictions on depth live, and may a surface show less than the
model allows?** Answer Q-13: restrictions on hierarchy, as policy, may name
Charter as their holder. Dossier 06: "Visible hierarchy must not limit
underlying capability."
*Bears on:* [input 4][ei4]; governance, operational awareness; Presentation.

---

## Session 7: Context boundaries

*Added 2026-12-01.* Exploratory wordings for Mission, Workspace, Contribution
and Consolidation, including whether a domain-independent "consolidation"
exists at all, are in the
[glossary](https://github.com/open-kitty/wayfinder/blob/main/docs/research/clear-deck/glossary-as-at-173498b.md#exploratory-not-ratified). They are not
ratified and not numbered as questions here.

**7.1 Does "Mission" mean the same in work definition and in work coordination,
and is "Mission instance" a term of its own?** Work definition holds types and
definitions; work coordination holds the running Mission. The canvas says
"Mission instance", which the glossary does not have (C-21). The canvas takes
lifecycle definitions as inbound and excludes defining "domain-specific
lifecycles".
*Bears on:* [D-07][d07]; work definition, work coordination; canvas
[Owned concepts][mc-own], [Inbound communication][mc-in],
[Explicit exclusions][mc-exc].

**7.2 Which context owns "evidence" and "outcome", and what is a "Mission
outcome"?** Input 2 records three senses of "evidence" and two of "outcome". The
canvas sends "Mission outcomes"; the glossary's "Outcome" is an execution
report (C-20). The proposal places evidence in operational awareness; Mission
Coordination evaluates it; collaborative execution produces it.
*Bears on:* [input 2][ei2], [input 3][ei3]; work coordination, collaborative
execution, operational awareness; canvas [Outbound communication][mc-out].

**7.3 Is the authoritative record part of coordination's model, and is
"progression" a record or an activity?** INV-03 says progression is
authoritative "in the event model"; the canvas has Mission Coordination decide
it; operational awareness lists "progress" (C-09).
*Bears on:* [D-09][d09], [D-10][d10]; [input 3][ei3]; work coordination,
operational awareness; message transport.

**7.4 How many concepts are artefact, asset, deliverable, resource and
reference, and do Harness Adaptation and Charter share a model of assets?** The
glossary defines an asset as a Charter-defined executable definition;
"deliverable" already means a shippable unit on the logical architecture page
(C-11). The mapping warns that Harness Adaptation "must not acquire progression
authority merely because it generates instructions".
*Bears on:* work context, work definition, collaborative execution.

**7.5 Does Presentation have a model?** Brief: "without creating a competing
domain model". The glossary: a presentation surface "chooses terminology and
visible hierarchy".
*Bears on:* [D-10][d10]; operational awareness.

**7.6 Is there one language for the ecosystem, or one per context, and what is
"Work context" called?** The glossary has no way to say "in context X".
"Context" also names the `docs/context/` section, a bounded context, an
acceptance scenario's context and an ADR's first section.
*Bears on:* canvas [Owned concepts and ubiquitous language][mc-own]; the
[glossary][gl] and [domain language][dl] pages; work context.

---

## Questions the proposal raises

**P.1 Why is the classification what it is?** Four core, two supporting, four
generic capability. Could operational awareness be core (Dossier 06, "Joyful
Observability"), or work context, or version management other than generic,
since keeping decisions near code "is intentional" (Dossier 06)? Whether the
rows are domains or subdomains is ruled (C-22: subdomains).
*Bears on:* the [candidate subdomain map][dd].

**P.2 Do governance and work definition share one model in Charter, and how do
guard, policy, constraint and permission relate?** The proposal: "may
legitimately share a coherent model in Charter". It lists guard and policy under
governance (section 3) and constraints and permissions (section 2) (C-08, C-24).
*Bears on:* governance, work definition; 2.4.

**P.3 Who owns "participant" and "assignment", how does assignment differ from
delegation and an execution request, and what are participant, principal, agent
and actor?** Dossier 04 requires "principal and agent attribution" and defines
neither. The glossary calls an execution provider "A participant that performs
delegated work"; the canvas purpose says "Enable participants to progress"
(C-11).
*Bears on:* [D-08][d08] (actor identity); [input 1][ei1]; collaborative
execution, governance; canvas [Owned concepts][mc-own].

**P.4 Are the canvas's owned concepts, candidate guarantees and open design
questions the right ones?** Candidates not on the canvas: time (4.5), authority
checks (5.2), well-formed definitions (2.5), fulfilment (C-09). A child Mission
is a Mission, yet "child mission" is an owned concept. How a candidate
guarantee relates to the invariant register is not stated (C-10).
*Bears on:* canvas [Owned concepts][mc-own], [Open design questions][mc-odq],
[Business rules and candidate guarantees][mc-gua]; [D-04][d04].

**P.5 Is the boundary verification enough?** "Introduce an entirely new mission
type without modifying the Mission Engine." What of a type with a different
lifecycle shape, a new kind of evidence, or a check that Harness Adaptation and
Events decide no transitions? What would an observer see?
*Bears on:* canvas [Boundary verification and observable acceptance][mc-ver];
AS-01, AS-02.

**P.6 Which way does a mapping arrow's contribution run?** The proposal draws
each arrow from a candidate subdomain to a logical responsibility, and says
"Arrows indicate contributions to addressing a domain, not runtime dependencies
or data ownership."
*Bears on:* the [domain-to-responsibility mapping][drm]; the [domain
language][dl] page, which draws no edge between the two views until this is
answered.

**P.7 Which context boundaries can be drawn before coordination semantics, and
which must wait?** The elaboration model draws Domain decomposition to Context
boundaries directly, and also Coordination semantics and Execution and outcomes
to Context boundaries.
*Bears on:* the [elaboration model](./architectural-elaboration.md).

[od]: ./open-decisions.md
[d04]: ./open-decisions.md#which-existing-guarantees-are-supported
[d06]: ./open-decisions.md#left-to-solution-design
[d07]: ./open-decisions.md#recipes-and-binding-governance-in-charter
[d08]: ./open-decisions.md#left-to-solution-design
[d09]: ./open-decisions.md#the-default-placement-of-coordination-records
[d10]: ./open-decisions.md#left-to-solution-design
[ei]: ./elaboration-inputs.md
[ei1]: ./elaboration-inputs.md#1-mission-definition
[ei2]: ./elaboration-inputs.md#2-coordination-semantics
[ei3]: ./elaboration-inputs.md#3-execution-and-outcomes
[ei4]: ./elaboration-inputs.md#4-responsibility-allocation
[cf]: ./strategic-design-conflicts.md
[dd]: https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/domain-decomposition.md
[dl]: https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/domain-language.md
[drm]: https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/domain-responsibility-mapping.md
[gl]: ../context/glossary.md
[inv]: ../architecture/invariants.md
[as]: ../architecture/acceptance-scenarios.md
[dos]: ../context/inception-dossier.md
[brf]: ../context/inception-brief.md
[mc]: https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/contexts/mission-coordination.md
[mc-in]: https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/contexts/mission-coordination.md#inbound-communication
[mc-out]: https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/contexts/mission-coordination.md#outbound-communication
[mc-own]: https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/contexts/mission-coordination.md#owned-concepts-and-ubiquitous-language
[mc-auth]: https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/contexts/mission-coordination.md#decision-authority
[mc-gua]: https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/contexts/mission-coordination.md#business-rules-and-candidate-guarantees
[mc-exc]: https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/contexts/mission-coordination.md#explicit-exclusions-and-non-responsibilities
[mc-ver]: https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/contexts/mission-coordination.md#boundary-verification-and-observable-acceptance
[mc-odq]: https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/contexts/mission-coordination.md#open-design-questions
