---
title: Operation Hidden Treasure
description: Executive debrief and index of the capability assessment of the existing Spec Kitty ecosystem and the critical review of Wayfinder's intended architecture.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Context
kind: Hub
tags: [research, hidden-treasure, capability-assessment, evolutionary-assessment, executive-debrief]
related:
  - research
  - context/architect-direction-2026-12-11-hidden-treasure
  - research/untangled-kitty/untangled-kitty-reconciliation
  - handbook/evolutionary-assessment
  - plans/research-programme
---

# Operation Hidden Treasure

> [!WARNING]
> **Research evidence and recommendations. Not guidance, not architecture,
> not a decision.** This is the record of an investigation commissioned by
> the Architect on 11 December 2026
> ([commission](../../context/architect-direction-2026-12-11-hidden-treasure.md)).
> It assesses the existing ecosystem at pinned revisions and reviews
> Wayfinder's own reference. Nothing here is ratified. Recommendations stay
> recommendations until the Architect decides. Code in other repositories is
> cited as **evidence**, never as intended architecture. Implementation
> facts are true of the pinned revisions on the stated date and may not hold
> later.

This page is the executive debrief (deliverable A) and the index.

## The question

How can the existing Spec Kitty ecosystem contribute to realising
Wayfinder's intended architecture: what is worth carrying forward, where do
current arrangements compromise it, and where should the intended
architecture itself be reconsidered?

Two working hypotheses were under test, neither assumed:

1. Substantial intellectual and engineering capital exists, with some of its
   utility obscured by implementation entanglement and accumulated
   adaptations.
2. The direction emerging from Wayfinder and the remediation direction
   emerging from Operation Legacy may converge.

## Answer in brief

- **The capital is real, and most of it is not hidden.** It is knowledge and
  guarantees, stated in the components' own decision records. Tests for
  them exist; most were not run by this investigation. What is missing is
  more often a decision about the arrangement that carries them than their
  discovery. Earlier research found that most guarantees that broke had not
  been written down before the incident [H].
- **In Core, the capabilities that work best tend to own one guarantee and
  not to care where files live.** The Core line reads [I] most of Core's
  fragmented or entangled capabilities as tied to workspace shape and to
  coordination records living on the branches that carry the product. There
  are exceptions on both sides.
- **Three things are absent and cannot be reached by simplification:** any
  representation of who may decide; shared work semantics between directly
  invoked and coordinated work; and an Objective above a Mission. Direct
  operations outnumber Missions in Core's own records and carry none of the
  semantics the Mission machinery protects.
- **A fourth category is neither treasure nor waste:** designs that are
  built, tested and run by nothing (the Charter service, parts of Kitty
  Events, a glossary integrity gate). They are unrealised, not obscured.
- **Wayfinder's direction of 11 December is judged largely sound [I]. Its
  reference is not yet usable as one target.** An earlier solution-space
  layer contradicts the direction and is unreconciled; the review argues
  [I, untested] that four guarantees cannot be established as worded where
  destinations are distributed; no guarantee names who owes it; and the
  volume of the reference is out of proportion to what is decided.
- **Convergence with remediation is partial: real in the assurance estate,
  not under way in the product core.** It is also visible at the edges of
  the migration mechanism. In placement, topology and resolution, fixes
  accumulate in the current shape, and the simplifications that would change
  the shape were declined or escalated [H, relayed]. Two of those declines
  defended a boundary the intended architecture wants.

## Baseline

| Subject | Repository | Revision examined | Date of revision |
|---|---|---|---|
| Architectural reference | `open-kitty/wayfinder` | `a9d6475` | 2026-12-11 |
| Spec Kitty Core | `open-kitty/spec-kitty` | `b7b31eceeb1a84342a4707726191bd95f5b69356` (4.0.0rc9 line) | 2026-12-11 |
| Kitty Events | `open-kitty/spec-kitty-events` | `86df42496c945afbc9cf9c55063edcb431db72ed` | 2026-12-10 |
| Charter | `open-kitty/spec-kitty-charter` | `3c2d7f6a6e7f6c8757601fc64f15a26921a82d8c` | 2026-12-11 |
| Reusable governance, profile, skill and Mission Type assets | `open-kitty/open-packs` | `f3349a75a4c345549d981d55514cd5baa2a82f6c`; and the packs Core pins and runs (built-in `a79c36318b7a`, internal `ecda7b00c789`) | 2026-12-10 |
| Comparison pin | Core `7b376ae019` | [Operation Switchyard](../operation-switchyard.md)'s pin | 2026-12-10 |

Core's two pins are 33 commits and one day apart. Every file that carries
Switchyard's structural findings is byte-identical between them, so those
findings are current for structure at this pin
([remediation](./remediation-relationship.md)). Hosted services and other
clients of these components were not inspectable.

## How the investigation was organised

Five lines of inquiry, each a separately briefed agent session started by
one coordinating session:

| Line | Read | Briefed not to read | Page |
|---|---|---|---|
| Architecture review | Wayfinder only | Any implementation | [Architectural review](./architectural-review.md) |
| Core capabilities | Core only | Wayfinder | [Existing capabilities in Core](./existing-capabilities-core.md) |
| Governance, events and packs | Charter, Events, open packs, Core's in-tree charter | Wayfinder | [Existing governance, events and pack capabilities](./existing-capabilities-governance-and-events.md) |
| Operational behaviour | The real CLI in throwaway repositories | — | [Operational evidence](./operational-evidence.md) |
| Remediation | Switchyard's synthesis, earlier research, Core's history between the pins | Wayfinder's domain architecture | [Remediation and its relationship to the research](./remediation-relationship.md) |

The synthesis is on three pages:
[capability assessment](./capability-assessment.md),
[evolutionary options](./evolutionary-options.md) and
[architectural feedback](./architectural-feedback.md).

**Against anchoring.** The architecture reviewer was briefed to see no
implementation findings. The two capability lines were briefed not to read
Wayfinder, so their maps should follow what the code does. The separation
rests on the briefs and the sessions' own reports; it was not enforced or
verified. Each brief stated both hypotheses as unproven and
asked for counter-evidence and for adequate, stable things with the same
effort as for defects.

**Independence, stated plainly.** The lines are not independent
corroboration of one another or of the earlier research. They share a
commissioning context, a coordinating session and several sources. Where two
lines reached the same reading without sharing material, the page says so;
that is weaker than independent replication. No person took part in the
analysis.

**Evidence labels**, used on every page: [O] observed at the pin, including counts measured at the pin, [X]
reproduced by execution, [H] historical evidence, [R] relayed and not
re-verified, [I] interpretation, [?] hypothesis, [Rec] recommendation.
Authorised decisions are quoted from their source records and are never
inferred.

## Most consequential findings

1. **In Core, adequacy tends to go with indifference to placement.**
   Transition legality, replayable history, the commit primitive, the Op
   trail and the kernel are adequate and do not depend on where files live
   [O]. Placement, the status source, incorporation, attempts and
   decomposition are fragmented or entangled, and each touches workspace
   shape [O]. The pattern is the Core line's reading [I], with exceptions:
   decisions, Mission Type definition, `doctor` and migrations are
   fragmented or entangled without being placement-bound, and rollback and
   the destructive guard are adequate while being specific to git.
2. **History works on real records.** Replaying 860 committed logs (58,935
   rows) produced no errors; of 821 with a committed snapshot, one lane
   differed [X]. That is consistent with sufficiency for recorded lane
   state. It is a self-consistency check, not independent correctness: the
   snapshots were written by the same reducer family. Precedence of the log
   is a design rule [O]. Completeness and gap detection are not
   established.
3. **Direct operations outnumber Missions and share no work semantics with
   them.** 4,045 Op records against 864 Missions in Core's own records;
   none of 4,032 started Ops carries a Mission or Work Package reference,
   though the record model permits one [O]. An Op has no review, dependency
   or acceptance [O]. Reading this as "direct work is the main path" is
   interpretation [I]: it is one repository, the tool building itself;
   Missions hold 31,925 lane transitions; a per-step record written by
   `next` does carry the references; and the code does not say whether
   light Ops are intended.
4. **Authority is absent; identity is asserted.** Reviewer independence
   compares caller-supplied strings. Approval, acceptance, decision
   resolution and governance activation record an asserted name or nothing.
   The code keeps technical permission apart from authority and has only the
   first. [O][X]
5. **Guards are overridden often, and the override is itself well designed.**
   13.4% of 31,925 lane transitions were forced, falling from 19% to 7%
   over seven months. A force needs an actor and a reason and cannot waive a
   review reference [O]. That the rate shows the guard set does not match
   practice, and that the mechanism is a worked model of bounded, recorded
   exception, are readings [I]. The Core line also reads the rate as
   evidence against the first hypothesis.
6. **Incorporation holds the most valuable guarantees in the most expensive
   arrangement.** An approval names the commit review saw; gate, then mutate,
   with rollback. It spans 64 modules [O]. The Core line reads [I] the
   coupling of its steps in one command as following from the status record
   living in the trees being merged. A second executor behind the external
   API has no rollback [O].
7. **Governance resolution exists and does not narrow by default.** A fresh
   project receives 35 of 38 directives for `implement` where the graph
   scopes 12. The running governance engine is Core's in-tree Python; the
   Charter service is on no Core runtime path and differs from it in 111
   recorded ways; open packs has moved to a shape Core refuses. [X][O]
8. **Grouping by mechanism recurs, and hurts only under one condition.** It
   is found in migrations, `doctor`, `meta.json`, pack artefact kinds and
   directives. It is harmless or helpful in the relation graph, the pin
   shape and one event vocabulary. The kernel is the counterexample: it is
   grouped by guarantee. The harm appears where *one rule
   about lifetime, authority or mutability is applied to the whole group*.
   [O][I]
9. **Wayfinder has two targets.** The solution-space pages of late November
   prescribe a state-machine interpreter, event-mediated execution and
   event-derived state. The direction of 11 December says not to assume any
   of them. An accepted decision record has Core adapt to an Events contract
   the reference has not yet described. [O]
10. **Bounded simplification stops at a diverged pair.** Remediation
    reliably removes what has no consumer and converges duplicates inside a
    module [O]. The duplicates whose two members had acquired different
    meanings were declined or escalated [H, relayed; I]. Two declines were
    correct by the intended architecture, so a decline is not uniformly
    evidence of entrenchment.

Eight executed probes add four things
([operational evidence](./operational-evidence.md)), each [X] on one
topology, one clone and no remote:

11. **The log wins over the snapshot, and nothing in the tool detects a
    shortened log.** A falsified snapshot is repaired silently. A deleted
    event or truncated tail passes validation once the snapshot is rebuilt.
    Git history is the only witness to completeness.
12. **Failed landings roll back cleanly; a landing killed mid-way recovers
    by rollback and redo**, after a stale lock is removed by hand.
13. **Enforcement is concentrated at landing.** Reviewer independence, a
    dependency on a cancelled package, a destroyed lane and an out-of-scope
    edit were all caught there and not earlier. One out-of-scope edit,
    carried by a reviewed conflict resolution, landed over the owning
    package's approved change while that package stayed `done`.
14. **Governance is resolved live and not recorded.** Adopting a charter
    mid-Mission changed routing, blocked resumption of in-progress work and
    tripled a prompt. Nothing records which governance applied to past work.

No probe lost or corrupted data through a crash or a failed landing. One
reviewed change was overwritten silently by an out-of-scope edit that landed
through a reviewed conflict resolution (F7). The machinery that looks heavy
(approval stamps, review windows, reconciliation) each did specific,
observable work.

## Capital worth carrying forward

The value is stated as knowledge or guarantee first. Where the
implementation is also worth keeping, the table says so.

| Capital | Value lies in | Evidence |
|---|---|---|
| Intended work is distinct from an attempt; recovery never advances past "in progress" and acts as a named system actor | Knowledge | `CC-06` |
| A lane state machine with one owner; a pure preparation step; a force contract; terminal, acceptable and provenance as separate predicates | Knowledge (the lane set is a reference configuration) and implementation | `CC-04` |
| Append-only history, deterministic fold, derived snapshot, reads that do not write | Both; real records replay | `CC-14`, `E-01` |
| An approval names the commit review saw | Knowledge | `CC-19` |
| Proof obligations before destruction, stated as numbered obligations with the callers they bind | Knowledge; implementation for one caller | `CC-16` |
| Exact-path commit to a declared destination; compare-and-swap rollback from a pre-mutation record | Both | `CC-18` |
| One pure decision for protected destinations, with capability as an explicit parameter | Both | `CC-13` |
| The Op record: one immutable file per act | Both; heavy real use | `CC-02` |
| Refuse, name the code, name the remedy; a printed recovery must run as printed | Knowledge (a collaboration convention) | `CC-25` |
| Callers name an artefact kind, never a path | Knowledge | `CC-17` |
| A decision as a durable, addressable record that blocks until answered | Knowledge | `CC-12` |
| Pack pins with two digests and refusal; authored descriptor apart from generated manifest; typed relation graph; layered composition that may tighten and not relax | Both for pins, descriptor and graph. Knowledge for layered composition, which exists in two override models | `G-01`, `G-02`, `G-03` |
| The agent profile model and its hashed projection into tool-native agents | Both | `G-12`, `G-13` |
| The Events diary contract, fixtures and compatibility record; three durability classes by purpose and lifetime | Both | `E-01`, `E-02`, `E-12` |
| The kernel: one lock door, atomic write, clock | Both | `CC-24` |
| Decision records that state guarantees as numbered obligations with residuals; self-critical current-state maps | Knowledge | `CC-26` |
| Architectural tests with shrink-only allowlists and planted-violation arms | Method. Each test needs sorting into "guards a guarantee" or "guards an arrangement" before reuse | `CC-26` |

Counterexamples to a broad-deterioration reading: the kernel, the
transition pipeline, the event log and reducer, the migration ledger as the
authority for what has run, and topology settled once. The Legacy
researcher adds, as judgement [R], a refusal culture that since
mid-November has chosen precondition and refusal over added behaviour; the
remediation line could neither confirm nor contradict that in its one-day
window. In earlier review rounds most corrections reduced findings and some
were raised. The lifetime hypothesis explains three of sixteen incident
rows, partly explains three and does not explain seven [H].

## Gaps and boundary problems

| Kind | What |
|---|---|
| **Absent** | Decision authority and verified identity. Shared work semantics across arrangements. Elaborating direct work into coordinated work. Objective and fulfilment. Reconstructing the governance that applied to past work. Event distribution to any other consumer within the four repositories. |
| **Not qualified** | Reviewer independence. Continued availability beyond one removal path. Governance narrowing by default. One shipped step-contract review gate is fail-open. Completeness and gap detection in history. |
| **Fragmented** | Placement and the status source (about forty resolvers by Switchyard's count [H], three read doors). Attempts (three stores). Decisions (two logs). Mission Type definition (eight surfaces and a table in code). Profile selection (four mechanisms). Ordering (five keys). |
| **Entangled** | Incorporation. Decomposition with topology settlement. The external orchestrator contract with internal payloads. `doctor`. Migrations. The charter activation package. |
| **Genuine boundary conflicts** | Placement determining domain semantics (which place is Coordination varies by topology). Coordination decisions inside execution mechanics (decomposition settles workspace shape). Lifetimes coupled through one carrier (lane branch, coordination branch, migration). A second landing executor with weaker guarantees. |
| **Harmless similarities** | One log with fifteen row kinds (mostly harmless today; a stated latent risk). One directory per Mission. One events package. One relation graph. Protection policy inside the commit primitive. |

Detail and evidence: [capability assessment](./capability-assessment.md).

## Challenges to Wayfinder's intended architecture

What the review judges sound [I] and worth keeping: the Undertaking
independent of its
arrangement; intended work distinct from an attempt; the non-inference chain
I-01 to I-07; guidance, obligation, authority, discretion, permission and
enforcement kept apart; proportionate traceability stated as information;
the rule that semantic independence does not require mechanical separation;
refusal and intelligible partial success in place of a promised
transaction.

What warrants reconsideration, in order of consequence:

1. Two unreconciled layers; say which leads.
2. Four guarantees that the review argues [I, untested] cannot be
   established as worded where destinations are distributed.
3. No guarantee has an obligor. Core's own decision records show a form
   that does.
4. An accepted decision record that points at an undescribed contract.
5. Retirement, recovery and custody of results have no place, though the
   incidents and the existing capability concentrate there.
6. "Events" and "Charter" each combine responsibilities with different
   authority and lifetime.
7. About a third of the named distinctions change nothing an actor does,
   by the review's test [I].
8. Historical assumptions survive in general form: Mission as structure,
   and a branch triple as three universal placement roles.
9. Roughly nine of seventy open questions are consequential, by the
   review's judgement; it read six of the seventy entries in full.

Each has alternatives and trade-offs on the
[architectural review](./architectural-review.md); what the investigation
returns to the reference is on
[architectural feedback](./architectural-feedback.md).

## The working hypotheses

**Hypothesis 1: capital exists, obscured by entanglement.**

| | Evidence |
|---|---|
| Supports | Of eight candidate invariants, three are kept apart by existing mechanisms and two partly, by this synthesis's reading [I]; the invariants were largely abstracted from this implementation, which weakens them as an independent test. Named guarantees and reproductions exist for the hardest properties. Action-scoped governance exists and is masked by a default. Mission Type knowledge is spread over eight surfaces. |
| Contradicts | Much of the capital is not obscured: it is documented, cited and tested, and Core's own documents name most of the entanglements. Where utility is missing, the shown cause is more often a default or a missing connection than entanglement. A large part of the visible capital is unrealised. Some adaptations *are* the capital: an earlier assessment found 7 of 36 proposed removals would bring back a recorded failure [H]. The override rate suggests the guards are not adequate as they stand. Earlier research found that most guarantees that broke had not been written down before the incident, and that two of three incident families need no entanglement [H]. The destructive guard was read, not reproduced; landing rollback was exercised on one repository without a remote (P-6). |
| Alternative explanation | Duplication ahead of adoption (two charters, three lane machines, five orders) is a different condition from calcification, and calls for deciding which copy is the record. |

**Reading [I].** Half right. Capital: yes. Obscured: less than supposed.
The better statement is that the capital is *bound to one arrangement* and
that the things most needed next are absent, not buried.

**Hypothesis 2: Wayfinder's direction and remediation may converge.**

| | Evidence |
|---|---|
| Supports | Gates judged by purpose and proxies retired, at scale. The ledger, not a version label, as upgrade authority. First install separated from refresh. Two declined simplifications defended the boundary between resolving and authorising. Fixes leave reproductions and named guarantees that carry forward. Charter's recent decision records adopt the Architect's direction and draw responsibility lines that would let Core shrink. Wayfinder's own desiderata (D-01, D-12, no prescribed saga) point the same way. |
| Contradicts | No file carrying the role, topology or resolver structure changed. The upgrade floor, where the lifetimes finding was stated, is being implemented on an unmerged branch without regrouping. The Legacy researcher judges that per-topology mechanisms keep growing [R]. Wayfinder's own solution layer is more machinery, not less. With the consequential questions open there is no single target to converge on. The shared vocabulary comes from one authority, so agreement in words is not independent evidence. |

**Reading [I].** Partial: real in the assurance estate, not under way in
the product core. There it waits on decisions that bounded simplification
cannot make.

## Recommended next architectural decisions

In the order that most unblocks the others. All are the Architect's.

1. **Which layer leads** where the pages of late November and the direction
   of 11 December differ. Until then the reference gives opposite verdicts.
2. **Which copy is the record** for each meaning held more than once: lane
   machine, Mission Type, ordering, activation, override permission. Five
   decisions, no code. The review reads ADR-0004's target as not yet
   described; applying the record would seem to need it.
3. **The floor for work under any arrangement.** The evidence offers a
   candidate found in practice: identity, actor, start, ending with outcome,
   governance context.
4. **Atomicity or separation for coordination records.** Co-location buys
   one commit for contribution and record. Separation buys clean review and
   real placement roles. Switchyard's AD-1 to AD-4 are the same decision
   seen from the code.
5. **Who answers for an Undertaking and who may accept a result**, at least
   as a default.
6. **Whether the existing guarantees should be named in Wayfinder**, as a
   short optional illustration.

None of these waits on the release work, and none asks it to wait.
Options, slices and dependencies:
[evolutionary options](./evolutionary-options.md).

## Sources reviewed and sources not available

| Source | Use |
|---|---|
| Wayfinder at `a9d6475`, including the [Untangled Kitty reconciliation](../untangled-kitty/untangled-kitty-reconciliation.md) and the [acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md) | The reference under review and the expectations used as probes |
| [Operation Switchyard](../operation-switchyard.md) and its synthesis in the version of 11 December | Historical evidence; structure re-checked and found current |
| [Operation Independent Lives](../independent-lives/README.md), [Operation Crime Scene](../crime-scene/README.md), [architectural coherence](../architectural-coherence/README.md) | Historical evidence, read at synthesis and corrections level |
| Operation Legacy, levels L0 to L2 | **Relayed** by the Legacy researcher as a summary with its standing; the reports themselves are not held in this repository and were not read |
| Current Decalcification and release-candidate work | Read from Core's history between the pins and from unmerged branch heads; statuses of open pull requests are relayed |
| Operation Cartography | Read only as carried by Wayfinder's own pages; no separate material was available |
| Operation Excavation | **Not available.** No report was located by this or any earlier investigation |
| Core's history before May 2026; telemetry or download data; organisation rulesets; hosted services | **Not available** |

## Limits

- One day of implementation evidence and four days of history for anything
  described as a trend.
- Record statistics describe one repository: the tool building itself.
- The capability lines read landing, rollback and the destructive guard and
  did not exercise them. The destructive guard was read, not reproduced;
  landing rollback was exercised on one repository without a remote (P-6).
  The probe line exercised a small number of paths.
- Charter's Java source, model routing, pack content quality and concurrent
  agents were not examined.
- The record does not report coordination with the dispatcher (commission
  §15) beyond relayed rulings.
- Class and verdict assignments are judgements. The pages give the evidence
  so that a reader can disagree.
- The investigation changed no code, opened nothing in any other repository
  and asked no active work to change.
- Seventeen journeys and eighty-five criteria were available. Seven journeys
  were read against the evidence. That is deliberate: the commission asks for representative
  probes, not coverage.

## Pages

| Deliverable | Page |
|---|---|
| A. Executive debrief | This page |
| B. Architectural review | [Architectural review of Wayfinder](./architectural-review.md) |
| C. Capability assessment | [Capability assessment](./capability-assessment.md), with [Core](./existing-capabilities-core.md) and [governance, events and packs](./existing-capabilities-governance-and-events.md) |
| D. Representative operational evidence | [Operational evidence](./operational-evidence.md) |
| E. Evolutionary options | [Evolutionary options](./evolutionary-options.md), with [remediation and its relationship to the research](./remediation-relationship.md) |
| F. Architectural feedback | [Architectural feedback](./architectural-feedback.md) |
| G. Diagrams | Inline, where they aid understanding: capability groups (assessment); slice dependencies and the remediation relationship (options); the pin chain (governance and events); the convergence reading (remediation); executed traces (operational evidence). No diagram was drawn for "Material responsibility and boundary conflicts" (§14G), because none was judged to aid understanding |
