---
title: Discussion agenda
description: Eight design conversations drawn from the Operation Rosetta research questions, each with the problem, an example, what exists and what is open.
doc_status: deprecated
updated: 2026-12-07T00:00:00Z
type: Plan
kind: Planning
tags: [design-sessions, discussion-agenda, operation-rosetta, candidate]
sidebar:
  order: 4
related:
  - ref: handbook/design-sessions
    note: How design sessions work, and how this agenda is meant to be used.
  - ref: handbook/distinctions
    note: The eight distinctions cited below as "handbook brief, section 3.3".
  - ref: context/architect-brief-2026-12-01-design-handbook
    note: The brief that asked for this agenda and set its rules.
  - plans/design-sessions
  - plans/strategic-design-conflicts
  - plans/open-decisions
---

# Discussion agenda

*Plan.*

> [!NOTE]
> **A record from before the reconciliation of 11 December 2026.** This page
> was written for earlier design sessions and is kept as it was. Identifiers
> such as `D-nn` and `DA-nn`, and phrases such as "seven logical
> responsibilities", refer to the reference as it stood then. The current
> reference starts at the [architecture overview](../architecture/README.md);
> what is undecided is on the one [worklist](./open-decisions.md). This page
> decides nothing.

This agenda groups the open matters of the research exercise Operation
Rosetta into eight design conversations, C1 to C8, for the Architect and an adviser
(the external assistant that reviews this work). Each conversation gives the
problem, an example, what exists and what is open. The Architect's
[brief of 2026-12-01](../context/architect-brief-2026-12-01-design-handbook.md)
asked for it.

## How to use this

The agenda is an aid for conversation, not a questionnaire. The conversations
are ordered so that one that others lean on comes first. The order is a
reading order, not a session plan. Several of the open questions may dissolve
once a coherent conceptual model exists; none has to be answered one by one.
Some numbered items hold two closely related questions; the count is of
subjects, not of question marks.

The full catalogue of fifty questions is kept whole in section 7 of the
[synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-rosetta/00-synthesis.md), and the
[classification table](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-rosetta/question-classification.md)
shows where each one went. Report codes such as "R4 F3" refer to the reports
under [Operation Rosetta](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-rosetta/README.md). Statements
under "What exists" about existing implementations are research
observations; read the
[evidence limitations](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-rosetta/README.md#evidence-limitations).
The conversations C1 to C8 are not the rulings C-01 to C-25 of the
[strategic design rulings](./strategic-design-conflicts.md).

Reading notes. "Charter ADR" is a decision record of the Charter repository; a
dagger (†) means "Accepted, superseded in part"; "d" followed by a number, as in
"d18", is a numbered decision within an ADR. "Wayfinder ADR" is a decision
record of Wayfinder. "Handbook brief, section 3.3" is the Architect's design
guidance of 2026-12-01 on distinctions to preserve; it is guidance, not ratified
architecture. Nobody ran the Java Charter service: every statement about it
comes from its documents, contracts and source. Every live probe used Core's
Python charter. A gap between an intended meaning, a decision, a contract and an
implementation is not automatically a defect in the intended model. "Consumer
behaviour" here means Core's behaviour as a user of Charter content; "Service
source, not run" is a reading of code. Codes such as R3 F4, L5 and A1 are
finding numbers in the research archive.

| Conversation | Theme | Open questions carried | Original questions traced |
|---|---|---|---|
| C1 | What a Mission's lifecycle is | 2 | 11, 12 |
| C2 | Defining work and coordinating it | 2 | 13, 14, 15 |
| C3 | Obligations and assurance | 2 | 7, 8, 15 |
| C4 | Composing governance from several sources | 2 | 1, 2, 3, 4, 5, 8, 10 |
| C5 | Governance over time | 4 | 17, 18, 19, 20, 21 |
| C6 | Participation and authority | 2 | 2, 16, 37, 50 |
| C7 | Contextual knowledge | 2 | 34, 35, 36, 45, 46, 47, 48 |
| C8 | Supporting human judgement | 3 | 9, 28, 30, 31, 32, 33, 35, 40, 49 |
| Total | | 19 | 36 of 50 |

## C1. What a Mission's lifecycle is

**The problem**

A piece of work passes through stages. So does each part of the work, and so
does the thing being worked on. The sources read name two of these: the ordered
steps of a mission type (the reusable definition of how an undertaking may be
conducted), and a lifecycle that runs once per work package (a unit of work
inside a Mission). It is not stated which of these is "the Mission's lifecycle",
or where a lifecycle belongs that describes the subject of the work.

**Why it matters**

The Architect's first design session asks what a Mission is, independently of
the system that coordinates it. In the words of the Architect's response of
2026-11-29, section 5, the resulting model is to "inform subsequent discussions
of identity, lifecycle, fulfilment, composition, delegation, authority, and
relationships to artefacts". A question about lifecycles cannot be settled
before it is clear whose lifecycle is meant.

**An example**

A clinical study has protocol stages: design, ethics approval, recruitment,
analysis, publication. Each patient visit follows its own short sequence. The
trial medication has its own states: ordered, released, quarantined, expired.
All three are "lifecycles" in ordinary speech. In the Meridian Press experiment
a manuscript lifecycle with a `legal-hold` state validated against the Charter
service's schema, and nothing could attach it to a step. Limits of that
experiment: it used Core's Python charter only, a mission definition written in
the project layer (governance content kept in the project itself, not in a
shared pack) for the probe, and schema validation only for the lifecycle; work
packages, review and accept were not exercised.

**What exists**

| Item | Kind | Where to read it |
|---|---|---|
| A mission type is a reusable definition; a Mission is a particular undertaking | Design guidance | Handbook brief, section 3.3 |
| Reaching a terminal lifecycle state does not establish fulfilment | Design guidance | Handbook brief, section 3.3 |
| Two levels: the step machine of the mission type, and a lifecycle instantiated once per work package | Decision, Charter ADR-0050 d18 (Accepted) | R3 §5; synthesis §5 |
| The lifecycle reference is `submachine`, with `per: work_package` | Decision, Charter ADR-0053 d19 (Accepted) | R3 F8; synthesis §3.2 L10 |
| The mission-type schema is a linear step list; a lifecycle is declarable and no step can bind it | Contract | R3 F1, F2 |
| No child-Mission construct or recursion policy in Charter records | Research inference | R3 F8; synthesis §3.1 L2 |
| A work package may delegate fulfilment to a child Mission | Proposed decision, Wayfinder ADR-0002 (not approved) | Wayfinder ADR-0002, decision 4 |
| What a Mission is; how many lifecycles it has | Unresolved question (Wayfinder) | Wayfinder design session companion, sessions 1 and 2.1 |

**What is open**

1. Is a Mission's own lifecycle the ordered steps of its mission type, a
   separately declared lifecycle, or both? Consequence not established; Charter
   ADR-0050 decides both constructs and the published schema carries the first
   only.
2. Does a domain lifecycle (such as "legal hold") belong to the mission type, to
   a work package, or to the subject of the work? Either it is part of the work
   definition, or it describes something the work acts on. Consequence not
   established.

Whether a lifecycle per work package could itself be a mission type (question
12) waits on the meaning of Mission composition and child Missions (Wayfinder
open decision D-06).

*Pointer, 2026-12-01.* The Architect has confirmed that Mission phases and
work-package lifecycles are both configurable state machines defined in Charter's
Mission types; see
[coordination semantics](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/coordination-semantics.md#a-generic-interpreter).
The two questions above stay open.

**Traces to**

11, 12

## C2. Defining work and coordinating it

**The problem**

Someone writes down how a kind of work may be conducted. Someone else, or
something else, coordinates one particular undertaking against that description.
The description refers to checks and behaviours that someone has to carry out.
It is not settled which of these the description may name, and which belong to
the coordinating side alone.

**Why it matters**

The Architect's design guidance keeps work definition distinct from coordination
(handbook brief, section 3.3). Ruling C-25 places declared lifecycle states with
work definition and the current state of a running Mission with coordination, at
the semantic level. Wayfinder's candidate invariant INV-01 (draft, not ratified)
says the engine holds no knowledge of the application domain. Where the line
runs decides whether a new kind of work can be described without changing the
coordinating side.

**An example**

A building permit process says: "the foundation inspection passes before
concrete is poured". The process description names the inspection. The site crew
and the inspector carry it out. If the description may only name inspections
from a fixed list that the builder already knows, a new kind of inspection needs
the builder's list to change. If it may name any inspection, someone has to
supply the means to carry it out.

**What exists**

| Item | Kind | Where to read it |
|---|---|---|
| Defining how work may be conducted is distinct from coordinating a particular undertaking | Design guidance | Handbook brief, section 3.3 |
| Declared lifecycle states belong to work definition; the current state of a running Mission belongs to coordination | Architect's ruling (not ratification) | Architect's response on the strategic design, section 3 |
| Charter owns intent and declarations; running and enforcing the machine is the client's concern | Decision, Charter ADR-0050 d1, d2 (Accepted) | R3 F4; synthesis §6.1 |
| Guards are data naming an executable asset or a built-in; client-enforced, fail closed | Decision, Charter ADR-0054 (Accepted) | R3 F4 |
| Forcing a transition stays the client's mechanism | Decision, Charter ADR-0050 d20 (Accepted) | synthesis §3.1 L7 |
| Lane names (a lane is a state of a work package in Core's status model) are shared with the events provider | Decision, Charter ADR-0050 d21 (Accepted) | R3 §5 |
| The guard built-in list is closed at six client-side ids; the asset runtime enum is `python` only | Contract | R3 F4; R6 F6; synthesis §3.2 L15 |
| `step_type` and other legacy fields were dropped from the mission-type shape, each for a stated reason; R3 reports RACI (who is responsible, accountable, consulted and informed), audit steps and step-level decisions among them (not named in the ADR text) | Decision, Charter ADR-0044† (Accepted; decisions 3 to 6 superseded in part by ADR-0050, which gives dropped machine behaviour a declared home); Research inference for the field list | R3 D7 |
| The work-package lifecycle exists as a pack artifact, as Core code and as an Events enum | Observed implementation | R3 F3; synthesis §4.2 |

**What is open**

1. Either a work definition may name only checks from a closed list known to the
   coordinating side, or it may name checks the coordinating side does not know
   in advance. With the closed list, the contract fixes client vocabulary; R3
   reports five of the six ids as specific to review and implementation work (R3
   F4). Consequence of the open form: not established.
2. The behaviours that R3 reports as dropped with Charter ADR-0044† (who is
   responsible and consulted, audit steps, step-level decisions) have no
   declared home that R3 found (R3 D7); ADR-0050 gives the dropped machine
   behaviour one. Either they return as declared parts of a work definition, or
   they stay with the coordinating side, or they go. Consequence not
   established.

Which copy of the work-package lifecycle is the authority (question 13) appears
answered within Charter by ADR-0050 d1 and d2. Ruling C-25 is consistent at the
semantic level and establishes no ownership. It is listed here as context and is
not ratified by this agenda.

**Traces to**

13, 14, 15

## C3. Obligations and assurance

**The problem**

A rule can be mandatory in two ways. It can be impossible to switch off. Or the
work can be unable to proceed until the rule has been met. These are different
things, and the word "required" is used for both, and also for a strength marker
on a single rule. Separately, it is not stated what counts as showing that an
obligation was met.

**Why it matters**

Handbook brief, section 3.3 separates governance applicability from compliance:
establishing that governance applies does not establish that the work complies
with it. Wayfinder's candidate INV-09 (draft) treats outcomes as evidence, and
evidence validity is open under D-08. An architecture that promises governed
work needs to know which of the two meanings of "mandatory" it carries, and what
evidence is.

**An example**

Meridian Press, a publishing house, made a libel review mandatory. In the
experiment the rule could not be deactivated: the attempt was refused (probe
output quoted in R6, not captured). A publishing Mission then reached the
runtime's terminal state after its required-input step was answered "skipped,
schedule is tight". No libel report existed and nothing checked the answer or
who gave it. Limits: Core's Python charter only; a mission definition written in
the project layer for the probe; the "gate" was a free-text required input, not
a guard and not an obligation declared through Charter; work packages, review
and accept were not exercised. The result shows the two meanings apart. It does
not show how the intended model behaves.

**What exists**

| Item | Kind | Where to read it |
|---|---|---|
| Governance applicability is not compliance | Design guidance | Handbook brief, section 3.3 |
| The required floor is derived from must-have items of governing presets (a preset is a named selection of governance items) | Decision, Charter ADR-0031 (Accepted) | R1 F5 |
| Deactivating a required item is refused | Decision, Charter ADR-0012† d7, ADR-0020† and ADR-0059 (Accepted); Consumer behaviour (probe output quoted in R6, not captured) | R6 F1; R8 F5 |
| Guards on transitions, fail closed | Decision, Charter ADR-0050 and ADR-0054 (Accepted) | R3 F4 |
| Directive `enforcement` has three levels: `required`, `lenient-adherence`, `advisory` | Contract | R8 F5 |
| Two uses of "required" are not reconciled in any document read | Research inference | R8 F5; synthesis §3.5 A19 |
| No published contract links a required directive to evidence before a transition | Research inference | R6 §4; synthesis §3.2 L5 |
| Evidence is file presence plus opaque guard verdicts; no typed evidence of a transition | Contract | R3 F6; synthesis §3.1 L3 |
| Outcomes are evidence, not authority; evidence validity is open | Candidate design (Wayfinder, draft) | Wayfinder invariants; open decisions |

**What is open**

1. Is "mandatory" a property of guidance (it cannot be removed), a property of
   work (a transition cannot be taken), or both, and how does the per-rule
   `enforcement` level relate to either? The contracts read carry the first; the
   publishing example looked for the second (R6 Q1). Consequence of each reading
   for the intended model: not established.
2. Either typed evidence of a transition (a verdict, who reviewed, a test
   result, a child's outcome) is something a work definition declares, or it
   stays inside the check that judges it. With the second, evidence is opaque to
   everything except the check (R3 F6). Consequence of the first: not
   established.

**Traces to**

7, 8, 15

## C4. Composing governance from several sources

**The problem**

Rules for a piece of work come from more than one source: a default set, one or
more organisations, the project itself. Something has to say what happens when
sources stack, derive from one another, or disagree. Charter has two mechanisms
for this. One is a fixed order of three levels (`built-in`, `org`, `project`).
The other is a graph of dependencies between packs (bundles of governance
content) of any depth.

**Why it matters**

Wayfinder's candidate INV-02 (draft) says Charter determines what applies to a
Mission. What "applies" means when several authorities contribute depends on the
composition model. The model also decides which real arrangements of
organisations can be expressed at all.

**An example**

A university and a professional society organise a conference together. Each has
its own rules on speaker fees and on who signs contracts. The rules differ.
Under the rules as R1 derived them on paper, a direct disagreement between two
packs at the same level is refused until a third, joint pack names the winner.
No document read discusses the two-organisation case, and no such composition
was run (R1 F10). A second case: company, division, department, team and project
is five tiers against three levels; R1 derived this on paper as well (R1 F9).

**What exists**

| Item | Kind | Where to read it |
|---|---|---|
| Opt-in packs are `org`; "no new pack level is added" | Decision, Charter ADR-0053 d1 (Accepted) | R1 F1 |
| The rule holds "over merge order ... and any tier added later" | Decision, Charter ADR-0012† d8 (Accepted) | R1 D1; synthesis §3.5 A1 |
| Composition by `depends_on`, any depth; sibling conflict refused unless a distribution pack (a pack that depends on the contesting packs) names the winner | Decision, Charter ADR-0048 d8, d9 (Accepted, amended) | R1 F1, F2, F7 |
| Same id at a later level replaces the whole artifact, if `open` | Decision, Charter ADR-0053 d6, ADR-0059 D3 (Accepted) | R1 F2 |
| The glossary and guides read `org` as an organisation's governance, where the decision above reads it as any published opt-in pack | Decision, Charter ADR-0053 d1 (Accepted), against documents without decision status | R1 F3; A5 |
| Integrity levels `open`, `extendable`, `locked`; tighten, never loosen | Decision, Charter ADR-0012†, ADR-0063 (Accepted) | R1 F6 |
| "Locked implies required", against a draft page saying a locked artifact "is not thereby required" | Decision, Charter ADR-0012† d7 (Accepted), against a draft design page | R1 D11; A4 |
| Removal by a derived pack is decided and has no file shape yet | Decision, Charter ADR-0030 (Accepted) | R1 F8 |
| No entity names an organisation; "two orgs" and "one org with two packs" are indistinguishable | Contract; Research inference | R1 F10; R9 F1 |
| Restrictions on hierarchy, as policy, may name Charter as their holder | Operator answer | Wayfinder open decisions |

**What is open**

1. Either pack level is a closed class of three, with all further structure
   carried by the dependency graph, or further tiers remain possible. Two
   Accepted Charter decisions read differently on this (A1). With the closed
   class, a deeper organisation is expressed only through dependencies inside
   one level; whether that is sufficient was derived on paper and not composed
   (R1 F9). What the `org` level stands for (question 2) depends on the same
   answer.
2. When two independent authorities govern one piece of work and disagree, is
   refusal until a joint pack settles it the intended answer? No source states
   it. Consequence of any alternative: not established.

Whether removal by a derived pack is intended to be built (question 10) appears
answered by Charter ADR-0030 (Accepted); not ratified here.

Three specific cases are material to test a model against, not separate
decisions: the difference between a same-level copy and a later-level copy
(question 3), the meaning of `parent_pack` beside `depends_on` (question 5), and
"locked implies required" (question 8).

**Traces to**

1, 2, 3, 4, 5, 8, 10

## C5. Governance over time

**The problem**

Work takes time, and the rules can change while it runs. Three things are not
stated. What does work already in progress see when the rules change? Does the
record of the work say which rules applied at each point? And is it enough to
know that the rules were different, or does one need to get the old rules back?

On the first question the Architect has since given direction: governance is
live, and work in flight sees the change
([interview](../context/architect-interview-2026-12-01.md), answer 5).

**Why it matters**

Wayfinder's open decision D-07 asks whether a running Mission keeps the
definition revision it started with. Wayfinder's candidate invariants page
(draft) lists this among the points not yet stated. Whether work can later be
traced to the rules that governed it depends on how governance and time relate
in the intended model.

**An example**

A clinical study amends its protocol in month seven. Patients enrolled earlier
were consented under the old version. An auditor later asks under which protocol
version a given visit took place. One answer is a version label on the visit
record. Another is a fingerprint that proves the protocol differed without
saying how. A third is the ability to produce the old protocol text itself.

**What exists**

| Item | Kind | Where to read it |
|---|---|---|
| One active charter per project; none per Mission | Decision, Charter ADR-0033 d4 (Accepted) | R4 F1 |
| Service reads are live by design; each read fingerprints its inputs | Decision, Charter ADR-0011† (Accepted); Service source, not run | R4 F6 |
| No document read states what a Mission in flight sees when governance changes | Research inference (absence in what was searched) | R4 F3 |
| Project-level version pins; upgrades opt-in per project; several versions side by side | Decision, Charter ADR-0033 d6† and d7 (Accepted) | R4 F23, F25 to F27 |
| A persisted lockfile | Decision, Charter ADR-0005 d3 (Accepted); absent from the contract | R4 D3; synthesis §3.2 L14 |
| `revision` and `governanceFingerprint` identify an activation; they are opaque to consumers | Contract | R4 F19, F21 |
| Citation of governance on events: a draft page names URNs (structured identifiers) and versions; the contract names digests (content fingerprints) | Contract, against a draft design page | R4 F20; A7 |
| Core records no charter identity on a Mission; a change was visible at the next read; reads come from the repository root checkout's working tree (the files as they are in the main checkout, uncommitted edits included) | Consumer behaviour (probe, Core's Python charter) | R4 F4, F5, F13 to F16 |
| Local `activation.yaml` is the source of truth; a Core ADR names the service after the cutover (the planned switch of Core's reads from its Python charter to the Charter service) | Decision, Charter ADR-0033 d1 to d3 (Accepted), against a Core ADR as cited | R4 D8; R5 F5; A6 |

**What is open**

1. When governance changes while a Mission is in flight, is "it sees the change
   at its next step" the intended meaning, or only what follows from one live
   charter per project? With the first, running work always follows current
   rules. With a pin per Mission, running work keeps the rules it started under
   until someone moves it. No per-Mission charter is decided (Charter ADR-0033
   d4).
2. Does the record of a Mission cite the governance that applied, and if so by
   version labels or by content identity? Labels name what was chosen. Digests
   show that content differed and are opaque (R4 F21). Consequence of citing
   neither: nothing in the durable record says which rules governed a step (R4
   F11 to F18).
3. Is it a requirement to recover a past resolution, or is it enough to identify
   it? The service is designed as a rebuildable read model with no history (R4
   F34, design document). Recovery would need the old content kept somewhere;
   consequence not established further.

4. Do side-by-side pack versions with opt-in upgrades (Charter ADR-0033 d7) and
   the persisted lockfile (Charter ADR-0005 d3) remain the intent? Both are
   Accepted and not marked superseded on these points. Whether they remain the
   intent, given what R4 D2 and D3 report, is not stated in anything read.
   Consequence not established.

**Traces to**

17, 18, 19, 20, 21

## C6. Participation and authority

**The problem**

Several words describe who takes part in work and who may decide: role, profile,
performer, operator, Human in Charge, mission owner. Some say who is suited to
do a step. Others say who may make a decision. The sources read do not connect
them, and the same word is used with different meanings in different places.

**Why it matters**

Handbook brief, section 3.3 states that suitability to perform work does not
intrinsically confer authority to make decisions. Wayfinder's candidate INV-12
(draft) says humans retain authority over objectives, delegation and governance
without a mandatory step at every transition. Wayfinder keeps open whether
"authority" is one concept or several (C-08; companion 5.5).

**An example**

In a kitchen renovation the electrician is the right person to do the wiring.
The homeowner decides whether to spend more on a better fuse box. The inspector
decides whether the wiring passes. Being the best person to do the wiring gives
the electrician neither of the other two decisions. If a job sheet names no
trade for a task, it is unclear whether anyone may do it or whether the sheet is
incomplete.

**What exists**

| Item | Kind | Where to read it |
|---|---|---|
| Competency does not intrinsically confer authority | Design guidance | Handbook brief, section 3.3 |
| Architectural authority belongs to a role held by a human, conferred by one recorded act | Decision, Wayfinder ADR-0001 (Accepted) | R9 F6 |
| Steps name roles, never profiles; ordered selection; `operator` reserved for a human-performed profile | Decision, Charter ADR-0032, 0068, 0069, 0078 (Accepted) | R3 F5; R9 F3 |
| Roles are open tokens in the Charter contract; Core's status events use a closed `implementer, reviewer, system` | Contract; Consumer behaviour | R9 F3; synthesis §4.2 |
| Events uses `mission_owner, advisory, informed`; Charter uses `operator`, `performer`; no mapping found | Contract | R9 F8, D7 |
| At least five carriers of "authority" today, with no record connecting them | Research inference | R9 §5; synthesis §5 |
| A step with no role reads as "any role may act"; the shipped pack names a role on 3 of 13 steps | Research inference from Charter ADR-0032 and pack content | R3 D6 |
| Four candidate distinctions: semantic ownership, decision authority, information stewardship, physical persistence | Candidate distinction (Architect's closeout) | Architect's closeout, section 2 |

**What is open**

1. Are the Charter role `operator`, the "operator" named in rulings, and
   Wayfinder's "Human in Charge" one concept or several, and do the Events and
   Charter authority words describe the same thing? Consequence not established;
   no mapping exists in anything read. Which of the four candidate distinctions
   a given authority statement expresses (question 50) is one instance of this.
2. What does it mean when a step names no role: that anyone may act, or that the
   definition says nothing yet? With the first, a role is a restriction that may
   be absent. With the second, an absent role is incomplete information. Neither
   reading says anything about who may decide.

Whether `org` denotes an accountable party (part of question 2) touches the
future organisational intelligence capability, which is not designed now.

**Traces to**

2, 16, 37, 50

## C7. Contextual knowledge

**The problem**

The same word can mean different things in different fields of work. Charter's
decisions keep vocabulary in separate contexts (ADR-0049 d12), so two
definitions of one word can sit side by side without conflict. What is not
decided is how a person or agent doing a particular piece of work learns which
definition applies to it. It is also not stated whether a context holds only
word definitions or other descriptive knowledge as well.

**Why it matters**

Handbook brief, section 3.3 states that access to vocabulary does not establish
which meaning applies in a particular context. Wayfinder's own domain language
page records words with more than one sense. An architecture meant for several
application domains meets this in every organisation with more than one field of
work.

**An example**

At a publishing house, "proof" means a typeset copy to the editors and evidence
to the lawyers. Both contexts are in force for the same book. The Meridian Press
experiment defined an editorial and a legal lexicon; both loaded, and neither
reached the participant unless fetched by id. Limits: Core's Python charter
only; a project-layer mission definition; the service-shaped lexicon was
validated against schemas only.

**What exists**

| Item | Kind | Where to read it |
|---|---|---|
| Vocabulary availability is not contextual meaning | Design guidance | Handbook brief, section 3.3 |
| The same name in two contexts is two terms and no conflict | Decision, Charter ADR-0049 d12 (Accepted) | R7 F1 |
| `applies_to` is advisory and filters nothing | Decision, Charter ADR-0049 d14 (Accepted) | R7 F4 |
| A context overrides across levels whole | Decision, Charter ADR-0049 d13 (Accepted), as amended 2026-11-14 by ADR-0076 d1 and d2 | R7 F3 |
| Term-level `confidence` and `provenance` are dropped | Decision, Charter ADR-0049 d5 (Accepted) | R7 F4; synthesis §3.1 L6 |
| The seam (the contract boundary through which Core reads Charter) drops `vocabulary` entries from delivery; Core delivers names with a fetch pointer | Decision, Charter ADR-0018† (Accepted), against Consumer behaviour | R7 D1; A12 |
| Activation-wide vocabulary reads and projections | Decision, Charter ADR-0076 (Accepted); Service source, not run | R7 F2, F3 |
| No decided statement says how a definition reaches an agent's prompt | Research inference | R7 F6 |
| No kind for descriptive knowledge other than term definitions | Contract; Research inference | R7 F8; L6 |
| The Charter repository's own docs glossary "is not a pack glossary and is out of scope here" | Decision, Charter ADR-0049 d15 (Accepted); the glossary itself is Charter ADR-0029 (Accepted) | R7 F9 |

**What is open**

1. Two contexts are in force and each defines the same word. How is the meaning
   for one particular piece of work chosen? Candidates named in the evidence are
   the kind of work, the step, the role of the person, an explicit link, or
   leaving it to the reader. `applies_to` is decided as advisory. Consequence of
   each: not established.
2. Is a glossary context the home of descriptive domain knowledge in general, or
   of term definitions only? With the second, knowledge whose authority differs
   item by item (a legal definition against a team convention) has no decided
   home, and term-level provenance is absent by decision (R7 Q5, Q6).

Two further questions are part given and stay open; they are noted here and are
not folded into the two numbered questions above. Question 47: Charter ADR-0049
d13, as amended by ADR-0076 d1 and d2, states today's rule (whole-context
override). Whether it is the long-term rule is open. Question 46: ADR-0049 d15
puts the repository's own glossary out of scope of the pack glossary; whether it
is to become a glossary context is open.

Whether a banned-word list is scoped by context (question 45) is one instance of
the first question. Where Mission-local vocabulary lives (question 48) waits on
what belongs to a Mission (companion 1.5).

**Traces to**

34, 35, 36, 45, 46, 47, 48

## C8. Supporting human judgement

**The problem**

Some guidance does not say what to do. It says what matters, and where two good
rules pull apart. The Charter conceptual model (an active page, not a decision
record) says of such guidance "never auto-decide"; Charter ADR-0028 uses the
same idea as its reason for rejecting an alternative. Three things are open:
whether a numeric weighting is part of this guidance, where exactly informing
ends and deciding begins, and what has to reach the person or agent at the
moment of the work for judgement to be possible.

**Why it matters**

Handbook brief, section 3.3 states that guidance and values inform judgement
without silently assuming decision-making authority. Wayfinder's principles keep
deliberate friction where judgement is needed. Whether ordering or selecting by
guidance amounts to taking a decision is part of what is open.

**An example**

A wedding planner works under two rules: stay within budget, and never
compromise guest safety or comfort. A marquee in bad weather sets them against
each other. A note that says "these two rules are in tension here; consider the
weather forecast and the guest list" frames the choice. A note that says
"comfort always wins" settles it. A score that ranks the options sits somewhere
between. And none of it helps if the note never reaches the planner on the day.

**What exists**

| Item | Kind | Where to read it |
|---|---|---|
| Guidance and values inform judgement without silently assuming decision authority | Design guidance | Handbook brief, section 3.3 |
| Tension is authored, never derived; "values make trade-offs visible but never decide them" | Charter ADR-0028 (Accepted): "authored, never derived" is decision 2; the quote is the rationale for a rejected alternative | R8 F1 |
| "Never auto-decide"; ethos "is not a list of weights" | Charter conceptual model (active page, not a decision) | R8 F1, F3 |
| Numeric bias on profiles and paradigms; "the creed feeds arithmetic" | Decision, Charter ADR-0014† D-1, D-3 (Accepted; superseded in part on D-2 only) | R8 F3; synthesis §3.5 A11 |
| Value set, value impact, creed and ethos have no schema, endpoint or pack content | Contract; Research inference | R8 F2; L12 |
| Tension with reconcilers (a reconciler is a third rule that says how to weigh two rules in tension) is served per action; it never refuses or selects; closed resolution vocabulary | Decision, Charter ADR-0045 (Accepted); Contract; Service source, not run | R8 F4, F5 |
| A reconciler must reach both sides of a tension | Decision, Charter ADR-0045 (Accepted) | R2 D4; R8 D4; A18 |
| The one shipped reconciler states a fixed resolution order | Research inference from pack content | R8 F6 |
| Paradigm principles are ordered; no weight field in the shape | Decision, Charter ADR-0067 d3 (Accepted) for the order; Research inference for the absent weight | R8 F7 |
| Glossary "Guideline": "at the highest precedence", no status line | Research inference | R8 D9; A17 |
| In the probe, tension, creed text and lexicons did not arrive on the default path; full guidance text only under four action names | Consumer behaviour (probe, Core's Python charter) | R6 F3, F4, F7, §5 |

**What is open**

1. Are "bias" (Charter ADR-0014†) and "ethos" (conceptual model) the same
   concept, and is it numeric? An Accepted decision and an active design page
   read differently (A11). Where a creed lives and how it ships (question 31)
   waits on this.
2. Where does informing end and deciding begin? Three instances from the
   evidence: whether a ranking may only order what is shown or may also affect
   selection (R8 Q3); whether a reconciler may state a fixed order or only frame
   the weighing (R8 Q8); whether "a value-based preference never displaces a
   mandatory obligation" is a principle or a consequence of what is built (R8
   Q1). Consequence of each placement of the line: not established.
3. What has to reach the person or agent at the point of work for judgement to
   be possible: the two rules, the fact that they are in tension, the
   reconciler, the vocabulary? Charter ADR-0045 decides what is served for
   tension; no decided statement was found on what a participant receives (R7
   F6; R8 F10). The probe's delivery findings are observations of Core's Python
   charter; an implementation does not determine the intended model.

**Traces to**

9, 28, 30, 31, 32, 33, 35, 40, 49

## Not on the agenda, and why

Thirty-six of the fifty questions are traced above, as open questions, as
instances of one, or as context. The other fourteen are not carried into any
conversation. The classification table gives the basis for every question.

| Class | Count | What it means here |
|---|---|---|
| Answered | 3 | An existing decision or direction appears to answer the question. The table cites it and ratifies nothing. Two are named above as context (10, 13); 44 is not. |
| Implementation or migration | 13 | Compatibility before the cutover, differences between Core and the service source, or contract detail of one component. Three give context above (21, 28, 40); ten are not carried (6, 22, 23, 24, 26, 27, 29, 41, 42, 43). |
| Premature | 4 | The question waits on semantics that are not settled yet. Three are named above with what they wait on (12, 31, 48); 25 is not carried. |
| Out of scope | 2 | Questions 38 and 39 concern the future organisational intelligence capability, which is not designed now. Their evidence stays in R9. |
| Manifestation of a broader concern | 11 | Each is folded into the conversation that holds the broader concern. |
| Unresolved choice | 17 | Fifteen are carried in the nineteen numbered open questions above. Questions 46 and 47 are part given and are carried as a note in C7, not as numbered questions. Some original questions hold two parts, and two numbered questions (C6 question 2, C8 question 3) come from folded manifestations. |
