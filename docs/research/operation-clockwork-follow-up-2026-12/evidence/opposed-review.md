---
okf_version: "0.2"
title: "Clockwork follow-up, evidence: the opposed review of the draft"
description: "The record of a reviewer briefed to argue against the draft's conclusions, with its dissent. Written against commit 85b5a7f. Evidence."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, clockwork, review, dissent]
related:
  - research/operation-clockwork-follow-up-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the Operation
> Clockwork follow-up research session: the opposed reviewer (a general-purpose delegate briefed to oppose; it reviewed the draft at commit `85b5a7f`, before the pages were revised), 22 December 2026. Its text is unchanged
> unless this note says otherwise; the front matter and this note are added. The delegate was
> started by the session's lead with a written brief. It shares the lead's harness, model
> family and brief, not its context or conclusions. It is not independent corroboration,
> and nothing in it is decided.
>
> Paths that begin `/tmp/claude-0/s/948274972839/scratchpad/` are the research session's
> scratch space, which no longer exists. What was kept from it is under
> [probes](../probes/README.txt): `trials/wp/` as `probes/journeys-work-packages/`,
> `trials/nw/` as `probes/journeys-without-work-packages/`, `trials/lead/` as
> `probes/lead/`, `trials/composition/` as `probes/composition/`, `phase2/l3-probes/` as
> `probes/events/`, `phase2/census/` as `probes/census/`; transcripts and outputs are in
> an archive there. The `recovery/` digests of existing Wayfinder pages were not kept:
> the pages themselves are the record. Paths that begin `/home/user/` are the session's
> read-only checkouts of the repositories, at the revisions each record names.

# Opposed review: Operation Clockwork, follow-up (draft at Wayfinder `85b5a7f`)

22 December 2026.

**Who wrote this, and what it is worth.** I was started and briefed by the research
session's lead. I run on the same harness and model family as the lead and its delegates,
in a separate context, and I was briefed to oppose. This is not independent corroboration,
and it is not balanced: I looked for what a sceptical Architect would attack. Every
objection cites a file and line, a transcript or a Wayfinder record. I edited no file in
any repository. Where I checked something by reading and did not run it, I say so.

**Path conventions.** `REC/` is `/home/user/wayfinder/docs/research/operation-clockwork-follow-up-2026-12/`.
`WF/` is `/home/user/wayfinder/docs/`. `CORE/` is `/home/user/open-kitty/spec-kitty/` at
`fc3e5231`. `CHARTER/` is `/home/user/open-kitty/spec-kitty-charter/` at `203b78a4`.
`XR/` is `WF/research/operation-crossroads-2026-12/`. `SCR/` is
`/tmp/claude-0/s/948274972839/scratchpad/`.

**What I could not check.** Core's tracker is closed to this session too (REST and GraphQL
both refused), so I could not test "no tracked fix found". I ran no probe of my own; I read
code, transcripts and records.

---

## Part 1. Objections, ranked

### 1. Stage 1 ("accept a supplied lifecycle only when it equals the lifecycle Core executes") is a compensating mechanism that makes the incumbent the oracle for authored definitions

**Claim attacked.** `REC/options-and-sequencing.md:154` (stage 1), `:160-166` ("the smallest
change that makes the provider's capability and its consumer meet"), and question A4 (`:186`).

**Counter-evidence.**

- *Direction against synchronised copies and compensating machinery.* Event Horizon D-6:
  "'One source for the transition table' by generating synchronised copies is rejected as
  the direction"; D-7: "Avoid introducing additional lifecycle-specific rules or
  compensating machinery that would further entrench the existing responsibility
  allocation" (`WF/plans/open-decisions.md:166-171`). The agreed design rules out
  "generated duplicate state machines" and a "permanent compatibility validator"
  (`WF/architecture/domain/operational-coordination.md:176-181`). Stage 1 keeps two
  statements of the lifecycle (the pack file and Core's eleven state classes) and adds an
  equality gate between them. The ruling's elaboration for this very work says: "Prefer
  recovering existing useful capabilities to building new compensating machinery"
  (`WF/context/architect-ruling-2026-12-22-lifecycle-outcomes-and-executable-capabilities.md:205-207`).
  The engineering directive: "Before introducing a compensating mechanism, investigate
  whether the generating constraint can be removed, simplified or relocated. Prefer a
  single authoritative representation of a rule where practical" (`CORE/CLAUDE.md:60-62`).
  The record concedes the point in one clause and moves on: "Its cost is that it adds a
  comparison that stage 2 removes" (`REC/options-and-sequencing.md:164-165`).
- *It inverts who adapts.* "Core and other consumers adapt to the supported, published
  Charter contract" (Keystone D1, `WF/plans/open-decisions.md:1844-1849`). "State
  vocabulary belongs to the authored lifecycle definition"
  (`operational-coordination.md:165-167`). The Operator's clarification: "ensure that
  current Core does not accidentally take over the successor design"
  (`WF/context/architect-handover-2026-12-20-keystone-clockwork.md:205`). Stage 1 lists as
  a prerequisite "the file reconciled with the machine (it has no `genesis` edges and names
  no guard on five guarded edges)" (`REC/options-and-sequencing.md:154`). That is Open
  Packs rewriting its definition until it equals the incumbent's code, including
  `genesis`, which Events itself calls "a producer-side state only"
  (Events 12.0.0 `status.py:239-243`). The handover says the opposite of Open Packs: it
  "is not required to reproduce every old guarantee"
  (`WF/context/architect-disposition-2026-12-22-crossroads.md:128`).
- *It leaves "absence means a default" in place while refusing everything else.* Charter
  ADR-0089 decision 2: "Absent means the mission has no work-package lifecycle. It does not
  mean a default lifecycle ... A client's built-in machine is an interim arrangement of
  that client" (`CHARTER/docs/adr/0089-...md:114-117`). No Mission Type references the
  lifecycle file today (`REC/receiving-seam.md:217`). After stage 1 a type that names no
  lifecycle and has a step `implement` still gets Core's machine by default, a type that
  names the incumbent's gets it by equality, and a type that names any other is refused.
  The record does not say what stage 1 does with absence.
- *It is a comparative experiment built into the product.* The record's own reason: it
  "turns the first qualifying journey with a lifecycle into a comparison of two statements
  of the same method" (`REC/options-and-sequencing.md:162-164`). Q2 as relayed: "No second
  executor, further comparative experimentation or parallel product programme"
  (`architect-disposition-2026-12-22-crossroads.md:114`). Crossroads already proposed this
  comparison as authored-material work, checked against tests and a table, not as a gate in
  Core (`XR/comparison.md:735-737`, "The control, stated ... This is experiment Q1").
- *It is internally inconsistent on guards.* The file names guards on 10 edges; Core checks
  15; `review-ref` and `review-approved` "each name different checks on different edges in
  Core" (`REC/receiving-seam.md:210-216`). Either equality ignores guards, and then Core
  records a definition stating 10 guards while applying 15, which is exactly the harm S1 is
  pressed against ("definitions that look complete and are not",
  `REC/options-and-sequencing.md:86-88`); or equality covers guards, which needs the inline
  guards addressable by name, which is S7, which the record puts in stage 2 (`:155`). The
  sentence "Core executes exactly the lifecycle it accepted" (`:161-162`) is not shown for
  either reading.
- *It is not shown to be smaller than stage 2.* Stage 1 already needs everything stage 2
  needs from outside: a released read, a pack reference, the reconciled file and decision
  A1 (`:154`). On top it needs a comparator and a canonical statement of Core's machine
  that stage 2 deletes. The only measured datum the record cites for interpretation is
  Crossroads' spike: one validation site, 19 hunks (`:129-130`). I do not treat that count
  as a threshold (the handover forbids it, `architect-disposition-2026-12-22-crossroads.md:105`),
  but the record offers no evidence at all that the comparator is the smaller work.
- *It is design around a contract that does not exist.* The commission: "connect the
  provider capability and its consumer, then establish utility rather than design around a
  speculative contract" (`REC/commission.md:88-90`). The read stage 1 consumes is "only on
  the unmerged branch `wp04/lifecycle-reads`" with a snapshot contract
  (`REC/receiving-seam.md:42`). The handover orders Core's receiving investigation after
  "a usable supplying contract" (`architect-disposition-2026-12-22-crossroads.md:128`).

**What I would have the record say.** Drop stage 1 as a stage and drop A4. Keep one
sentence that is supported: Core refusing a lifecycle it does not execute is the loader's
existing rule and is what ADR-0089 decision 11 asks of an executor ("fails closed there",
`CHARTER/docs/adr/0089-...md:213-215`). List the equality check, if at all, as an option
considered and its cost: a second representation, a pack bent to the incumbent, an
unresolved guard comparison. State that the first consumption cannot be sequenced until a
released read exists.

### 2. The record pre-selects retention and the in-place route, against its commission, and its "generic today" inventory fails its own definition

**Claims attacked.** "What is missing is larger than what is wrong" (`REC/README.md:114-119`).
"What can remain unchanged" (`REC/options-and-sequencing.md:56-68`). "Reconstruction is
warranted where adaptation has nothing to adapt" and "The work-package machine itself is a
candidate for adaptation first" (`:113`, `:127`). "Generic today" (`REC/responsibility-map.md:109-115`).

**Counter-evidence.**

- *The commission.* "Do not select replacement or retention in advance" (`REC/commission.md:88`).
  Step 4 of the decided sequencing puts the choice after real undertakings qualify the
  composition (`:215-220`). No trial in which Core receives a lifecycle could run
  (`REC/README.md:141-142`). Q1 as relayed: "Do not choose adaptation versus selective
  reconstruction prematurely" (`architect-disposition-2026-12-22-crossroads.md:113`).
- *The definition does the selecting.* If reconstruction applies only "where adaptation has
  nothing to adapt", every existing part is assigned to adaptation by definition. Q1 says
  "selective reconstruction where justified", not "where nothing exists".
- *Stages 2 to 4 are one of Crossroads' two routes.* "The edge decision ... come[s] from the
  recorded lifecycle; the machine's table goes", then readers converted
  (`REC/options-and-sequencing.md:155-157`). That is Crossroads' "In place. Convert the
  incumbent at the move door, and delete as content moves out", which Crossroads left for
  the Architect "on criteria fixed beforehand by someone who is not an advocate" and said
  "Neither experiment tried" (`XR/comparison.md:761-771`). The record presents it as "a
  candidate sequence" with no mention that the other route exists.
- *"Generic today" against the map's own definition, "would work unchanged for any
  definition"* (`REC/responsibility-map.md:38-39`):
  - The step planner. It turns the definition into "a strict sequence"; it has "no slot for
    an event, a guard, a back edge or an end" (`REC/receiving-seam.md:240`;
    `REC/evidence/receiving-seam.md:542`, "generic, linear only"). The ruling's own
    illustration has a declared rework edge, and its elaboration asks to "Exercise
    unfamiliar graphs, branches, rework and guard refusal"
    (`architect-ruling-2026-12-22-...md:117`, `:205-206`). The same record lists
    "Progression of an undertaking as a graph with guards" under reconstruction
    (`REC/options-and-sequencing.md:119`). The planner cannot be both. Its map row is
    marked C, carried from Crossroads and not re-read (`REC/responsibility-map.md:84`).
  - The frozen record. It holds "only files the definition names"; a lifecycle, its guards
    and assets have "no place in the record and no digest coverage", and the digest is
    compared with nothing (`REC/receiving-seam.md:113-117`, `:139`).
  - The closed-world loader. It refuses the lifecycle keys by name
    (`CORE/src/runtime/next/mission_definition.py:20-26`).
  - The one write door. For other state names it refuses at three points
    (`REC/evidence/events-necessity.md:117-122`, W2 to W4, W8), and under clock skew it
    returns success for a move that does not apply (`SCR/phase2/l3-probes/p4_core_door_skew.events12.txt`,
    case B). The record lists "the write door, the locked append and the read-back" as able
    to remain unchanged (`REC/options-and-sequencing.md:60`) on the same pages that class
    that behaviour a demonstrated defect (`REC/events-coupling.md:267`).
  - The landing's git safety. Generic "for any landing of reviewed commits", which is
    software delivery; `consolidate` refuses a Mission without work packages for a missing
    `lanes.json` (`REC/journeys.md:165-167`).
  - The blocking-output check. It let a four-step type reach terminal "with no work done and
    no file written" (`REC/journeys.md:154`). Generic, and vacuous; the ruling's elaboration
    warns that existence "is evidence of existence, not adequacy"
    (`architect-ruling-2026-12-22-...md:181`).
  None of these was exercised with a lifecycle-bearing or non-linear definition, because
  none could be supplied. "Names no step" is what was shown. The commission warns against
  exactly this inference: "Do not ... make the success of one familiar journey evidence of
  generic configurability" (`REC/commission.md:209-211`).
- *"The parts both of Crossroads' advocates kept"* (`REC/options-and-sequencing.md:48-51`;
  `REC/responsibility-map.md:114-115`) is used as support. The handover: the advocates'
  agreement is "the lead's unconfirmed classification; not a mandate to retain 25
  implementations" (`architect-disposition-2026-12-22-crossroads.md:101`).
- *"Larger than what is wrong" has no measure and the record's own pages contradict it.*
  695 name-deciding occurrences in 129 files (`REC/responsibility-map.md:149-152`); ten
  hard-coded assumptions "that no record calls interim" (`:139-145`); three readers that
  disagree on whether an undertaking is over (`REC/journeys.md:197-201`); a run that records
  a step completed after issuing no prompt (`:156`); a digest checked by nothing; one
  boolean carrying five meanings (`REC/options-and-sequencing.md:118`). The sentence is
  framing, and the framing favours keeping the machine and adding to it.
- *"Each waits on a decision already listed as open"* (`REC/README.md:118-119`) is not true
  of every row. Trust for pack-supplied guards is decided in direction with a
  solution-design residue (`operational-coordination.md:509-513`).

**What I would have the record say.** Replace "generic today" by "contains no step, lane or
type literal; not exercised by any definition that departs from a linear step list".
Replace "can remain unchanged" by "not shown by this evidence to need change", and move the
planner, the record and the write door out of it. Drop "what is missing is larger than
what is wrong". Say that stages 2 to 4 are the in-place route, that the other route is not
assessed here, and that nothing run in this follow-up discriminates between them.

### 3. "Real and narrower in consequence" is produced by how the steps were drawn; on the record's own tables the hypothesis holds

**Claim attacked.** `REC/README.md:104-112`; `REC/events-coupling.md:87-98`, `:258-261`.

**Counter-evidence.**

- *Step A needs nothing from Events because it changes nothing Events sees.* It is the
  incumbent restated: the rows are today's rows. The delegate's verdict says as much: the
  refusals "are Core's", and "the parity oracle is a pinned Core commit, so Events' CI does
  not notice" (`REC/evidence/events-necessity.md:65`, `:376-379`). That is a tautology, not a
  narrowing.
- *Step A is not definition-driven in the sense already decided.* The agreed design: Events
  "records attributable outcomes and relevant context, including a reference to the
  executable definition. State names are open identifiers rather than a mandatory global
  lane enum" (`operational-coordination.md:145`). Step A delivers neither. And even under
  step A the delegate found that two edges the shipped file declares as ordinary `reset`
  edges are "written `force: true`" on 12.0.0, because the mark comes from Events' copy of
  the table (`REC/evidence/events-necessity.md:123`, W7, column S-a; `:390-391`). The page's
  row for A says only "Every Events point passes" (`REC/events-coupling.md:89`) and its
  compatibility row says "unaffected" four times (`:210`). The delegate's accommodation is
  left out.
- *Step B's "named restrictions" are Events changes by another name.* b1, b3 and b4 "sit in"
  Events; b3 and b4 are "Not in 13.0.0" (`REC/events-coupling.md:104-107`). The page's own
  compatibility row for B without a change: older readers "degrade: ordinary moves appear
  forced"; acceptance and consolidation "degrade: force discounts and slots misread"
  (`:211`). A step whose acceptance misreads claims and verdicts has not been shown usable.
  The README compresses this to "one with other edges needs none to be recorded"
  (`REC/README.md:105-106`); "to be recorded" carries the whole sentence.
- *The Core-only remedies are tied to Events anyway.* S8 "belongs with the Events 13
  question" (`REC/options-and-sequencing.md:83`). The slot remedy is stated as "the
  annotation seam exists" for claim and verdict (`:98`); the delegate showed it for the
  claim only ("Avoidable in Core for the claim", `REC/evidence/events-necessity.md:403`).
- *"Has it, unreleased" is thin ground.* Neutral continuity rests on 13.0.0, which is
  untagged and "still open to change under the same number" (`REC/events-coupling.md:204-206`).
- *Much of the page is prior.* Step C's refusal at decode, the inner fold accepting foreign
  names, and one foreign row blocking the Mission are Crossroads X-C
  (`XR/experiments.md:107-115`, `:143-147`, `:160-167`). The page marks the foreign-name
  fold "[Probe] [Lead]" as if new (`REC/events-coupling.md:185`). It also does not carry
  Crossroads' correction that the open fold "does not stand under Core's decisions as a
  whole" (`XR/experiments.md:169-183`).

**What I would have the record say.** "The hypothesis holds. The only step that needs
nothing from Events is a restatement of the incumbent that changes no recorded row, and
even it leaves two declared edges recorded as forced. Every step that changes recorded
behaviour needs an event-side change or accepts a misreading in Core's acceptance; both
properties the agreed design requires of the record (open state identifiers, a definition
reference) need one. One of the needed changes exists, unreleased." What is new is the
grading of which change each step forces and the bump class of each; say that, and no more.

### 4. S1, "the consequential detail" and stage 0: a projected failure with no instance, an existing protection ignored, design content denied, and a release condition in effect

**Claims attacked.** `REC/README.md:98-102`; `REC/receiving-seam.md:100-109`;
`REC/options-and-sequencing.md:76`, `:86-88`, `:153`.

**Counter-evidence.**

- *The premise is "a routine client bump and no other change". The one precedent is the
  opposite.* Core's adoption of rc.7 (`CORE` commit `eb876dbc`) touched 13 files: the seam,
  the loader, the pins, two guides, the changelog and tests, and carried the new member.
  The record cites that commit as the precedent for how a member is carried
  (`REC/receiving-seam.md:106-109`) and still headlines the case where nobody does it. The
  finding is "projected from source; not run" (`:104-105`).
- *An existing boundary already protects.* The exact-version handshake exists for this
  reason: a prerelease "can add or retire fields ... so reading it could record incomplete
  definitions silently" (`CORE/src/specify_cli/core/charter_provider.py:236-252`; commit
  `71aefaae`). Each adoption is therefore a deliberate, per-version act. Charter tells
  consumers: "Read every CHANGELOG section between your pin and the new one, `### Breaking`
  included, before you raise your pin" and lists a new response member under `### Breaking`
  (`CHARTER/docs/development/contract-consumers.md:143-146`). The governed qualification
  (Core issue 8410) sits behind both. The directive: "Do not introduce additional
  enforcement merely because an expectation exists. Establish whether an existing actor,
  mechanism or boundary already provides the necessary protection" (`CORE/CLAUDE.md:56-57`).
  The record does not weigh these before pressing S1.
- *"It has no design content" is wrong.* The governed door drops served members today: the
  envelope's `kind`, every `_links`, the skeletons' `sha256` and `size`, a step's
  `modelTier` (`REC/evidence/receiving-seam.md:222-240`). S1 as worded, "refuses ... a
  served member it does not carry", would refuse every governed create on the current
  composition. So S1 must decide which members count, whether to refuse or to state, and
  where a statement is recorded. That is design.
- *Tension with the contract's own posture.* Charter's clients are generated to tolerate
  additions: "a client generated today must read what a later 0.x minor adds"
  (`CHARTER/docs/guides/service-build.md:697-700`). A consumer that refuses on any unknown
  served member reverses that. The exact-version gate already makes Core strict by version;
  S1 would make it strict by member as well.
- *Stage 0 is a release condition in effect.* "Before the first lifecycle-bearing contract
  is adopted: S1" (`REC/options-and-sequencing.md:153`). The Architect ruled that lifecycle
  provision joins "Same RC as S1+S2 if ready"
  (`architect-disposition-2026-12-22-crossroads.md:153-155`), and that release candidate is
  the one relayed as the 4.0.0 qualifying composition (`WF/plans/roadmap.md:666-679`, "The
  composition", relayed and not yet on the issue). If the read is ready, the first
  lifecycle-bearing contract Core adopts is the 4.0.0 one, and "before" makes S1 a
  prerequisite of 4.0.0. With the refuse variant, governed create then fails on that
  composition unless Core also does stage 1. The record says twice that it adds no
  condition to 4.0.0 (`REC/README.md:127`; `REC/options-and-sequencing.md:253`) and does
  not draw this line. The commission allows evidence "for an explicit decision" only for a
  necessary event-related change (`REC/commission.md:255-257`); this is neither.

**What I would have the record say.** Take the item out of the short answer. State the
observation plainly: "the governed door writes named members only; at the one adoption so
far the new member was named in the same change". Relay it to the session that owns the
next contract adoption, which the Operator's instructions name as the channel
(`REC/commission.md:53`). Drop "the one the research would press" and "no design content".
If the lead keeps stage 0, say openly that it may bear on the 4.0.0 composition and put it
as a question, not as a stage.

### 5. Most questions for the Architect are already answered, already on the worklist, or solution design; "four are new" overstates

**Claim attacked.** `REC/README.md:183-187`; `REC/options-and-sequencing.md:175-201`.

| Question | Counter-evidence | Standing I would give it |
|---|---|---|
| B3, "Should a recorded fact name the definition and revision?" | **Decided.** Events records "attributable outcomes and relevant context, including a reference to the executable definition" (`operational-coordination.md:145`; `WF/plans/open-decisions.md:182-184`). How it is represented is "design work" (`operational-coordination.md:183-184`). Offering `policy_metadata` (`REC/options-and-sequencing.md:195`) is solution design, and the delegate filed it under ideas with "None is recommended" (`REC/evidence/events-necessity.md:524-531`) | Drop the question; keep the observation that no row carries one |
| B1, open the lane fields or a new record family | "State names are open identifiers" is decided. The representation is deferred to the future undertaking, "not left for anyone to settle piecemeal" (`open-decisions.md:205-208`, `:219`). Crossroads posed the same two forms and said "The form is for Events' owners" (`XR/comparison.md:743-745`). Q10 as relayed: "Investigate actual contract constraints when needed" | Keep the bump-class evidence, which is new; drop it as a question to the Architect |
| B2, when Core adopts 13.0.0 and whether it stops forcing | This is question 6 of the deferred entry, nearly word for word: "Is the trigger the move to Events 13, or also Core ceasing to force rejections?" (`open-decisions.md:1061-1063`). The Architect's selection was "Accept the interim risk ... No new work" (`:1032-1035`). "A deferred question is not an obligation in the meantime" (`:1023-1025`) | A pointer, not a question |
| A2, where completion is recorded and which reader is authoritative | "Not decided by any record yet: how work units come into being, and an undertaking's own completion" (`operational-coordination.md:372-376`); "Who owns step position", deferred (`open-decisions.md:1078-1101`); "What operational history is authoritative for" (`:1335-1360`). The record says it "adds evidence"; the README counts it among the four that are new | Evidence added to three existing entries |
| A3, does a live activation that drops a type stop the Mission | See objection 7: the behaviour is documented and follows existing direction; the observation is one run of one command | At most a case added to an entry; not "needs decoupling" |
| A1, the recorded form of a resolved definition | Partly answered in principle: ungoverned operation supplies "through the same executor boundary" and coordination "must obtain a sufficiently complete executable definition" (`operational-coordination.md:156-164`). Field names and representation are "left to solution design" (`:369-370`); Q5 as relayed: "Address when recording and adopting supplied definitions" (`architect-disposition-2026-12-22-crossroads.md:117`) | The resolved-against-authored observation is new and useful. As put, it asks the Architect for a file layout |
| A4, equality stage or interpret first | Created by the record's own stage 1; narrows Crossroads Q1, which was disposed as not to be chosen prematurely (`architect-disposition-2026-12-22-crossroads.md:113`) | Drop with stage 1 |
| C1, should 4.0.0 say so, "or is one of them to work?" | See below | Relay, not a question |

**C1 is a gate put as a question.** "Is one of them to work?" asks whether a non-software
type becomes a release requirement. The record answers itself in the next sentence by
quoting the Operator: such findings "must not commit us to repairing the incumbent"
(`REC/options-and-sequencing.md:201`; source `XR/commission.md:526`). The evidence is not
new: Crossroads recorded that `gathering` and `output` wait for rows "no command writes"
(`XR/surviving-implementation.md:722-724`). It was observed on an unreleased Core build
with rc.7, which Wayfinder records is not the qualifying composition
(`REC/journeys.md:44-49`). Core's 4.0 upgrade guide already carries a section "Limitations
of supplied Mission Types" that states the named-step guards and the research limitations
(`CORE/docs/guides/how-to/installation/upgrade-to-4-0.md:106-136`); what it lacks is the
acceptance rule on a step named `review`, which is a documentation item for the release's
owners. The commission's licence to put release-allocation evidence up for decision covers
"a necessary event-related change" only (`REC/commission.md:255-257`).

**What I would have the record say.** Section 7 of the README: "One observation is new
(the provider answers a resolved form and the packs contract has an authored form). The
rest add evidence to entries the worklist holds, or restate decided direction." Remove B3,
A4 and C1 as questions; turn B1, B2 and A2 into evidence notes against their entries.

### 6. The clock-skew result (E1) is a named residual of an accepted record, not a new "demonstrated defect"; E2 is the rollback exemption the direction of 18 December already handled

**Claim attacked.** `REC/events-coupling.md:135-144`, `:267-268`; the delegate's "results I
did not expect" (`REC/evidence/events-necessity.md:74-78`).

**Counter-evidence.**

- Core ADR `2026-02-09-3`, Amendment 2026-10-22, accepted on an Operator ruling: "The
  ordering decision for 4.0.0 is that wall-clock order", with "**Residual, named:** a
  non-approval transition minted on a clock behind the event it follows still sorts before
  that event", and Lamport-primary ordering as "the post-GA direction in #6609"
  (`CORE/docs/adr/2.x/2026-02-09-3-event-log-merge-semantics.md:150-165`). The same is in
  Core's agent instructions (`CORE/CLAUDE.md:649`) and in a P0 grounding note of October
  (`CORE/research/issue-4941-wall-clock-claim/grounding.md`). Crossroads' inventory already
  lists the capital "Entries are folded by whether they continue the record, not by clock
  order alone" with the same issues (`XR/capital-inventory.md:887`).
- Under the commission's classes (`REC/commission.md:252-254`) a residual named in an
  accepted decision with a stated later remedy is a confirmed limitation or a deliberate
  transition accommodation. The page classes it "Demonstrated defect of the incumbent" and
  adds the known-limitation clause after a semicolon.
- "On 12.0.0 nothing says so" (`REC/events-coupling.md:138`) is true of the write function
  only. `validate_timestamp_continuity` flags exactly this shape as a warning in
  `spec-kitty agent status validate` (`CORE/src/specify_cli/status/validate.py:214-270`;
  `CORE/src/specify_cli/cli/commands/agent/status.py:991-994`). I read this; I did not run it.
- The probe is a hand-built history through the flat function, with the predecessor stamped
  six months ahead (`SCR/phase2/l3-probes/p4_core_door_skew.events12.txt`, case B). The
  page says so in its limits. It also marks the result "[Lead: re-run]". The only lead
  re-run kept is `lead-rerun-p1-12.txt`, which is the fold probe on 12.0.0 and is
  byte-identical to the delegate's transcript; no re-run of probe 4 is kept
  (`SCR/phase2/l3-probes/`; `REC/probes/README.txt`, "lead-rerun-p1-12.txt is the lead's
  re-run"). The page says the lead "re-ran two of the four probe sets" (`REC/events-coupling.md:54-55`).
- The clock-skew result is placed under "Is record continuity independent of lifecycle
  legality?" It has nothing to do with legality, as the page admits ("It does not depend on
  any step above", `:142-143`). There it pads the case that the fold is "not neutral".
- E2 (a stale unforced rejection reopens a `done` unit on 12.0.0) is the rollback exemption.
  The direction of 18 December reshaped Events pull request 331 around removing it
  (`WF/context/architect-direction-2026-12-18-event-horizon-reconciliation.md:129-133`;
  `WF/architecture/observed-implementation.md:78`), and the interim risk was accepted
  (`open-decisions.md:1032-1043`). Classing it "demonstrated defect" without that standing
  reads as news.

**What I would have the record say.** E1: "Confirmed limitation; the named residual of Core
ADR 2026-02-09-3 as amended, re-observed at the write function; `status validate` warns."
E2: "The rollback exemption of the 18 December direction, present in the pinned 12.0.0."
Correct the statement of what the lead re-ran, or keep the transcript.

### 7. Journeys: correct behaviour framed as a finding, and absence claims on single scripted runs

- *"Governance reaches the prompt ... and reaches no transition"* is in the short answer
  with the sentence "a work package was approved and a Mission accepted, merged and closed
  with the provider unreachable" (`REC/README.md:91-94`; also
  `REC/options-and-sequencing.md:45`; `REC/responsibility-map.md:71-72`;
  `REC/journeys.md:94-95`). This is the design. The commission: Charter "does not execute
  the lifecycle or evaluate the guards" (`REC/commission.md:114`). Keystone D7: "A recorded
  executable definition may permit progression without a fresh Charter call if no
  applicable obligation requires one" (`WF/context/architect-handover-2026-12-20-keystone-clockwork.md:199`).
  D8: "Avoid introducing compulsory runtime mediation" (`operational-coordination.md:459-462`).
  Core's guide: "Every other command works without asking Charter"
  (`CORE/docs/guides/how-to/governance/connect-to-a-charter-service.md:24`, `:136`). The
  real finding is a different one: no *definition-supplied guard* reaches a transition. The
  record's phrasing merges live governance with the recorded definition and gives a
  correct behaviour the shape of a defect.
- *The in-flight refusal is documented behaviour and follows direction.* Core's guide:
  `next` advancing, when Charter refuses, is "Refused before the run advances", and
  `CHARTER_MISSION_TYPE_NOT_IN_FORCE` means "The activation does not put this Mission Type
  in force ... adopt it in Charter" (same guide, `:135`, `:178`). ADR-0007 I-1: the record
  "is not a cache of Charter's answer; current guidance and applicability remain separate"
  (`WF/adr/0007-...md:336`). INV-02: "Charter determines which ways of working apply"
  (`WF/architecture/invariants.md:91-94`). The lead removed the type's selection by hand
  and ran one advancing `next` at a definition step
  (`SCR/trials/lead/out/f9-transcript.txt`, lines 174 to 240). On the record's own journeys
  page, `move-task`, `accept`, `consolidate` and close ask Charter nothing
  (`REC/journeys.md:232-238`), so "stops that Mission" (`REC/options-and-sequencing.md:185`)
  and "stops work in flight" (`REC/journeys.md:224`) are wider than one refused command
  shows. Listing it under "What needs decoupling" (`REC/options-and-sequencing.md:102-105`)
  answers A3 before it is asked.
- *Absence claims from one run.* "Then has no way to end" (`REC/README.md:117`) rests on
  four commands tried once (`REC/journeys.md:165-169`); the same page records that
  `mission close --discard --force` ends a Mission (`:182`). "No command found writes them",
  "no command was found that clears it" (`:122`, `:181`) are searches by one scripted
  runner. They are labelled on the page and lose the label in the short answer.

**What I would have the record say.** "No guard supplied by a definition reaches a
transition; live governance is consulted where a prompt is handed on, as designed."
Describe the in-flight case as "one advancing `next` refused, as the guide says a refusal
does", and move it out of "needs decoupling".

### 8. The Orchestrator page: "can remain unchanged" against its own findings, "guided actors cover" with no run, and largely Crossroads restated

- *"It can remain unchanged while coordination is done by guided actors"*
  (`REC/orchestrator.md:181-182`; `REC/options-and-sequencing.md:67`). The commission's
  word is "reasonably" (`REC/commission.md:187`). The same page finds that it records an
  untrue policy in Core's log and starts an agent with permission checks off (O3, a
  "demonstrated defect"), writes `done` with an older meaning (O2), and passes any contract
  major (O6) while Core pull request 8446 raises the contract (`REC/orchestrator.md:96-101`),
  and it prints a hazard notice for anyone who runs it (`:152-156`). "Nothing in Core
  depends on it" holds for imports. Core still registers a state surface it produces
  (`CORE/src/specify_cli/state/contract.py:419-432`), ships 6,230 lines of interface and a
  guide for it. "Can be left alone without breaking Core" is shown; "can reasonably remain
  unchanged" is not.
- *"Guided actors already cover higher-level coordination"* and "No dedicated coordination
  machinery is indicated by this evidence" (`REC/options-and-sequencing.md:135-142`). The
  Orchestrator page: "No run of that form was observed in this follow-up or in the prior
  record, so nothing here compares the two" (`REC/orchestrator.md:140-142`). The journeys
  page: "No model followed a prompt, so nothing here says whether the guidance works"
  (`REC/journeys.md:68-69`). Crossroads made the same point with its limit attached: "one
  skill's text, not observed runs" (`XR/orchestration.md:674-682`). The follow-up drops the
  limit and strengthens the verb. Q9 as relayed: "no presumption of existing loop retention
  or new service" (`architect-disposition-2026-12-22-crossroads.md:121`); a presumption
  that guidance suffices is a third presumption with no run behind it.
- *Duplication.* The eight verbs, the floor without a ceiling, the declared policy against
  the launch flags, `last_actor`, the single identity at acceptance and the candidate
  dispositions are all on Crossroads' page (`XR/orchestration.md:496-500`, `:559-572`,
  `:591-595`, `:730-742`). New here: the release state of 0.1.3, O2, O5 and the hazard note.
- *One inaccurate sentence.* "The README and Core's guide describe 0.1.3 and send readers
  to an index that serves 0.1.0 to 0.1.2" (`REC/orchestrator.md:118-120`). The
  Orchestrator's README sends readers to its GitHub Releases page, "not on PyPI"
  (`/home/user/open-kitty/spec-kitty-orchestrator/README.md:35-37`), and that page is what
  the session could not list (`REC/orchestrator.md:193-194`). Core's guide says "published
  on PyPI" and "No published version is verified as compatible"
  (`CORE/docs/guides/how-to/collaboration/run-external-orchestrator.md:20-22`, `:72-76`);
  it names 0.1.3 with its commit as the build that was checked, not as something to install.

**What I would have the record say.** "Leaving it alone breaks nothing in Core. Leaving it
as a documented route is not reasonable on findings O2, O3 and O6." Restore Crossroads'
limit on the guidance form. Cut the page to what is new and point to Crossroads for the rest.

### 9. "Corrections" that are interpretations, and relayed or coded statements given more standing than their records give

**Corrections (`REC/options-and-sequencing.md:203-243`).**

| Row | Why it is an interpretation |
|---|---|
| "U1" (`:219-222`) | The commission's "Reuse Crossroads' U1 and materially different probe definitions" (`REC/commission.md:201`) reads naturally as two things, the yardstick and the probe definitions. The record corrects the commissioning text on a reading of an ambiguous phrase |
| `dispatch` help, "governed Op" (`:229`) | The glossary: the tool's "Op" is "an implementation term and not this definition" (`WF/context/glossary.md:89`). Whether an Op with `governance_context_available: false` is "governed" depends on what the tool means by the word; the map itself classes "Dispatch loads no governance" as an accommodation (`REC/responsibility-map.md:128`) |
| Events `lane-vocabulary.md` (`:236-240`) | The row ends "it is correct as a description of the library". Then it is not a correction |
| "Core uses Events' legality answer only to mark a move `force`" (`:216`) | The row begins "true". A completion, not a correction |
| Charter ADR-0089 decision 11 "still lists actions" (`:233-234`) | A pending change on a pull request branch does not make `main` wrong |
| Core's Orchestrator guide, "install 0.1.3 from the index" (`:230`) | The guide does not say that (objection 8). The delegate's own word is that the texts "imply" it (`REC/evidence/orchestrator-source-reading.md:623`) |
| "no such Mission has been shown accepted" (`:213`) | A real correction, but it rests on one scripted pair on an unreleased build; the row should say so |

The Charter README row and the Events `COMPATIBILITY.md` pin row are plain facts and stand
(`CHARTER/README.md:18-20`; Events `COMPATIBILITY.md:144`; `CORE/pyproject.toml:81`).

**Standing.**

- "The decided order is ..." (`REC/options-and-sequencing.md:146`). The source is the
  commission, which the session "did not receive ... first-hand" and whose page "does not
  settle in which role each text was given" (`REC/commission.md:27-45`), and a handover
  "relayed through K4, endorsed by the Operator in conversation"
  (`architect-disposition-2026-12-22-crossroads.md:45-50`). Crossroads' lead made this slip
  and corrected it: "The next work follows 'the order already decided' | The order is a
  candidate" (`XR/comparison.md:716`). The README promises "a relayed disposition is called
  relayed" (`REC/README.md:172-173`).
- Q3 and Q7 are cited as "the disposition of 22 December" to classify a row and to frame C1
  (`REC/responsibility-map.md:88`, `:123`; `REC/options-and-sequencing.md:201`). The
  worklist is careful that Q3 to Q11 are "directions on handling the queue", with "no
  separate first-hand confirmation by the Architect" (`open-decisions.md:941-944`, `:985-986`).
- "Deliberate transition accommodations, each documented as interim"
  (`REC/responsibility-map.md:117`). The exact-version handshake is documented in a
  docstring as the rule, citing an "operator ruling 2026-12-21" about which candidates to
  land (`charter_provider.py:236-247`). Nothing there calls it interim, and a docstring is
  evidence about code, not a ruling held by Wayfinder.
- The README's method table lists the opposed review and the claims check as done
  (`REC/README.md:152-154`, `:163`) while section 6 reads "To be completed" (`:177`).
  Until they are in, the method sentence should be in the future tense.

### 10. The other candidates: enforcement before the guarantee, open questions pre-empted, tracker items presented as research

- **S2** (compare the digest and report). The Operator's instruction on these very
  findings: "Investigate recorded-definition integrity and execution continuity as
  substantive guarantees, rather than immediately proposing additional enforcement
  machinery" (`XR/commission.md:526`). Q5 as relayed: "Exact guarantee and evolution
  mechanics remain to be established". S2 names the file and function to change before the
  guarantee is stated.
- **S4** (declare the files in packs, retire the named guards). It answers by proposal what
  the worklist holds as "Left": "what replaces a guard that a step's name brings with it"
  (`open-decisions.md:993-994`), under the reminder that such findings "must not
  prematurely commit us to repairing the surviving implementation" (`:999-1002`). It moves
  the incumbent's twelve file names into Open Packs' definitions, and leaves seven named
  guards standing, so the result is a hybrid. The twelve-file table is Crossroads'
  (`XR/surviving-implementation.md:714-724`). I grant that the mechanism it leans on,
  a declared artefact checked because the definition says so, is what the ruling of
  22 December describes; the objection is to presenting the retirement as a sized
  candidate.
- **S7** (name the inline guards after Charter's built-in ids). Whether the built-in guards
  "form a closed list in Charter's contract is not ruled" (`operational-coordination.md:500-505`).
  S7 makes the incumbent's inline checks the meaning of those ids, and the record's own
  finding is that two ids "each name different checks on different edges in Core"
  (`REC/receiving-seam.md:215-216`). That is a semantic decision, not a renaming.
- **S3, S5** depend on members that exist only on an unmerged branch ("once the contract has
  it", "when served").
- **S8** proposes work where the Architect selected "No new work" until Events 13
  (`open-decisions.md:1032-1035`). The delegate listed it as an idea, "None is recommended"
  (`REC/evidence/events-necessity.md:524-530`); the options page promotes it.
- **S6, S9** and the documentation rows are defects for a tracker. The commission:
  "Consolidate with existing records rather than duplicating research and issue trackers"
  (`REC/commission.md:281-282`). The session could not read Core's tracker
  (`REC/README.md:198-199`), and the Operator had the triage session file Crossroads'
  findings "as Core issues, consolidated by cause" (`XR/commission.md:526`). "Tracked fix
  found: none", four times (`REC/responsibility-map.md:181-188`), therefore cannot be told
  from "tracked, and not visible from here", and any S-row may duplicate an issue.

**What I would have the record say.** Keep section 3 as "places where a hard-coded name
could be replaced by a declared input", without file paths as targets, without "press",
and with S2, S7 and S8 marked as touching a decision that is open or deferred.

### 11. Duplication: what restates Crossroads or Clockwork without adding

| In the follow-up | Already at |
|---|---|
| Six findings re-confirmed; 19 names and their files; `research` gates no command writes | `XR/surviving-implementation.md:705-724` |
| Step C refuses at decode; inner fold takes foreign names; one foreign row blocks the Mission; edges checked nowhere in the fold | `XR/experiments.md:107-167` |
| 7,458 of 32,107 moves; 34 import sites; three copies of the edges | Crossroads and Clockwork, quoted as [Prior] |
| Events needs open names and a definition reference; two forms | `XR/comparison.md:743-745` |
| "Control, stated" as a check of software delivery against the incumbent | `XR/comparison.md:735-737` |
| Orchestrator: verbs, floor, policy, `last_actor`, dispositions, the guidance form | `XR/orchestration.md` (objection 8) |
| A fresh clone restarts a Mission without work packages | worklist, "who owns step position" |
| Rollback exemption; forcing as interim; clock-skew residual | direction of 18 December; Core ADR 2026-02-09-3 |

What I accept as added: the provider's contract as it now stands and what each member
would meet at Core's seam; a governed run on a real service; the grading of event-side
changes by bump class; the census distribution; the release state of the Orchestrator;
the acceptance of a Mission whose only qualification is a step named `review`.

---

## Part 2. Objections I tried and abandoned

- **"Never released" is under-supported.** Abandoned. No `v0.1.3` tag exists on the remote
  (I ran `git ls-remote --tags`), the release workflow fires only on a published release
  whose version matches its tag, and the delegate read the public index
  (`REC/evidence/orchestrator-source-reading.md:616-619`). Residue: the README's own claim
  that 0.1.3 was on PyPI was not reconciled with a deletion, so "is not obtainable from the
  tags or the index" is safer than "never".
- **The source facts at the seam are wrong.** Abandoned. I re-read each: acceptance keyed on
  `"review" not in facts.step_ids` (`CORE/src/specify_cli/acceptance/non_wp_runtime.py:80-81`);
  the loader's refusal of lifecycle keys (`mission_definition.py:20-26`); the exact-version
  comparison (`charter_provider.py:236-252`); the digest compared with nothing
  (`mission_definition.py:545-556`); Core's lanes derived from Events' enum
  (`status_lanes.py:17-28`); `force` taken from Events' validator
  (`tasks_transition_core.py:253-292`, `:393-394`). All as the record says.
- **Refusing a lifecycle Core does not execute is itself wrong.** Abandoned. ADR-0089
  decision 11 asks the executor to check at obtain time and fail closed. Objection 1 is
  against acceptance by equality only.
- **The in-flight refusal did not happen as described.** Abandoned. The transcript shows it.
  Only the framing is attacked.
- **Step C does not really need an Events change.** Abandoned. Both versions refuse at
  decode; the record is right, and so was Crossroads.
- **The record smuggles in a universal FSM, an event taxonomy or a new service.** Abandoned.
  The Events page states conditions and not a design, and says of both private routes
  "Neither is recommended" (`REC/events-coupling.md:188`).
- **A sequence and a list of options are outside the commission.** Abandoned. The commission
  asks for "minimum coherent remediation options, dependencies and recommended sequencing"
  and for "what can remain unchanged". My objections are to their content.
- **The composition is misdescribed or passed off as qualification.** Abandoned. It is
  exact, and the disclaimer about Core issue 8410 is repeated where it matters.
- **The delegates' reports are misrepresented wholesale.** Abandoned. I found three
  departures, all in one direction: the forced-row accommodation under step A is left out;
  the annotation remedy is widened from the claim to the verdict; ideas the delegate marked
  "None is recommended" appear as candidates. Otherwise the pages follow the reports.
- **The Charter README and Events compatibility corrections are wrong.** Abandoned; both
  check out.

---

## Part 3. Dissent, for publication with the record if the main objection is not accepted

> **Dissent of the opposed reviewer.** I was started and briefed by this research's lead,
> on the same harness and model family, in a separate context, with a brief to oppose. I am
> not an independent reader.
>
> I do not accept the candidate sequence, and stage 1 least of all. The record found that
> a supplied lifecycle and Core's machine differ in two edges and five guards, and proposes
> that Core accept the lifecycle only when the two are equal. That makes the incumbent's
> code the test an authored definition has to pass. Direction already given rejects
> synchronised copies of the transition table, warns against compensating machinery that
> entrenches the present allocation, and asks that current Core not take over the
> successor design. The record names the cost of its own stage in one clause and does not
> show that interpreting the lifecycle first would be larger.
>
> More widely, the record was told not to choose retention or replacement in advance, and
> no trial in which Core receives a lifecycle could run. It nevertheless sorts the
> surviving machinery into parts that "can remain unchanged" and parts to adapt, reserves
> reconstruction for what does not exist, and calls generic several parts that its own
> pages show would refuse or misread a definition unlike software delivery. I read that as
> a preference for the in-place route stated as a finding. On Events, the result I take
> from the record's tables is that the commission's hypothesis holds: only a restatement
> of the incumbent needs nothing from Events.
>
> I accept the record's observations at Core's seam, its account of the provider's
> contract, and its governed runs as far as single scripted runs go. I would publish those,
> and hold the sequence, the "what can stay" table and the questions until a released
> contract serves a lifecycle and one undertaking has been run on it.
