---
okf_version: "0.2"
title: "Operation Crossroads: the two options compared"
description: "Evolution, selective reconstruction and a contract-first order compared for Core, with a recommendation, criteria, experiments and open decisions. Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, crossroads, comparison, core, evolutionary-assessment, dispositions, events]
related:
  - research/operation-crossroads-2026-12
  - research/operation-crossroads-2026-12/capital-inventory
  - research/operation-crossroads-2026-12/surviving-implementation
  - research/operation-crossroads-2026-12/needs-and-definition-semantics
  - research/operation-crossroads-2026-12/experiments
  - architecture/domain/operational-coordination
  - handbook/evolutionary-assessment
audience:
  - profile: architect
    guidance_text: Why neither option can start as worded, what comes first, which criteria would separate the routes, and the decisions that are yours.
  - profile: kitty-maintainer
    guidance_text: What each option would do with each part of Core, in what order, and which statements about 4.0.0 are recommendations. No gate is declared.
  - profile: software-engineer
    guidance_text: The disposition table and the proposed measurements. Nothing here is authorised, and no figure is an estimate of delivery time.
---

# Operation Crossroads: the two options compared

*Research evidence and a recommendation, 21 December 2026, for commission §6 and
deliverables 4, 6, 7 and 8 of §7 (and what deliverable 5 asks about readiness). It compares two arrangements argued by two
delegates, and a third put by an opposed reviewer, from evidence held on the other pages of this
record. No experiment was run for this page; figures were checked against the records they cite, and
a few were counted again at source and are marked. It is not
architecture and not a decision, and it authorises no work.*

## 1. In short

- **What was compared.** Not "keep" against "rebuild". The Architect asked for
  "coherent prospective arrangements rather than treating preservation and
  replacement as mutually exclusive choices"
  ([as relayed](./commission.md#the-architects-dispositions-of-21-december-as-relayed)).
  So two advocates each proposed a disposition for every asset in the
  [inventory](./capital-inventory.md), and an order of work.
- **They converged on much of it.** Each was briefed for one option, did not see
  the other's work, and could borrow. For 25 of the 41 assets they would do the
  same thing, or keep the same thing in another form. They put the same work
  first, and both need the same three things from outside.
- **They differ on one thing above all**: where the part that interprets a
  supplied lifecycle goes, and in what order. Advocate A puts it *inside* the
  incumbent and moves software delivery onto it first. Advocate B puts it
  *beside* the incumbent and moves software delivery last, or never. Of the 24
  rows where they differ in substance, 19 follow from that; five do not
  ([section 3](#3-the-two-arrangements-side-by-side)).
- **Agreement here is not corroboration.** The two share a harness, a model
  family and an evidence pack ([section 2](#2-how-the-comparison-was-made)).

**The recommendation, in short** (the lead's; [section 12](#12-the-recommendation)):

- **Commission neither option as worded.** Neither can start, in either place, because what an
  executor would execute does not exist yet.
- **The next work is authored statements, the contract and Events, and not an executor.** That the
  contract comes before the executor is the order of D8's *candidate* sequence. What comes first inside
  that, stating software delivery, a second lifecycle and what Events has to admit, is this research's
  proposal.
- **The end state that is Decided:** the incumbent's hard-coded lifecycle machinery is retired, and
  Core's executor takes its lifecycle from the supplied definition. That *one* mechanism then carries
  every lifecycle is the lead's reading, not a Decided sentence.
- **The route to it**, in place or beside and then switched, is for the Architect to decide when the
  first step returns, on criteria fixed beforehand.
- **A pilot only on three conditions**: one named undertaking, one named person and an end date.
  None exists today.

## 2. How the comparison was made

"The incumbent" is the merged Core at
[`e7ad884e`](https://github.com/open-kitty/spec-kitty/tree/e7ad884e81fc68688d7131fc9a81c4669f154c2f),
which the records call B1. RC9 is the released 4.0.0rc9.

1. **The yardstick first.** What undertakings need, and what a definition must be
   able to say, was recovered from journeys before Core was assessed
   ([needs and minimum definition semantics](./needs-and-definition-semantics.md)).
2. **Four traces** of the merged Core, summarised on
   [the surviving implementation](./surviving-implementation.md) and the
   [inventory](./capital-inventory.md).
3. **Four experiments**, X-A to X-D, with hypotheses and exit criteria written
   before each ran, and a fifth measurement, X-E ([section 10](#10-x-e-how-many-places-a-journey-reaches)).
   In four of the five a criterion was badly posed or handed over. Each outcome is reported
   against the criterion as written ([experiments](./experiments.md)).
4. **Two advocates**, one per option, using two Open Packs tactics:
   [`dialectic-research`](https://github.com/open-kitty/open-packs/blob/d62f6a765c7a60f15ab2d0adab1b1b80b43ce98f/packs/foundation/tactics/analysis/dialectic-research.tactic.yaml)
   and
   [`premortem-risk-identification`](https://github.com/open-kitty/open-packs/blob/d62f6a765c7a60f15ab2d0adab1b1b80b43ce98f/packs/foundation/tactics/analysis/premortem-risk-identification.tactic.yaml).
   Their documents are kept as returned:
   [the case for evolution](./evidence/advocate-evolution.md) (Advocate A) and
   [the case for selective reconstruction](./evidence/advocate-reconstruction.md)
   (Advocate B).
5. **An opposed reviewer**, set against the lead's stated position
   ([opposed review](./evidence/opposed-review.md)). It returned 25 findings, and it changed the
   recommendation ([what was done with each](#the-opposed-review-and-what-was-done-with-each-finding)).
6. **A verifier**, another delegate of this session, then checked this page, the
   [hub](./README.md) and the [experiments](./experiments.md) against their sources. Its corrections are
   applied here. Three points among them correct the lead's position
   ([section 12](#how-the-leads-position-changed)).

**What "independent" means here**, by actual relationship:

| Who | Shares with the lead | Did not see |
|---|---|---|
| Both advocates | The harness, the model family, a written brief and the evidence pack. The inventory in that pack already had a column on how the options differ, drafted by another delegate | Each other's work; the lead's leaning. While they wrote, the lead sent both the same correction, about the decision on step-keyed guards |
| The opposed reviewer | A delegate of this session with the same harness and evidence pack, briefed to argue against the lead's leaning. A different model of the same family. By its own count its findings ran nine toward evolution, three toward reconstruction, five toward neither and eight on method | Nothing was withheld: it read the lead's stated position and both advocates. It calls itself "an adversarial reading and not an independent one" |
| The lead | Commissioned everything, wrote the experiments' criteria and saw all results | Neither advocate's document when writing its [leaning](./probes/lead-prior.txt) |

**The lead had a leaning, and dropped it.** Before either advocate reported, the lead
[wrote](./probes/lead-prior.txt) that it leaned to an executor beside the incumbent, with
"moderate" firmness. The leaning survived both advocates and fell to the opposed reviewer. The
[recommendation](#how-the-leads-position-changed) says how.

**Labels.** [Run], [Read] and [Measured] are used as on the
[inventory](./capital-inventory.md#how-to-read-this-page). A statement without a
label is the cited advocate's or record's. [This page] marks a reading made while
drafting. "D8" is Keystone's direction on
[definition-driven execution](../../architecture/domain/operational-coordination.md#definition-driven-execution)
(Decided).

## 3. The two arrangements, side by side

```mermaid
flowchart TB
  subgraph OUT["Outside Core, needed first by both"]
    direction LR
    EV["Events: releases that<br/>accept other state names"]
    CH["Charter's contract: binds a<br/>lifecycle to a Mission Type"]
    SD["Software delivery stated<br/>completely as a definition"]
  end
  subgraph A["Advocate A: in place"]
    direction TB
    A1["One executor.<br/>Its lifecycle layer is converted:<br/>an interpreter at the move door,<br/>state classes deleted"]
    A2["Every undertaking,<br/>software delivery first"]
    A2 --> A1
  end
  subgraph B["Advocate B: beside"]
    direction TB
    B1["Incumbent executor.<br/>Its lifecycle code is frozen"]
    B2["New small interpreter"]
    B3["Software delivery, and<br/>all Missions already open"] --> B1
    B4["Definitions the<br/>incumbent refuses"] --> B2
  end
  CAR["The shared carrier: definition record, governance seam, locked append,<br/>Op record, git safety, landing, upgrade, readers of history"]
  A1 --> CAR
  B1 --> CAR
  B2 --> CAR
  OUT -.-> A1
  OUT -.-> B2
```

*How to read it: a solid arrow means "runs on" or "uses"; a dotted arrow means "waits for".
A and B are alternatives, drawn over one carrier because both keep it. The new
interpreter uses only part of it: landing, for example, stays with the incumbent. A third arrangement, which
puts the dotted part first and leaves the choice of place for later, is in
[section 6](#a-third-arrangement-contract-first-then-one-replacement).*

### The table

Verbs are Wayfinder's
[seven alternatives](../../handbook/evolutionary-assessment.md#seven-alternatives),
plus "another question" where something other than the option decides first.
Letters are the advocates' splits, except 23a and 23b, which this page split
because both advocates treat the two parts differently. In B's column "the
successor" is the new executor and B-1 and B-2 are its two additions; I-1 to I-3
are A's.

**The rule used to class a row** [This page]:

- **Same**: the same thing would be done with the asset, or B's own entry says so.
  Verbs may differ where they name one act from two sides (rows 11, 26, 29).
- **Form**: both keep it and what it holds. It stays in place under A, and is
  shared, copied, stated or called by command under B.
- **Substance**: what is done, where, or what becomes of the asset differs. Where A
  changes the incumbent's code and B leaves it as it is and states the rule for
  the successor, that is substance. "→" marks a row that follows from the one
  difference; "•" marks one that does not.

| # | Asset | Advocate A | Advocate B | Class |
|---|---|---|---|---|
| 1 | [Definition intake](./capital-inventory.md#1-definition-intake-and-supply) | Adapt, when the contract publishes a field | Retain; adapt when the contract can bind a lifecycle. Shared, or a copy | Form |
| 2 | [Recorded definition](./capital-inventory.md#2-the-recorded-definition-and-late-recording) | Retain the record, with the referenced lifecycle in it; adapt the reading. Integrity on read is "a guarantee to settle" | Retain the record; adapt the reading to compare the digest, for the successor from its first day. The incumbent stays as it is | **Substance** • |
| 3 | [Governance seam](./capital-inventory.md#3-the-governance-seam) | Retain | Retain. Shared | Form |
| 4a | [Step planner and engine](./capital-inventory.md#4-the-step-planner-the-run-engine-and-its-cursor) | Retain; adapt the projection, in place | Extract and try first, as a copy; replace if it cannot carry a back-edge or a unit's own pace | **Substance** → |
| 4b | [The cursor's home](./capital-inventory.md#4-the-step-planner-the-run-engine-and-its-cursor) | Another question (U-1, E2) | The store stays with the incumbent and is not taken; its locking rules are stated | **Substance** • |
| 5a | [`next` bridge: prompts, places, envelope, governance consultation](./capital-inventory.md#5-the-next-bridge) | Retain | Retain for the incumbent, frozen; not taken | **Substance** → |
| 5b | [`next` bridge: decision logic keyed on `implement` and `review`](./capital-inventory.md#5-the-next-bridge) | **Replace** | **Retain** for the incumbent, frozen; not taken | **Substance** → |
| 6a | [State machine: the shape of a decision](./capital-inventory.md#6-the-work-package-state-machine) | Adapt into the interpreter | Retain for the incumbent; replace for the successor (B-1) | **Substance** → |
| 6b | [State machine: classes and moves as content](./capital-inventory.md#6-the-work-package-state-machine) | Extract to the definition, then **retire** the classes | **Retain** the classes; state the content (29, 40) | **Substance** → |
| 6c | [The closed `Lane` type](./capital-inventory.md#6-the-work-package-state-machine) | **Replace** by an identifier scoped to the recorded lifecycle | No row of its own. Left as it is in the incumbent; the successor never has it | **Substance** → |
| 7 | [Move pipeline and command-level guards](./capital-inventory.md#7-the-move-pipeline-and-its-command-level-guards) | Adapt the door; extract twelve guards as named capabilities | Retain for the incumbent; not taken as code; the rules are stated | **Substance** → |
| 8 | [Review evidence and independence](./capital-inventory.md#8-review-evidence-and-independence) | Retain the guarantee; adapt the mechanism into a bound capability | Retain the guarantee; the string comparison stays; stated as a declared constraint on performers | **Substance** → |
| 9 | [Pre-review gate binding](./capital-inventory.md#9-the-pre-review-gate-binding) | Retain as interim, then replace by a declared binding | Retain as interim for the incumbent; the successor binds a declared check | **Substance** → |
| 10a | [Locked append (`kernel`)](./capital-inventory.md#10-the-write-discipline) | Retain | Retain. Shared, imported as it is | Form |
| 10b | [Status-store write discipline](./capital-inventory.md#10-the-write-discipline) | Retain | Retain for the incumbent; stated as rules | Form |
| 11 | [The fold (Events)](./capital-inventory.md#11-the-fold-what-the-record-says-now) | Compose, after Events adapts it | Adapt, in Events, by its owners | Same |
| 12 | [Core's typed store](./capital-inventory.md#12-cores-typed-event-model-and-status-store) | Adapt, with 6c | Retain as the incumbent's store and the reader of history; not taken | **Substance** → |
| 13a | [Upgrade runner, ledger, in-flight stop](./capital-inventory.md#13-upgrade-salvage-and-format-repair) | Retain | Retain | Same |
| 13b | [Readers of old formats](./capital-inventory.md#13-upgrade-salvage-and-format-repair) | Retain for the supported window, then extract | The same | Same |
| 14 | [Op record](./capital-inventory.md#14-the-op-work-under-no-definition) | Retain | Retain. Shared | Form |
| 15 | [Harness delivery](./capital-inventory.md#15-delivery-to-agent-harnesses) | Retain the mechanism; adapt the content | The same | Same |
| 16 | [Machine interfaces](./capital-inventory.md#16-the-machine-interface-and-the-external-authoring-interface) | Another question; adapt only its summary to the lifecycle | Retain for the incumbent; **not inherited**. A reading interface is introduced when a consumer asks | **Substance** → |
| 17 | [Landing](./capital-inventory.md#17-landing-accepted-work) | Compose, as a specialised capability a definition binds; do not generalise it | Retain in place; compose behind its command; do not rebuild it | Form |
| 18 | [Approval bound to content](./capital-inventory.md#18-approval-bound-to-content-and-the-range-a-reviewer-must-read) | Retain | Retain in place; stated, and extracted later | Form |
| 19 | [Git safety](./capital-inventory.md#19-git-safety-primitives) | Retain | Retain. Shared, or a copy | Form |
| 20 | [Places to work](./capital-inventory.md#20-places-to-work) | Adapt; retire the topic guess and the size rule | Retain for the incumbent, those two rules included; the successor accepts a place and guards it with 19 | **Substance** → |
| 21 | [Record routing](./capital-inventory.md#21-routing-the-operational-record) | Another question; retain meanwhile, for every undertaking | Another question; the successor does not take it, on an assumed answer (A-3) | **Substance** • |
| 22a | [Write port](./capital-inventory.md#22-service-ports-clients-and-pins) | Retain | Retain, unbound | Same |
| 22b | [Write-service protocol](./capital-inventory.md#22-service-ports-clients-and-pins) | Hold | Hold | Same |
| 22c | [Launcher and pins](./capital-inventory.md#22-service-ports-clients-and-pins) | Extract or retire | No verb: "Product composition; same under both" | Same |
| 23a | [Dependency graph: the algorithm](./capital-inventory.md#23-the-dependency-graph-and-readiness) | Retain | Copy three functions | Form |
| 23b | [Dependency graph: what satisfies a dependency](./capital-inventory.md#23-the-dependency-graph-and-readiness) | Adapt to a declared rule | State the rule for the successor; the incumbent's stays in code | **Substance** → |
| 24 | [Scope grouping](./capital-inventory.md#24-grouping-work-by-overlapping-scope) | Retain the rule | Restate the rule | Form |
| 25a | [Union of two logs](./capital-inventory.md#25-combining-two-records-and-catching-a-dangerous-fork) | Retain | Lift the function, as a copy | Form |
| 25b | [Fork check](./capital-inventory.md#25-combining-two-records-and-catching-a-dangerous-fork) | Adapt | Replace: the definition says which moves stop or undo work | **Substance** → |
| 26 | [Safe-landing method](./capital-inventory.md#26-the-method-of-a-safe-landing) | Extract as written knowledge, early | Retain as knowledge; "write it down now" | Same |
| 27 | [Refusal vocabulary](./capital-inventory.md#27-the-refusal-vocabulary) | Retain; even it out as layers are converted | Retain; generate the list; stated | Form |
| 28a | [Step-guard meanings](./capital-inventory.md#28-what-must-be-true-before-a-planning-step-counts-as-finished) | Extract as named capabilities | Extract as named capabilities; stated | Form |
| 28b | [How a definition comes to have a step guard](./capital-inventory.md#28-what-must-be-true-before-a-planning-step-counts-as-finished) | Another question; retain as decided, add no key | The Operator's answer "stands for the incumbent"; no new special case | Same |
| 29 | [Software delivery as a statement](./capital-inventory.md#29-the-software-delivery-lifecycle-as-a-statement) | Retain and complete it. "This is the first work" | Adapt: complete it. "This is my first step" | Same |
| 30 | [Journeys and scenarios](./capital-inventory.md#30-journeys-as-runnable-statements) | Retain | Retain; the successor's primary assurance | Same |
| 31a | [Verification: the portable part](./capital-inventory.md#4-verification-assets) | Retain | Retain | Same |
| 31b | [Verification: tests through internals](./capital-inventory.md#4-verification-assets) | Adapt: an oracle while a layer is converted, then re-pointed or retired | Retain with the incumbent; read as a specification | **Substance** → |
| 31c | [Verification: architectural tests](./capital-inventory.md#4-verification-assets) | Retain the single-owner rules; judge the upkeep ones one by one | They stay with the incumbent; the purpose is stated | Form |
| 32 | [Skills and guides](./capital-inventory.md#32-shipped-skills-and-guides) | Adapt; move method content to Open Packs | Adapt; Open Packs is the home | Same |
| 33 | [Incident and removal records](./capital-inventory.md#33-records-of-incidents-and-removals) | Retain as an index | Retain as an index | Same |
| 34 | [Open Packs practice](./capital-inventory.md#34-coordination-and-remediation-practice-in-open-packs) | Compose (reuse, with amendments) | Reuse | Same |
| 35 | [Recorded history](./capital-inventory.md#35-the-recorded-history) | Retain; no reference means the incumbent's lifecycle | Retain; the same rule | Same |
| 36 | [Orchestrator's end-to-end suite](./capital-inventory.md#36-its-end-to-end-suite-and-fixtures) | Extract into an interface check, if the interface stays | Retain as the check of 16 | Form |
| 37a | [Orchestrator's loop](./capital-inventory.md#37-its-loop-launch-table-and-process-supervision) | Retire | Retire, or replace by guidance | Same |
| 37b | [Launch table and supervision](./capital-inventory.md#37-its-loop-launch-table-and-process-supervision) | Extract or retire | Keep as reference | **Substance** • |
| 38 | [Landing-invariant suite (`tests/terminus`)](./capital-inventory.md#38-the-landing-invariant-suite) | Retain | Retain. Shared, once its builders are replaced | Form |
| 39 | [Portable fixtures](./capital-inventory.md#39-fixtures-that-know-git-and-users-not-core) | Retain | Retain, as a copy | Form |
| 40 | [Transition table (2,057 rows)](./capital-inventory.md#40-the-transition-table) | Retain as the oracle of 29 | The same | Same |
| 41 | [Confidentiality](./capital-inventory.md#41-confidentiality-of-the-record-and-of-the-project) | Retain; whether it is a requirement is the Architect's | Not judged. A copy of the function if the Architect confirms it | **Substance** • |
| I-1, B-1 | An interpreter of a supplied lifecycle | Introduce, **inside** 6a and 7, at the move door | Introduce, **beside**: a separate executor, with steps and completion | **Substance** → |
| I-2, B-1 | Running a declared guard with four outcomes | Introduce, at the move door | Introduce, as part of B-1 | **Substance** → |
| I-3, B-2 | A reference from a row to its lifecycle | Introduce, on Core's own log | Introduce, on the successor's record only | **Substance** → |
| A's step 3, B-2 | What Events is asked to release | Open the existing parser and summary to other names | Add one new neutral fact type, and expose the continuity rule over strings | **Substance** → |

### The count

| | Rows (59) | Assets (41) |
|---|---|---|
| Same | 18 | 12: 11, 13, 15, 22, 26, 29, 30, 32, 33, 34, 35, 40 |
| Differ only in form | 17 | 13: 1, 3, 10, 14, 17, 18, 19, 24, 27, 28, 36, 38, 39 |
| Differ in substance | 24 | 16: 2, 4, 5, 6, 7, 8, 9, 12, 16, 20, 21, 23, 25, 31, 37, 41 |

An asset is counted by its most different row. The four rows of additions are not
among the 41. The classes are one reader's, made for this page, and neither advocate has checked
them. A reader may move a row; rows 8, 9
and 17 are the closest calls.

The inventory names a different set of
[assets on which the choice turns](./capital-inventory.md#2-candidate-dispositions): 4, 5, 7, 12, 13a, 16,
17, 20 and parts of 6 and 31. It was made earlier, by another reader, from the tracers' cards, and asks
which assets have a future under only one option. This table asks whether the two advocates would do the
same thing. Both keep 13 and 17. In 2, 8, 9, 23 and 25 they keep the asset and differ on what is done to it.

**Nineteen rows follow from the one difference.** In each, A converts what the
incumbent has and B leaves it and states the rule for something new.

| Rows | What the difference is |
|---|---|
| 4a | A extends the planner where it is; B copies it out, and may drop it |
| 5a, 5b | A keeps the generic half of the bridge and replaces its decision logic; B freezes the whole and does not take it |
| 6a, 6b, 6c | A ends with the state classes and the closed type gone; B ends with both still in service |
| 7 | A turns the one door for moves into the interpreter's door; B leaves it to the incumbent |
| 8, 9 | A rebinds the running checks as declared ones; B leaves them running and declares new ones for the successor |
| 12 | A teaches the store and every summary the supplied lifecycle; B leaves the store as it is and does not take it |
| 16 | A's machine interface comes to serve supplied lifecycles; B's does not reach them |
| 20 | A changes how places are allotted and removes two rules; B leaves them until the incumbent retires |
| 23b, 25b | A changes the running rule; B writes a new one and leaves the old |
| 31b | A uses the internal tests to guide each conversion and then replaces them; B leaves them guarding unchanged code |
| I-1, I-2 | One executor or two |
| I-3 | A puts the reference on Core's own log; B only on the successor's records |
| What Events is asked for | A needs the existing row type opened, because Core's fold is Events' fold; B asks for a new neutral fact beside it |

**Five do not follow from it**, and would remain if the main question were settled:

| Row | What the difference is |
|---|---|
| 2, recorded definition | B requires the successor to compare the digest, and leaves the incumbent's gap. A calls integrity a guarantee to settle and proposes no mechanism |
| 4b, the cursor | A waits for the answer to U-1. B rejects the present store for the successor because it does not survive a clone |
| 21, record routing | A keeps it for every undertaking until its home is decided. B assumes an answer: one committed place for each undertaking |
| 37b, launch table and supervision | A takes them out or drops them; B keeps them to read |
| 41, confidentiality | A keeps it whatever the answer. B's successor has it only if the Architect confirms it. B names this as "the one place I can weaken something silently" |

**A correction to the lead's first statement** [This page]. It lists as agreed that
the bridge's decision logic and the closed state type "are replaced, not
adapted". Only A replaces them. B retains both for the incumbent, frozen, and
does not take them for the successor. What the two agree on is that neither would
*adapt* them. "Replace" is A's borrowed disposition and is untested: it rests on one function
seen misbehaving, and by one trace "the specific part is about ten functions and two tables".
Ten functions may be adaptable. Nobody tried.

**Agreed is not the same as sound.** The advocates worked from one inventory, whose text
already leaned to each verdict. The [opposed reviewer](./evidence/opposed-review.md) names the three it trusts least:

| Disposition | The reviewer's doubt |
|---|---|
| 17, landing: retain, compose | "The nearest thing to a sunk-cost retain." It ran; but about 400 forced moves reconcile landings made outside it. The reviewer would say "retain for now; the guarantee is what is retained", and give its size a question of its own |
| 21, record routing: both answer "another question", though they differ in substance on what to do meanwhile | Use is lower than in September: 29 of 120 Core Missions created then name a coordination branch, 8 of 209 in October and 10 of 116 in November [Run, by the reviewer; October added by the verifier]. "Another question" hides a candidate for partial retirement |
| 13, upgrade and old-format readers: retain | Nobody has counted the projects that need them, and both advocates write "supported window" without giving one |

## 4. What both arrangements need first, and neither owns

X-A changed the incumbent and X-B built beside it. Both met the same three
obstacles. None is an argument for either option.

| Obstacle | Evidence | Whose it is to move |
|---|---|---|
| **Events' fixed names.** Released Events 12.0.0 refuses a state name it does not hold, on every durable path that carries a state. Core refuses first, from its own list | [X-C](./experiments.md#x-c-the-events-seam) [Run]. X-A passed only by patching the released package in memory. X-B used a stand-in ledger | Events' owners. The direction exists: "State vocabulary belongs to the authored lifecycle definition" (agreed design of 17 December). [ADR-0008](../../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md), which gathers it, is **Proposed**. Core's own list is Core's to open. A decided line of the same day reads "Freeze proposed work that would extend Events' operational lifecycle semantics"; the reviewer reads opening names as removing semantics, and asks that a request say so |
| **The contract cannot tie a lifecycle to a Mission Type** (gap G1). Nor can it say which step makes which move (G4), when a step or an undertaking is complete (G5, G8), what a terminal state means (G6), what a guard is given (G9) or how units come to exist (G11). No read serves a lifecycle or a guard (G15) | [Gaps G1 to G15](./supplying-side.md#contract-gaps-g1-to-g15) and [what X-A met](./supplying-side.md#what-x-a-met-of-these-gaps). X-A invented a folder; X-B invented keys | Charter's contract owners. G1, G4, G5 and G15 are decided and not built. G6 has a direction only. For G11 no decision was found |
| **Software delivery is not yet complete as a definition.** The shipped [lifecycle file](https://github.com/open-kitty/open-packs/blob/d62f6a765c7a60f15ab2d0adab1b1b80b43ce98f/packs/foundation/lifecycles/work-package.lifecycle.yaml) guards 10 moves and the code 15. On every move out of review the two apply different conditions | Core's status tests run with the file's rules: of 50 tests that did not pass, 46 were guarantees ([X-A](./experiments.md#x-a-the-tests)) [Run]. Of those, 23 are gaps in the file; for the other 23 the experiment's own binding of guard names is partly responsible. X-B could not run the control as written | Open Packs' owners for the file. The knowledge of what is missing is in Core |

**The advocates do not agree on how tightly Events binds each option.** A concedes:
"If Events does not move, A is blocked at step 3 and B is not." B says the
opposite of its own option: "A new executor is bound exactly as the old one is.
Reconstruction buys nothing here", and refuses to write a second ledger to get
round it. On B's own terms, then, both stop. What remains of the asymmetry is what
each asks for: A needs the row type of Core's own log opened, and B a new
type beside it [This page].

## 5. Direction already given that bears on the choice

Five passages bear directly on where an interpreter goes and in what order. The lead's first statement cited
none of them. Both advocates quote part of the fourth; neither cited the others for this question. The
[opposed review](./evidence/opposed-review.md) found the first four (F1 and F13), and a verifier found the
fifth. The lead then read each at source.

| Text | Standing | What it says to A's order | To B's order | To the lead's first leaning |
|---|---|---|---|---|
| **1. Roadmap, [section 8](../../plans/roadmap.md#8-a-future-undertaking-definition-driven-transition-execution).** "Record a separate future undertaking for definition-driven state-transition execution and retirement of the incumbent hard-coded machinery, sequenced with Saving Grace. Its qualification must demonstrate materially different lifecycles, not merely reproduce the existing nine-lane software-development state machine." | **Decided.** "Recorded here and not commissioned" | Supports its end: the machinery goes. Rules out its first milestone, software delivery alone, as sufficient | Supports its first use, a different lifecycle. Rules out "or never" | Rules out leaving software delivery on its built-in lifecycle for good |
| **2. [ADR-0007, section 4](../../adr/0007-core-executes-work-and-consumes-established-governance.md#4-one-evolving-product-line-d-10).** "There is one evolving product line, developed on ordinary topic branches, with coherent capability replacement and no long-lived successor branch." | **Accepted**, 16 December | Fits | Its subject is a branch. Whether it bears on a component beside the incumbent is a question for the Architect ([decision 2](#15-decisions-for-the-architect)), not an argument here | The same question |
| **3. [The D8 sequence](../../architecture/domain/operational-coordination.md#definition-driven-execution), steps 4 and 5.** "Reconcile Open Packs and Charter's contract, then retire hard-coded progression in favour of definition interpretation." "Qualify meaningfully different undertaking definitions through the same generic mechanism; remove obsolete special cases and assurance machinery." | ***Candidate***, "not a production commission" | The contract comes first, then the retirement | The contract comes first. Its fifth step has one mechanism, not two | The contract comes before the place of the interpreter |
| **4. D8, the Operator's clarification** ([handover](../../context/architect-handover-2026-12-21-keystone-consolidated.md)). "Core should be a non-preconfigured FSM loop defined by the supplied configuration from Charter." "Avoid coupling between systems and ensure that current Core does not accidentally take over the successor design. Assess salvageability after Saving Grace." | **Decided**, first-hand | Its end fits the first sentence. The second is the strongest objection to it: it tells "current Core" from "the successor", which A's plan blurs | Supports keeping the incumbent's shape out of the design | Supports its caution about conversion |
| **5. Roadmap, section 8, "If the capability leaves Core"**, and what qualifies it. "prefer a dedicated operational module. This is not a decision to create another service" ([agreed design of 17 December](../../context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md)). Since 21 December, D8: "If a separate transition management capability is later useful, consider it on its own merits", and "Avoid introducing compulsory runtime mediation or importing the incumbent design into new services" | **Decided**, as a condition and a preference. It commissions nothing | It does not require that the interpreter be inside the incumbent | It admits a separate capability on its merits. A component beside or outside the incumbent that later replaces its machinery is not ruled out | It admits the component. It does not admit "last, or never" |

**What is Decided, and what is not.** Decided, in terms: the incumbent's hard-coded machinery is retired; the
qualification shows materially different lifecycles; Core's executor is a loop that is not preconfigured and takes
its definition from outside; and a separate capability may be considered on its merits. *Not* Decided in terms:
"through the same generic mechanism", which is the candidate sequence's fifth step, and "one mechanism", which is the
lead's reading of the first and third of these together. The one ordering given is candidate as well: the contract
is reconciled, "then" hard-coded progression is retired. The sequence does not say to state software delivery first,
or a second lifecycle, and it does not mention Events.

**What that rules out is narrow**: leaving the hard-coded machinery in service with no retirement in view, which is
B's "or never". It does not rule out a component beside or outside the incumbent that later replaces it. The route
stays open: the handover's own step 4 says "through the appropriate realisation".

## 6. The one difference

| | Advocate A: in place, control first | Advocate B: beside, new kinds first |
|---|---|---|
| **Order** | Software delivery is moved first onto the interpreter, inside the incumbent. The code that held the same content is deleted, layer by layer | The incumbent's lifecycle code is frozen and stays in service. A small executor takes definitions the incumbent refuses. Software delivery moves last, by a separate decision, or never |
| **The rule it holds itself to** | "**No fork as an end state.**" A step is done when software delivery runs through the converted layer "and the code that held the same content is deleted in that layer" | "An undertaking is under exactly one of the two for its whole life, decided by its recorded definition; no record is written by both" |
| **How progress is counted** | "Name-keyed sites removed, never … foreign journeys made to pass by an added branch" | Definitions run to declared completion with no change to the executor between them |
| **The test of success** | The renamed control: software delivery "with every *state* renamed behaves identically" | Boundary parity on the journeys users rely on, "counted per scenario", then the Architect's decision |
| **The fact its advocate calls most decisive** | `prepare_transition` "is a single door and the internal tests found every gap in the definition in one run" | X-A "*removed none* of the incumbent's name-keyed sites (835 before, 837 after)" |
| **The fact its advocate calls most decisive against it** | "X-A removed no site, and Saving Grace left the reach of state names unchanged" (the second half is void as evidence; see below) | X-A crossed the seam with 20 edits (19 diff hunks as the patch is kept; [why they differ](./experiments.md#x-a-the-change-and-what-then-ran)); X-B is "a few per cent" of a successor; 11 of 90 tests transfer |

### For and against A's order

| For | Against |
|---|---|
| **It leads to the decided end state**, the hard-coded machinery gone. No second executor has to be ended later | **It is closest to what D8 warns of**: "current Core" taking over the successor design. Moving software delivery first cannot by itself count as qualification |
| **The door is single, and narrower than first stated.** `prepare_transition` has four call sites in two files [Read, recounted]. X-A put a first unit through it 17 minutes after starting | **X-A removed none of the 835 places that decide or refer by name.** It left two machines in the code. But it was asked for the smallest change in a time-box, and such a spike adds a branch by design. **A's own route, converting the state classes and deleting them, was tried by neither experiment** |
| **The conditions behind the door look separable.** By the reviewer's reading they are about eleven tests of a context, none of which consults a state's name | **The harder half is elsewhere.** Twelve command-level guards, several keyed on state names, and facts gathered in the command modules. X-A had to switch one off |
| **The tests are an oracle for the incumbent's behaviour.** They found the gaps in the definition file in one run | **For a supplied lifecycle there are "no tests at all"**, so A has no advantage in assurance where the new value lies |
| **One record, one board, one machine interface** | **The conversion would not be mechanical.** `is_terminal` is asked at 4 sites (one property read, three calls of a function of that name) [Run, by the verifier], against 129 direct comparisons with a state name in the move commands [Run] |
| | **It may stop half converted.** Its steps 6 and 7 wait on contract fields that do not exist, on the path that 97.3% of recorded Missions took |
| | **It is large for as long as it lasts.** 372,964 lines of source and 1,083,922 of tests are carried while it converts, and A gets smaller only at step 8 |

### For and against B's order

| For | Against |
|---|---|
| **Its steps leave the record alone.** The reversibility is of *records*: no incumbent Mission or log is touched. It is not complete: step 3 refactors incumbent packages, and undertakings already run on the successor would need a reader after it was deleted | **X-B is "a few per cent" of a successor** by its author's unsourced estimate. Nine of 24 capabilities were not attempted in its first phase; its performers were scripts and its ledger a stand-in |
| **It keeps a half-finished change off the path in use** | **No user of its first delivery was found.** The needs page names four research undertakings, all run as Ops. Core also holds 12 Missions of type `research` and 8 of type `documentation`; three of those 20, all with work packages, were accepted, and one of the three, a `documentation` Mission, was merged, on 16 November 2026 [Run, recounted]. What the runs show is narrower: a Mission *without work packages* is refused at acceptance unless a step is named `review` |
| **It keeps the incumbent's shape out of the new design**, as D8 asks | **It has no forcing end**, and the decided direction is that the hard-coded machinery is retired. B itself rates "the transition never ends" high for impact and for likelihood |
| | **What it shares is small only as a floor.** 34 modules and 10,984 lines follow module-level imports alone. With the packages' start-up code, as Python loads them today, the same eight parts bring 182 modules and 64,323 lines, 17% [Run, by the reviewer]. The small figure is the state after B's step 3, which changes the incumbent |
| | **It carries the same mass, frozen**, plus a second part |
| | **It stands on three assumptions**: one product; Events opens; one committed place for each record |

### Measured on one side, promised on the other

The commission asks for both to be assessed "against equivalent capabilities, user journeys and
required guarantees". The experiments were allowed to differ. The first comparison went further and
set A's measured failures against B's intentions.

| | A, evolution | B, reconstruction |
|---|---|---|
| **What was run** | X-A, on the real Core: its commands, lock, store and snapshot, against 2,882 real status tests (2,889 collected, 7 skipped). X-A's record tables eleven surfaces that refused, were wrong or showed nothing for a supplied state ([section 4.3](./evidence/x-a-record.md)) | X-B, a scratch executor: three definitions, scripted performers, a stand-in ledger. Five parts of Core tried under it |
| **What is only promised** | Conversion with deletion; the renamed control; every step after the first | Everything after "step N": a real record under concurrency, custody, attribution, harness delivery, recovery, upgrade of its own records, a board and machine interface, a second set of guidance |
| **What is charged to it unfairly** | Defects of the incumbent that B keeps as well, since it keeps the incumbent: guards that cannot be satisfied, the acceptance rule on `review` | Missing features the commission says a spike need not have |

### Three corrections to the first statement

- **Saving Grace is no evidence here.** The first statement argued that Saving Grace removed 28%
  of the source and left the reach of state names unchanged. The count is right. The inference is
  void: its [specification](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/kitty-specs/core-consumes-only-01MA3P9W/spec.md)
  puts "the work-package lifecycle transfer (R-1)" out of scope, and its constraint C-005 is headed
  "Lifecycle untouched". Work told not to touch a layer says nothing about how hard the layer is to
  change. Advocate A conceded the point on the same mistake.
- **Events binds both.** A says "If Events does not move, A is blocked at step 3 and B is not." B
  says "A new executor is bound exactly as the old one is." B's own plan writes no second ledger, so
  both stop ([section 4](#4-what-both-arrangements-need-first-and-neither-owns)).
- **What X-A's record says of itself**, in full: "Calling this "confirms" would count a parallel
  path, with a patched dependency and a disabled gate, as an adaptation. Calling it "refutes" would
  ignore that the lifecycle seam itself is narrow and was crossed in 17 minutes." The first
  statement quoted a shorter phrase, "a parallel path, not an evolved one". That came from its
  author's message to the lead, by the lead's account. It is not in the record.

### What each conceded

| Advocate A | Advocate B |
|---|---|
| "I concede the facts, all of them": X-A is "not a confirmation", and the bridge's decision logic must be replaced | "**Conceded, on the move.**" For "may this unit move, and record it once" the incumbent is nearer than a new executor |
| The portable tests serve both options equally. Internals-bound tests are an oracle only while the internals stand, and re-pointing them is a real cost "I have not sized" | "**Conceded for software delivery, and for as long as step 7 is not taken.**" Nothing is removed before then. "'Substantially smaller' is true of the executor and not of the product" |
| The strongest objection: the last in-place remediation did not reduce the reach of state names (void as evidence, as above), and the only in-place experiment produced a second machine. Discipline is not "as good as construction. It is not" | "**Conceded on existing behaviour**": evolution is stronger there. "**Conceded that the end is not forced**" |

### A third arrangement: contract first, then one replacement

The opposed reviewer put a third arrangement (F14 and its section A.2): "The interpreter's place is
the wrong first question, because its input does not exist."

- *What it is.* 4.x is a software-delivery tool with Ops and supplied step lists, "and says so". The
  next work is authored material (the control and one materially different lifecycle), the contract
  fields already decided, and Events' open names. "Only then is one interpreter introduced at the
  move door and the incumbent's table deleted in the same undertaking."
- *Why.* Both spikes had to invent notation, X-A a folder and X-B 34 keys. An executor built now, in
  either place, "hardens such inventions". The reviewer calls it "D8's candidate order read literally".
- **Where it fails**, in the reviewer's words: "A contract designed with no running consumer is
  guesswork; the spikes found gaps that reading had not. It delays any D8 benefit and depends wholly on
  two other components' owners. A time-boxed consumer with an end date is therefore a fair companion to
  it." And: "Nobody has shown it would work."

**Two further alternatives**, which the reviewer states and does not recommend:

| Alternative | For it | What it contradicts |
|---|---|---|
| *Retire the generic ambition*: a software-delivery tool, with Ops for everything else | 97.3% of Missions are software delivery, and 749 requested Ops ran without a definition | D8 and R13, "so only the Architect could choose it". U-10 may force the question |
| *A clean separate product* | It removes the problem of shared packages | ADR-0007, section 4, "on its face". "Not credible without reopening that record" |

## 7. The ten considerations of commission §6

No scores and no weights. "Estimate" marks an advocate's estimate, with its
basis. The arguments in full are in section 4 of
[A's document](./evidence/advocate-evolution.md) and section 2 of
[B's](./evidence/advocate-reconstruction.md).

The last column says what differs under the contract-first arrangement. Its reading is this page's,
from the reviewer's text, which does not go through the ten.

| Consideration | A's order | B's order | Not known | Contract first |
|---|---|---|---|---|
| **Architectural coherence and domain autonomy** | One executor at the end. *Conceded:* during steps 3 to 7 Core is "part converted and part not" | "No identifier decides" can be checked for all of a new executor: 0 of 175 identifiers in X-B's [Run]. *Conceded:* X-B's has 34 keys and 7 operators of its own, and "a clean executor is not a coherent system". Two mechanisms until step 7 | Whether a second executor in the product is "Core" for D8. How the decision on step-keyed guards sits with D8 | One mechanism. Charter's and Events' owners settle their part before Core builds on it |
| **Implementation effort and remaining uncertainty** | *Estimate of extent:* about 480 of 615 references to the state type, in about 40 files and four areas (basis: A's scan), plus 3,986 in tests. No time given | B rates itself weak on effort. *Estimate:* steps 1 and 3 are each the size of an experiment already run (basis: X-A's 79 minutes). Step 4 is larger than X-B, whose executor would "roughly double" before the control's ordinary journey ran. Steps 5 to 7: "I cannot size" | The twelve command-level guards; the subsystems X-B left out; A's conversion, which nobody tried | Same total, plus authored work nobody sized. Less risk of building on invented notation |
| **Migration and data continuity** | **No Mission changes executor, but the form of its record changes.** Readers must be released before writers, and a record with new states does not revert. An RC9 project under way was once carried to a landing on the merged Core, on a copy [Run] | **No migration, but two histories.** Every open Mission ends on the incumbent. The reader of both kinds "does not exist". If software delivery moves later, new Missions move and old ones do not | How many projects the upgrade path serves. Which of 59 open Missions are truly active. Whether any marker stops a 4.0.0 reader cleanly on a later log | No change to any record until Events' form is settled. Then as the route chosen |
| **Behavioural assurance** | The internal tests check the incumbent's behaviour while it is converted. *Conceded:* a supplied path has "no tests at all", and 47% of the sample does not transfer | Software delivery stays on the code its tests cover until step 7. The portable assets start assurance at the boundary | Whether any test transfers. The 72 scenarios were not run | The completed control becomes the oracle for either route, before any code changes |
| **Maintenance and operational cost** | **One executor, all of its mass**: 372,964 lines of source and 1,083,922 of tests while converting, less only at step 8 | **The same mass, frozen, plus a second executor**, second record, second board and second set of guidance, until something ends it. The frozen packages already change little | **Not evidenced.** Sizes were counted. No maintenance or operating cost was measured for either, so which is dearer is a judgement | The incumbent's present cost, unchanged, for longer. No second part |
| **Time to usable capability** | Software delivery: usable now and at every step. Another lifecycle: after step 7 | Software delivery: the same, since nothing changes. Another lifecycle: after step 4, for one opt-in undertaking | **The wait is common.** Nothing can be recorded for another lifecycle until Events moves, or bound until the contract does. **Not evidenced:** when either will, and which route is then faster | Latest for a running executor. The wait it adds is one both others meet anyway |
| **Compatibility and adoption needs** | Commands, machine interface, scenarios and skills keep working. A counts this "as convenience, not obligation" | Adds nothing to the six changes a consumer from RC9 already meets. Two sets of guidance for the agents that make most moves, and a machine interface that does not see the successor's undertakings | Consumers outside the repositories read cannot be seen from here | Nothing changes for a consumer. The release says what it executes |
| **Risk of reproducing historical implementation assumptions** | "A's weakest ground." Its answer is a practice: control first, and the renamed control | A new executor must choose each open question visibly; X-B lists twenty such choices. *Conceded:* "visible is not right" | Whether either holds under delivery pressure. The record kept in git, a source of many past incidents, is unchanged by both | The open questions are answered in the contract before code can assume them. A contract written without a consumer may be wrong in new ways |
| **Opportunity cost of transitional arrangements** | **One tree, part converted.** *Conceded:* the transition "has no natural end". What it would hold up is unknown | **Two executors without a date.** "The whole arrangement is transitional until step 7, and step 7 may never be taken." The two meet only at a routing decision and shared parts, and either can be deleted | **Not evidenced.** Each cost is named by its opponent and weighed by nobody. No record says what other work either would displace | No transition until the contract returns. Its cost is delay, also unmeasured |
| **Reversibility and incremental delivery** | Steps 1 to 5 are reversible and leave a working product, except that step 4 is "the one-way door for the record's form" | Reversible in its records to step 6. Step 3 changes the incumbent | Whether undertakings run on a deleted successor would still be usable. B says they "remain plain files" | Documents and contracts, which can be revised. The one-way step comes later, once |

## 8. Against the yardstick

Row numbers are those of the [yardstick](./needs-and-definition-semantics.md).
"After n" names a step of the advocate's own sequence
([section 13](#13-sequencing-and-bounded-experiments)). For B, "successor" rows
say when something becomes checkable, "not that it is known to pass".

### Rows both treat alike

| | Rows |
|---|---|
| **Met today, and kept by both** (some only in part) | R9, R11, R12, S0, S1, S25, E9, and three guarantees: upgrade without silent loss, ungoverned runs, truthful governance results |
| **Met by neither** | R2 (work, attempt and contribution apart), R6 (silence and takeover), S13 (evidence without a move), S14 and S15 (specialised), S21 (a decision changes a running definition), S24 (landed or published elsewhere), E5 (forgotten work), E6 (lasting evidence references), E7 (undertakings giving rise to others) |
| **Both after a named step, and both waiting on the contract** | S2, S3, S6, S17, S23, R8 |
| **Settled by the common first step** | S18, what a built-in condition means, for software delivery only |
| **No improvement claimed by either** | E3, attribution: asserted strings, unrecorded on 14.6% of moves |

### Rows where they differ

| Row | Under A | Under B |
|---|---|---|
| **R13, different lifecycles through one mechanism** | After 1 at the move door; after 7 to acceptance. For every undertaking | "The purpose of steps 4 and 5", on the successor. Not met on the incumbent. One mechanism for all only if step 7 is taken |
| **R1, integrity** | Met inside one repository, and kept | The same on the incumbent. On the successor, after 5 |
| **R4, approval states its content** | Met | Met on the incumbent. "**Not met until step 6**" on the successor, and then by using the incumbent's landing |
| **R5, three questions apart** | After 3 and 4 | After 2 and 4 on the successor. Not met on the incumbent |
| **R3, R14, facts and distinctions kept apart** | In part, after 4 and 7 | In part, after 5, on the successor |
| **R7, taking work on** | Met; declared after 1 | Met on the incumbent. After 5 on the successor, and never tried |
| **R10, explicit refusal** | Met | Met for fields. B notes that extra *files* are carried in silence today |
| **S8, S16, the definition's own states, and which condition on which move** | S8: after 1 for moves, 4 for the record, 5 for views. S16: after 1 for lifecycle moves | After 4, once Events' release lets a state be recorded. Not met on the incumbent |
| **S4, S5, units: their pace, how they come to exist** | S4 met for software delivery; S5 not provided | S4 after 5. S5 in part |
| **S7, when a step is finished** | After 6 | Open; waits on U-3 |
| **S9, S10, rework and return** | After 1, as declared moves without `force` | After 4 on the successor. In code on the incumbent, as now |
| **S11, moves outside every step** | Met as the incumbent behaves | Open; X-B's choice left 18 of the control's 27 moves reachable only by override |
| **S12, what an ending means** | After 7 | In part; waits on U-5 |
| **S17a, distinct outcomes of a guard** | After I-2, which has no step number of its own | After 4 |
| **S19, which condition refused** | After 1, by guard name | After 4 |
| **S20, an authorised override** | Not provided: its representation is deferred | After 4, as a recorded decision |
| **S22, an unanswered question is not approval** | Met | Met in part on the incumbent. Not attempted on the successor |
| **E1, E2, places and custody** | Met with work packages, not without | The same on the incumbent. After 5 on the successor |
| **E4, append-only, damage detected** | Met | Met on the incumbent; after 2 and 5 on the successor. No repair either way |
| **E8, recorded definition** | Met for steps; after 1 and 4 for the lifecycle. Integrity on read is left to settle | After 4 with the digest compared. The incumbent's digest stays uncompared |
| **Review independence** | Met for the nine states. Must be bound before a supplied lifecycle that declares review is accepted | Unchanged on the incumbent. "Until step 1 states it, no review-bearing work goes to the successor" |

### The unresolved requirements

What each assumes, and what happens if the Architect answers the other way.

| # | A assumes | B assumes | If answered the other way |
|---|---|---|---|
| U-1, step position | Two levels, connected by declaration | Nothing before step 5 | A: simpler than today; step 6 "changes shape, not feasibility". B: little cost; both readings ran in X-B |
| U-2, dependencies | Declared per definition, inside one Mission | A definition can say it | If across undertakings: outside one executor for both |
| U-3, step finished | The performer's report plus a declared condition | A declared signal or decision exists | A: a decision point, which Core records. B: definitions must be written for it |
| U-4, do steps restrict moves | No, as today | No, unless declared | A: one check at the single door, which "favours A slightly". B: the control's definition changes, not the executor |
| U-5, shared outcomes | A small shared set that landing and acceptance can ask for | None in the executor | A: landing bound to one named lifecycle; reuse is lost. B: the vocabulary goes into definitions |
| U-6, evidence and overrides | Evidence rides on a move | An override is an attributed decision | A: the row format changes, which "costs A more than B". B: new fact types change while few records exist |
| U-7, guards | Capabilities the host provides and a definition binds | The same, with four outcomes | Closed list in the contract: A's I-2 is smaller. B's executor holds a table of guard names |
| U-8, a decision binding a running definition | Not possible until authorised | Running work is not moved | New work under both. A has one function to change |
| U-9, forgotten work | Nothing | Nothing | No change to either |
| **U-10, what research and documentation need** | Their own lifecycle is a test vehicle, "not yet a shown need" | "**That they need at least unit states and a back-edge**" | If they need none: the case for the working software path strengthens, and R13 needs another real lifecycle. B "reduces to 'keep the incumbent'" |
| **U-11, work, attempt and contribution** | One state stays, in the control's definition | One state for each unit at first | If three standings: "the answer that most weakens A". Its store, fold and history have the wrong shape. B: definitions change, and the incumbent would still have to be unpicked |
| **Step-keyed guards and D8** (raised by both, not on the yardstick) | Nothing. Works under either answer; step 6 is smaller if the decision stands | Nothing. The decision "stands for the incumbent" | If the decision stands as intended, B says part of its coherence argument "weakens". If D8 governs, A retires the table at step 6 and waits for a place in the contract |

## 9. The common first step, and the criteria it needs

Both advocates put the same work first: complete the software-delivery lifecycle as a definition, and
check it against the incumbent's status tests and the
[transition table](./capital-inventory.md#40-the-transition-table) of 2,057 rows. Advocate B stops
there. Advocate A goes on in the same spike, in a scratch copy: delete the state classes, and see
whether the tests stay green.

**As they wrote it, it tests the easier half** (the reviewer's F10). The state classes hold about eleven
conditions, none of which consults a state to reach its verdict, so the step would very probably
succeed there [Inferred, by reading]. The harder half is twelve guards in the command modules, and only
4 of the step's 147 test files mention them [Run, by the reviewer]. So the step proposed here, Q1,
covers both halves: 23 conditions.

### One shared stop condition does not discriminate; three others do

Each advocate wrote down when it would stop and recommend the *other* option. One condition is shared:

> **Advocate A, second of three:** "Guard capabilities still need state or edge names as keys in
> code after the definition has been completed. Then the software method cannot be stated as a
> definition plus bound capabilities, and the third layer cannot be deleted, only hidden."

> **Advocate B, first of two:** "refusals remain that can only be reproduced by executor code that
> names a state or an edge (X-A already saw the shape: 'A table that got this right would have to be
> keyed on the edge as well as on the guard name: a table of state names in code')"

It is the same observation, and each advocate reads it toward the other's option. It would mean
neither: software delivery could not yet be written as a definition plus bound capabilities, and what
is short is the contract's vocabulary. It is also easy to defeat by naming, since giving each awkward
move its own guard name leaves no state name in code. Hence the rename test below.

| Advocate's condition | Its author would then recommend | Criterion |
|---|---|---|
| A, second, and B, first: names remain as keys | A: reconstruction. B: "evolution for software delivery", and then asks whether a successor for other undertakings is worth having on its own | **C2.** Neither route |
| A, first: the tests "can be kept green only by keeping the state classes alongside the interpreter" | Reconstruction | **None.** C4 counts files changed elsewhere before the classes can go, not whether the tests stay green without them. Experiment Q2 would show it, if it ran the status tests after the deletion |
| A, third: the closed type "has to be replaced through presentation, acceptance and consolidation before legality alone goes green" | Reconstruction | **C4** |
| B, second: "most of the conditions need facts that only the incumbent's pipeline and landing code can establish" | Evolution | **C3**, which gives "most" a figure, as B asked |

These are the conditions for the *step*. Each advocate also lists, in its section 11, what else would change its mind:
among them Events' refusal, U-10, the record staying in git branches, a cheap port of the tests, and
three separately recorded
standings. No criterion here covers those.

### Proposed criteria

*A proposal. The opposed reviewer drafted these, and the lead adopts them as a draft. The figures are the
reviewer's judgement, to be fixed or changed by someone who is not an advocate before any run.*
Population: 11 state-level conditions and 12 command-level guards, 23 in all.

| | Measure | One way | The other way |
|---|---|---|---|
| **C1 closure** | X-A's 46 failures and the 151 divergent table rows closed by amending the definition | At least 44 of 46, and every remaining row explained: the control can be stated | Fewer than 35 of 46: it cannot yet. **Neither route**; the list goes to the contract's owners |
| **C2 rename** | Rename every state in the definition and data. Count capabilities that then decide differently, take a state's name, or are bound to one edge because they encode it | At most 2 of 23: meaning is in names a definition binds | 6 or more: the vocabulary is short. **Neither route** |
| **C3 facts** | Conditions whose facts cannot be had from the record and repository without the incumbent's pipeline or command modules | At most 5 of 23: a component beside is viable for software delivery too | 12 or more: a second executor would be a shell round the first. **In place**, for software delivery |
| **C4 deletion** (after a decision only) | Files changed outside `specify_cli/status` and direct callers of `wp_state_for` before the state classes can go | At most 10: in place is practicable | The closed type must first be replaced in presentation, acceptance and landing: **beside, or wait** |
| **C5 demand** | A named undertaking, with a named person, that would run from a definition with a back-edge in place of an Op | One exists: a pilot has a user | None by the time Q1 returns: **no pilot** |

**How to read them.** C1 or C2 failing means neither route. C3 and C4 separate the routes. C5 can veto a
pilot alone. A result between the bounds is reported as undecided, with no lean.

**Four things to know before using them** [This page]:

- **Q1 returns only C1, C2, C3 and what is known of C5.** C4 needs the deletion, which is experiment Q2
  and may run only after a decision. So when Q1 returns, one of the two criteria that separate the
  routes will still be missing. The Architect could decide on C3 alone, or allow Q2 first.
- **C1 mixes two causes.** Of X-A's 46 failures, 23 are gaps in the file. Some of the other 23 may need the
  experiment's binding corrected, not the file, so "closed by amending the definition" needs that
  settled before the run.
- **A's first stop condition has no criterion**, as the table above says.
- **The reviewer's own C5 is stricter.** It reads "no second executor", where the lead's reads "no pilot".

## 10. X-E: how many places a journey reaches

Both advocates named the same measurement as one that would move them. X-A counted 835 places in Core's
source that decide or refer by an unambiguous name, and nobody knew how many a
journey reaches.

**The design in brief** ([experiment designs](./probes/experiment-designs.txt),
"X-E"; written after both advocates reported and before the run):

- *Question.* Of X-A's 835 places, how many lie on the path of a complete
  software-delivery journey on the unmodified Core, and of X-A's research journey
  on its changed copy?
- *Method.* Line coverage of every command in the journey. A place counts when it is
  inside a function and its line ran.
- *What decides.* The first figure, for state-keyed places. *Tens, not hundreds*:
  fewer than 100 are reached by the union of the complete journeys. *Most*: more
  than half of all state-keyed places inside functions. Anything between meets
  neither.
- *Known misreadings, written first.* A place that ran is not a decision that turned on
  the name. The journeys are few. The count is of places, not of work. The
  thresholds are the lead's reading of two phrases without numbers.

**It cannot be used to choose.** The first three points are why; the fourth is about timing. The design's own notes
record all four:

1. *One threshold could not be reached.* The opposed reviewer estimated the figure before any existed:
   about 200 places, in a range of 140 to 270. "Fewer than 100" was never attainable for a complete
   delivery. So the design could only ever fail to support one side. The lead did not make that estimate
   before fixing the threshold.
2. *The advocates' conditions were clipped.* The two sentences in the design came from their messages to
   the lead, not from their documents, and each is half a condition:

   | | In the advocate's document | Left out of the design |
   |---|---|---|
   | A would move | "shows most of the 835 on its path, **and not concentrated as my scan suggests**" | Concentration |
   | B would move | "reaches *tens* of the 835 sites and not hundreds; **together with an adapted copy in which `accept` and `consolidate` complete for a supplied lifecycle** without replacing the `Lane` type across its 58 importing files" | The adapted copy, which does not exist |

3. *The base differs.* Both advocates speak of a Mission with a supplied lifecycle. The deciding figure is for
   the incumbent's own journeys.
4. *The criteria predate the run by twenty seconds*: the design was saved at 22:38:40 UTC and the run started
   at 22:39:00. They were fixed first. Its author then listed twelve ways to misread
   them before running any journey, which was too late to change them.

**So the lead reports X-E as description, and it moves no leaning.** The first statement had committed to
dropping or firming the leaning on the result. That commitment is withdrawn. The design's note fixes this
before the finished result was read. It was not fixed in ignorance of every figure: the opposed review,
which the lead had read, prints an interim figure for one journey and shows that it falls on either side
of the upper threshold by a choice of counting rule [This page].

**What was found.**

On the unmodified merged Core, the two complete software-delivery journeys together
reached **286 of 525** state-keyed places in function bodies by the rule fixed before the
run (54.5%), and **271** when each name's evaluation was recorded directly (51.6%).
Twenty-nine of those are table bodies that every process runs at import; without them it
is 242 (46.1%). Half is 262.5, so "most" takes 263. "Tens, not hundreds" is not met under any
reading. "Most" is met by 23 places under the rule fixed before the run and by eight under direct
measurement, which was added during the run; it is not met without the table bodies. The research
Mission on X-A's
changed copy, whose states share no name with the built-in ones, still executed 187
state-keyed places before it stopped at acceptance, and missed 96 of the 272 the delivery
journey reached. Two files hold 81 of the reached places: the state classes and the board.
The figures are the delegate's; the lead read the result files and did not repeat the
runs. The full table is on [the experiments page](./experiments.md#x-e-how-many-name-keyed-places-a-journey-reaches).

**What the lead takes from it.** Nothing for the choice of route, as fixed beforehand. As
description: a delivery journey leans on state names at a few hundred places concentrated
in the move commands, the status package and the board, and a foreign lifecycle passes
through about two thirds of them and is answered "not this state". Whether that answer is
right at each place is the unmeasured thing. No criterion in section 9 measures it either; C4
counts what has to change before the state classes can go.

## 11. Premortems

Each advocate imagined that it is December 2027 and its arrangement has failed. The
last column is this page's reading of the experiments proposed in
[section 13](#13-sequencing-and-bounded-experiments).

| | Why it failed | Earliest sign | Could a proposed experiment show it? |
|---|---|---|---|
| **A1** | **The fork became permanent.** Supplied lifecycles run beside the nine-lane machine, and software delivery never moved | A merged change branches on "a lifecycle is recorded" and deletes no name-keyed place; or the count is flat across two steps; or no renamed-control test exists after step 1 | Yes, in Q2, which needs a decision first: whether the count falls and the renamed control runs |
| **A2** | **Core filled other components' gaps**, and invented a folder, a field or a meaning | A Core change reads a key the published contract does not define, or patches Events' types | In part, in Q1 (a completed definition that needs keys the contract lacks) and Q3 |
| **A3** | **A guarantee eroded during conversion.** A check keyed on a state name silently stopped applying | A log the previous release refuses; a board showing zero units; an approval by the implementing identity on a supplied lifecycle | In part, in Q2 if it runs a foreign lifecycle, and Q3 for old logs |
| **B1** | **The transition never ended.** Two executors were maintained by people who could afford one | Step 6 is not scheduled within one release of step 5; or incumbent packages change beyond defect fixes after the freeze | No. It appears only once a successor exists |
| **B2** | **The executor grew its own workflow language**, because the contract's gaps stayed open | The second definition needs an executor change the first did not; or a key the contract does not carry | Not by Q1 to Q6 as they stand, unless Q4 is allowed. X-B already showed a mild form: two operators added for one dependency rule |
| **B3** | **Nobody needed it.** Research went on running as Ops | The first real undertaking offered to the successor is run as an Op instead, by choice | Yes: C5 asks for a named undertaking and a named person before any pilot |

A1 and B1 are one failure seen from two sides: a second machine that stays. The
only difference is whether it was meant to be there [This page].

## 12. The recommendation

*The research session's lead recommends; nothing here is decided or commissioned.* The position the
lead wrote after the opposed review is kept as a [probe file](./probes/lead-comparison-final.txt).
Three passages below correct it: 12.2, 12.3 and the last weakness.

### How the lead's position changed

The lead's [first statement](./probes/lead-comparison-notes.txt), written after reading both advocates, leaned
toward a second executor beside the incumbent, "with moderate firmness". That leaning
[predated the advocates](./probes/lead-prior.txt), and they did not shift it. The opposed review dislodged it.
It showed that the leaning ignored direction already given, that three of its grounds were wrong (Saving Grace,
research undertakings, a one-way test on X-E), and that "not decided now", with no end, owner or
default, would have been a decision for two executors taken by nobody.

**The revised position was then corrected too.** A verifier checked it against its sources and the lead read the
passages again. The lead had been wrong on three points:

| The lead's revised position said | What the texts say |
|---|---|
| The next work follows "the order already decided" | The order is a candidate, and gives one ordering only: the contract, then the retirement. What comes first inside it is this research's proposal |
| "The end state is one mechanism", "per the decided texts" | The retirement is Decided, and so is an executor that is not preconfigured. One mechanism for every lifecycle is a reading |
| A second executor that persists is not recommended, as hard to square with decided direction | A decided passage had been left out. It admits a separate capability on its merits. What is ruled out is the hard-coded machinery staying with no retirement in view |

### 12.1 Commission neither option as the commission words it

On this evidence neither can start, in either place, because the thing an executor would execute does not exist
yet: the contract cannot bind a lifecycle to a Mission Type, Events cannot durably record a state it does not
hold, and software delivery is not complete as a statement. Both experiments had to invent notation to run at
all. An executor built now would harden the invention.

### 12.2 Contract before executor, and what that has to contain

*Corrected.* D8's candidate sequence gives one ordering that bears here: "Reconcile Open Packs and Charter's contract,
then retire hard-coded progression in favour of definition interpretation". The list below is this research's proposal
for what that step has to contain, and in what order to begin. The sequence does not give it.

The next work is authored material and contracts, not an executor:

1. **The control, stated.** Complete the software-delivery lifecycle as a definition, over both its halves: the
   state-level conditions and the command-level guards (23 by the opposed reviewer's count). Check it against
   the incumbent's status tests and the 2,057-row transition table. This is experiment Q1.
2. **One materially different lifecycle, stated.** The research and retirement definitions written for this
   assessment are a start. Their gaps are listed ([G1 to G15](./supplying-side.md#contract-gaps-g1-to-g15)).
3. **The contract.** The fields already decided and not built: a lifecycle bound to a Mission Type, which step
   performs which move, when a step is complete, and a read that serves a lifecycle. And the ones not yet
   settled: what an ending means, completion, the facts a guard receives, how units arise.
4. **Events.** State names it does not hold, and a reference to the lifecycle a row was written under. The
   advocates asked for different forms (open the existing parser and summary; or one new neutral fact type).
   The form is for Events' owners.
5. **Knowledge that exists only in code, written down:** the safe-landing method, the guard meanings, the
   readiness rule.

### 12.3 The end state

*Corrected.* The end state that is Decided: the incumbent's hard-coded lifecycle machinery is
retired, and Core's executor
takes its lifecycle from the supplied definition. So software delivery cannot stay on a built-in
lifecycle for good. That
one mechanism then carries software delivery and every other lifecycle is the candidate sequence's fifth step and the
lead's reading, not a Decided sentence ([section 5](#5-direction-already-given-that-bears-on-the-choice)).

The lead does not recommend an arrangement in which the hard-coded machinery stays in service with
no retirement in view.

### 12.4 The route to it is the Architect's to decide when Q1 returns

On criteria fixed beforehand by someone who is not an advocate. Two routes remain:

- **In place.** Convert the incumbent at the move door, and delete as content moves out. Neither experiment tried
  this as Advocate A proposes it: X-A added a branch because it was asked for the smallest change in a time-box.
- **Beside, then switched.** Build the interpreter beside the incumbent's lifecycle code, on the shared carrier,
  then switch software delivery and delete. This is evidenced by a scratch spike its author puts at "a few per
  cent".

The criteria are [proposed in section 9](#proposed-criteria).

> **Until that decision, the default is:** no interpreter is built in either place, the incumbent is
> unchanged, and 4.x is described as a software-delivery tool with Ops and supplied step lists.

The reviewer asked for one more sentence beside any such default: "until then Core behaves as B's step 0". An
unchanged incumbent is B's first line, so the default is not neutral [This page].

### 12.5 A pilot, only on three conditions

A contract designed with no running consumer is guesswork: the spikes found gaps that reading had not. If a running
consumer is wanted while the contract is reconciled, a pilot beside the incumbent is the lower-risk form (no change
on the path in use; its records are plain files). It should not start without one named undertaking, one named
person who would run it in place of an Op, and an end date, all fixed before it starts. None of the three exists
today.

### 12.6 What the lead still leans to, and how firmly

On the route: no leaning the evidence supports. On the form of a pilot: beside, at low firmness, on two grounds the
opposed reviewer accepted: the reversibility of records, and the risk that an in-place conversion stops half done
on the path nearly all recorded Missions use.

### Where this position is weakest

- It is a recommendation to wait for two other components' owners. If the contract and Events do not move,
  nothing here moves.
- The lead's first leaning predated the advocates and survived them; it took a reviewer cast against it to dislodge
  it. The revised position may over-correct toward that reviewer, whose findings ran nine toward evolution and three
  toward reconstruction, by its own count.
- The convergence of the two advocates is an observation about the method (one evidence pack, permission to borrow,
  the Operator's sentence against repair), not evidence about the options.
- The two options were not held to one bar. Evolution was measured on the real system with 2,882 real tests;
  reconstruction by a scratch executor with scripted performers and by "after step N". Nine of X-B's
  24 capabilities were not attempted in its first phase; later phases tried dependencies and, in
  part, places to work.
- Whether undertakings other than software delivery need an executable definition at all (U-10) is
  unanswered. If they do not, the programme's value is architectural integrity alone.
- The lead's revised position at first over-corrected against a component beside the incumbent, and
  a verifier found the
  decided text that qualifies it.

### The opposed review, and what was done with each finding

The [review](./evidence/opposed-review.md) returned 25 findings: 5 blocking, 12 major and 8 minor. All are accepted.
F16 and F25 are accepted with a qualification.

| Finding | Severity | What was done |
|---|---|---|
| F1 decided direction omitted | Blocking | Accepted. Read at source. The verifier later added a passage the review had not named. [Section 5](#5-direction-already-given-that-bears-on-the-choice), 12.3, decisions 1 and 2 |
| F2 Saving Grace argument void | Blocking | Accepted. Read at source (C-005, R-1). Removed |
| F3 research undertakings and acceptance | Blocking | Accepted. Counted at source (12 `research`, 8 `documentation`; three accepted, all with work packages, and one of them merged). Claims corrected; no named user is recorded as found |
| F4 X-E pre-commitment | Blocking | Accepted. Withdrawn; X-E reported as description |
| F5 deferral without end, owner, default | Blocking | Accepted. 12.4 gives an end, an owner and a default |
| F6 Events binds both | Major | Accepted. Both advocates' statements shown |
| F7 quotation not in the record | Major | Accepted. The record's sentence is quoted in full; the shorter phrase is attributed to the hand-back |
| F8 a smallest-change spike adds a branch by design | Major | Accepted. 12.4 says the route Advocate A proposes was tried by neither experiment |
| F9 the other stop conditions discriminate | Major | Accepted. [Section 9](#9-the-common-first-step-and-the-criteria-it-needs) maps each to a criterion, except Advocate A's first, which none measures |
| F10 the common step tested the easier half | Major | Accepted. Q1 covers the command-level guards |
| F11 the shared closure is a floor | Major | Accepted. Both figures given |
| F12 not held to one bar | Major | Accepted. "Where this position is weakest"; [a table](#measured-on-one-side-promised-on-the-other) says what was run and what was promised for each |
| F13 the strongest objection to evolution omitted | Major | Accepted. Section 5 |
| F14 a third arrangement, contract first | Major | Accepted, and it is now the recommendation (12.2) |
| F15 convergence is about the method | Major | Accepted. "Where this position is weakest" |
| F16 Q2 and Q4 cross the Architect's line | Major | Accepted with a qualification: both stay in the table, marked "only after a decision", because the commission asks for proposed experiments |
| F17 four considerations not compared | Major | Accepted. [Section 7](#7-the-ten-considerations-of-commission-6) covers all ten and says "not evidenced" where it is |
| F18 46 of 50 | Minor | Accepted. The qualifier is in [section 4](#4-what-both-arrangements-need-first-and-neither-owns): 23 are gaps in the file; for the other 23 the experiment's binding is partly responsible |
| F19 reversibility is of records | Minor | Accepted. 12.6 and section 6 say so |
| F20 "The benefit to those users is nil" | Minor | Accepted. Removed; maintenance was not compared |
| F21 X-E conditions clipped | Minor | Accepted. Recorded in the design's post-run notes |
| F22 "replaced, not adapted" rests on one function | Minor | Accepted. Stated as Advocate A's borrowed disposition, untested |
| F23 cost Advocate A conceded | Minor | Accepted. Both carry the same mass; evolution shrinks only at its last step |
| F24 the tests are an oracle for the incumbent only | Minor | Accepted |
| F25 section E order and two constraints | Minor | Accepted with a qualification: the dogfooding line is added, since the Operator asked for it |

*What the table does not cover* [This page]. The review also asked that three shared dispositions be marked as the
weakest (its section E); that is done in [section 3](#3-the-two-arrangements-side-by-side), and the lead's
text does not answer it.

### The dissent I would keep even if nothing changes

*The reviewer's heading and words, unchanged.*

> **Dissent of the opposed lens (Reviewer Renata, a delegate of this session; not independent of it).**
> I do not support a leaning toward a second executor beside the present one. Direction already Decided
> says the hard-coded lifecycle machinery is to be retired, and the accepted product direction is one
> evolving line. A second executor that may take over software delivery "last, or never" is a way of not
> doing the first and of straining the second. The case for it leans on users nobody has named, on an
> earlier undertaking that was forbidden to touch the layer it is blamed for leaving alone, and on a
> comparison between measured faults and promises.
>
> Nor do I support starting conversion in place today. Neither path has an input: Charter cannot yet bind
> a lifecycle to a Mission Type, and Events cannot yet record its states. An executor built before that,
> in either place, would invent the contract and then defend its invention. The place of the interpreter
> is the second question. The first is the authored statement of two different lifecycles and the
> contract that carries them.
>
> I would have the report recommend that order; one interpreter, introduced once, with the incumbent's
> table deleted in the same undertaking; and, if a pilot beside the incumbent is wanted to test the
> contract, one named undertaking, one named user and an end date fixed before it starts. "Not decided
> now" without those three is a decision for two executors, taken by nobody.

**Where the recommendation still differs from it.** The reviewer would have "one interpreter, introduced once, with
the incumbent's table deleted in the same undertaking", which is the in-place route. The lead leaves the route to the
Architect, on criteria C3 and C4.

## 13. Sequencing and bounded experiments

> [!NOTE]
> **Added 22 December, after the Architect's disposition** ([as relayed](./commission.md#the-architects-disposition-after-crossroads-as-relayed)):
> "no further comparative executor experiments or parallel implementations". The direction
> stays definition-driven execution, with Charter's provision of a lifecycle first and Core's
> receiving side once an actual lifecycle contract exists. Q2 and Q4 below are therefore not
> to be run as proposed. The section is kept as written.

**Nothing here is authorised.** The Architect has ruled: "Do not redesign or implement the
successor FSM during this assessment". The commission adds that "implementation or
architectural replacement requires a subsequent decision". The sequences are the advocates'
proposals. The experiments are measurements proposed, not work begun.

### The two sequences, aligned

| | Advocate A | Advocate B |
|---|---|---|
| **State software delivery** | **A1.** Complete the definition, serve the move door from it, delete the state classes in a scratch copy, run the renamed control and a foreign lifecycle | **B1.** Complete the definition and check it. No executor code, no deletion |
| **Write down what exists only in code** | **A2.** The safe-landing method, guard meanings, readiness rule | No step. The landing method "now"; guard facts within B1; the readiness rule stated, with no time given |
| **Events** | **A3.** Existing names open; a lifecycle reference | **B2.** One new fact type with a reference; continuity over strings |
| **Shared parts importable alone** | No step. B expects evolution to want it too | **B3** |
| *From here the two part* | | |
| | **A4.** Released readers cope with other states before any build writes one | **B4.** One undertaking the incumbent refuses, opt-in and labelled unqualified |
| | **A5.** Board and summaries ask the lifecycle | **B5.** A second, different definition, and the hard journeys |
| | **A6.** The loop reads which step makes which move; the bridge's logic is replaced | **B6.** Software delivery in shadow; landing through the incumbent |
| | **A7.** Acceptance and landing bound by declaration | **B7.** The Architect decides whether new software-delivery Missions move |
| | **A8.** Retire the incidental mass | After B7: retire the incumbent's executor as code |

**The recommended order** ([12.2](#122-contract-before-executor-and-what-that-has-to-contain)) takes
the first three rows and
the contract, and stops there until the Architect decides. It keeps B3 as useful on either route (Q5).

A's steps 6 and 7 "cannot honestly start" before U-1, U-3, U-5 and the contract gaps are
answered. B's step 4 stops if Events' owners decline.

```mermaid
flowchart TB
  subgraph COMMON["Common work: statements, contract, Events"]
    direction LR
    Q1["Q1 The control stated:<br/>states and command guards"]
    L2["A different lifecycle,<br/>stated"]
    CT["Charter's contract:<br/>decided fields built,<br/>open ones settled"]
    EV["Events: other state names,<br/>a lifecycle reference"]
    KN["Knowledge only in code,<br/>written down"]
  end
  G1{"C1 closure, C2 rename:<br/>can the control be stated?"}
  C3["C3 Where do the<br/>conditions' facts come from?"]
  C5["C5 A named undertaking<br/>and a named person?"]
  D{"Decision 1, the Architect:<br/>which route?"}
  Q2["Q2 and C4: can the state<br/>classes be deleted?<br/>Only if allowed"]
  A["In place:<br/>convert and delete"]
  B["Beside, then switch<br/>software delivery and delete"]
  END["Decided: hard-coded machinery retired,<br/>lifecycle taken from the definition.<br/>One mechanism: the lead's reading"]
  P["Pilot beside,<br/>with an end date"]
  Q1 --> G1
  Q1 --> C3
  G1 -->|"no: list of gaps"| CT
  G1 -->|"yes"| D
  C3 --> D
  L2 --> CT
  CT --> D
  EV --> D
  D -.-> Q2
  Q2 -.-> D
  D --> A
  D --> B
  A --> END
  B --> END
  C5 -.-> P
  P -.->|"gaps found"| CT
```

*How to read it: a solid arrow means "feeds" or "comes before"; a dotted arrow means "only if
allowed or wanted". This is the contract-first arrangement; only "contract, then retirement" is from
D8's candidate sequence. The fork comes after the common work and is fed by the criteria of
[section 9](#9-the-common-first-step-and-the-criteria-it-needs). Decision 1 can be taken when Q1 returns; nothing is built
until the contract and Events have moved as well.*

### Bounded experiments

| # | Experiment | Shows | Standing |
|---|---|---|---|
| Q1 | **State the control**, over both halves, against the incumbent's tests and transition table. Report C1, C2 and C3 | Whether software delivery is a definition plus a short list of capabilities, and which route its conditions favour | A measurement of the incumbent and an authored statement. Inside this assessment's bounds; needs commissioning. The reviewer agrees *if* it reuses X-A's existing measurement mode |
| Q3 | **Events**: the smallest surface for other names and a lifecycle reference, in a scratch build, with Core's 863 logs as regression | Whether released Events can carry any supplied lifecycle | For Events' owners |
| Q5 | **Shared assets importable alone**, without the package's start-up code; measured closure | What sharing costs the incumbent | An ordinary refactor; useful on either route |
| Q6 | **The commission extension's consumer journeys** on the latest landed components ([operational viability](./operational-viability.md)) | Whether the ecosystem is usable for dogfooding | Already commissioned; on hold for [Core pull request 8406](https://github.com/open-kitty/spec-kitty/pull/8406) and [issue 8389](https://github.com/open-kitty/spec-kitty/issues/8389) |
| Q2 | **Q1 continued in a scratch copy**: delete the state classes; run the renamed control; report C4 | Whether in-place conversion is practicable at the narrowest seam | **Only after a decision.** It approaches "Do not redesign or implement the successor FSM during this assessment" |
| Q4 | **Transfer trial**: run the 72 scenarios and portable fixtures against a second implementation of one journey | Turns "would transfer" into an observation | **Only after a decision.** It needs a second implementation |

Budgets were suggested only for the advocates' forms of the first step [Estimate]. For Q1 and Q2 together, A gives four
hours of one delegate's work, twice X-A's budget. For its narrower Q1, B gives one bounded Op. Q1 as recommended here
also covers the command-level guards, and nobody has sized that.

## 14. Core, Events and 4.0.0 readiness

*Recommendations to the Operator, the research session's own. They are kept apart from the agreed
4.0.0 conditions. They declare no gate and add no prerequisite.* The question comes from the
[Root Dispatcher's note](./commission.md#the-root-dispatchers-note-of-21-december), item 4.
Most of the evidence is in section 8 of the
[state and Events trace](./evidence/trace-state-events-recovery.md#8-the-entanglement-stated-for-a-decision-maker).

In order of bearing on whether the composition is usable:

| # | Recommendation or finding | Evidence |
|---|---|---|
| 1 | **Composition.** The merged Core refuses five of the six Mission Types shipped complete in Open Packs v0.3.0, for one field, `requirement_kinds`. [Core pull request 8406](https://github.com/open-kitty/spec-kitty/pull/8406) addresses it, by its session's account; it was open and unmerged at 22:28 UTC on 21 December. *Added 22 December:* it merged at 06:01 UTC, and Core `main` is `b77c2d8e`. A run recorded on [Core issue 8410](https://github.com/open-kitty/spec-kitty/issues/8410) by another session reports Open Packs v0.3.0 working on that revision with Charter rc.7; this research has not run it. This is the one item here that bears on whether the latest components work together. It is already in hand | [Surviving implementation, difficulties](./surviving-implementation.md#difficulties) [Run] |
| 2 | **The coupling does not stop 4.0.0 from doing what it offers.** No Events service is bound. All 863 of Core's logs fold under Events 12 and under the unreleased 13 | [Trace, 8.2](./evidence/trace-state-events-recovery.md#82-what-a-400-user-can-and-cannot-do-because-of-it) [Run]; 8.3: "None of this is needed for what 4.0.0 offers" |
| 3 | **Say in the release what is executed**: supplied step lists with declared blocking outputs, and one built-in work-package lifecycle. State which step names carry built-in checks, since that is decided behaviour an author meets, and that a Mission without work packages is refused at acceptance unless a step is named `review`. No run shows one accepted even then, and the code also refuses unless a blocking output is declared | [What a consumer meets](./surviving-implementation.md#5-what-a-consumer-meets-today) [Run]; [the names that are taken](./surviving-implementation.md#the-loop); [`non_wp_runtime.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/acceptance/non_wp_runtime.py) [Read] |
| 4 | **Write down the rule** "a log with no lifecycle reference was written under the built-in lifecycle". It costs nothing now and keeps 4.0.0's logs readable later | [Trace, 8.3](./evidence/trace-state-events-recovery.md#83-what-would-have-to-be-true-for-it-not-to-bind-later-work). Both advocates propose it |
| 5 | **`force` in the record** is set from Events' legality answer on backward moves, not only by a person's override. It is best not read as evidence of an override | [Trace, 3.3](./evidence/trace-state-events-recovery.md#33-who-sets-force); [X-C, the Core side](./experiments.md#x-c-the-core-side) |
| 6 | **For the Operator to weigh.** Nearly every 4.0.0 command finds a whole Mission unreadable on one row with a state it does not know. (`events tail`, `list-tasks`, `session-start` and one `doctor` audit still work.) If a later 4.x writes such rows into a shared repository, every 4.0.0 install there meets it. State-move rows carry no schema version (0 of 32,107 in the recorded logs); 6,487 other rows in the same logs do [Run, by the verifier; recounted]. Whether a 4.0.0 reader would stop cleanly at a marker was not tested | [Trace, 4.2](./evidence/trace-state-events-recovery.md#42-one-such-row-appended-by-hand-wp02-planned--investigating) [Run] |
| 7 | **For experimental dogfooding.** Nothing seen is an immediate data-loss risk. A Mission without work packages loses its step position in a fresh clone; no committed work is lost. The working rule is to read its committed events and outputs before following `next` in a new session | [Two guarantees](./surviving-implementation.md#two-guarantees-behind-these-observations); the [lead's check](./probes/lead-checks/) [Run] |

Two items of the lead's first statement were constraints on the 4.x line, not findings on readiness. They are now
[decision 10](#15-decisions-for-the-architect).

**What the advocates add:**

- *A*, on the unreadable row: the installed 4.0.0 could refuse by name and remedy, or later builds
  could write other names only behind a format marker that 4.0.0 already refuses cleanly. Some rows
  of these logs do carry a schema version (item 6). Whether a 4.0.0 reader stops at it was not
  tested, and "it decides how expensive step 4 is".
- *A*: Events' second opinion on moves should go only with, or after, a decision on the rule it also
  protects. In Events 13 the mark keeps a late rejection from losing a race.
- *B*: describe the nine states, the row format and machine-interface contract 2.0.0 as "the
  built-in work-package lifecycle of 4.x", and not as a surface for extension.
- *B*: disclose the step names, and do not special-case them further. B adds that its option is "better
  served" by releasing the incumbent as it stands, and says: "That is my path's interest speaking".
- *Both*: Events 13 is not needed for 4.0.0.

## 15. Decisions for the Architect

1. **The route to the decided end state**: in place at the move door, or beside and then switched.
   To be decided when Q1 returns,
   on criteria fixed beforehand. The texts of [section
   5](#5-direction-already-given-that-bears-on-the-choice) give the end state, a candidate order and
   room for a separate capability on its merits; they leave "through the appropriate realisation"
   open. *Turns on it:* everything after the
   common work. *Evidence:* sections [6](#6-the-one-difference) and
   [9](#9-the-common-first-step-and-the-criteria-it-needs).
2. **Whether ADR-0007's "no long-lived successor branch" admits a bounded pilot beside the incumbent in the same
   product**, and whether such a component is "Core" for D8. *Turns on it:* the pilot, and B as a whole. *Evidence:*
   [section 5](#5-direction-already-given-that-bears-on-the-choice); section 4 of
   [B's document](./evidence/advocate-reconstruction.md).
3. **"Key guards on step ids" beside D8.** A recorded Operator decision of 20 December. The
   consequence for names such as `design` and `publish` is stated beside it by the coordinator, not
   in the Operator's words.
   Transitional or standing? And what of a guard that cannot be satisfied because the definition does not declare its
   file? *Turns on it:* the size of A's step 6, and part of B's coherence argument. *Evidence:*
   [the loop](./surviving-implementation.md#the-loop) and the
   [lead's check](./probes/lead-checks/lead-check-publish/transcript.txt).
4. **Who owns step position** (U-1), and so where it lives. Today a unit's state is in the committed log, and the
   undertaking's step is in a directory git ignores. *Turns on it:* assets 4a and 4b, and what the contract says about
   steps. *Evidence:*
   [unresolved requirements](./needs-and-definition-semantics.md#8-unresolved-requirements-in-one-place).
5. **What the recorded-definition guarantee is.** Who relies on the recorded copy being the one that runs, and what
   should follow when it changes. *Turns on it:* row 2, where the advocates differ. *Evidence:*
   [two guarantees](./surviving-implementation.md#two-guarantees-behind-these-observations).
6. **Where the operational record lives** (asset 21). *Turns on it:* the size of any executor beside the incumbent, and
   what landing has to do. *Evidence:* [inventory, asset 21](./capital-inventory.md#21-routing-the-operational-record).
7. **Whether undertakings other than software delivery need an executable definition** (U-10). If the answer is no, the
   option "retire the generic ambition: a software-delivery tool with Ops for everything else" has to be named. It
   contradicts D8 and R13, so only the Architect could choose it. *Turns on it:* whether there is a programme beyond
   architectural integrity. *Evidence:*
   [is a definition needed at all](./needs-and-definition-semantics.md#3-is-a-definition-needed-at-all).
8. **Confidentiality** as a guarantee on the yardstick. Core tests one; the yardstick names none. *Turns on it:* whether
   a successor may be built without it. *Evidence:*
   [inventory, asset 41](./capital-inventory.md#41-confidentiality-of-the-record-and-of-the-project).
9. **The Orchestrator's future role.** The lead's candidate: retire the loop, and keep the end-to-end suite as the check of
   the machine interface if that interface stays. *Turns on it:* assets 36 and 37, not the route. *Evidence:*
   [orchestration, candidates](./orchestration.md#candidate-dispositions).
10. **Two constraints on the 4.x line**: not to bind the write port to a writer that decides legality from its own copy of
    the rules; and to keep `kernel/event_log_append.py`, whose header schedules its retirement, until the write-service
    question is settled. *Turns on it:* whether a second decider can appear, and the one part found reusable as written.
    *Evidence:* [trace, 3.1 and 8.3](./evidence/trace-state-events-recovery.md#31-is-a-service-bound) [Read];
    [X-B, phase 2](./experiments.md#phase-2-what-ran) [Run]; the
    [module's header](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/kernel/event_log_append.py) [Read].
11. **Already open, and unchanged.** Who authorises moving running work to another definition, and where the consequences
    of a guard that cannot run are declared (Keystone research
    [Q11](../keystone-dispositions-2026-12/README.md#16-questions-requiring-architectural-judgement-d5-to-d9)). *Turns on
    it:* neither route. *Evidence:* U-7 and U-8 in the
    [yardstick](./needs-and-definition-semantics.md#8-unresolved-requirements-in-one-place).

## 16. Limits and bias check

**The five [biases](../../handbook/evolutionary-assessment.md#biases)**, in the direction each could push here:

| Bias | Toward A | Toward B, or the lead's first leaning |
|---|---|---|
| Sunk cost | Landing's 39,995 lines and 254 cited issue numbers invite respect. Both advocates keep landing, and both say it is because it ran and nobody has extracted it | Little: X-B cost 52 minutes |
| Status quo | "Retain" on the governance seam and the Op record covers known unmet parts. A's assumptions on U-4 and U-8 are today's behaviour standing in for a decision | B keeps the incumbent for software delivery indefinitely. B asks whether that is prudence "or status-quo bias wearing the other path's clothes" |
| Novelty | — | X-B looks clean because it met none of the hard problems. Its problems are unknown, not absent |
| Confirmation | A read X-A for what supports A. Its own scan came out against it, and it reports that | The lead wrote its leaning first and kept it past both advocates. Its first statement carried a quotation that is not in the record it named, a void inference from Saving Grace and a count that had lost its qualifier, all in the leaning's favour ([section 6](#three-corrections-to-the-first-statement)) |
| Recency | X-A's 17 minutes is the easiest figure to over-read | So is X-B's 22. Every run is from one day, on a loaded machine |

**Limits.**

- *The criteria.* In four of five experiments, X-A, X-B, X-C and X-E, the criteria had a flaw in how the lead posed them
  or handed them over. X-D's had none that was found; its outcome was inconclusive as written.
- *The leaning.* The lead's first leaning survived two advocates and fell to one reviewer. Two advocates who may borrow did
  not test it; one reader briefed against it did.
- *Which texts were found, and by whom.* The reviewer cast against the lead's leaning found the
  texts that cut one way, toward
  evolution. A verifier with no side found the one that cuts the other. The omission had run against Advocate B, whose
  opponent's findings the review already favoured nine to three. There may be others.
- *The recommended order is argued from what is missing.* Nobody has shown that contract first would work.
- *The reviewer read in part* the traces, the inventory and X-B's and X-D's records, and ran no journey and no test. Its
  figures for the criteria, and its forecast that the state-level half can be stated, are judgement.
- *One harness.* Everyone here shares a harness and a model family. Agreement between them does not
  corroborate.
- *Convergence by borrowing.* Both advocates could borrow, and B suspected that two advocates told so "can
  converge on the same hybrid". That may have hidden a purer form of either option.
- *Single runs.* X-A and X-B are one delegate's spike each, in scratch copies, with scripted
  performers. X-D is one reader's classification of 90 tests.
- *What the advocates did not read.* Neither read every trace in full. A's claims about landing and places rest
  on the inventory's cards. Neither ran a journey or a test.
- *The incumbent is the only one with a record.* It can show a failing and a successor cannot. B says
  of its own column that it is "promises".
- *The classes in section 3 are one reader's.* The advocates' tables were not written to be laid
  side by side, and neither advocate has checked this one.

**What nobody ran:** a copy of any asset; a transfer of any test to a second implementation; a real
Charter service; concurrency on a successor, beyond the borrowed append; a supplied lifecycle on
the arrangements with a coordination branch; acceptance or landing under a supplied lifecycle; the
72 scenarios.

## 17. Sources

- **The two cases:** [evolution](./evidence/advocate-evolution.md) and
  [selective reconstruction](./evidence/advocate-reconstruction.md); the
  [brief both had](./probes/advocate-briefs.txt).
- **The lead's own texts, kept as written:** [leaning before the advocates](./probes/lead-prior.txt);
  [first statement of the comparison](./probes/lead-comparison-notes.txt);
  [position after the opposed review](./probes/lead-comparison-final.txt).
- **The opposed review:** [record](./evidence/opposed-review.md).
- **This record:** [commission](./commission.md), [yardstick](./needs-and-definition-semantics.md),
  [surviving implementation](./surviving-implementation.md), [inventory](./capital-inventory.md),
  [experiments](./experiments.md), [supplying side](./supplying-side.md),
  [orchestration](./orchestration.md), [remediation practices](./remediation-practices.md).
- **Experiment and trace records:** [X-A](./evidence/x-a-record.md), [X-B](./evidence/x-b-record.md),
  [X-D](./evidence/x-d-record.md), [state, Events and recovery](./evidence/trace-state-events-recovery.md),
  [recorded use](./evidence/recorded-use.md).
- **Wayfinder:** [operational coordination](../../architecture/domain/operational-coordination.md)
  (D8, Decided); [evolutionary assessment](../../handbook/evolutionary-assessment.md);
  [agreed design of 17 December](../../context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md);
  [ADR-0008](../../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md)
  (Proposed); [ADR-0007](../../adr/0007-core-executes-work-and-consumes-established-governance.md) (Accepted);
  [roadmap, section 8](../../plans/roadmap.md#8-a-future-undertaking-definition-driven-transition-execution);
  [roadmap, Crossroads](../../plans/roadmap.md#operation-crossroads-the-yardstick-first).
- **Core** at `e7ad884e81fc68688d7131fc9a81c4669f154c2f`, evidence and not intent:
  [`status/transition_pipeline.py::prepare_transition`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/status/transition_pipeline.py)
  and its callers.
