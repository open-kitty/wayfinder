---
okf_version: "0.2"
title: "Operation Crossroads, evidence: journeys recovered from records"
description: "A delegate's reading of eight kinds of undertaking from recorded instances, and what each needed from a definition and an executor. Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, crossroads, journeys, needs, definition-semantics]
related:
  - research/operation-crossroads-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the Operation
> Crossroads research session, on the journey half of the needs recovery (profile `analyst-annie`; a top-tier model
> of the lead's own model family), 21 December 2026. Its text is unchanged; only the front matter and this note are
> added. The delegate was started by the session's lead with a written brief. It shares
> the lead's harness and brief, not its context or conclusions. It is not independent
> corroboration, and nothing in it is decided.
>
> Paths that begin `/tmp/claude-0/s/766853066813/scratchpad/crossroads/` are the
> research session's scratch space, which no longer exists. What was kept from it is in
> this record: `prep/` and `u1/` records are the pages of this folder, and `definitions/`,
> `x-b/`, `x-c/`, `journeys/` and `u1/mining/` are under [probes](../probes/); transcripts,
> logs and files from directories named `out` are in an archive there, and the traces'
> scratch files in a second. Paths that
> begin `/home/user/` are the session's read-only checkouts of the repositories, at the
> revisions each record names.

# Crossroads U1, part 1: journeys recovered from records, and what each needed

*Delegate report, 21 December 2026. Profile applied: `analyst-annie` (loaded with
`spec-kitty agent profile show analyst-annie`, RC9, in the Wayfinder checkout: requirements
traceable to a source artefact; alternate paths and edge cases stated; no implementation or
architecture choices), with `researcher-robbie`'s brief read for method (reduce uncertainty,
evaluated options, no decisions). Wayfinder has no established Charter, so profile and
context are built-in defaults, applied by reading. Not independent of the lead: same
harness, same model family, briefed by the lead. Nothing here is a decision.*

**What this is.** The journey half of U1, as the Architect's disposition of 21 December puts it
("Recover the actual needs and minimum required definition semantics from representative
undertaking journeys before assessing the incumbent executor against them"). It replaces the
journey part of the provisional yardstick (`prep/01-prior-art.md` §3(b)). It does **not**
count moves (the other delegate does), design a definition format, or assess Core.

**Labels.** *Obs* = what a record says (path, commit). *Int* = my interpretation. *Hyp* =
unsourced. Standing of Wayfinder sources is given where it carries weight. "Need" means "it
must be possible to say that …" and is marked with the instance that shows it.

**Pins read.** Core-SG `core-sg` `47def1b9`; Core main `spec-kitty` `eacde182`; Charter
`e36af03`; Open Packs `d62f6a7`; Wayfinder `d01c443`. Wayfinder pull requests via the API.

---

## 0. The instances read, and how I chose them

| # | Journey | Instances (kind of record) | Why these |
|---|---|---|---|
| J1 | Software delivery | (a) Saving Grace, Core `core-sg@47def1b9` `kitty-specs/core-consumes-only-01MA3P9W/` (spec, tasks, `lanes.json`, `meta.json`, `status.events.jsonl` 389 lines, `retrospective.yaml`, `research/*.md`, `decisions/`). (b) An ordinary feature Mission, Core `spec-kitty@eacde182` `kitty-specs/durable-concurrent-review-cycle-records-01M0QRX7/` (7 WPs, 7 lanes with declared lane dependencies, `status-history-errata.md`, `mission-review-cycle-1.md`) | (b) chosen by script as a Mission with ≥3 lanes, real dependencies and rework, not by reading its content first |
| J2 | Research | Clockwork (`wayfinder/docs/research/operation-clockwork-2026-12/README.md` §§1–3, 9, 11; `implementation-archaeology.md` §10); Keystone (`keystone-dispositions-2026-12/README.md` §12, Parts I–III structure); Crossroads' own commission and delegate brief (scratchpad `commission.md`, `delegate-common.md`) | The three records that say most about framing, challenge and ending |
| J3 | Retirement | Saving Grace read as retirement (same files); Core `retire-pre30-readers-01KW0MJE` and `feature-alias-removal-01KW0N87` specs | Two small retirements as contrast to a large one |
| J4 | Documentation | Charter `e36af03` `kitty-specs/charter-conceptual-model-and-journeys-01M5WYZV/` (documentation Mission Type; `mission-events.jsonl`, `release.md`); Wayfinder reconciliation `docs/changelog/2026-12-21-keystone-reconciliation.md` (an Op) | One run under a documentation definition, one run as an Op |
| J5 | Migration of work in flight | Saving Grace US5, FR-009/010, and the Operator's in-flight answer of 21 Dec (spec "Decisions recorded"); Core ADR `docs/adr/4.x/2026-11-06-3-topology-is-settled-once-at-first-finalize.md`; Core `docs/migrations/planning-lane-write-branch.md` | The only recorded in-flight decisions found |
| J6 | Governed Op | Wayfinder `kitty-ops/*.jsonl` (5 records, all read); Charter `kitty-ops/*.jsonl` (182 records, summarised by script; the abandoned, failed and unclosed ones read) | All available |
| J7 | Landing / qualification | Open Packs `packs/internal/procedures/landing-contributor-prs` and `mission-wrap-up-sequence`; Wayfinder PR #124 lander's comment (API); J1(b)'s mission review and double acceptance | A recorded landing plus the procedures it follows |
| J8 | Multi-repository programme | Forward Bearings (`operation-forward-bearings-2026-12/README.md`, "What this record is", "The returns", "Where the dispositions answered") | The clearest recorded case of one undertaking fanned out across repositories |

Not read: Doc Kitty and Open Packs documentation Missions beyond their file lists (the Open
Packs one, `docs-overhaul-charter-terminology-01M56S6Z`, stops after `SpecifyStarted` in its
record); Event Horizon's method; Charter's `issue-*` research notes; any Orchestrator run.

---

## 1. Journey cards

### J1. Software delivery with rework, dependencies and parallel work

**Instances.** J1a Saving Grace (also J3, J5); J1b `durable-concurrent-review-cycle-records`.

**How it actually went (Obs, from the event logs and specs).**

*J1a, Saving Grace.*
- **Framing.** Created 18 Dec 04:24 with a purpose "close the governed leaks, keep the
  incumbent"; three decision points (R-2, R-3, R-4) opened and resolved in the same minute.
  The **spec was rewritten deletion-first the same day** after a relayed correction from the
  Operator ("removal is preferred over coexistence"); `meta.json`'s `purpose_tldr` differs from
  the creation event's (`spec.md` "Revision history"). The Mission's framing looped back
  before planning, and the record of that is prose plus a changed summary.
- **Division.** 11 WPs. Declared dependencies (`tasks.md`) form a partial order (WP06, WP08
  and WP09 depend only on earlier WPs and could have run beside each other), but `lanes.json`
  put WP01–WP10 in **one lane** (`lane-a`, a write scope of most of `src/`) and WP11 in
  `lane-b` after it. All work ran strictly one WP at a time. *Int:* parallelism was limited by
  overlap of places to work, not by dependency.
- **Moves.** 163 WP transitions; 22 backward, 21 of them recorded `force: true`
  (count by script; the other delegate owns the counts). Every review rejection is a forced
  "backward rewind" carrying a `review-cycle://` reference to a feedback file. Implementers
  also forced themselves back from `for_review` to take in new Operator rulings ("Round-8
  rulings", "Round 11", "Restamp to include de2c2e9b"). WP04 was approved, then forced back
  from `approved` to `in_progress` and re-approved unchanged "only to re-record the approval
  with a lane-head stamp".
- **Checks before moves.** An independent reviewer profile (`reviewer-renata`) on every WP;
  verdicts cite commits verified "first-hand". Approval of WP04 was blocked by a tool check
  (missing issue-matrix rows), recorded as a handover note.
- **Authority during the run.** Twelve numbered rounds of Operator rulings plus Architect
  dispositions arrived **while WPs were in progress or in review**, each changing scope,
  adding stated losses, or moving work between WPs (`spec.md` "Decisions recorded";
  `research/pending-planning-notes.md`). One question to the Operator was "interrupted" and
  carried in a handover file across an environment shutdown.
- **Waiver.** "Architect-approved waiver of strict ATDD-first for this Mission. This is a
  waiver of a prescribed development technique, not of the required assurance obligations"
  (`research/post-spec-squad.md` l.187), scoped to WP01–WP04, with named evidence checks kept.
- **Ending.** Acceptance recorded `accepted_by: "system"` at 09:30 21 Dec; all WPs
  `approved → done` "Merged … into feat/core-consumes-only" at 09:38–09:40; further Operator
  answers "at acceptance" and "at the pre-PR review" then added closeout work outside any WP
  (`spec.md`, last decision entries). The Mission is still unlanded on `main`: done in its
  own record, not finished as a delivery.

*J1b, durable review-cycle records.*
- Seven WPs in seven lanes with declared lane dependencies (`lanes.json`: e.g. lane-g
  depends on a, e, f) that match `tasks.md`'s WP dependencies. WP01 and WP02 ran in
  parallel; WP05 and WP06 in parallel.
- 144 transitions, 44 forced, **25 of them forward** (`in_progress → for_review FORCE`,
  `in_review → approved FORCE`). 11 backward moves **from `approved`**: approved work reopened
  by later review cycles after other WPs were integrated (e.g. "integrated approved WP04").
- One forced handoff correction is kept with an erratum file, not rewritten: "The event is
  intentionally not rewritten: `status.events.jsonl` is append-only mission history"
  (`status-history-errata.md`).
- Two acceptances recorded the same day (`meta.json` `acceptance_history`, 14:08 and 19:14)
  and a mission-level review, `mission-review-cycle-1.md`, verdict **FAIL** (a required
  `issue-matrix.json` deleted by the acceptance commit; an E2E timeout). *Ordering of the
  review against the two acceptances is by date only; not established by timestamp.*

**What it needed from a definition.**

| Concern | Need ("it must be possible to say that …") | Shown by |
|---|---|---|
| Steps | the undertaking has named activities (specify, plan, decompose, implement, review, accept, integrate) each with a purpose and a role | J1a, J1b |
| Steps | decomposition into units is a step whose outputs are the units and their dependencies | J1a `finalize-tasks`, J1b |
| Progression | the undertaking may return to framing after it has started (spec rewritten, scope revised) | J1a revision history |
| Progression | a unit may cycle implement → review → implement any number of times, **per unit**, while other units are elsewhere | J1a (one unit at a time), J1b (interleaved) |
| Progression | a unit depends on another unit, and what "satisfied" means for that dependency (J1b reopened approved units after integration, so "approved" did not always satisfy) | J1b `lanes.json`, reopenings |
| Progression | an accepted undertaking can be reopened (acceptance → review → rework → accept again) | J1b two acceptances, FAIL review |
| Lifecycle | a unit has states including "submitted for review", "approved", "integrated"; terminal "done" or "cancelled" | J1a, J1b |
| Lifecycle | approved is not terminal: approved work may return to work | J1b (11), J1a WP04 |
| Guards | a move to "approved" requires an independent reviewer's verdict with its evidence reference | J1a, J1b |
| Guards | the reviewer must differ from the implementer (declared, not assumed) | J1a `reviewer-renata` vs `python-pedro`; *Obs:* in J1b, WP05 and WP06 were taken into review under the profile `python-pedro` in role reviewer (implementer recorded as `codex`); whether the performers differed cannot be told from the record, which is the point: identity is self-asserted |
| Guards | named obligations must hold before acceptance (every tracked issue has a terminal verdict) | J1a WP04 block; J1b DRIFT-1 |
| Actions | entering implementation requests a place to work | J1a, J1b |
| Actions | approval of all units leads to integration into a target, as an act whose result is recorded | J1a `approved → done` "Merged" |
| Completion | the undertaking's declared completion is "all units in terminal states and accepted", and is distinct from "landed" and from fulfilment | J1a (done in record, unlanded), J1b |
| *Not* in the definition | the content of review criteria, the scope rulings, the waiver | J1a: all came from the Operator mid-run as decisions, not from the definition |

**What it needed from the executor (not carriable by a definition).** Places to work with
known write scope, and the knowledge that overlapping scopes serialise work (J1a). Custody of
partial work across an environment shutdown, with a handover of what was claimed by whom and
what question was pending (J1a "Handover state"). Attribution of each move to actor, role and
profile (both). A way to accept a **mid-run decision** that changes scope and to tie later
moves to it (J1a's twelve rounds). Append-only history with errata, not rewriting (J1b).

**Incumbent shape followed without need, and real needs it meets (Keystone's test).**
- *Without need (Int):* **rework recorded as `force`.** In both Missions a rejection, a
  re-submission to pick up a ruling and a stamp refresh are all `force: true`; in J1b force
  is also used for 25 forward moves. Nothing in the intended semantics makes rework an
  override (ADR-0008 §6: "A Boolean force flag is not, in itself, evidence of authority"), and
  the record shows force carries no authority meaning. Rework is a declared back-edge; the
  incumbent's lifecycle lacks it.
- *Without need:* **approval stamps bound to a lane SHA** forced a working rule: "Main is taken
  at the closeout rebase, not mid-Mission, because approval stamps bind to lane SHAs" (J1a
  `spec.md`), and a forced restamp of an unchanged approval (WP04). The underlying need is
  "the approval refers to the thing approved"; binding it to a branch tip is one realisation.
- *Without need:* `claimed` as a separate state before `in_progress` (always immediate in both
  logs). *Hyp:* it stands in for the attempt/claim distinction the domain keeps apart
  (`work-packages-and-execution.md`, Work identity and attempt identity).
- *Real need met:* independent review with recorded evidence; append-only history; declared
  WP dependencies; isolation per lane. *Real need not met:* reopening an accepted undertaking
  is done by hand (two acceptance records, an errata file), not as a declared move.

### J2. Research with a loop and contradictory findings

**Instances.** Clockwork; Keystone; Crossroads' delegate arrangement.

**How it actually went.**
- **Framing (Obs, Clockwork §1–2).** A commission relayed by the dispatcher; the original
  text not available. The session **wrote its own reading of the question and sent it for
  confirmation before research**; no answer came; it proceeded "on the cautious course" and
  said so at the head of the record. The Operator's "yes" to opening the PR "is not a
  confirmation that the reading is the question that was meant".
- **Unit of work.** Both ran as **governed Ops, not Missions**. Keystone: "A research Op …
  It needed no Mission: there are no work packages, no implementation and no hand-over"
  (§12).
- **Division.** Clockwork: seven delegates by lens (inventory, four systems, opposed review,
  verification), each with its profile and a brief, each reporting with sources. Keystone:
  four lenses in parallel with one shared brief "with no draft conclusions". Crossroads:
  delegates with a common brief and a timebox ("If the question is larger than that,
  deliver what you have and say what remains", `delegate-common.md`).
- **Challenge.** An opposed reviewer read the draft; 21 findings, three blocking, all
  checked at source and accepted; the table of what changed is in the record; **dissent is
  kept verbatim** where the session kept its view (Clockwork §9). Independence was assessed
  "by relationship", not by model family.
- **Contradictions.** Kept, not resolved by the researcher: "Presented as one reading of two,
  with what it depends on and what it sits against" (Clockwork §9 table).
- **Loop and ending.** Clockwork published, then answers arrived; the record was **kept as
  written** and an answers section appended (§11); the Operator then said the work "does not
  demonstrate completion of the requested implementation archaeology"; the original
  commission was recovered and a second body of work followed (`implementation-archaeology.md`).
  Keystone grew in three Parts, each after a round of dispositions (Part II D5–D9, Part III
  after Q1–Q4). The **end was decided by the Architect's disposition each time**, not by
  the researcher; "sufficient" was withdrawn from Clockwork's own text by the reviewer.

**What it needed from a definition.**

| Concern | Need | Shown by |
|---|---|---|
| Steps | framing, investigation by lens, opposed challenge, verification, synthesis, publication | Clockwork §3 table; Keystone §12 |
| Steps | confirming the reading of the question is a step that may produce no answer, and the work proceeds with the gap stated | Clockwork §2 |
| Progression | challenge may send the synthesis back for change; a disposition may send the whole undertaking back to investigation | Clockwork §9, §11; Keystone Parts II–III |
| Progression | lenses run in parallel and do not depend on one another | Keystone §12, Clockwork §3 |
| Lifecycle | a claim or finding has a standing (verified, relayed, self-attested, interpretation, withdrawn, kept as dissent) that changes under challenge | Clockwork labels and §9 |
| Guards | publication follows an opposed review whose findings are answered (changed, or kept with the reason) | Clockwork §9 |
| Completion | the researcher's completion is "findings, dissent, limits and questions published"; the undertaking's ending is a disposition by the accountable party | Clockwork §11, Keystone |
| *Not* in the definition | "sufficient": a judgement of the accountable party, revised after publication (Clockwork) | Clockwork §9, §11 |
| *Not* in the definition | how many lenses, which profiles, the timebox | chosen per commission (Clockwork, Keystone, Crossroads differ) |
| *Not* needed | requirement IDs, a spec, a plan, Work Packages, a review lane | Keystone §12 ("It needed no Mission") |

**From the executor, not a definition.** Delegation with briefs and reports (custody of the
reports: Clockwork's opposed report is "a working file and is not committed"); continuity of
a commission across sessions (the original commission was lost and recovered by relay);
attribution of who said what and how it reached the session (relayed vs first-hand).

**Entanglement.** *Obs:* `spec-kitty charter context` fell back to `software-dev-default`
for a research Op (Clockwork §1). Open Packs' research Mission Type is linear with
`requires_substantive_spec: true` (Keystone §14.4, Verified there). *Int:* none of the
recorded research journeys used it; all ran as Ops and carried their loop in prose and in the
Architect's dispositions. The research needs above are not shaped by the incumbent because the
incumbent was not used for them.

### J3. Retirement and remediation

**Instances.** Saving Grace as retirement; Core `retire-pre30-readers`, `feature-alias-removal`.

**How it actually went (Obs).**
- **Fulfilment as absence.** SG FR-001: "The check is by capability, not by name: the removed
  commands are absent from the CLI command tree (computed as the base revision's tree minus
  the new one)"; NFR-001 "pinned by a check that fails on reintroduction under any name".
  `feature-alias-removal` SC-001: "zero occurrences of the literal `--feature`".
- **External guard before an irreversible step.** `retire-pre30-readers` C-001: "Prove zero
  callers before removal; de-export rather than delete load-bearing internals. The spec
  explicitly requires this as a mandatory step". SG: "Pins committed first … extractor
  --check reproduces them" before deletion (WP01's first submission).
- **Stated losses.** Accumulated through the run: WP11 lists losses from rounds 3, 5, 7, 8,
  9, 10, 11, 12 (`tasks/WP11-documentation-and-stated-losses.md`). Losses are decided by the
  Operator, round by round; the WP that documents them is last.
- **Technique waived, obligation kept.** The ATDD waiver (J1a) separates a development
  technique from the assurance obligation.
- **Kept, not rewritten.** "Shipped migrations are not edited … their history stays in the
  ledger" (C-006); incumbent governance files are reported "by existence only", never read
  or rewritten (FR-008).
- **Ordering against other undertakings.** C-002: PRs #8333 and #8334 "continue their own
  qualification … Whichever lands second rebases"; R-1 "no lifecycle transfer in 4.0".
- All three ran under the `software-dev` Mission Type.

**What it needed from a definition.**

| Concern | Need | Shown by |
|---|---|---|
| Steps | an inventory/census step whose output fixes what is removed and what is kept | SG FR-001 ("the plan freezes it"), FR-006 census |
| Progression | removal follows a recorded baseline and a zero-use proof | SG WP01, `retire-pre30-readers` C-001 |
| Progression | qualification of the result is its own step after the removals | SG WP05 "qualify the cut" |
| Guards | a guard on a fact about the world, not about the record (zero callers; a capability absent from the command tree) | all three |
| Actions | an irreversible act (deletion) requested with attribution, after its guard | SG WP01, `retire-pre30-readers` |
| Completion | completion is the **demonstrable absence** of a liability, with a check that fails on reintroduction | SG FR-001/NFR-001; `feature-alias-removal` SC-001 |
| Completion | the ending carries a list of stated losses, accepted by the accountable party | SG WP11 |
| *Not* in the definition | which losses are acceptable; whether a technique is waived | SG: Operator rulings, ATDD waiver |

**From the executor.** A recorded baseline before destruction; the ability to keep a
development checkout usable or accept that it is not ("The deletion may leave the development
checkout unusable between work packages. RC9 is the instrument meanwhile", SG Assumptions):
the instrument and the product under change must be separable.

**Entanglement.** *Int:* the retirements were cast as software delivery (user stories,
"Priority P1", red→green). SG had to **waive** red→green because "the only test that fails
on base is 'package absent'" (`post-spec-squad.md` l.185). That is Keystone's test failing in
the record: a constraint holding for one way of working (feature delivery) and not needed by
the semantics of retirement. The real need underneath (assurance that the absence is real
and stays so) is met by a different check.

### J4. Documentation and knowledge work

**Instances.** Charter `charter-conceptual-model-and-journeys` (documentation type);
Wayfinder Keystone reconciliation (an Op).

**How it actually went (Obs).**
- Charter: eight steps (discover, audit, design, generate, validate, publish, accept,
  terminal) recorded as `MissionNextInvoked` events between 20:39 and 21:15 on 26 Oct; one
  `blocked` at generate, resumed 40 s later. No Work Packages (`tasks/README.md` only). The
  publish step's handoff (`release.md`) records "Caveats accepted in validate", names an
  owner of publication, and says "The operator merges; publication follows the merge". Each
  step also appears as an Op record in Charter's `kitty-ops` ("Execute mission step contract
  custom:documentation:discover …").
- Wayfinder reconciliation: an Op (`01MABKV5KSV0HN5CQ20FEBENE7`) after "a squad of five lenses";
  changed pages across the reference "by dated pointer notes only; no decision text changed";
  "It approves nothing. Every page touched is a draft" (changelog).

**What it needed from a definition.**

| Concern | Need | Shown by |
|---|---|---|
| Steps | audit before design; validate before publish | Charter Mission |
| Guards | publication follows a validation whose verdict may carry accepted caveats | Charter `release.md` |
| Actions | publication is an external act by someone else (the merge), after which the result exists | Charter `release.md` |
| Completion | done when published, owner named; no units | Charter Mission |
| *Not* needed | Work Packages, isolation, review lanes | Charter Mission (none), Wayfinder Op |
| *Not* in the definition | that nothing is approved by the change (Wayfinder governance: ADR-0001) | Wayfinder changelog |

**From the executor.** Little: a record of step progress and a pause/resume. The Wayfinder
case needed only an Op and the repository's own review-at-landing.

**Entanglement.** *Obs:* the documentation Mission's record and Charter's step Ops carry
`spec-kitty` step-contract ids in request text. *Int:* the steps fit the work; nothing
software-shaped was visible in this run. Too little evidence to say more.

### J5. Migration of work in flight

**Instances.** SG US5, FR-009, FR-010 and the in-flight answer; Core's topology ADR.

**How it actually went (Obs).** No recorded instance of a real salvage was found; the record
is of **decisions about** in-flight work:
- SG: an upgrade "names those Missions, and does not proceed until the operator chooses":
  wait, or upgrade and salvage by recording a definition the operator supplies, "marked as
  recorded after creation"; "A Mission that cannot be salvaged is reported by name, never
  resumed silently" (US5). In-flight means "no recorded definition **and** … not finished".
  The Operator ruled at the pre-PR review: "`approved`, `done` and `canceled` work packages need
  no further implementation. This is not Mission fulfilment or successful delivery."
- Core topology ADR: "Legacy Missions … are settled and never re-decided, so upgrading changes
  no in-flight Mission's shape." `planning-lane-write-branch.md`: "No migration runs, and no
  second evidence rule is kept for in-flight Missions (operator ruling 'guidance only')."
- SG's own run crossed the change it makes: it ran on RC9 while deleting RC9's machinery in
  its lane (C-003).

**Needs.**

| Concern | Need | Shown by |
|---|---|---|
| Lifecycle | an undertaking's definition identity is fixed at establishment and later changes to the definition do not change running work | Core topology ADR; SG FR-003 |
| Lifecycle | a definition may be recorded **late**, by an attributed decision, and is marked as such | SG FR-010 |
| Completion | "needs no further work" is distinguishable from "fulfilled", per unit, so a migrator can tell what is in flight | SG in-flight answer |
| *Not* in the definition | whether to wait or salvage | SG: operator's choice at upgrade |

**From the executor.** Detecting unfinished work without its definition; refusing to proceed
silently; recording who chose what. *Hyp:* a definition-revision change mid-run (a swap of a
running undertaking's definition) is a need nobody has recorded; Keystone ruling Q4 says
adoption "does not by itself authorise swapping".

### J6. The governed Op

**Instances.** Wayfinder 5 Op records; Charter 182 Op records.

**How it actually went (Obs).**
- A record is `started` (profile, action, request text, actor, governance-context hash), then
  `completed` with an outcome (`done` 177, `abandoned` 3, `failed` 1 in Charter), and optional
  `artifact_link`, `commit_link`, `evidence_ref`. `closed_by` is always `agent`.
- One Charter Op has no `completed` (`01M7B1K1TSY6Z9S6EA949R8FGT`, 13 Nov, "Research and
  remediate #461"): unclosed for five weeks, unnoticed in the record.
- Two abandoned Ops were opened and abandoned within 10–20 s (re-dispatch under another
  profile or wording); one lasted two hours and was abandoned with an evidence file.
- `evidence_ref` and some `artifact_link`s point into `/tmp/.../scratchpad/` (ephemeral).
- Action routing is noisy: Wayfinder's first Op ("Amend the ratified ways-of-working
  sentence …") was routed to action `classify`.
- Ops carry large work: Event Horizon's reconciliation (1 h), Clockwork and Keystone
  (whole research operations), Forward Bearings' dispatch (an Op that commissioned Ops).
- Charter recorded each step of its documentation Mission as an Op as well (J4).

**Needs.** *Int:* the lightest arrangement needs **no definition**. What it needs is a record:

| Concern | Need | Shown by |
|---|---|---|
| Lifecycle | open, then exactly one ending with an outcome among at least done / failed / abandoned | Charter Ops |
| Completion | an ending names who closed it and, where it exists, durable evidence | Charter, Wayfinder Ops |
| *Not* needed | steps, progression, guards, actions | all 187 records |

**From the executor.** Attribution (profile as stated, not verified: SG FR-015 "recorded as
stated and marked unverified"); links to durable results; **visibility of Ops left open**
(the unclosed one); durable evidence location (scratch paths rot). Possibly: a link from an
Op to the Op that commissioned it (Forward Bearings; *Obs:* not a field today, done in prose).

**Entanglement.** *Obs:* the `action` vocabulary (`generate`, `specify`, `plan`, `tasks`) is
the software Mission's step names applied to Ops. *Int:* incidental.

### J7. Landing and qualification: undertakings whose work is a decision about other work

**Instances.** Wayfinder PR #124 landing comment; `landing-contributor-prs`;
`mission-wrap-up-sequence`; J1b's mission review and second acceptance.

**How it actually went (Obs).**
- PR #124: "I am landing this PR." The lander records the Operator's **specific**
  authorisations in the landing session (which scope choices, what to fold now and defer,
  "authorised the force-push … and the rebase-merge under his bypass"); "Nothing is marked
  Accepted or `active`"; "The review was the independent review session's (same model
  family) … I verified the must-fix first-hand"; one fold commit.
- `landing-contributor-prs`: entry "PR is open and ready for review"; first step "If `isDraft`
  is true, stop … ask the operator"; then "Decide whether the PR is worth landing", "Claim
  before touching", classify each red into bins, fold fixes, independent review, hand off;
  outcomes LAND, RESCOPE, CLOSE; "Merging into `main` … is the operator's decision".
- `mission-wrap-up-sequence`: entry "Every work package … approved"; "An Op has no work
  packages: it enters at 'Compact the branch'"; exit "The operator, not the agent, merges".
- J1b: an aggregate mission review returned FAIL; acceptance recorded again.

**Needs.**

| Concern | Need | Shown by |
|---|---|---|
| Steps | triage (worth landing?) before work; claim before touching | `landing-contributor-prs` |
| Progression | the subject (a PR, a Mission) has its own lifecycle owned elsewhere; the landing reads it and may stop (draft) | procedure step 1 |
| Lifecycle | outcomes of the decision: land, rescope, close | procedure |
| Guards | the merge is the accountable party's act; the lander's completion is a hand-off | procedure, PR #124 |
| Guards | an aggregate review of combined units, separate from per-unit reviews | wrap-up "The sum of the per-WP reviews is not the final gate"; J1b FAIL |
| Completion | ends at hand-off, with an evidence trail posted where the subject lives | procedure exit |
| *Not* in the definition | the authorisations themselves (force-push, bypass): attributed decisions per run | PR #124 |

**From the executor.** Claim visibility to others (the procedure posts a comment); a place
to work per subject (a landing worktree); reading another undertaking's state without owning
it. *Int:* the recorded landings happen entirely outside Core's records (PR comments), by
procedure.

### J8. Multi-repository programme (my addition)

**Instance.** Forward Bearings. *Obs:* the dispatcher's Op commissioned "one return per
repository and then consolidated them"; each return is its own Op in its own repository,
except Open Packs: "None. RC9 refuses the repository (last upgraded by 3.2.5); disclosed in
the return"; the consolidated recommendation had an opposed review; the Operator's
dispositions answered item by item; the record maps which were "not taken up by name" and
keeps their standing as candidates.

**Needs.** It must be possible to say that an undertaking gives rise to others in other
places, and to gather their results; that a sub-result may arrive without the instrument
(Open Packs ran without an Op and disclosed it); that the parent's ending is a disposition
that may take up only some items. *Int:* this is coordination across undertakings, which
Keystone §14.4 puts outside one executor ("D8's executor runs one undertaking's definition").
The record supports that: nothing here needed a shared definition, only links and a
consolidation.

---

## 2. Every distinct need, classified

Headings (the Architect's): **IDS** intended domain semantics; **LSB** legitimate specialised
behaviour (belongs to a kind of undertaking's definition or a capability); **IIA** incidental
implementation assumption; **GUA** actual contractual or operational guarantee; **UNR**
unresolved requirement. Journeys: 1a/1b, 2–8.

| # | Need | Journeys | Class | Source and standing |
|---|---|---|---|---|
| N1 | An undertaking may run with **no definition** and still have an attributable record with one ending and an outcome | 2, 4, 6, 8 | IDS | `operational-coordination.md` "a Governed Operation may need none" (Decided, answer 4); `undertakings-and-coordination.md` |
| N2 | Named steps with purpose and role | 1, 2, 3, 4, 7 | IDS | D8 table (Decided) |
| N3 | **Undertaking-level back-edges**: re-framing after start; challenge sends synthesis back; disposition reopens; acceptance reopened | 1a, 1b, 2 | IDS (progression incl. "permitted sequences") | D8 table (Decided); not in Charter's contract (G2) |
| N4 | **Per-unit cycles** (implement/review) while other units are elsewhere | 1a, 1b | IDS for units having their own lifecycle (Charter ADR-0089 d3, accepted); **UNR** for whose the step position is (X-B F-2) | see §3 |
| N5 | Declared dependencies between units, with a declared meaning of "satisfied" | 1a, 1b | IDS (`work-packages-and-execution.md` Dependencies, Decided in part, Clear Deck 2.4) / **UNR** in the contract (G11) | J1b reopened approved units after integration: "approved" did not always satisfy |
| N6 | Lenses or units that run in parallel with no dependency | 1b, 2, 8 | IDS ("Not dependencies", same page) | |
| N7 | Approved is not terminal; approved work can return to work | 1a, 1b | IDS (open lifecycle vocabulary, ADR-0008 §4) | Absent as a declared edge: done by force |
| N8 | **Rework is a declared move, not an override** | 1a, 1b | IDS (ADR-0008 §6, Proposed; D-5 Decided) | Incumbent records it as `force` (IIA) |
| N9 | An override is an attributed decision with authority, scope, rationale | 1a (ATDD waiver), 7 (force-push under bypass) | IDS + GUA | ADR-0008 §6; G8 in prep 01 (SG ruling c) |
| N10 | Independent review with an evidence reference before approval; reviewer differs from implementer | 1a, 1b, 2, 7 | **LSB** (software delivery, research publication); **GUA** where established (SG ruling (c) "Preserve applicable independent audit and attribution guarantees") | `work-packages-and-execution.md`: "no mandatory review stage" (so not generic). J1b shows it unenforced |
| N11 | An aggregate review of combined units before acceptance | 1b, 7 | LSB (delivery) | `mission-wrap-up-sequence` (Open Packs, internal) |
| N12 | Guards on facts about the world (zero callers; absent command; issue verdicts terminal) | 1a, 1b, 3 | IDS (guards; D8) / **UNR** what a guard receives (G9) | |
| N13 | An irreversible action requested with attribution after a guard and a baseline | 3 | IDS (actions name capabilities, D8; I-05 incorporation ≠ permission to retire, Candidate wording) | |
| N14 | Completion as **demonstrable absence**, failing on reintroduction | 3 | LSB (retirement) | SG FR-001, NFR-001 |
| N15 | Ending carries **stated losses** accepted by the accountable party | 3 | LSB (retirement); GUA nearby ("no silent loss", FB disposition §3) | |
| N16 | Completion is the arrangement's; fulfilment is the accountable party's | 1a, 2, 5, 7 | IDS (answer 4, Decided) | SG in-flight answer: "not Mission fulfilment" |
| N17 | "Sufficient" for research is a judgement after publication, not a condition | 2 | IDS (follows N16) | Clockwork §9, §11 |
| N18 | Terminal outcomes beyond "done": abandoned, failed, cancelled, rescoped, closed, withdrawn | 1, 6, 7 | IDS in direction; **UNR** shared minimum (Q10, ADR-0089 Q3) | |
| N19 | Mid-run decisions by the accountable party change scope, and later moves cite them | 1a, 2 | IDS (decisions and operational history) / **UNR** how a decision binds a running definition | SG's twelve rounds sat in prose |
| N20 | A step may wait on a question to the accountable party and continue with the gap stated | 1a (interrupted question), 2 (reading unconfirmed) | IDS (referral; pending is not approval, `operational-coordination.md` Responsibilities) | |
| N21 | Definition identity fixed at establishment; running work unaffected by later definition changes | 1a, 5 | **GUA** (ADR-0007 §5 Accepted; D8 "recorded-definition continuity") | |
| N22 | Late recording of a definition, marked as such, by attributed decision | 5 | LSB (migration) / GUA in 4.0 (SG FR-010) | |
| N23 | Append-only history; errors corrected by errata, not rewriting | 1b, 3, 2 | **GUA** ("Do not silently rewrite history", ADR-0008 §5; Clockwork "kept as written") | |
| N24 | Places to work with known scope; overlap serialises | 1a, 1b, 7 | Executor capability (C20); not a definition concern | |
| N25 | Custody and continuity across interruption (claims, pending questions, partial work) | 1a | IDS (silence rules, Decided 12 Dec) + executor | |
| N26 | Attribution of every move (actor, role, profile; stated vs verified) | all | GUA (G8) | SG FR-015 "stated, unverified" |
| N27 | Visible open/forgotten undertakings (an Op unclosed 5 weeks) | 6 | IDS ("silence establishes nothing"); **UNR** who notices | |
| N28 | Durable evidence references | 6, 2 | GUA nearby (history integrity, G6) | scratch paths in Op records |
| N29 | An undertaking gives rise to others in other places and gathers their results | 8, 2 | IDS (recursive composition possible, not imposed: Clockwork answer Q2) | Outside one executor |
| N30 | Reading another undertaking's state without owning it (landing, wrap-up) | 7, 8 | IDS (independent status consumers, Clockwork answer Q3) | |
| N31 | A technique may be waived while its obligation is kept | 1a, 3 | IDS-adjacent (DIRECTIVE_056 purpose before proxy) — **not** a definition concern | ATDD waiver |
| N32 | Approval refers to what was approved | 1a, 1b | IDS (I-02 production ≠ acceptance, Candidate wording) | Realised as lane-SHA stamps (IIA) |
| N33 | Units are created by a decomposition step; zero units is a meaningful case | 1, 4 | IDS (decomposition contextual) / UNR (ADR-0089 Q6 ruled: holds with none) | Charter doc Mission had none |
| N34 | Requirement IDs and coverage over units | 1, 3 | LSB (software); not needed by 2, 4, 6 | ADR-0092 test (§3) |

**Incidental implementation assumptions found in the records** (each fails Keystone's test):
`force` as the carrier of rework and of routine forward moves (N8); approval bound to a lane
SHA and the resulting "rebase only at closeout" rule (N32); `claimed` before `in_progress`
always immediate; `accepted_by: "system"`; Op `action` vocabulary taken from software steps;
`software-dev-default` fallback for research; retirement cast as user stories with red→green
(waived); research Mission Type as a linear software pipeline (unused by every recorded
research journey).

---

## 3. The questions U1 was to absorb, answered as far as the journeys allow

| Question | What the journeys say | Status |
|---|---|---|
| **Clockwork Q1** (which definition-driven capabilities are required), row by row | *What a step does:* needed (N2), as data. *Order beyond a sequence:* needed (N3, N4, N5); the strict-sequence lane is not enough for J1b or J2. *Which workflow a Mission follows:* needed only as "which definition", fixed at establishment (N21); project override tiers: no journey needs them (SG retired the tier by ruling (b)). *Which check on which move:* needed, per kind of undertaking (N10–N12), not as one constant. *Which definition a run in flight uses:* needed (N21, N22). *The lifecycle's states and moves:* needed in the definition (N7, N8, N18); fixed-in-code fails J1b's reopenings and J1a's rework-as-force | Answered for the six rows, from journeys |
| **ADR-0089 Q2** (do a step's declared moves restrict when a move may be performed) | J1a/J1b: rework, reopen and cancel happened under no step (X-B F-11: 18 of 27 control transitions performed by no step). J7: the merge is done by someone outside every step. *Int:* the journeys need moves no step claims, made by an attributed party; restriction to the step would turn every such move into an override | **Partly answered** (need shown); the rule belongs to the executor undertaking, as ADR-0089 says |
| **ADR-0089 Q3** (terminal outcomes, shared vocabulary) | Recorded outcomes: done, failed, abandoned (Ops); done/approved/canceled (WPs); land, rescope, close (landing); merged-but-unlanded (SG); "ended unfulfilled" not recorded anywhere | **Unresolved**; evidence given. Holder: the Architect (Event Horizon D-4; Keystone Q10) |
| **ADR-0089 Q4** (attempts and contributions: executor alone, or declared assessment points) | Review verdicts with evidence references are the declared assessment points in J1; Clockwork's opposed review is one in J2; both feed the next move. Attempts (claims, handovers) were never declared in a definition | *Int:* assessment points declared, attempts kept by the executor. **Partly answered** |
| **ADR-0089 Q5** (activity-internal progression) | No journey needed a step with its own lifecycle; J2's claim standing is a lifecycle of findings, not of a step | No case found |
| **ADR-0008 "Not decided here"** | *Override representation:* J1a/J1b show the current one carries no authority and is used for rework (N8, N9). *Whether a refused request is recorded:* J1a's WP04 refusal lived in a handover note; no journey needed it in the record. *When incumbent machinery is retired, how records carry over:* J5 (finished history stays readable; in-flight needs a choice). *Continuity vs legality:* N23 is continuity; nothing in the journeys needs the record to judge legality | Evidence for each; decisions stay with the Architect |
| **Keystone Q10** (completion = arrangement's ending; shared outcomes) | First half Decided since (answer 4); journeys agree (N16, N17, SG in-flight answer) | Shared outcomes **unresolved** (see Q3 above) |
| **Keystone Q11** (guards bind the arrangement; closed built-in list) | Every recorded guard was specific to a kind of undertaking (review, zero callers, issue verdicts, validation caveats). None was shared across J1–J4 | *Int:* supports "guards bind the arrangement" and a list each executor declares rather than one in the contract. **Unresolved** formally; Architect |
| **Keystone Q13** (actions name capabilities, never code) | Actions recorded: request a place to work, merge, delete, publish (by someone else), request a performer. None needed pack code | Consistent with "capabilities"; the trust question (#157) is untouched by the journeys |
| **Keystone Q15** (must a definition declare which steps consume current guidance) | J1a: the Operator's rulings arrived as decisions, not as fresh guidance reads; one step-specific rule ("no governance alignment checked" only in analyze) was keyed on a step id and accepted by the Operator with a stated tension | **Unresolved**; one data point that a step-specific guidance need exists |
| **X-B: whose is the step position** | J1a ran units one at a time, so either reading fits it. J1b interleaved units at different steps (WP02 in review at 04:57 while WP01 was in implementation; WP06 approved at 08:13 while WP05 was still in review, then sent back at 08:16); J2's lenses each at their own stage; J8's returns each in their own repository. *Int:* the journeys show per-unit pacing at least for the implement/review cycle, and an undertaking-level position for framing and acceptance (N3 and N4 together). Both levels are needed; a single position for the whole undertaking does not fit J1b | **Unresolved** as a ruling; evidence favours two levels |
| **X-B: a declared dependency model** | J1a and J1b declared dependencies as unit lists; "satisfied" was not declared and was taken as "approved", and J1b then reopened approved units after integration. The domain's distinction (ordering vs availability) appears: J1a's WP11 depends on behaviour existing (availability) | **Partly answered**: a declaration of dependencies and of what satisfies one is needed (N5); its form is U2's |
| **ADR-0092 test** (research and documentation with no requirement kinds) | J2, J4, J6, J8 ran with none. J3 used FR/NFR IDs because it used the software type, and needed a different check (absence) | Passes in the records: no non-software journey needed requirement IDs |
| **§5 audit** (methodological entanglement) | See §2's IIA list | Evidence added; nothing decided |

---

## 4. What I could not recover, and hypotheses

- **No recorded salvage of an in-flight Mission.** J5 is decisions and tests only.
- **No research run under a research definition** with its loop. Every recorded research
  journey ran as an Op; the loop lives in prose and dispositions. The needs in J2 are therefore
  recovered from narrative, not from a progression record.
- **No undertaking that ended "unfulfilled"** with that outcome recorded.
- **No real takeover** of an attempt by another performer (J1a's handover was the same
  arrangement resuming). The silence rules are Decided but unexercised in these records.
- **No triage pass** read (`issue-triage-pass` procedure exists; no instance read).
- **No publishing lifecycle** (AS-11's draft → editorial review → published) in any record.
- *Hyp:* a definition swap mid-run (new revision adopted by decision) will be needed by long
  undertakings like SG whose scope changed twelve times; nothing recorded asks for it, and the
  rulings were absorbed as decisions without changing the definition.
- *Hyp:* undertakings that cross repositories (J8) will want a parent link in the record;
  today it is prose.
- *Hyp:* research may need a lifecycle of claims (open, challenged, sustained, withdrawn), as
  Keystone's lens proposed; the records show the standing labels but not transitions of them.

## 5. Bias check

- **Status quo.** I read the incumbent's own logs as the main J1 evidence; their vocabulary
  (lanes, claimed, for_review) can pass for needs. I have tried to state needs without it and
  to list incumbent shapes separately (§2 IIA). N10 (review) and N11 (aggregate review) are
  the needs most at risk of being status quo; the domain says "no mandatory review stage",
  so I classed them as specialised, and their guarantee only "where established".
- **Novelty.** The force finding (N8) is easy to over-read as "the incumbent is wrong". The
  record supports only: rework and routine forward moves are recorded as force, so force
  carries no authority meaning here. It does not show the lifecycle itself is mis-shaped.
- **Recency.** SG dominates J1, J3 and J5 because it is large, recent and richly recorded. It
  is also atypical (a deletion under twelve rounds of rulings). J1b is a counterweight for
  delivery; I found no counterweight for retirement of SG's size.
- **Confirmation.** Keystone and X-B framed what I looked for (back-edges, dependencies, step
  position). The journeys confirmed several framings; where they did not (ADR-0089 Q5, no case;
  Ops need no definition at all), I have said so.
- **Selection.** J1b was chosen by script, not by content; the research instances are the ones
  Wayfinder records, which are written by the same kind of session as mine.

## 6. Open Packs artefacts used

- `internal/procedures/landing-contributor-prs` and `mission-wrap-up-sequence`: used as
  **evidence** of J7's journey (their entry and exit conditions are precise statements of
  undertakings whose work is a decision about other work). Useful; their entry conditions are
  written against Core's lane names ("every work package … approved"), which is itself a small
  entanglement data point.
- `foundation/procedures/orient-on-entering-work` and the analysis tactics: not opened; the
  brief and Keystone's existing method sufficed. No artefact for "recover requirements from
  records of real runs" was found or used; the method here was ad hoc (script counts of event
  logs, then reading the cited prose). *Recommendation (mine):* if this is repeated, a short
  procedure for record-based journey recovery would be worth authoring in Open Packs.

## 7. Limits

Read, not run. Event-log counts by my own script (the other delegate owns definitive counts).
Charter's 182 Ops summarised by script; only the anomalous ones read in full. Wayfinder PR
comments: one landing comment read. The J1b mission-review/acceptance order is by date only.
I did not read Event Horizon's method, Doc Kitty's Missions, or any Orchestrator run.
