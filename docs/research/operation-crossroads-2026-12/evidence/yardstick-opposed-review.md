---
okf_version: "0.2"
title: "Operation Crossroads, evidence: opposed review of the needs page"
description: "An opposed reviewer's twenty findings on the first version of the needs page, and its re-check of the second. Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, crossroads, review, opposed, yardstick]
related:
  - research/operation-crossroads-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the Operation
> Crossroads research session, on the opposed review of the journey-derived yardstick (profile `reviewer-renata`; a top-tier model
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

# Crossroads U1 / 04: opposed review of `03-needs-and-minimum-semantics.md`

*Reviewer: delegate cast as the opposed lens, profile `reviewer-renata` (loaded with
`spec-kitty agent profile show reviewer-renata`, built-in layer; Wayfinder has no charter, so
directives are advice). Procedure: Open Packs `foundation/procedures/adversarial-squad-deployment`
(structured findings, cited evidence, concessions). 21 December 2026.*

*Independence: I did not write the page and have not seen the lead's reasoning beyond it. I share
the lead's harness, model family and common brief, and I read the same two delegate records the
lead read, so I share their framing and their blind spots unless I checked a source myself.*

*What I checked at source: `01-journeys.md`, `02-recorded-use.md`, `prep/01-prior-art.md` §2–3;
Wayfinder `d01c443`: `architecture/domain/work-packages-and-execution.md` (three things kept
apart, silence rules, endings, contribution and disposition, dependencies),
`operational-coordination.md` (responsibilities; definition-driven execution),
`guarantees.md` (D-01 to D-27), `acceptance-scenarios.md`; the status of Charter ADR-0089 (Charter
`e36af03`, ADR-0054/0050 headers: "ADR-0089 … accepted 2026-12-18 (operator)"). One count I
re-derived myself (claims, below; script `u1/renata-scratch/gaps.py`, read-only over the
repositories, re-using the mining library). I did not re-check any other number;
`undertakings-and-coordination.md` I only searched, not read.*

Directions: **R** = tilts toward replacing the incumbent; **K** = toward keeping it; **N** =
neither (sufficiency or classification).

## Findings

### Blocking

**F1 [BLOCKING] §8::"This replaces the provisional yardstick" together with §1::"A need is listed only if a journey or the record shows it" — N.**
The two rules combine to drop Decided requirements whose journey evidence happens to be thin. The
page itself says (§2) that every non-software journey rests "on a handful of narratives". The
result is that a requirement the Architect has already decided enters the comparison only as a
"cross-check on coverage", while a requirement that only the incumbent's own logs show (for
example, separate submission and review points) enters as a row. Items from `prep/01-prior-art.md`
§3 that are Decided or accepted and that no row carries:
- G1, operational integrity: "no transition outside the definition and authority; no lost or
  duplicated effect" (D8, Decided). AS-04's "without a silently duplicated or lost effect" is also
  absent.
- G5, the semantic invariants I-01 to I-08. Only I-01 survives, through S22. I-02 to I-04 are
  Decided on `work-packages-and-execution.md` ("None is inferred from another. **Decided**").
- G7 and the definition-driven-execution bullet, "Events records continuity, not legality"
  (Decided).
- G9 / AS-08, explicit refusal over silent degradation.
- G10, the independent utility of Charter, Events, Open Packs and Doc Kitty.
- G11, the human in charge as authority, not as a mandatory step.
- C19 (native delivery of guidance) and C24 (standalone operation).
- The qualification rule "materially different lifecycles, not merely reproduce the existing
  nine-lane … state machine" (roadmap §8, Decided). AS-11 appears only as "not recovered".

These items cut both ways: integrity and refusal favour neither option, while independent utility
and standalone operation bear on how the work is arranged. Leaving them out leaves the comparison
blind on exactly the points where the two options differ by construction.
*Recommendation:* make the yardstick the union of Decided direction and the needs recovered from
journeys. Let the journeys rank, refine and challenge items; do not let them gate entry. In each
row, say whether it rests on direction, on journeys, or on both.

**F2 [BLOCKING] §4 "Lifecycle of work units" and §5 E2::the Decided distinctions the page does not carry — N.**
Three pieces of Decided domain semantics are central to a definition and an executor, and no row
states them:
1. **The Work Package, the Execution attempt and the Contribution are kept apart** (Decision 3,
   11 December, Decided, `work-packages-and-execution.md` "Three things kept apart"). The page
   speaks throughout of the "lifecycle of a work unit". That is the incumbent's conflation: in the
   lane model the state of the work package and the state of the attempt are one thing. The
   comparison would then never ask whether either option keeps them apart, and it matters to S9,
   S10 and S13 and to the re-claims (F6).
2. **Three concerns when a change of standing is recorded**: "Domain lifecycle legality. Actor
   authorisation. Event admissibility against the current authoritative state" (the Architect's
   confirmation of 13 December, Decided as to the distinction). S18 covers authority only. Nothing
   covers stale information ("Exceptional authority does not make stale information current").
3. **The five silence rules, in full.** E2 cites them, but its need is only "custody and
   continuity". Rule 4 (a taken-over attempt's late effects are refused or arrive as conflict) and
   rule 5 (work that cannot be repeated needs enforceable exclusivity) are not stated. Rule 5 is
   exactly what J3's irreversible deletion needs.

*Recommendation:* add these three as Domain rows with their sources. Do not leave them to the
cross-check.

**F3 [BLOCKING] §4 Guards::"Class Incidental: guards that assume one arrangement of branches and worktrees" — R.**
The *mechanism* may well be incidental. The *need it serves* has been dropped, though. `01-journeys.md`
N32 reads "Approval refers to what was approved … IDS (I-02 production ≠ acceptance, Candidate
wording)", and the reference holds the same idea: "an acceptance names the identity of the content
it accepted" (Candidate, "Then and now"). AS-07 adds "Straightforward work runs on the reference Git
arrangement without the operator manipulating Git directly" (Candidate). N32 is the one need in
01's list that has no row on this page. The cited force reasons are equally consistent with the
guard doing its job. "Implemented in a side worktree and cherry-picked, so no claim base" means
that the tool could not establish what had been reviewed against what. That is a correct refusal,
not necessarily a misfire. The figure of 200–270 rests on keyword themes with about two-thirds
precision. As written, the yardstick would score the incumbent's topology guards as pure
incidental cost and would not require a reconstruction to bind an approval to content identity.
*Recommendation:* add a row: "an acceptance or approval states the identity of what it accepted,
and incorporation can show that it is what was accepted" (Domain, Candidate wording; I-02/I-03
Decided as direction). Then class *the particular branch arrangement the guards assume* as
incidental. Reword the evidence so it says "misfiring or correctly refusing: the record cannot tell
which".

### Substantive

**F4 [SUBSTANTIVE] §4 Lifecycle::"`blocked` as a state (49 entries …, while real waits were written as notes or as cancellations)" — R.**
"Real waits were written as notes or as cancellations" rests on one cancel ("Deferred: waits on PR
#5656") and one note that is not a wait at all ("Known reds … until WP08" assigns known failures
to a later package). The low count is just as well explained by selection: the median Mission
lasts 2.6 hours and agents perform most moves, so few waits would arise in the first place. The
page's own §2 says that "never used" can mean prevented, unnecessary or worked around. The counter-evidence
was also dropped:
- 25 of the 49 entries resume to `in_progress`, which is the wait-and-resume use.
- J4, the only non-software journey with a step record, used `blocked` at its generate step and
  resumed 40 seconds later (`01-journeys.md` J4).
- The domain holds waiting as a meaning: "A dependency … makes someone wait or check"; "the
  dependent … can tell temporary unavailability from permanent impossibility"; "Work that waits for
  a decision does not need anyone kept waiting with it".

S20 carries waiting on a question only. Waiting on a dependency, or on something outside the
undertaking, has no row.
*Recommendation:* add the need "that work stands waiting, on what, and resumes", classed Domain,
from the dependencies section and the responsibilities list. Class `blocked` *as one shared lane*
as incidental, and say "weak evidence" rather than "real waits were written elsewhere".

**F5 [SUBSTANTIVE] §4 Lifecycle::"`claimed` always followed at once by `in_progress`" — R (concession inside).**
I re-measured this, and the observation holds corpus-wide. Over 5,585 `claimed→in_progress` pairs
the median gap is about 0 s; 59 exceed 5 s, 6 exceed a minute and none exceeds an hour. **A separate
`claimed` state is therefore incidental. I concede that.** What the page loses is the need the claim
stands for: taking on work under a constraint (none, exclusive, or a required set of holders), with
the claim visible to others. The sources are the Decided rules 2 and 5; "Taking on, giving back,
withdrawing" (Candidate); "Allocate or offer the work" in the responsibilities; and J7's "Claim
before touching" and "claim visibility to others". No row states exclusivity or taking on.
*Recommendation:* add that need (Domain, Decided in part), and keep `claimed`-as-a-separate-state
incidental.

**F6 [SUBSTANTIVE] §4 Progression::"rejection always returning to the first state, which costs a re-claim per round (841 of 1,001 repeated claims)" — R.**
"Costs" reads a recorded new taking-on as waste. The domain says: "Rework is a further attempt"
(Candidate), and after non-acceptance what follows is "a further attempt …, a changed Work Package,
or abandonment", which is a decision. A return to "not begun" followed by a fresh claim is one
legitimate way to record a further attempt and its taker. My count: of 1,303 successive claim pairs
on the same work package, 568 have a different actor string and 735 the same. Actor strings are
unstable (263 forms), so 568 is an upper bound on real reassignment, but it is not negligible. The
same record has 44 `in_review→in_progress` moves, so the shorter loop existed and was rarely chosen.
*Recommendation:* treat the target of a rejection as a choice each definition makes. State the need
as "after non-acceptance, whether the next attempt starts afresh or continues, and who takes it, can
be said". Drop "costs".

**F7 [SUBSTANTIVE] §3 S0, interpretation::"including all recorded research … it is one arrangement's instrument, not the gate to recorded work" — R.**
S0 is correctly Domain ("a Governed Operation may need none"). The interpretation goes further, and
draws from "used no definition" the conclusion that research needs none. That is the inference the
page forbids in §2. The research journeys had a progression and guards (`01-journeys.md` J2:
"publication follows an opposed review whose findings are answered"; reopening by disposition).
Those were carried by procedures, such as the adversarial-squad and landing procedures in Open
Packs, which are authored definitions held outside the executor, and by the Architect's
dispositions. The research Mission Type that research avoided is the linear one that "requires a
substantive spec", so avoiding it is evidence about that definition, not about need. In addition:
- the Ops are themselves recorded by the incumbent's `dispatch`;
- 570 of the 749 requested Ops are "fix or deliver a tracker issue", which is software delivery;
- December's 126 Ops include Wayfinder's 50, written by research sessions of this same kind
  (recency and selection).

U-10 states the open question honestly; the interpretation pre-empts it.
*Recommendation:* limit the interpretation to "work can be recorded without an executable
definition". Note that research's progression lived in procedures and dispositions. Move the
sentence about the executor's role to the assessment. (See also D1.)

**F8 [SUBSTANTIVE] §6::"Not guarantees on this evidence … the particular status store layout" — R.**
The layout as such is not promised; I agree. Two Decided or Candidate items still make what it
carries matter:
- AS-06: "any guarantee available only through the earlier arrangement is stated";
- §6's own row: "upgrades from every supported release without silent loss of work".

Both require the existing 1,062 Missions and 78,652 log lines to stay readable. The disposition
vocabulary the Architect asked for treats data as capital ("domain knowledge, contracts,
implementation, … data, operational experience").
*Recommendation:* replace the item with: "the layout is not a guarantee; reading existing records
across an upgrade is (row 3); which guarantees the current store provides is stated per AS-06."

**F9 [SUBSTANTIVE] §4, the frame of the six D8 concerns, and the non-software journeys — K.**
Six of the 22 rows (S8 to S13) are a work-unit lifecycle, a shape that J2, J4, J6 and J8 mostly do
not have. Their own needs are recorded in `01-journeys.md` and are missing or renamed here:
- J2: the standing of a finding (verified, relayed, self-attested, withdrawn, kept as dissent),
  which changes under challenge.
- J4: a validation verdict that is *accepted with stated caveats*, and publication as someone
  else's act after which the result exists.
- J7: triage ("is it worth landing?"), which can end the undertaking at its start, and the outcomes
  LAND, RESCOPE and CLOSE. S12 has "landed elsewhere" but not "rescope", and not ending at triage.
- Where non-software journeys do appear, it is as add-ons in Specialised notes (absence, losses).

D8's six concerns were taken as the grouping without any journey asking for them. They fit, but
they also make delivery's shape the default.
*Recommendation:* add rows or Specialised notes for these needs, each from its own journey. Add one
line to §9 saying the grouping is D8's, adopted, not recovered.

**F10 [SUBSTANTIVE] §4 Lifecycle, Specialised::"separate 'submitted' and 'under review' points (used in 844 Missions since March 2026)" — K.**
"Legitimate specialised behaviour" claims legitimacy. The only evidence is that the incumbent
introduced the split and then used it: use of an affordance, not a need. No journey asks to tell
"submitted" from "being reviewed". §9 flags this item as the one most at risk of being the
incumbent read back, and then keeps it.
*Recommendation:* class it "incumbent affordance; need not shown". Alternatively, find a journey
that needs the distinction (for example, a reviewer taking on a review exclusively, which is really
F5's need).

**F11 [SUBSTANTIVE] §6::"A status log that is damaged is detected, and derived views are regenerable from it — Observed on RC9" and "A dispatched request leaves a record — Saving Grace FR-015" — K.**
By the page's own definition, a Guarantee is "something users or other components rely on today,
with where it is promised or relied on". "Observed on RC9" is a behaviour: nothing cites a promise
or a party relying on it. FR-015 is a requirement of a Mission accepted this morning, so it is a
fresh commitment, not established reliance. A behaviour nobody has relied on, placed in the list
that "both options must keep or retire by explicit decision", raises the bar Option B must meet on
evidence of observation only.
*Recommendation:* move the first to "behaviour observed, reliance not shown". It may still belong
under E4. Keep FR-015 and label it "newly committed (Saving Grace), not yet relied on".

**F12 [SUBSTANTIVE] §4 S6::dependencies — K in framing, N in class.**
- **Framing (K).** The need is cast as a graph between units of one undertaking. "80% declare a
  dependency" counts the use of what the tasks step offers. The domain also says "A dependency may
  cross Undertakings", and J3 (C-002: "Whichever lands second rebases") and J8 show it. No row
  carries that; E7 is about composition, not dependency.
- **Class (N).** "Unresolved: what 'satisfied' means, and whether it can change" understates the
  reference. Clear Deck 2.4 (Decided) requires "conditions under which the dependency is satisfied,
  transferred, substituted or discharged", and says an established dependency "stays satisfied
  until it is discharged, transferred, substituted or otherwise legitimately resolved". What
  remains open is how a definition declares this (G11).
- **Scope.** "The dependency guard can be walked round through `blocked` … (Core issue 8382,
  reproduced again here)" is an assessment of the implementation. It belongs in the assessment.

*Recommendation:* state the need without "units", across undertakings as well. Class it Domain
(Decided, Clear Deck 2.4) with the *declaration in a definition* Unresolved. Move the 8382 point.

**F13 [SUBSTANTIVE] §4::classes missing or under-claimed on S11, S12, S13 and S17 — N.**
- S17 has no class at all ("Need shown" is not one of the five).
- S11 is "rule Unresolved". Yet rule 3 (ending someone else's attempt is an explicit, attributed
  decision by whoever allocated it, else the accountable party) is Decided, and taking on, giving
  back and withdrawing are Candidate. "Who may" is partly decided.
- S12: the endings table (attempt: interrupted / unsuccessful / finished as reported; Work Package:
  complete / abandoned; Undertaking: fulfilled / ended unfulfilled) is in the reference. The open
  part is a *shared vocabulary in definitions* (Q10, ADR-0089 Q3), not the meanings.

The two-class pattern ("need shown; rule unresolved") is mostly honest (see Concessions). Here it
hides settled parts.
*Recommendation:* class S17 (I would say Domain under D-13 operational intelligibility plus
Event Horizon D-5, or Unresolved). Split S11 and S12 into their Decided, Candidate and open parts.

### Minor

**F14 [MINOR] §4 S4 (and S8's "G1: decided (ADR-0089)")::"Domain as far as units have their own lifecycle: Charter ADR-0089, accepted" — K.**
ADR-0089 is a component's ADR ("The mission type references its work package lifecycle"), accepted
by the operator on 18 December. The page's Domain class is "Wayfinder's reference or the
Architect's recorded direction". A component contract written in the incumbent's vocabulary is
weaker standing than that, and it presupposes Mission Types and work packages.
*Recommendation:* cite it as a "component decision (Charter, accepted)", and find the Wayfinder
source if there is one (the Decided "Progression" paragraph on the work-packages page is close).

**F15 [MINOR] §6::"Work is not landed as reviewed without an independent review of record … Enforced at acceptance" — K.**
The record has 216 approvals (4.7%) by the same identity string as the implementer, 20
`ReviewerSelfApproval` events, and J1b, where `01-journeys.md` says the guarantee is "unenforced".
The domain adds that "A different reviewer label does not by itself establish independence", so the
string check can also pass work it should not. The page reads only the friction side ("misfires").
*Recommendation:* state the guarantee as promised (Saving Grace ruling (c); the Orchestrator-guide
disposition), and record its enforcement as partial both ways.

**F16 [MINOR] §4 S7::"173 plans were started with no completion recorded" — R.**
This may be format drift: phase events arrived with a generation, and nothing shows whether
`PlanCompleted` was emitted on every path. It may also be ordinary abandonment. It is not evidence
that the completion of a step is undeclared.
*Recommendation:* rest S7 on X-B and J2, or qualify the count.

**F17 [MINOR] §4 S17::"511 name no recognisable guard" — N.**
"Recognisable" means "matched by the delegate's keyword list", at about two-thirds precision. That
is a property of the list, not of the record.
*Recommendation:* say "511 matched none of the keywords used".

**F18 [MINOR] §4 Completion, Specialised::"completion by landing elsewhere with a reference (delivery)" — N.**
That acceptance does not establish incorporation (I-03, Decided as direction) is generic. J4's
publication by a merge is the same act in documentation. Only the *delivery-specific* realisation
is specialised.
*Recommendation:* state "incorporated or published elsewhere, with a reference" as Domain, and keep
the merge-to-branch form as Specialised.

**F19 [MINOR] §4 S13 — K.**
The only evidence cited is Saving Grace's re-stamps, which partly exist because approval is bound
to a lane SHA, an incumbent mechanism. The need is better supported than the page shows: J2 has the
same need ("kept as written", with an answers section appended).
*Recommendation:* cite J2. Otherwise the need reads as an incumbent workaround promoted to a
requirement.

### Dissent (kept even if the page is not changed)

**D1 [DISSENT] §3 S0::"This bears on what 'the executor' is for: it is one arrangement's instrument, not the gate to recorded work." — R.**
Even if true, this sentence is a conclusion about the incumbent's role, and a yardstick should not
carry it. A yardstick that tells the assessor what the executor is for has already started the
assessment. I would keep this objection even with F7 fixed.

## Count by direction

| Direction | Findings |
|---|---|
| Toward replacing (R) | F3, F4, F5, F6, F7, F8, F16, D1: **8** (1 blocking) |
| Toward keeping (K) | F9, F10, F11, F12 (framing), F14, F15, F19: **7** (0 blocking) |
| Neither (N) | F1, F2, F13, F17, F18 (and F12's class part): **5** (2 blocking) |

The R and K counts are balanced. The weight differs, though: the R findings cluster where the page
demotes a mechanism to incidental and loses the need the mechanism served (blocked, claimed,
topology guards, rejection target, store layout). That pattern is in the page, not in my lean: the
page applies Keystone's entanglement test to *mechanisms* correctly, and then does not carry the
underlying need forward as a row. The K findings cluster in framing (the D8 grouping, the
work-unit vocabulary, guarantees from observation). My own lean: as the opposed lens I searched
harder for omissions than for over-inclusions, which favours finding R items. The two blocking N
findings are omissions too.

## Where my lens does not apply, or the page is right against my expectation

- **`claimed` as a separate state is incidental.** I expected the "always immediate" claim to rest
  on two instances. It holds across all 5,585 pairs (F5).
- **Scope.** I found no row that designs a format, a field or a notation. The "Contract" column
  cites decisions; section 5 says "abilities, not modules"; X-B is labelled experiment evidence.
  Only S6's issue 8382 and S0's role sentence stray into assessment, not design.
- **The two-class rows are honest** on S4, S6, S14, S15 and S19. The need is shown and the rule
  genuinely sits with a named holder.
- **The Op counting is careful.** Excluding the 3,543 per-step records changes the conclusion.
- **The page's own bias section** already names its most exposed items: review, the
  submission/review split, the force rate falling tenfold. F10 asks only that the page act on its
  own warning.
- **The Orchestrator interface is not a guarantee.** This is sourced ("not a 4.x commitment yet"),
  and the dispositions assign its future to this assessment.
- **Governed versus ungoverned use, and an unavailable provider,** are carried as §6 guarantees with
  the decided transitional behaviour. A journey row would add little, because both are decided.
- **S9 and S18 (rework is not an override; an override is an attributed decision)** rest on Decided
  direction ("Ordinary, legitimate review rejection should not require exceptional force"), not on
  the force counts. They do not depend on the novelty reading the page warns about.

## Verdict

**Fit to use as the yardstick only after the blocking findings are fixed.**
- **F1:** make Decided direction an entry route, not only a cross-check.
- **F2:** add the attempt / Work Package / contribution distinction, the three concerns on a change
  of standing, and silence rules 4 and 5.
- **F3:** restore the content-identity need behind the topology guards.

As it stands, the page would mislead in a specific direction. The incumbent's mechanisms would be
scored against needs that are missing, so their cost would be visible and their function invisible.
And a reconstruction would not be held to Decided requirements that the thin journeys happened not
to exercise. The substantive findings make the comparison fairer, but they do not invert it.

## Open Packs artefacts used

`foundation/procedures/adversarial-squad-deployment.procedure.yaml`. I used its output contract
and its concession rule, and both were useful. The `[SEVERITY] file:anchor` form adapts well to
`section::row`. Its point-cut list (pre-spec, post-plan, pre-merge…) and its pre-load-the-diff step
assume a code change. For reviewing a research yardstick, nothing in it says how to check
*sufficiency* against a reference. I did that ad hoc, by diffing against the provisional yardstick
and the domain pages.

## Re-check of the second version

*Same reviewer, same profile, 21 December 2026. I read the revised §1, §4 (R1–R13), §5 (the Incidental and Specialised notes) and §9. I checked the quotations in R2, R4, R5, R6, R8 and R9 against Wayfinder `d01c443`. I did not re-review the other findings.*

**F1: RESOLVED.**
- §1 now gives two entry routes. Direction counts "whether or not a journey happened to exercise it", and journeys "do not decide whether a Decided requirement counts".
- §9 makes the yardstick the union of §4 to §7, and says "Its Decided items are now rows of section 4".
- Every item I listed as missing now has a row:
  - operational integrity and AS-04 (R1);
  - I-01 to I-05 (R3);
  - continuity not legality (R5);
  - AS-08 and duplicate refusal (R10);
  - human authority (R11);
  - independent utility, standalone operation and native delivery (R12);
  - the qualification on materially different lifecycles (R13).

**F2: RESOLVED.**
- R2 keeps intended work, the attempt and what it produced apart, and the "Standing of work" preamble applies it.
- R5 carries the three questions about a recorded change of standing.
- R6 carries all five silence rules, and names J3's deletion as the case for rule 5.

**F3: RESOLVED.**
- R4 states the need for an approval to say what it approved, with I-02/I-03, the Candidate wording and AS-07.
- R4's evidence column now says the record cannot tell a guard misfiring from a guard refusing correctly.
- The Guards Incidental note now names only "the particular arrangement of branches and worktrees … (R4 is the need they serve)".

**Quotation checks** (all six rows are correct in substance; two attributions are slightly off).

| Row | Result |
|---|---|
| R2 | Both quotations verbatim (`work-packages-and-execution.md`: "A Work Package outlives its attempts"; "They describe an attempt. They must not be taken for the intended work"). |
| R4 | "an acceptance names the identity of the content it accepted" is verbatim, Candidate as stated. AS-07 is Candidate as stated. |
| R5 | The three questions and "the record's keeper" answering admissibility match the table in `decisions-and-operational-history.md`. One nit: "Exceptional authority does not make stale information current" is on `work-packages-and-execution.md`, in a paragraph marked **Candidate** ("Three concerns…"), not on the cited page. The distinction is Decided; that sentence is not. |
| R6 | The five rules match verbatim in substance. Decided is correct. |
| R8 | "satisfied, transferred, substituted or discharged", "A dependency may cross Undertakings" and "can tell temporary unavailability from permanent impossibility" are all verbatim. Decided in part is correct. |
| R9 | "makes someone wait or check" is under Dependencies. But "Work that waits for a decision does not need anyone kept waiting with it" is under *Execution attempt*, not the "same section". Minor; cite the right section. |

**Did the revision introduce a new tilt?**

*Holding both options to requirements no journey exercised.* This is fair, and it is what F1 asked for. The requirements are Decided or Candidate direction, and §9 asks the same four questions of both options. Two cautions, neither blocking:

1. **The "What the journeys add" column of §4 tilts toward replacing.** Several cells record incumbent behaviour as a failing:
   - R10: RC9 "advances on a bare 'success' with nothing checked";
   - R11: "`accepted_by: system` on 107 Missions";
   - R5: Events refuses state names outside its ten (experiment X-C);
   - R2: a rejection, a re-claim and a restamp all recorded as moves of one package.

   These observations are accurate. But only the incumbent has a record that can be shown failing, while a reconstruction has none. Built into the yardstick, the column can only count against Option A.

   *Recommendation:* label such cells "incumbent observation, for the assessment", or move them to it. Keep the journey evidence that shows the *need*.

2. **§4's heading "Requirements that direction already holds" also includes Candidate items:** AS-04, AS-07, AS-08, INV-12, and the taking-on rule in R7. Each row states its standing, which is honest. The assessment should still weigh a Candidate item as a stated expectation, not as a Decided bar.

   This cuts neither way in itself. It would tilt only if one option were failed on a Candidate row alone.

No new tilt toward keeping found.

**Verdict on the second version:** the three blocking findings are resolved. The page is fit to use as the yardstick. The two cautions above and the two citation nits (R5, R9) are worth fixing, but none would mislead the comparison.
