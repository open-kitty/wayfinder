---
okf_version: "0.2"
title: Operation Clockwork, December 2026
description: "How the intended domain describes undertakings at different scales, composes them and has them executed by different instruments, with four external systems compared. Evidence."
doc_status: draft
updated: 2026-12-20T00:00:00Z
type: Context
kind: Hub
tags: [research, clockwork, undertaking, recursion, execution, external-systems, kestra, garrison, muster, studio]
related:
  - research
  - research/operation-clockwork-2026-12/commission
  - research/operation-clockwork-2026-12/external-systems
  - research/operation-clockwork-2026-12/debrief
  - architecture/domain/undertakings-and-coordination
  - architecture/domain/operational-coordination
  - architecture/domain/work-packages-and-execution
  - architecture/logical-architecture
  - adr/0009-discover-the-operational-capability-before-its-software-realisation
---

# Operation Clockwork, December 2026

*Research evidence, 20 December 2026. Evidence and candidate readings,
not architecture and not a decision. Nothing was installed, run,
prototyped or integrated, and no repository but this one was changed.
The work was done by one coordinating session in the Custodian Lab's
cloud environment and the delegates it started. The delegates are
separate from the session and not independent of it
([section 3](#3-method-evidence-standing-and-independence)).*

> [!WARNING]
> **The scope is a working reading, not a confirmed one.** The original
> commission for Operation Clockwork was unavailable: it was given in
> Cloud Kitty, the dispatcher does not hold it, and it was not found
> where searched. The dispatcher's confirmation of the reading had not
> arrived when this was written. The evidence on the four external systems does not
> depend on the reading. Sections 4, 6 and 8 do, and would need redoing
> if the question was another one
> ([section 2](#2-the-question-as-researched)).
>
> **Added later on 20 December.** The Operator has since answered that
> the reading "is aligned, but it represents only part of the original
> commission", and the original commission has now been recovered
> ([as relayed](./original-commission.md)). It also asks for an
> implementation archaeology of Core and the Orchestrator, which is
> not in this record
> ([section 11](#11-answers-received-after-the-record-was-written)).
> That part has since been done and is on
> [its own page](./implementation-archaeology.md).

| Page | Holds |
|---|---|
| This page | The question, the findings on the domain, candidate readings, the questions for the Architect, the dissent and the limits |
| [The commission as relayed](./commission.md) | The dispatcher's commission and the Operator's addendum in summary, unchanged |
| [Four external systems](./external-systems.md) | Kestra, Garrison, Muster and Studio at pinned revisions, with options under three relationships |
| [Debrief](./debrief.md) | A short reading for the Operator and [the navigator] |
| [Candidate relationships](./candidate-relationships.md) | Added after the Operator's answers: one candidate relationship per system, with alternatives, dissent and uncertainty. The Architect has since accepted architectural reference as the current standing of all four systems ([20 December](../../context/architect-rulings-2026-12-20-outstanding-decisions.md#109--external-systems)) |
| [The original commission, as relayed](./original-commission.md) | Added once it was recovered: the commission of 20 December, which this record covers only in part |
| [Implementation archaeology](./implementation-archaeology.md) | The second part of the commission: whether Core and the Orchestrator are a suitable foundation, with a comparison, a candidate model, alternatives, findings for Operation Keystone and questions for the Architect |
| [Core and the Orchestrator as they are](./execution-traces.md) | The evidence for the second part: Core at three pinned states, four execution traces, the lifecycle representations, the Orchestrator |
| [Debrief of the implementation archaeology](./archaeology-debrief.md) | A short reading of the second part for the Operator and [the navigator] |
| [Working files](https://github.com/open-kitty/wayfinder/tree/main/docs/research/operation-clockwork-2026-12/working-files) | Not pages and not reference: the delegates' reports and the relayed texts, kept as written when the session closed. Where they differ from these pages, the pages hold |

**Labels.** Each claim says what it rests on.

| Label | Means |
|---|---|
| **[Reference]** | A statement of Wayfinder's own at `cda6c10`, given with the standing Wayfinder gives it: Decided, Candidate, open, or an accepted or proposed ADR. |
| **[Verified]** | The coordinating session read the cited source first-hand. |
| **[Delegate]** | Reported by a delegate with its source. Not re-read by the coordinating session. |
| **[Relayed]** | Received by message from the dispatcher. Not checked against its origin. |
| **[Self-attested]** | The coordinating session's statement about its own conduct. |
| **[Interpretation]** | The coordinating session's reading. A candidate, for the Architect to judge. |

## Short answer

**The reference already holds most of what the question asks for. The
research found nothing that calls for a new concept, a new service or
a decision before Core 4.0.0, and none of the four external systems
is, on this evidence, a candidate implementation of a responsibility
of ours.**

- **One model already spans the scales.** The same work semantics hold
  under every arrangement, by decision, and an Undertaking's identity
  does not depend on its size. A larger undertaking is described by
  what its arrangement has more of, by several Undertakings under one
  Objective, or by a Work Package fulfilled through a further pursuit.
  The last two are Candidate and unexercised.
- **On recursion the reference already holds the open questions**: how
  far nesting goes, how cycles are prevented, where limits on depth
  live, who notices a definition that cannot work. Kestra adds a worked
  example of two separate guards, one on definitions and one on running
  instances. It adds no new question.
- **"Execution instrument" is not a term of the reference.** What the
  addendum's systems do falls into four jobs. The reference has
  statements on three, and on part of the fourth: five Decided rules
  already govern what happens when a performer goes silent or is
  replaced. It leaves what starts a performer, and what is remembered
  of a run in flight, to realisation.
- **An orchestrator's plumbing comes inside its own definitions.**
  Using Kestra or Garrison for timing and capacity while keeping their
  semantics out is a discipline someone would have to maintain. It is
  not a separation either tool provides.
- **The three relationships fit two of the four systems.** Kestra and
  Garrison are things we might use. Muster and Studio are consumers of
  Spec Kitty's own artefacts, and the question they raise is the
  inverse: what a consumer of ours may rely on.
- **What the four systems' own sources add to the addendum**
  ([external systems](./external-systems.md)):
  - Kestra's documentation says what the addendum says. Its engine
    source, at a development head, refuses only cycles it can prove
    unconditional and bounds the rest by depth at run time.
  - Garrison's long-lived supervisor with short-lived agents resembles
    our dispatcher and its delegates. It differs from our landers, and
    it coordinates through a database where Cloud Kitty coordinates
    through messages and the operator.
  - Muster checks Spec Kitty profiles statically only, against a
    schema pinned in its code that differs from the one RC9 ships.
  - Studio's tree calls itself `kitty-mission-ui`. It reads one status
    contract with closed lists of lanes and phases, pinned from Core's
    main branch on 8 October. That path is not on Core's main today.

## 1. The commission and the unit of work

**The commission** came on 20 December 2026 from the Custodian Lab
dispatcher, by a message that started this session. It is kept
[as relayed](./commission.md). The dispatcher says the Operator assigned
Operation Clockwork to the Lab that day and gave its original text in
Cloud Kitty, and that the dispatcher does not hold it. **[Relayed]**

**The original scope was searched for and not found.** **[Verified]**
"Clockwork" does not occur, in any letter case, in:

- Wayfinder `main` at `cda6c10`, the whole tree;
- the 22 other remote branches of Wayfinder, among them the heads of
  the open pull requests 93, 96, 97, 100, 101 and 102;
- issues and pull requests of `open-kitty/wayfinder`,
  `open-kitty/open-packs`, `open-kitty/spec-kitty-charter` and
  `open-kitty/spec-kitty`, by GitHub's search;
- Open Packs `main` at `780a158` and its branches
  `ops/forward-bearings-packs`, `ops/second-nature-recovered-practice`
  and `ops/review-independence-trace`;
- Charter `main` at `2a2fba2` and its branches
  `op/keystone-charter-coherence` (`64f2002da`) and
  `ops/forward-bearings-charter`.

Other branches of Open Packs and Charter, and Core's branches, were not
searched.

**Unit of work: a governed Op.** **[Self-attested]** The session opened
Spec Kitty Op `01MA9GECEV600GF20GQ9K382WN` (profile
`architect-alphonso`, released CLI 4.0.0rc9) on the branch
`research/operation-clockwork-2026-12`, as the commission asks. Its
record is `kitty-ops/01MA9GECEV600GF20GQ9K382WN.jsonl`.

**Guidance loaded, and what was missing.** **[Self-attested]**

- Wayfinder's `AGENTS.md`, the
  [ways of working](../../operations/ways-of-working.md) and
  `CONTRIBUTING.md` were read.
- `spec-kitty charter context` returned the tool's built-in default
  only. Its own diagnostics say: "No activated directive set
  configured; using built-in catalog default" and "Template set not
  selected in charter; fallback 'software-dev-default' applied."
  Wayfinder has established no Charter of its own, so no governance
  specific to Wayfinder reached the session through the tool. The ways
  of working were applied by reading them.
- The Op's routing advice named a model. It is advisory. Models were
  chosen per delegate
  ([section 3](#3-method-evidence-standing-and-independence)).
- The documentation toolkit could not be installed in the research
  environment, because the package registry refused the session's
  credential. The pages were checked by a script for links, anchors and
  frontmatter, and by the repository's two workflows on the pull
  request.

## 2. The question as researched

**The dispatcher's working reading.** "How the intended domain
describes and executes undertakings at different scales, composed
recursively where appropriate, through different execution instruments,
under one conceptual model." **[Relayed]**

**How the session read it**, as sent to the dispatcher before any
research. **[Self-attested]**

1. How does the one model Wayfinder has decided describe undertakings
   at different scales: a one-line correction, an Op, a Mission, an
   operation of several Missions, the dispatcher-and-lander arrangement?
2. How are they composed recursively, keeping apart an undertaking
   *instance* that gives rise to others and an executable *definition*
   that refers to or invokes definitions?
3. What is an "execution instrument" in the domain's terms, and what
   must stay with the domain when an instrument carries work out?
4. For Kestra, Garrison, Muster and Studio: what do their public
   sources show, and what are the options under the three
   relationships?
5. How does this sit with Operation Keystone's open decisions and the
   dispositions of 20 December, deciding none of them?
6. Is anything new needed at all?

**Readings of terms.** **[Interpretation]** Stated because the
[ways of working](../../operations/ways-of-working.md#terms-and-shared-language)
ask for it.

- **Undertaking, Work Package, attempt, arrangement, Mission Type** are
  used as the [glossary](../../context/glossary.md) defines them.
- **Operation**, in "Operation Clockwork", is a working name
  ([question Q5](#8-open-questions-for-the-architect)).
- **Execution instrument** is the addendum's phrase. This record does
  not use it as a term
  ([section 4.3](#43-execution-instrument-is-not-a-term-of-the-reference)).
- **Scale** is not defined anywhere. It is used loosely, for how much
  work, how many participants and how long.

### Confirmation of the reading

The session asked the dispatcher four things with its reading: whether
time- and event-triggered activation is a subject in its own right;
whether to state a recommended relationship per system or only options;
whether the Cloud Kitty arrangement is in scope as evidence; and that
"ADR-0009 (Agentic Reasoning Scaffold)" means Wayfinder's ADR-0009,
whose title is "Discover the operational capability before its software
realisation".

**No answer had arrived when this record was written.** The record
takes the cautious course on each: activation is treated only as it
arises from the four systems; options are laid out and no relationship
is recommended as a decision; the Cloud Kitty arrangement is used as
evidence, labelled; ADR-0009 is read as the record of that number.

**The Operator's instruction to open the pull request.**
**[Self-attested]** With the record written and pushed, the research
session asked, in its own conversation: "Shall I open the draft pull
request for Operation Clockwork on Wayfinder now, on the unconfirmed
working reading?" The Operator answered there, first-hand: "yes". The
session then opened
[pull request 103](https://github.com/open-kitty/wayfinder/pull/103).
No public record shows the exchange; it is the session's account of an
instruction it received directly, not by relay.

That instruction allows the record to be published on the working
reading. **It is not a confirmation that the reading is the question
that was meant**, and the record does not treat it as one. Scoping
answers that the dispatcher relayed after the pull request was opened
are not reflected here.

## 3. Method, evidence standing and independence

**Evidence standing.** Comparative research from public documentation
and source. Nothing was installed, built, run or integrated. Wayfinder
was consulted for intended direction; nothing about intent is inferred
from incumbent code. Evidence from other repositories is cited by
repository, path and commit.

**Who did what.** **[Self-attested]**

| Work | Done by | Profile | Brief |
|---|---|---|---|
| Inventory of what Wayfinder already says | A delegate | `architect-alphonso` | The working reading and a list of topics. No conclusions. |
| Kestra, Garrison, Muster, Studio | One delegate each | `researcher-robbie` | The addendum's description of that system, given as a claim to test, with the instruction to look for evidence against it as hard as for it. |
| Synthesis and these pages | The coordinating session | `architect-alphonso` (the Op's) | — |
| Opposed review of the draft | A delegate | `randy-reducer` | The draft, and the instruction to argue against its necessity, its conclusions and the Operator's assumptions. |
| Verification of quotations, standings and constraints | A delegate | `reviewer-renata` | The draft and its sources. No conclusions to defend. |

Each delegate loaded its profile itself with the released CLI, read its
sources itself and wrote a report with a source for each claim. The
coordinating session re-read the load-bearing claims at source; those
are the ones marked **[Verified]**.

**Independence, assessed by relationship.** The dispositions of
20 December hold that "the shared model family and commissioning
session do not by themselves establish that a review is
non-independent", and ask to "Assess the actual relationship of the
reviewer to the work, its framing, evidence and conclusions"
**[Relayed]** (the
[dispositions](../../context/architect-disposition-2026-12-20-forward-bearings.md),
section 9; read on a branch that was unmerged at the time and landed on
`main` later that day). On that basis:

- **Framing.** Every delegate was briefed by the coordinating session.
  The researchers' briefs carried the addendum's descriptions, so each
  started from the picture of its system that the Operator had.
- **Evidence.** Each researcher read sources the coordinating session
  had not read. Their findings are independent of the session's reading
  in that sense, and dependent on it for what they were asked to look
  for. The inventory missed Decided rules that the opposed reviewer
  later found ([section 9](#9-dissent-and-what-the-review-changed)),
  which shows the limit of relying on one reader.
- **Conclusions.** No researcher was shown a conclusion; none existed
  when they were briefed. They did not review the synthesis.
- **The opposed reviewer** read the finished draft, so it was anchored
  on the draft's framing and on eight points of attack the coordinating
  session chose. It went beyond them on three findings, read the
  sources itself, and changed the record substantially. That is
  evidence of a real challenge. It is not an outside review.
- **Each other.** The researchers did not see one another's work. They
  are not corroboration of one another: each read a different system.
- **Model.** The delegates ran on models of one family, of different
  sizes, chosen for the task. By the disposition this does not by
  itself decide independence, and it is not offered as establishing it.

Nobody outside the commissioning arrangement has reviewed this record.

## 4. Findings on the domain

### 4.1 One model already spans the scales, and scale is not a level

**[Reference]** These are Wayfinder's statements.

- **One set of work semantics, whatever the arrangement.** "Direct
  governed invocation and more elaborate coordination arrangements
  share the same work semantics." (**Decided**;
  [Work Packages and execution](../../architecture/domain/work-packages-and-execution.md).)
- **An Undertaking's identity does not depend on its size.** It is
  independent of its coordination arrangement, of any Mission Type and
  "of the number of actors or Work Packages". (**Decided**;
  [Undertakings and coordination arrangements](../../architecture/domain/undertakings-and-coordination.md#objective-and-undertaking).)
- **A Work Package has no fixed size.** "Its size is not predefined."
  (**Decided**; [glossary](../../context/glossary.md).)
- **At the small end the concepts fold into one act.** For a handful of
  corrections, "Objective, Undertaking and Work Package are then three
  meanings of one act." (Page text.)
- **The one sentence on scale.** "Scale changes the need, not the
  concern." (The
  [domain hub](../../architecture/domain/README.md#higher-level-coordination-an-additional-concern)'s
  own wording, on the direction of 14 December 2026.)

**[Interpretation]** The reference describes a larger undertaking in
three ways. None is a level in a hierarchy.

| How scale shows | What the reference says | Standing |
|---|---|---|
| **More of some characteristic.** Planning depth, orchestration, concurrency, isolation, formality, durability and traceability "are independently variable characteristics of an arrangement". | Which ones grow is not fixed: "Heavy orchestration can be administratively light." | **Decided** |
| **Several Undertakings under one Objective.** "One Objective may motivate several Undertakings", at once or in turn. | Which Undertakings to establish is strategic coordination's to decide. | **Candidate** |
| **A Work Package fulfilled through a further pursuit.** "A Work Package may delegate its fulfilment to a further pursuit, however that pursuit is coordinated. The same work semantics apply at every level." | "There is no special entity, nesting depth or taxonomy for an organisational level." The outcome "is evidence for the delegating Work Package. It does not by itself establish its fulfilment." The glossary's *Campaign* is "a large Undertaking whose Work Packages each delegate their fulfilment to a further pursuit", a name that "is presentation, not a required layer". | **Candidate** ([INV-08](../../architecture/invariants.md#inv-08-delegated-fulfilment-uses-the-same-work-semantics-at-every-level)); how far nesting is part of the architecture is [left to solution design](../../plans/open-decisions.md#left-to-solution-design) |

Above these sits **higher-level coordination**, which the Architect
recognised on 14 December as "an additional problem-space concern". Its
bounds include "Do not assume a fixed goal-to-Mission mapping or
mandatory hierarchical decomposition" and that "Recursive composition
and independently progressing undertakings are preserved." Its
"terminology, information ownership, commissioning semantics and
oversight mechanisms" are open. **[Reference]**

**[Interpretation]** Two observations, both modest.

- **"Composed recursively" can mean two relations.** A pursuit can
  serve a Work Package of another, and several pursuits can serve one
  Objective. The reference states each in its own place. Whether the
  efforts of this month that span repositories are better read as the
  first or the second was not examined, and is offered only as a
  hypothesis worth a look when higher-level coordination is taken up.
- **Both are unexercised.** The reference's own worklist lists
  "Objectives above Undertakings; nested Undertakings and delegated
  fulfilment" among what no worked collaboration has exercised.

### 4.2 Recursion: what the reference holds, and what Kestra adds

The addendum says Kestra's rule "separates recursively composing
undertaking instances from recursively invoking executable
definitions".

**What the reference holds. [Reference]**

- On instances: INV-08 above, **Candidate**, which says of its own
  general wording that it "is not in a source record". Its earlier,
  confirmed form: "Missions are recursive in intent. A campaign … may
  contain work packages that are each a complete Mission execution."
  (Historical record, 29 November 2026;
  [coordination semantics](../founding-solution-architecture/coordination-semantics.md#recursive-composition).)
- On definitions: "Mission Types specify or reference executable
  lifecycle definitions" (**Decided**, D-1b;
  [rulings on executable lifecycles](../../context/architect-rulings-2026-12-17-event-horizon-executable-lifecycles.md)),
  and "Operational coordination must obtain a sufficiently complete
  executable definition" (**Decided**;
  [agreed design of 17 December](../../context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md)).
- The open questions are already asked:
  - "How the outcome is weighed, and how cycles are prevented, are left
    to solution design." (**Candidate**;
    [acceptance scenarios](../../architecture/acceptance-scenarios.md), AS-03.)
  - "Who notices a definition that cannot work? A lifecycle with no
    reachable end; two work packages that each wait for the other."
    ([Design sessions](../../plans/design-sessions.md), 2.5.)
  - "How many parents may a child have, and what governs it?" (The
    same, 6.3.)
  - "Where do restrictions on depth live", with the answer on record
    that "restrictions on hierarchy, as policy, may name Charter as
    their holder". (The same, 6.5.)

**What Kestra adds.** Kestra has two separate guards
([external systems](./external-systems.md#nesting-and-recursion)).

- On the graph of definitions, its documentation says a flow "cannot
  call itself directly or indirectly". **[Verified]** Its engine
  source, at a development head, refuses when a flow is saved only a
  cycle in which every link fires unconditionally, on the ground that a
  conditional cycle "may be intentional and terminating".
  **[Verified]** Whether that finer behaviour is in a release was not
  established.
- On the chain of running instances, it counts depth and stops at a
  configured limit, default 100. **[Verified]**

**[Interpretation]** Three things, each a reading.

- **The addendum's distinction holds, and the two sides are closer
  than it suggests.** In Kestra every nested instance is an invocation
  of a definition, so "an instance inside an instance" and "a
  definition invoking a definition" are one act seen from two sides.
  What Kestra's documented rule excludes is a definition that
  eventually invokes itself. In our terms that is a Mission Type used
  again at a greater depth: a research recipe whose Work Package is
  fulfilled by a pursuit under the same recipe. The earlier confirmed
  wording ("recursive in intent"), a historical record and not the
  current Candidate form, appears to want that. So a nested
  pursuit under one recipe at two depths is a case where Kestra's
  documented rule and our intent would part, and a point to check
  before anyone treats a Kestra flow as the carrier of a Mission Type.
- **Kestra answers two of the reference's open questions for itself**,
  and in different places: "who notices a definition that cannot work"
  when a definition is saved, and "where do restrictions on depth live"
  in the configuration of the running engine. That is an example of
  the two being separable. It is not a reason to adopt either answer.
- **Nothing here needs taking up before the work it belongs to.** No
  Mission Type calls for another today, and the form of definitions is
  open. The roadmap already records
  [a future undertaking for definition-driven transition execution](../../plans/roadmap.md#8-a-future-undertaking-definition-driven-transition-execution),
  which is where these questions would be designed.

**The reference's own tension on delegated fulfilment.** **[Reference]**

- The domain pages say "A Work Package may be fulfilled through a
  further Undertaking."
- The worklist holds open "whether a Work Package fulfilled through a
  further pursuit makes that pursuit an Undertaking, a nested
  arrangement or an attempt".
- One recorded reading, proposed "as a reading only": "what a Work
  Package delegates to is a further Undertaking, whose arrangement is
  its own matter and need not be a Mission." (Research evidence;
  [Untangled Kitty reconciliation](../untangled-kitty/untangled-kitty-reconciliation.md),
  UKR-11.)
- A recorded objection to it: "An Undertaking requires a commitment to
  an Objective. If an actor holding a package can create one, actors
  commission". (Research evidence;
  [critical review](../untangled-kitty/untangled-kitty-critical-review.md).)
- And: "A dispatcher that hands the whole of an allocated Work Package
  to a specialist stays responsible for it; the specialist performs an
  attempt" (**Candidate**).

**[Interpretation]** A second reading can be set beside UKR-11's. The
three options on the worklist may answer three questions and not one:

- *What does the delegating Work Package see?* Something whose outcome
  is evidence and not fulfilment, as INV-08 already says.
- *How is the delegated pursuit organised?* Under whatever arrangement
  it needs.
- *Is it an Undertaking?* On this reading, only where someone entitled
  to establish an Undertaking established one. Having a Work Package
  fulfilled through a further pursuit would not by itself do that.

This reading does not settle the tension. It moves the question to one
that is itself open: who is authorised to establish an Undertaking,
and whether delegation moves accountability
([who answers for an Undertaking](../../plans/open-decisions.md#who-answers-for-an-undertaking-and-who-accepts-a-result)).
It also sits against the page text quoted first above, and it makes
what a pursuit is depend on who started it, which the Decided
definition of an Undertaking does not say. It is put to the Architect
as one reading of two ([question Q2](#8-open-questions-for-the-architect)).

### 4.3 "Execution instrument" is not a term of the reference

**[Reference]** The phrase "execution instrument" does not occur in
Wayfinder. "Instrument" occurs in one sense: what an Operator rules
that the sessions of an environment work through. The glossary says
such a ruling "governs how work is done in that environment, not what
Wayfinder intends." The reference's own words for what carries a
responsibility out are **realisation** ("Whatever provides a
capability: software, an existing arrangement, an external system or a
human practice"), **candidate mechanism**, **execution provider** and
**harness**. It already takes a position on external systems:
"Existing tools, external services, human practices, configuration and
custom software are equally legitimate realisations." (Domain hub, from
the direction of 7 December 2026.)

**[Interpretation]** The addendum's systems, the released Spec Kitty
CLI and an agent session working from guidance would each be called an
"instrument". Between them they do four jobs. The split below is this
record's, made to sort the evidence; it mixes logical responsibilities
with matters of realisation and is not proposed as vocabulary.

| Job | What the reference says of it | Which "instruments" do it |
|---|---|---|
| **Interpreting a definition and working out what follows** | *Coordinating work*, a candidate responsibility. The lifecycle interpreter is a candidate mechanism for it. | The Spec Kitty CLI. A dispatcher session, provisionally ([ADR-0009](../../adr/0009-discover-the-operational-capability-before-its-software-realisation.md)). Kestra, for its own flows. Garrison's supervisor, for its own ticket columns. |
| **Performing the work** | *Performing work*; execution provider; harness. | An agent session; a person. In Kestra and Garrison the agent is a task or a subprocess that the system starts. |
| **Providing a place to work** | *Providing places to work*. | The CLI's worktrees. Garrison's per-agent containers. A cloud session's container. |
| **Starting performers and bounding them** | In part. See below. | Kestra and Garrison are mostly this. In Cloud Kitty it is the operator, the session tools and scheduled messages. |

**What the reference says of the fourth job. [Reference]**

- **When a performer goes silent, or two overlap: five Decided rules.**
  "1. Silence establishes nothing. 2. Whether a second taker can be
  refused is declared by the arrangement. 3. Ending someone else's
  attempt is an explicit, attributed decision by whoever allocated it,
  else the accountable party. 4. A taken-over attempt's late effects
  are refused or arrive as conflict, never as progress. 5. Work that
  cannot be repeated needs enforceable exclusivity." (**Decided**,
  answers of 12 December 2026;
  [silence, takeover and exclusivity](../../architecture/domain/work-packages-and-execution.md#silence-takeover-and-exclusivity).)
- **A performer's lifetime is not the work's.** "The work's progress is
  not the sitting's. A sitting or session that ends has not finished
  the work. Work that waits for a decision does not need anyone kept
  waiting with it." (Page text, the same page.)
- **Deciding what follows an ending is coordination's.** "An
  interrupted attempt, a refusal or a contribution that was not
  accepted leaves a decision: resume, reassign, change the Work Package
  or abandon it." (**Candidate**;
  [operational coordination](../../architecture/domain/operational-coordination.md#responsibilities).)
- **How many at once is execution topology.** "Who works where, and how
  many at once, is execution topology." It varies independently of
  placement and storage. (Page text;
  [placement and lifetimes](../../architecture/domain/placement-and-lifetimes.md#placement-roles).)
- **No statement was found** on what causes a performer to begin and
  when, or on what is kept of a coordination in flight as distinct
  from its history. A candidate realisation says only that it
  "prescribes no new broker, queue, daemon or scheduler".

So the fourth job is partly governed and partly left to realisation.
Living Blueprint records, as relayed to it, the direction given on the
part that is left:
"The actual coordination needs are to be investigated through the
existing provisional realisation before any notification or persistence
mechanism is chosen"
([Operation Living Blueprint](../operation-living-blueprint-2026-12/README.md#6-limits-that-remain)).

**What this means for an orchestrator. [Interpretation]** Kestra and
Garrison are mostly the fourth job, and each brings its own first job
with it: Kestra's flow and Garrison's ticket columns both say what
follows what. Two consequences.

- **The plumbing comes inside the definitions.** In Kestra, limits,
  retries, timeouts, waits and triggers are declared in a flow and
  attached to its tasks. In Garrison, activation and capacity hang on
  ticket rows. Neither offers the fourth job without a first-job
  artefact of its own. Using one "without inheriting its workflow semantics"
  therefore means writing the smallest such artefact (one flow with
  one task, one ticket route) and keeping our lifecycle out of it.
  That is a discipline to maintain, and the tool does not enforce it.
- **Several of an orchestrator's conveniences touch the Decided rules.**
  The table reads the two systems against them.

| What an orchestrator does by itself | What the reference says | Which is it |
|---|---|---|
| Retries a failed task, or resubmits it after a worker stops ("at least once", in Kestra) | Rule 5: "Work that cannot be repeated needs enforceable exclusivity." What follows an ending is coordination's decision. | Decided rule; Candidate responsibility. A retry is legitimate as a configured decision of whoever coordinates, and not for work that cannot be repeated. |
| Ends a run on a timeout, or by age | Rule 3: ending someone else's attempt is "an explicit, attributed decision by whoever allocated it". Observing that an attempt appears not to be running "changes nothing, and closing attempts by age alone is no more than that" (**Candidate** application). | Decided rule. |
| Treats a run that ended as done (Garrison moves the ticket; Kestra reports `SUCCESS`) | "What a performer reports is evidence. It is never authority to move on." A performer's report is not to be fused with a disposition. | Candidate ([INV-09](../../architecture/invariants.md#inv-09-outcomes-are-evidence-not-authority)); Candidate logical architecture. |
| Holds a slot while a run waits for a person (Kestra) | "Work that waits for a decision does not need anyone kept waiting with it." | Page text. |
| Carries its own named states | "State vocabulary belongs to the authored lifecycle definition … Neither Charter, Core nor Events owns a mandatory universal lane vocabulary." | **Decided**, 17 December. |
| Interprets its own definition of what follows what | Ruled out for our lifecycles: "generated duplicate state machines". And "The organisational decision rights remain with authorised actors, not with the software that interprets and executes the transition." | **Decided**, 17 December. An external tool realising coordination is not excluded as such. A second definition of the same lifecycle is, and no software holds the decision right. |
| Keeps its own record of a run | One authority per fact; a derived copy is not a competing authority. | Candidate (INV-03). |

Two further points are this record's own and rest on no Decided
statement: that a run should be relatable to the Work Package and
attempt it served, and that work should not come to depend on one
instrument being present. The second is a preference drawn from
ADR-0009's "without presupposing compulsory mediation by a dedicated
orchestration service", which says what the architecture presupposes
and does not forbid an environment from choosing to work through one
tool.

The table is a starting checklist. It is not complete, and it is not a
gate.

### 4.4 What the reference leaves unsaid

**[Delegate]**, corrected after review. The inventory searched the
reference, research excluded, and found no statement, decided,
candidate or open, on:

1. scale as a dimension, beyond the one sentence quoted in 4.1;
2. one Undertaking containing, starting or depending on another,
   except through a Work Package's delegated fulfilment;
3. an execution instrument as a concept;
4. what activates work: a time, an event, a schedule;
5. the state of a coordination in flight, as distinct from its history;
6. one definition invoking another;
7. whether a Governed Operation may coordinate a Mission, or a Mission
   be a step of one.

A silence is not by itself a gap. Under modelling restraint, and since
"Responsibilities must earn their existence through the work they
perform", items 4 and 5 are matters the direction on Living Blueprint
already puts under observation.

### 4.5 This Operation as a small case

**[Self-attested]**, from inside the arrangement it describes, and so
weak evidence. The Operator assigned the Operation to the Lab
(**[Relayed]**); the Lab's dispatcher commissioned this session by a
brief; this session opened an Op and gave seven pieces of work to
seven delegates; each returned a report that the session weighed.

Read with the reference, the same act looks different from each side:
to the dispatcher, a piece of work handed whole to a specialist; to
this session, an arrangement with several pieces of work and a
synthesis; to each delegate, one bounded piece of work. Whether an
Undertaking was established, by whom and against what Objective, is
not known to this session. The case shows delegation to specialists,
which Living Blueprint had already shown. It exercises neither
Objectives above Undertakings nor the question of 4.2.

## 5. The four external systems, in short

The findings, with sources, are on
[the external-systems page](./external-systems.md). No row below is a
recommendation to adopt, integrate or support anything, and none is a
4.0.0 matter.

**On the three relationships. [Interpretation]** The addendum gives
them as alternatives: architectural reference, supported external
instrument, future implementation. Two remarks on the framing itself.

- **Reference is not an alternative to the other two.** Nobody
  supports or adopts a system without reading it, and reading costs
  nothing. All four systems are worth reading. The live choice is
  between reading only and something more.
- **The framing fits Kestra and Garrison and misfits Muster and
  Studio.** The first two are things we might use. The second two use
  *us*: Muster validates against Spec Kitty's profile schema, and
  Studio reads Spec Kitty's status contract. For them the question is
  what a consumer of ours may rely on, which none of the three
  relationships asks.

| System | What it is | Reading only | Something more |
|---|---|---|---|
| **Kestra** | A workflow orchestrator: YAML flows, executions with their own states, triggers, retries, waits for a person. Apache-2.0, with a commercial edition. | Two separate guards on recursion; a durable wait for a person; what an orchestrator's conveniences cost against the five rules. | *As an instrument one environment chooses:* conceivable, for starting and watching work that an existing capability carries out, with a minimal flow kept free of our lifecycle. *As the realisation of our coordination:* hard to sustain. It interprets its own definitions, so our lifecycle would exist twice or be authored in a vendor's format. |
| **Garrison** | One person's orchestrator for agent subprocesses, modelled as a company with tickets. AGPL-3.0 code, CC-BY-4.0 specifications. | Its written rationale, with rejected alternatives; a worked outbox-and-listen activation; a supervisor-and-short-lived-agents shape close to our dispatcher and delegates. | Nothing speaks for more. One harness, one host, one operator, tickets as the unit, completion as the performer's own statement. Its guarantees rest on the persistence the addendum would set aside. |
| **Muster** | A conformance harness for agent definition files. Apache-2.0. Its package is named under Garrison's scope. | How a checking tool guards against its own false assurance. | *As a voluntary check:* conceivable once it follows the current schema, which is its maintainer's decision. *As a gate:* excluded by the addendum. Its relation to Charter's own validation of what it accepts would need stating. |
| **Studio** | Web components for Mission screens. One commit, unpublished packages, conflicting licence statements. | Presentation kept apart from retrieval, enforced by tooling; vocabulary kept out of components. | A community-built interface is already permitted in kind: "A community-built UI may independently consume Charter and the event ledger." Studio reads neither today. What an interface would read is our question, not Studio's. |

**Three things about the set.**

- **Muster and Garrison appear to share an origin.** Muster's package
  is named `@garrison-hq/muster`. **[Verified]** The package registry
  was not checked. Muster and Studio sit under one organisation. The
  four are closer to two sources than to four.
- **Muster's pinned schema differs from the one RC9 ships.**
  **[Verified]** Which is the older was not established. The pin is
  deliberate, with a closed list of accepted digests; what is missing
  is a way for it to follow a change.
- **Studio pins a status contract that is not on Core's main branch
  today.** Its pin names the repository `spec-kitty/spec-kitty`, the
  path `contracts/mission-status`, a commit of 8 October 2026 and the
  version `1.0.0-SNAPSHOT`. **[Verified]** (`contracts/spec-kitty/PIN.json`.)
  That contract fixes nine lanes and five phases as closed lists.
  **[Delegate]** At `open-kitty/spec-kitty` `main`, commit `0a610f50`,
  there is no `contracts/mission-status` directory and no file named
  `StatusLane.yaml`, `MissionPhase.yaml` or `openapi*`. **[Verified]**
  Where the contract now lives, or whether it was withdrawn, was not
  established.

**[Interpretation]** The last point is the one finding here with a
possible owner. If a status contract for outside readers exists or is
planned, a closed list of lanes in it would sit against the Decided
statement that "Neither Charter, Core nor Events owns a mandatory
universal lane vocabulary". Whether it does was not established, since
the contract was not found on Core's main
([question Q3](#8-open-questions-for-the-architect)).

## 6. Candidate readings

All **[Interpretation]**. None changes a page of the reference, and
none is proposed for decision here.

- **On scale.** A candidate reading: nothing found calls for a new
  concept, a level or a programme entity. The Decided statements carry
  the scales named in the question.
- **On delegated fulfilment.** A candidate reading, to stand beside
  UKR-11's: the delegated pursuit is an Undertaking only where someone
  entitled established one. It depends on the open question of who may
  ([section 4.2](#42-recursion-what-the-reference-holds-and-what-kestra-adds)).
- **On "execution instrument".** A candidate reading: the phrase has no
  home in the reference, "realisation" covers what it means, and
  "instrument" already has an operational sense. This record does not
  use it as a term and proposes none in its place.
- **On orchestrators.** A candidate reading: an external orchestrator
  can be read against the five Decided rules and the rulings of
  17 December, as section 4.3 does. Where an environment chooses one,
  what keeps its semantics out is a minimal definition and a
  discipline, not the tool.

## 7. Reconciliation with Operation Keystone and the dispositions of 20 December

**Operation Keystone** is Cloud Kitty's assessment of Charter's
architectural coherence (`open-kitty/spec-kitty-charter`, branch
`op/keystone-charter-coherence` at `64f2002da`,
`docs/plans/engineering-notes/keystone-architectural-coherence-2026-12-20.md`).
**[Verified]** It predates the addendum. The commission says its open
decisions D1 to D13 "belong to the Operator"; Keystone's own table
addresses most of them to the Architect, a role the Operator also
holds. This record decides none and contradicts none.

| Keystone decision | How Clockwork bears on it **[Interpretation]** |
|---|---|
| **D1.** Is the Charter service's published contract the intended contract Core adapts to? | A consumer such as Muster can rely only on a schema someone has said will hold. The profile schema RC9 ships sits among Charter's offering schemas. D1 is where "which contract" is settled for Charter. |
| **D7.** Who owns the workspace pointer schema? | Keystone notes it is "what every non-Core consumer must learn outside the contract". Anything that runs work outside Core is such a consumer: it has to find which activation to consult. |
| **D8.** Do step and lifecycle semantics enter the packs and service contract? | Keystone finds that "To execute Missions as Core does" a consumer needs "unpublished Core conventions". That is a precondition for any realisation of Mission execution other than Core's. It is not one for an instrument that starts and observes Core. |
| D2, D4, D5, D12, D13 | Slight. A delegated pursuit may run in another context than the Work Package it serves, which meets D2's question of which activation governs. Nothing more than a reader of Keystone already has. |
| D3, D6, D9, D10, D11 | None found. |

**One label to raise, not fix.** **[Verified]** Keystone's D8 is headed
"R-1" and cites "Wayfinder roadmap §8". In Wayfinder's roadmap, R-1 is
the ruling on Core's release gate, and section 8 is the future
undertaking for definition-driven transition execution. The Forward
Bearings consolidated record uses "the lifecycle transfer (R-1)" as
Keystone does. The label appears to come from another register. Which
one was not established.

**The dispositions of 20 December 2026** **[Relayed]** (read on the
branch `research/operation-forward-bearings`, unmerged at the time and
landed on `main` later that day; "Not confirmed in a public record"). Four of them bound what Clockwork may conclude, and
the record stays inside them:

- "No large new implementation programme is required." "The present
  objective remains completing Saving Grace and qualifying Core 4.0.0."
- "The proposed fixes to shipped-artefact qualification should be
  undertaken by their respective component owners. No shared
  qualification framework is implied." This bears on Muster in any
  compulsory role.
- "Do not introduce a compulsory Charter activation merely to satisfy
  the operational instrument." Here "instrument" has its operational
  sense, the released tool.
- "Reframe them as one definition-driven lifecycle undertaking against
  the current Wayfinder direction." That undertaking is where the
  questions of 4.2 on definitions would be designed.

**ADR-0009.** Nothing here asks for its step 7. The Cloud Kitty
arrangement is the provisional realisation, and its evidence is "one
environment, about two days and one coordinating session". Reading how
others built a durable realisation is consistent with capturing and
distilling before any decision to build or adopt.

## 8. Open questions for the Architect

None needs an answer before Core 4.0.0.

- **Q1. Is this the question that was meant?** The original commission
  was not found. If Operation Clockwork was to be about something
  narrower or other, for example scheduling and time-triggered work,
  the evidence on the four systems stands and sections 4, 6 and 8
  should be redone. This question comes before the others.
- **Q2. Delegated fulfilment.** Two readings are on record: that what a
  Work Package delegates to is a further Undertaking (UKR-11), and that
  it is one only where someone entitled established it
  ([section 4.2](#42-recursion-what-the-reference-holds-and-what-kestra-adds)).
  Is either the direction for the worklist item "Recursion and
  delegated fulfilment", or does it stay with solution design?
- **Q3. A status contract for outside readers.** The direction of
  18 December has an interface read "Charter and the event ledger". A
  third thing existed in October: a Mission Status contract with closed
  lists of lanes and phases, which at least one outside interface
  pinned. Is such a contract intended, where does it live now, and is
  it to follow the open state vocabulary decided on 17 December? This
  may be for Core's contract owner before it is for the Architect.
- **Q4. What a consumer of ours may rely on, and what "supported"
  would mean.** For Muster and Studio the question is which schema and
  which contract an outside tool may depend on, and who says when they
  change. For Kestra the question is what supporting an external
  instrument would commit the ecosystem to: a description, a qualified
  journey, or nothing beyond not preventing it.
- **Q5. Two matters of language.** "Operation" is used for efforts
  beyond "a research or documentation undertaking of this repository",
  the glossary's sense. "R-1" names different items in Wayfinder's
  roadmap and in Keystone and Forward Bearings. Both are raised, not
  corrected.

**Already asked in the reference; nothing is added here.** Cycle
prevention (AS-03); who notices a definition that cannot work (design
sessions, 2.5); how many parents a delegated pursuit may have (6.3);
where limits on depth live (6.5); who may establish an Undertaking
(the worklist); and the coordination needs behind the relay burden
(the direction on Living Blueprint). The four systems give examples for
several of these and settle none.

## 9. Dissent and what the review changed

**The opposed review** read the first complete draft of this page and
of the external-systems page. It made 21 findings: three it rated
blocking, eleven substantive, two as dissent and five minor. The
coordinating session checked the blocking findings at source and found
all three right. The reviewer's report was a working file when this
was written. It is now kept, as written and not corrected, among the
[working files](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-clockwork-2026-12/working-files/reports/opposed-review.md).

**What changed in response.**

| The draft said | The reviewer found | Now |
|---|---|---|
| The reference "is silent" on starting and bounding performers. | Five Decided rules govern what happens when a performer goes silent or is replaced; page text separates a session's end from the work's; capacity is assigned to execution topology. The inventory had missed them. | Section 4.3 cites them. The silence is narrowed to what activates work and what is kept of a run in flight. |
| A table of "what any instrument may and may not do", each line a restatement of a Decided statement, and "sufficient". | "May retry" and "may bound" sit against Decided rules 3 and 5. "Decides no transition of ours" contradicted the draft's own table and Wayfinder's "equally legitimate realisations". Two lines were new rules. | The table is rebuilt around what an orchestrator does by itself, with the standing of each line. The two new points are marked as this record's own. "Sufficient" is withdrawn. |
| "Four corrections to the addendum's descriptions". | The addendum reported Kestra's documentation accurately, never said Studio consumes Charter or Events, and was narrowed, not corrected, on Muster. | "What the four systems' own sources add to the addendum." |
| Garrison is "the opposite" of our dispatchers and landers. | Its supervisor and short-lived agents have the shape of our dispatcher and delegates. Only the landers differ. | Reworded on both pages. |
| A distinction between a definition that *includes* another and one that *invokes* another, with judgement as the bound on invocation. | Reference cycles can be resolvable; "invocation" is instance recursion renamed; no one proposed the rule argued against; authority makes a further pursuit legitimate and does not make a chain stop; the design sessions already hold the questions. | Withdrawn. Section 4.2 points to the existing questions and keeps one concrete observation about a recipe reused at a greater depth. |
| A "candidate answer" to delegated fulfilment that "met" a recorded objection. | It moves the question into an open one, strains the Decided definition, and ignored the opposite recorded reading. | Presented as one reading of two, with what it depends on and what it sits against. |
| Keystone's D8 is "the precondition for most of what the addendum imagines". | Only for replacing Core as the executor, which the draft itself called hard to sustain. | Narrowed. |
| "The main thing the four systems show about us" is a contracts problem. | A generalisation from one organisation's two repositories; Studio pins a contract from Core's own repository; Muster's pin is deliberate. | Replaced by the specific findings in section 5, among them that the pinned status contract is not on Core's main today. |
| The three relationships taken as alternatives. | Reading is implied by the others; "no relationship" and "consumer of ours" are missing. | Section 5 says so. |
| A third "consequence" that a Decided and a Candidate statement "do not yet meet". | The reference already joins them. | Removed. |
| "A larger effort of ours is usually sideways." | Unsourced; the glossary's Campaign describes large work as downward. | A hypothesis, with the Campaign entry cited. |
| Seven implications and ten questions. | Most restate the reference or prepare for work not commissioned. | Four candidate readings and five questions, with a list of what the reference already asks. |
| A worked case offered as exercising what was unexercised. | It exercises only what Living Blueprint had shown. | Cut to a short section that says so. |

**Where the coordinating session keeps its view.**

- **The synthesis is published with the evidence, not held.** The
  reviewer would have published the evidence with one page and waited
  for the Operator. The commission asks for findings, implications and
  questions, and the dispatcher's reading is the only one there is. The
  record instead carries a warning at its head and puts the question of
  scope first.
- **The remark that "composed recursively" can mean two relations**
  stays, as an observation and without a proposal to name them.
- **The status contract is not raised to the headline.** The reviewer
  called it "a live inconsistency with an owner" and noted it had not
  checked Core's main. The coordinating session checked: the contract
  is not there. The finding is reported as it stands.

**Dissent, in the reviewer's words.** Written against the draft. The
paragraphs are reproduced unchanged; the table above says what was done
about each.

> The opposed reviewer holds that the record overstates its central
> claim about execution instruments. Wayfinder is not silent on what
> happens when a performer stops: five Decided rules on silence,
> takeover and exclusivity (answers of 12 December 2026) govern it, and
> page text says that a sitting's end is not the work's. Several of the
> record's "conditions for any instrument" are new rules rather than
> restatements, and one, "may retry", sits uneasily with those Decided
> rules. The reviewer would not call the conditions sufficient for
> judging any instrument.
>
> The reviewer reads the addendum more charitably than the record does.
> Kestra's own documentation says what the addendum said about
> recursion; Studio was never said to consume Charter or Events; and
> Garrison's long-lived supervisor with short-lived agents has the same
> shape as the dispatcher-and-delegate part of Cloud Kitty. These are
> refinements and new findings, not corrections.
>
> The reviewer doubts that the distinction between inclusion and
> invocation adds to what Wayfinder already holds in its design
> sessions on recursion and depth. Authority to establish a further
> pursuit makes it legitimate; it does not make the chain stop. The
> reviewer would defer the whole topic to the future definition-driven
> undertaking.
>
> The reviewer does not regard the proposed answer on delegated
> fulfilment as a reconciliation. It makes the kind of a pursuit depend
> on who started it, which is the open question of who may establish an
> Undertaking, and it sits against the domain pages' own sentence that
> a Work Package "may be fulfilled through a further Undertaking". It
> should stand as one reading beside the opposite one recorded in the
> Untangled Kitty reconciliation.
>
> The reviewer thinks the three relationships are neither alternatives
> nor exhaustive. Reading a system is implied by any other
> relationship. Muster and Studio are better understood as consumers of
> Spec Kitty's own schema and contract than as instruments we might
> use. For them, the question is what Spec Kitty owes its consumers.
>
> The strongest conclusion the evidence supports is one the record
> ranks low: Spec Kitty's published Mission Status contract fixes lanes
> and phases as closed lists, against Wayfinder's Decided statement
> that no component owns a mandatory universal lane vocabulary.
> Everything else in the evidence is optional reading; this is a live
> inconsistency with an owner.
>
> On necessity, with a declared bias towards reduction: the evidence
> page earns its place. Most of the seven implications and ten
> questions restate Decided text, existing design-session questions or
> recorded direction, or prepare for work that is not commissioned.
> Since the original scope was never confirmed, the reviewer would have
> published the evidence with a one-page synthesis and waited for the
> Operator before asking the Architect anything.

**A further dissent, on the premise.** The reviewer also questioned
whether "one conceptual model across scales" buys anything. That the
reference's vocabulary can *describe* every scale is easy for an
abstract vocabulary. At the top it describes little: strategic
coordination is unexercised and keeping Objectives above Undertakings
is read as missing. What would show the benefit is whether people and
agents at different scales can hand work to one another without
translation, and that was not tested. This Operation itself used
"commission", "brief", "Op" and "delegate" at different hand-downs.
The coordinating session has no answer to this and records it.

**The reviewer on its own independence.** "Same model family as the
author; commissioned by the author; briefed with the draft and with a
list of attack points … that the author chose. My framing therefore
depends on the author's choice of where to look. I went outside the
list where the sources led".

## 10. Limits

- **The question is a working reading.** The original commission was
  unavailable: given in Cloud Kitty, not held by the dispatcher, and
  not found where searched. The dispatcher's confirmation had not
  arrived. The Operator's instruction to open the pull request on the
  reading is not a confirmation of it
  ([section 2](#confirmation-of-the-reading)).
- **Public sources only.** Nothing was run. Behaviour was read, not
  observed. Limits specific to each system are on
  [the external-systems page](./external-systems.md#what-was-not-established).
- **The addendum was received as a summary**, relayed. The Operator's
  own wording was not seen.
- **Relayed and unmerged inputs.** The dispositions of 20 December and
  the Forward Bearings record were read on a branch that was unmerged
  at the time. It landed on `main` later that day, after this record
  was written; the dispositions remain "Not confirmed in a public
  record". Keystone is on an unmerged branch of Charter and marks
  itself "Research for discussion, not a decision."
- **Wayfinder was read at one commit**, `cda6c10`, and by one
  inventory, which missed at least one Decided passage. Others may have
  been missed.
- **Working files are not reference.** The inventory, the four system
  reports, the review and the verification report are the session's
  working files. What matters from them is on these pages with its
  source. They are kept, as written and not corrected, in the
  [working files](https://github.com/open-kitty/wayfinder/tree/main/docs/research/operation-clockwork-2026-12/working-files) beside these pages; where they
  differ, these pages hold.
- **One session's synthesis**, made in an afternoon and substantially
  revised after one opposed review.
- **Not read.** Core's source, beyond a listing of its tree for one
  path; the Second Nature branch of Open Packs; Charter beyond the
  Keystone note; the Events repository.
- **Recency.** Everything here was written within days of the records
  it relies on, several of which are themselves drafts.

## 11. Answers received after the record was written

*Added on 20 December 2026, after sections 1 to 10 had been written,
reviewed and proposed. Those sections are kept as written, apart from
the note added to the warning at the head and the two rows added to
the table of pages.*

The Operator answered the record's questions and the four scoping
points on 20 December, in the dispatcher's session. The dispatcher
relayed both texts, described as verbatim, and they are kept as a
[source record](../../context/architect-answers-2026-12-20-clockwork.md).
Every quotation of the Operator in this section is from that record
and is **[Relayed]**. The record's standing is stated on it: the texts
name no role, it ratifies no page, and it is "Not confirmed in a
public record". Nothing in this section treats an answer as a decision
of the reference.

### The scoping points

| Asked of the dispatcher | The Operator's answer | What it means here |
|---|---|---|
| Is time- and event-triggered activation a subject in its own right? | "Scheduling and triggered activation are relevant insofar as they illuminate responsibility allocation and the assessment of existing capabilities. Do not expand these into separate design undertakings." | As the record treated it. Nothing changes. |
| Options only, or a recommended relationship per system? | "Recommend candidate relationships for each external system, preserving alternatives, dissent and uncertainty." | The record gave options only. Candidates are now on [their own page](./candidate-relationships.md). |
| Is the Cloud Kitty arrangement in scope as evidence? | "Cloud Kitty's current arrangement is observational evidence, not a prescribed architecture." | As the record used it. |
| Is "ADR-0009 (Agentic Reasoning Scaffold)" Wayfinder's ADR-0009? | "ADR-0009 is the relevant architectural reference." | As the record read it. |

The Operator added: "Preserve the qualification concerning the
unavailable original commission. No external product adoption,
integration or implementation is authorised."

### The five questions

| Question | The Operator's answer | What it means here **[Interpretation]** |
|---|---|---|
| **Q1.** Is this the question that was meant? | "The conceptual and comparative reading is aligned, but it represents only part of the original commission." | The reading stands for what it covers. What it does not cover is below. |
| **Q2.** Delegated fulfilment | "Delegation of an activity does not intrinsically establish a new undertaking. A separately established undertaking has its own identity, objective and applicable authority. Preserve the possibility of recursive composition without imposing it universally." | It excludes the reading that delegating always yields a further Undertaking, and is closest to the second reading in [section 4.2](#42-recursion-what-the-reference-holds-and-what-kestra-adds). It is not the same as either: it speaks of an *activity*, it names what a separately established undertaking has of its own, and it asks that recursive composition stay possible without being imposed. Whether it is direction for the worklist item is not this record's to say. |
| **Q3.** A status contract for outside readers | "Independent status consumers are intended. Preserve the open lifecycle vocabulary and the responsibilities established by Event Horizon. A presentation contract must not reintroduce incumbent lifecycle semantics as universal constraints." | Such consumers are intended, and a contract for them keeps state names open. Where such a contract lives today was not established: the one an outside interface pinned in October is not on Core's main. |
| **Q4.** What a consumer may rely on; what "supported" would mean | "Distinguish architectural reference, independent contractual interoperability and officially supported integrations. No external integration commitment is made by this research." | Three relationships to tell apart, with names only. [The candidates page](./candidate-relationships.md) uses them in place of the addendum's and states its own reading of each. |
| **Q5.** Two matters of language | "Reconcile terminology and ambiguous decision references through existing material." | Not done in this record. "Operation" and "R-1" remain raised. |

**Who takes the reference changes.** **[Relayed]** The dispatcher
reports that the Operator has assigned the reconciliation of the
reference for answers 2 to 5 to the Wayfinder reconciliation session,
as proposed amendments for the Architect's review. This record changes
no page of the reference.

The Operator also wrote: "The qualified findings about Kestra,
Garrison, Muster and Studio should be retained. In particular, Muster's
static Spec Kitty adapter and its broader behavioural research
capabilities should be considered separately." The findings stand as
written, and the candidates page takes Muster's two parts separately.
And: "No new implementation, compatibility mechanism or release
prerequisite is authorised."

### What the record does not cover

The Operator's message says the debrief "does not demonstrate
completion of the requested implementation archaeology", and lists
six things. **None of them is in this record.**

**The original commission has since been recovered.** **[Relayed]**
The dispatcher relayed it as verbatim, and it is kept
[as relayed](./original-commission.md), with the Operator's instruction
that the archaeology proceed. Against it, this record covers the
commission's section 4 in part (scale-independent semantics, in
concept only) and the external assessment that the commission assigns
to [the navigator]. It does not cover sections 2 and 3 (Core and the
Orchestrator), the traces, or the exchange with Operation Keystone
beyond section 7 here. Those were done afterwards and are on
[the archaeology page](./implementation-archaeology.md).

**A first check for duplication.** The Operator asked: "Determine
whether these are already being investigated by another session before
commissioning additional work. Do not duplicate existing
investigations." The check below was of **finished documents and
pushed branches only**. No live session was asked what it is doing;
that is the dispatcher's to establish. Saving Grace in particular is
in flight and unmerged, and its branches moved while this was written.

Two delegates read existing investigation records, one in Core's
repository and one in Wayfinder, Charter and Open Packs. They analysed
no source. The coordinating session confirmed that each file or branch
marked **[Verified]** exists at the commit given, and checked the two
Event Horizon quotations. What the documents *say*, and each verdict,
is **[Delegate]**. The check is not the archaeology and settles none
of the six.

| Asked for | Covered by existing documents? | Where **[Delegate]** unless marked | What the delegates found missing |
|---|---|---|---|
| Core's actual Mission Type interpretation and progression machinery | Partly | `open-kitty/spec-kitty` `main` at `0a610f50`: `docs/reports/architecture-recovery-assessment/2026-11-28/mechanisms/M2.md` and `M6.md` (exist: **[Verified]**; dated 28 November, before RC9). Wayfinder: [Event Horizon findings](../operation-event-horizon/findings.md), "a generic step-graph interpreter over the loaded definition, with guard tables for the four built-in types only" (**[Verified]**; Core `23278d89`, 17 December). | A trace at current `main` and on the Saving Grace branch. |
| Hard-coded lifecycle, lane, action and Mission Type semantics | Partly | Event Horizon findings: "from one hard-coded machine of 11 state classes with no Mission Type input" (**[Verified]**). Core: `M3.md` in the same folder; the Forward Bearings return, branch `ops/forward-bearings-core` at `dfec8ae3`, `kitty-ops/research/01MA96TGHGQ11Q5DGT9D61MCE0/forward-bearings-core.md` (exists: **[Verified]**); the Saving Grace specification. Keystone, finding K13 (`open-kitty/spec-kitty-charter`, branch `op/keystone-charter-coherence` at `64f2002da`, `docs/plans/engineering-notes/keystone-architectural-coherence-2026-12-20.md`; **[Verified]**). | An inventory after the cut that tells what is kept on purpose from what is left over. |
| RC9, current `main` and the Saving Grace implementation | Touched | Pieces only: the Forward Bearings return (RC9 against the Saving Grace lane, for six code sites); Event Horizon (lifecycle only); Keystone (`main` and pull-request heads). | No document compares the three. |
| The Orchestrator's actual capabilities and implementation | Partly inside Core; touched for the repository | Core's `M6.md`; branch `research/unshackled-kitty` at `0c5f0de8`; Wayfinder's [Hidden Treasure](../hidden-treasure/README.md). For `open-kitty/spec-kitty-orchestrator` at `55df93b1`: only its `README.md` (exists: **[Verified]**). | Any reading of the Orchestrator's code. |
| Which reusable execution capabilities survive governance retirement | Partly; the best covered | The Forward Bearings return; the Saving Grace specification; Wayfinder's [governance responsibility transfer](../governance-responsibility-transfer-2026-12/README.md) and [Forward Bearings](../operation-forward-bearings-2026-12/README.md) records. | A list at the level of modules. |
| Reconciliation of those findings with Keystone | Not done | Keystone's own findings on Core (K11, K12, K13; the note cited above), which it says it read and did not run. | The reconciliation itself. Section 7 reconciles Keystone's decisions with this record only. |

Saving Grace is Core's Mission `core-consumes-only-01MA3P9W`. Its
planning branch `kitty/mission-core-consumes-only-01MA3P9W` held the
specification, plan and research under
`kitty-specs/core-consumes-only-01MA3P9W/` at `fce2d8fe` when read.
**[Verified]** that the branch and the three files existed at that
commit. It had not landed.

Most of these records read Core at revisions between 5 and 22 days
old, across a period in which Core changed heavily. Several are relayed
or were made by delegates of one session.

### Review of this addition

A delegate (`reviewer-renata` profile, with an opposed brief) read
this section, the source record, the candidates page and the index
entries before they were proposed. It was commissioned and briefed by
the coordinating session and worked from that session's copy of the
relayed texts. In its words, that makes it "a second reading, not
independent corroboration". Quotations of both reviews on the
candidates page are from their reports. This report was a working file
when this was written; it is now kept, as written and not corrected,
among the [working files](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-clockwork-2026-12/working-files/reports/followup-review.md).

**Confirmed.** The two texts on the source record differ from the
relayed copy only by the two changes the record declares, and both
hashes match. Every quotation of the Operator is verbatim. Sections 1
to 10 are unchanged apart from what the note above declares. No
reference page is touched.

**Changed in response.**

| The draft said | The reviewer found | Now |
|---|---|---|
| Muster's adapter "already is" independent contractual interoperability; Studio likewise. | Each asserts a contract of ours that has not been decided or was not found. | Both are "architectural reference, for now", with interoperability as the alternative and what it would need. |
| A definition of interoperability that had us keep and announce a contract; "the work it implies is ours". | Obligations built into a term the Operator only named, close to the compatibility mechanism he excluded. | The reading is thinned, and the page commissions nothing. |
| Kestra's alternative filed under interoperability. | It is an environment's choice of instrument, and the conditions from the evidence page had been dropped. | Named as that, as not a relationship of the ecosystem's, with the conditions restored. |
| Two details about Muster's behavioural research that were not on the evidence page. | The page claims to add no new evidence. | Removed. |
| No counter-view per system; some alternatives dropped as "none proposed". | The Operator asked that alternatives and dissent be preserved. | A counter-view column, and each alternative kept with why it is set aside. |
| "Of the two readings in section 4.2, this is the second." | Too exact: the answer differs from both. | Reworded. |
| The duplication check described without its limit. | Only finished documents were checked; no live session was asked. | Said so. |
| Coverage cells that described documents marked only as verified to exist. | The labels were not honest about who read what. | Relabelled, with paths and commits added. |

**Kept, against the reviewer's view.** The source record keeps a file
name beginning `architect-` and is listed with the Architect's
direction, although the texts name no role. The reviewer held that
this inflates its standing. Earlier records of the Operator's texts
are named and listed the same way, and a second convention for one
record would mislead more than it clarifies. The record's own note,
its row in the source records and its row in the Context hub each say
that the texts name no role.
