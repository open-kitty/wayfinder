---
okf_version: "0.2"
title: "Operation Crossroads: needs and minimum definition semantics, recovered from journeys"
description: "Needs and minimum definition semantics for definition-driven execution, recovered from recorded journeys and counted use, as the yardstick for assessing Core. Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, crossroads, yardstick, definition-semantics, journeys, requirements, core]
related:
  - research/operation-crossroads-2026-12
  - research/operation-crossroads-2026-12/supplying-side
  - research/operation-crossroads-2026-12/commission
  - research/keystone-dispositions-2026-12
  - architecture/domain/operational-coordination
  - architecture/domain/work-packages-and-execution
  - architecture/domain/guarantees
  - adr/0007-core-executes-work-and-consumes-established-governance
  - adr/0008-operational-coordination-decides-transitions-and-events-records-them
audience:
  - profile: architect
    guidance_text: The yardstick for assessing surviving Core and a reconstruction, with each requirement's class, source and standing, and the unresolved requirements held for the Architect.
  - profile: kitty-maintainer
    guidance_text: What recorded use shows about the incumbent's lifecycle, guards, overrides and records, with counts, and where reliance is and is not shown.
  - profile: software-engineer
    guidance_text: The minimum semantics a definition must be able to express, and the abilities that must come from whatever carries the work, without any format design.
---

# Operation Crossroads: needs and minimum definition semantics, recovered from journeys

*Synthesis by the research session's lead, 21 December 2026. Second version, revised
after an opposed review ([record](./evidence/yardstick-opposed-review.md)) and a verification of its numbers and
quotations ([record](./evidence/yardstick-verification.md)); what each changed is in section 11. Sources: two
delegate records, [the journeys record](./evidence/journeys.md) (eight journeys read from recorded instances) and
[the recorded-use record](./evidence/recorded-use.md) (the repositories' own committed Mission and Op history, counted),
and Wayfinder's reference at [`d01c443`](https://github.com/open-kitty/wayfinder/tree/d01c44323451766600022304c206dc3f9f0f7644/docs). Research evidence with candidate readings. It
decides nothing, designs no definition format, state machine or executor, and assesses no
implementation. It is not architecture and not a decision.*

## 1. Why this exists, and what it is not

Keystone [D8's candidate sequence](../../context/architect-handover-2026-12-21-keystone-consolidated.md#d8--definition-driven-undertaking-execution) puts "recover requirements from contrasting real
journeys; specify minimum expressive definition semantics" before the assessment of
surviving Core. Keystone's [research](../keystone-dispositions-2026-12/README.md#17-recommended-follow-up-undertakings-and-a-sequence) named that step U1. It had not been done when
Crossroads was commissioned. On 21 December the Architect ruled, as [the dispatcher relays it](./commission.md#the-architects-dispositions-of-21-december-as-relayed): "Incorporate the substance of U1 into the initial research activity of
Crossroads. Recover the actual needs and minimum required definition semantics from
representative undertaking journeys before assessing the incumbent executor against
them. Use existing Keystone and Clockwork research rather than repeating completed work.
The assessment must distinguish: Intended domain semantics. Legitimate specialised
behaviour. Incidental implementation assumptions. Actual contractual and operational
guarantees. Unresolved requirements. Do not redesign or implement the successor FSM
during this assessment."

The same direction is now recorded in Wayfinder, confirmed first-hand
([Crossroads and Saving Grace context](../../context/architect-handover-2026-12-21-crossroads-saving-grace.md), section 1;
[roadmap](../../plans/roadmap.md#operation-crossroads-the-yardstick-first)): "Recover actual needs from
representative undertaking journeys and determine the minimum expressive and execution
semantics those journeys require before assessing surviving Core", and "Do not use the
historical Core implementation as the normative yardstick."

This page is that substance. Its requirements come by two routes, and each row says
which:

- **Direction:** the Architect's recorded direction or Wayfinder's reference already
  holds it. It is a requirement whether or not a journey happened to exercise it.
- **Journeys:** a recorded journey or the counted record shows the need.

The journeys rank, sharpen and challenge what direction holds. They do not decide
whether a Decided requirement counts: the non-software journeys rest on a handful of
narratives, and a requirement they did not exercise is not thereby absent.

Each row carries one of five classes, the Architect's:

| Class | Meaning here |
|---|---|
| **Domain** | Intended domain semantics. The source and its standing are given (Decided, accepted ADR, Candidate, component decision) |
| **Specialised** | Legitimate specialised behaviour: a journey shows a real need for some kind of undertaking, so it belongs in that kind's definition or in a capability an executor offers, not in the generic mechanism |
| **Incidental** | Incidental implementation assumption: an artefact of the incumbent or of one method. It fails Keystone's test: "a constraint is entanglement if it holds only for one way of working and nothing in the intended semantics needs it". Where a mechanism is incidental, the need it serves is stated in its own row |
| **Guarantee** | Actual contractual or operational guarantee: something promised or relied on today, with where |
| **Unresolved** | The need is shown, or direction asks for it, and no record decides how. The open part and its holder are named |

That Core does something is not evidence of a need. That a journey forced its way round
Core is not evidence that Core is wrong: the same record often fits a guard misfiring and
a guard refusing correctly.

## 2. The evidence, and how far it reaches

**Journeys read** ([the journeys record](./evidence/journeys.md); each from at least one recorded instance):

| | Journey | Instances |
|---|---|---|
| J1 | Software delivery with rework, dependencies and parallel work | Saving Grace's own Mission (11 work packages; Core `47def1b9`); one ordinary feature Mission chosen by script (Core `eacde182`) |
| J2 | Research with a loop and contradictory findings | Clockwork, Keystone, Crossroads itself (Wayfinder `d01c443`) |
| J3 | Retirement and remediation | Saving Grace read as a retirement; two small Core retirements |
| J4 | Documentation and knowledge work | A Charter documentation Mission; the Wayfinder Keystone reconciliation |
| J5 | Migration of work in flight | Saving Grace's FR-009 and FR-010 and its salvage journey (decisions and tests; no recorded salvage) |
| J6 | The governed Op | All Wayfinder Op records; 182 Charter Op records by script |
| J7 | Landing and qualification (work that is a decision about other work) | A Wayfinder landing; two Open Packs procedures |
| J8 | A programme across repositories | Forward Bearings |

**Recorded use** ([the recorded-use record](./evidence/recorded-use.md)): 1,062 Missions and 78,652 status-log lines in
five repositories (3 lines unparseable); 38,050 work-package moves recorded at the time
(a further 2,391 were reconstructed by migration and are excluded from every count
below); 749 requested Ops in six repositories.

**How far this reaches. Read before using any number.**

- Every record is from the Spec Kitty ecosystem's own repositories; 82% of Missions are
  in Core, the instrument itself.
- 97.3% of Missions are `software-dev` (1,033 of 1,062). The 27 others produced
  documents; the newer ones have no work packages at all.
- 82% of dated Missions were created between June and November 2026. The median time
  from creation to acceptance is 2.6 hours, and agents make most moves. Long-running,
  multi-person or interrupted undertakings are almost absent, so waits, takeovers and
  reassignments would rarely arise.
- The records hold only work done inside the instrument. "Never used" can mean
  prevented, unnecessary or worked around.
- Not recovered from any record: a real salvage of an in-flight Mission; a research run
  under a research definition; an undertaking recorded as ending unfulfilled; a takeover
  of one performer's attempt by another; a publishing lifecycle such as acceptance
  scenario [AS-11](../../architecture/acceptance-scenarios.md)'s.

So the software-delivery needs rest on a large record of one team's practice, and the
needs of every other kind of undertaking on a few narratives. The minimum semantics
cannot yet be derived with equal confidence for the journeys [D8](../../context/architect-handover-2026-12-21-keystone-consolidated.md#d8--definition-driven-undertaking-execution) asks the mechanism to
carry.

**The grouping in section 5 is [D8](../../context/architect-handover-2026-12-21-keystone-consolidated.md#d8--definition-driven-undertaking-execution)'s**, adopted because the direction is stated in those
six concerns. No journey asked for it, and it makes delivery's shape easy to mistake for
the default. Needs of the other journeys are given rows of their own.

## 3. Is a definition needed at all?

| # | Requirement | Class | Route | Evidence |
|---|---|---|---|---|
| S0 | Work can be recorded under no executable definition and still leave an attributable record with one ending and an outcome | **Domain** ("a Governed Operation may need none": [Architect's answer 4 of 21 December](../../context/architect-answers-2026-12-21-keystone-reconciliation.md#4-d8-the-executor-judges-the-definitions-conditions), on [`architecture/domain/operational-coordination.md`](../../architecture/domain/operational-coordination.md#definition-driven-execution)) | Both | 749 requested Ops. Every recorded research undertaking (Clockwork, Keystone, Forward Bearings, this one) and the Wayfinder documentation reconciliation ran as an Op: "It needed no Mission" ([Keystone research §12](../keystone-dispositions-2026-12/README.md#12-method-limits-and-evidence)). In Charter, requested Ops outnumber Missions (127 against 71); Wayfinder records Ops only; in December to the 21st there were 126 requested Ops against 12 Missions created across the six repositories |

*What this does and does not show.* It shows that work can be recorded without an
executable definition. It does not show that research needs no progression: the
recorded research had one (publication after an opposed review whose findings are
answered; reopening by disposition). That progression was carried by authored
procedures in Open Packs and by the Architect's dispositions, outside any executor. The
research Mission Type those undertakings did not use is the linear one that requires a
substantive specification, so not using it is evidence about that definition. Of the
749 requested Ops, 570 are "fix or deliver a tracker issue", which is software
delivery; December's 126 include 50 written by research sessions of this same kind.
What a research or documentation undertaking needs from a definition is U-10, open.

*What the Op record lacks, on the same evidence:* nothing notices an Op left open (one
Charter Op open five weeks; 22 Core Ops closed only by a sweep at a median age of about 14
days); evidence references point into scratch directories; the action vocabulary is the
software Mission's step names; no Op names a Mission or a work package (0 of 749).
3,543 of Core's 4,045 Op records are automatic per-step records written during
Missions, closed within five seconds by the delegate's count and linked to nothing: an Op count that includes
them overstates requested Ops about six-fold across the six repositories (4,439 records
against 749) and eight-fold in Core (4,045 against 502).

## 4. Requirements that direction or the reference already holds

Any realisation is held to these, whatever the journeys exercised. Each row gives its
standing. A Decided item is a bar. A Candidate item ([AS-04](../../architecture/acceptance-scenarios.md), [AS-07](../../architecture/acceptance-scenarios.md), [AS-08](../../architecture/acceptance-scenarios.md), INV-12, and
the taking-on wording in R7) is an expectation the reference proposes; it is weighed as
such.

The right-hand column is not part of the requirement. It holds what the journeys and
the record show, as observations for the assessment. Only the incumbent has a record
that can show a failing, so these cells say more about it than about any alternative;
that is an asymmetry of evidence, not a finding against it.

| # | Requirement | Source and standing | Observations for the assessment |
|---|---|---|---|
| R1 | **Operational integrity.** No transition outside the definition and the applicable authority; after an interruption the work continues as the same Work Package "without a silently duplicated or lost effect" | [D8](../../context/architect-handover-2026-12-21-keystone-consolidated.md#d8--definition-driven-undertaking-execution): "Preserve operational integrity" (Decided, 21 December). [AS-04](../../architecture/acceptance-scenarios.md) (Candidate) | Nothing recorded tests it under concurrency: almost all Missions ran serially within hours |
| R2 | **Intended work, the attempt to do it, and what it produced are kept apart.** "A Work Package outlives its attempts"; identity, actor, start, ending and governance context "describe an attempt. They must not be taken for the intended work" | [`work-packages-and-execution.md`](../../architecture/domain/work-packages-and-execution.md#three-things-kept-apart), "Three things kept apart" (Decided, [Decision 3 of 11 December](../../context/architect-disposition-2026-12-11-hidden-treasure.md#decision-3--shared-work-semantics)) | The record has one state per work package, so a rejection, a re-claim and a restamp all appear as moves of the package. 1,303 successive claims on the same package are further attempts by this reading; in at most 568 the actor string differs (an upper bound: the strings are unstable) |
| R3 | **No fact about a contribution is inferred from another.** Production does not establish acceptance, acceptance incorporation, incorporation permission to retire; ending does not establish fulfilment | Invariants [I-01 to I-05](../../architecture/domain/guarantees.md#semantic-invariants-i-01-to-i-08) ([`guarantees.md`](../../architecture/domain/guarantees.md); "None is inferred from another. Decided" on [the work-packages page](../../architecture/domain/work-packages-and-execution.md#contribution-and-disposition)) | About 400 forces record completion after a merge made outside the tool: incorporation and the recorded state had separated, and an override joined them |
| R4 | **An approval or acceptance states what it approved, and incorporation can show that what landed is what was approved** | [I-02 and I-03](../../architecture/domain/guarantees.md#semantic-invariants-i-01-to-i-08) (Decided as direction); ["an acceptance names the identity of the content it accepted"](../../architecture/domain/work-packages-and-execution.md#contribution-and-disposition) (Candidate); [AS-07](../../architecture/acceptance-scenarios.md) (Candidate) | J1: approvals bound to a commit; six restamps in Saving Grace when the content changed under review. About 200 to 270 forces name a branch, lane or topology guard. The record cannot tell which of those were the guard misfiring on an arrangement it did not expect and which were the guard correctly refusing because it could not establish what had been reviewed |
| R5 | **Three questions about a recorded change of standing are kept apart:** is the record admissible against the current state; is the change legal under the domain's rules; was the actor entitled. The record's keeper answers the first only. "Exceptional authority does not make stale information current" (Candidate, on [the work-packages page](../../architecture/domain/work-packages-and-execution.md#endings-and-what-follows)) | [Architect's confirmation of 13 December](../../context/architect-confirmation-2026-12-13-option-a.md); [`decisions-and-operational-history.md`](../../architecture/domain/decisions-and-operational-history.md#legality-and-the-consistency-of-the-record) (Decided as to the distinction). [Event Horizon D-2](../../context/architect-disposition-2026-12-17-event-horizon.md#d-2--event-admissibility) and [the direction of 18 December](../../context/architect-direction-2026-12-18-event-horizon-reconciliation.md): Events records continuity, not legality (Decided; [ADR-0008](../../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md) Proposed) | Released Events refuses state names outside the incumbent's ten on every durable path, and one fold applies no edge table ([experiment X-C](./supplying-side.md)). The record's `force` flag answers none of the three |
| R6 | **Silence and takeover.** Silence establishes nothing; whether a second taker can be refused is declared by the arrangement; ending someone else's attempt is an explicit, attributed decision; a taken-over attempt's late effects are refused or arrive as conflict; work that cannot be repeated needs enforceable exclusivity | [Five rules](../../architecture/domain/work-packages-and-execution.md#silence-takeover-and-exclusivity), Decided ([answers of 12 December](../../context/architect-answers-2026-12-12-first-assembly.md#2-silence-takeover-and-exclusivity)) | Unexercised: no takeover in any record. 46 work packages sit in `claimed` or `in_progress` in Missions nobody ended. J3's irreversible deletion is the case rule 5 is for |
| R7 | **Taking work on is visible and under a declared constraint** (none, exclusive, a required set of holders); work is allocated or offered | [Rules 2 and 5](../../architecture/domain/work-packages-and-execution.md#silence-takeover-and-exclusivity) (Decided); "Allocate or offer the work" ([`operational-coordination.md`](../../architecture/domain/operational-coordination.md#responsibilities), responsibilities); taking on, giving back, withdrawing (Candidate) | J7: "claim before touching". Of 5,585 claim-then-start pairs the median gap is about zero seconds and none exceeds an hour: the need is real, a separate state for it is not shown |
| R8 | **Dependencies.** Ordering and availability are two meanings; a dependency states the conditions under which it is "satisfied, transferred, substituted or discharged", may cross Undertakings, and the dependent "can tell temporary unavailability from permanent impossibility" | [`work-packages-and-execution.md`](../../architecture/domain/work-packages-and-execution.md#dependencies), Dependencies; [Clear Deck 2.4](../../context/architect-disposition-2026-12-11-clear-deck.md#24-established-dependencies) (Decided in part) | 80% of Missions with work packages declare one (816 of 1,026; 5,346 edges), all inside one Mission and none saying what satisfies it. J3 and J8 show dependencies across undertakings, held in prose |
| R9 | **Work can stand waiting, on something named, and resume** | [Dependencies](../../architecture/domain/work-packages-and-execution.md#dependencies): each meaning "makes someone wait or check". [Execution attempt](../../architecture/domain/work-packages-and-execution.md#execution-attempt): "Work that waits for a decision does not need anyone kept waiting with it" (both on [the work-packages page](../../architecture/domain/work-packages-and-execution.md)) | `blocked` was entered 49 times; 25 resumed to work. J4 used it and resumed 40 seconds later. Few waits would arise in Missions that last hours |
| R10 | **Unsupported or unauthorised execution semantics are refused explicitly, not silently degraded**; duplicate definition identifiers are refused, not ranked | [AS-08](../../architecture/acceptance-scenarios.md) (Candidate); [ADR-0007 §2](../../adr/0007-core-executes-work-and-consumes-established-governance.md#2-where-a-mission-type-definition-comes-from-d-1a) (accepted) | Saving Grace's closed-world reader is one realisation. On RC9 a custom Mission Type's steps advance on a bare "success" with nothing checked |
| R11 | **Human authority is not a mandatory step**, and software executing a transition holds no decision right | The [agreed design of 17 December](../../context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md) (Decided); [INV-12](../../architecture/invariants.md#inv-12-human-in-charge-is-authority-not-a-mandatory-step) (Candidate) | `accepted_by: system` on 107 Missions; acceptance recorded under agent or system identities as often as under human ones |
| R12 | **Independent utility of Charter, Events, Open Packs and Doc Kitty; no compulsory mediation**; standalone operation without a service, governed operation against a released Charter; guidance delivered natively to the performer's harness | [Handover of 21 December §1](../../context/architect-handover-2026-12-21-keystone-consolidated.md#1-executive-direction) (Decided); [A2 of 19 December](../../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md); [ADR-0007 responsibility 5](../../adr/0007-core-executes-work-and-consumes-established-governance.md#1-cores-responsibility-d-1) (accepted) | Not exercised by the journeys read. It bears on how the work is arranged, which is where the two options differ by construction |
| R13 | **Qualification demonstrates materially different lifecycles through one mechanism**, "not merely reproduce the existing nine-lane software-development state machine" | [Roadmap §8](../../plans/roadmap.md#8-a-future-undertaking-definition-driven-transition-execution) (Decided); [D8](../../context/architect-handover-2026-12-21-keystone-consolidated.md#d8--definition-driven-undertaking-execution) step 5; [AS-11](../../architecture/acceptance-scenarios.md) (Decided as illustrative) | No journey with a different lifecycle is on record (U-10) |
| R14 | **Eight distinctions are preserved:** operational reality and execution state; contribution completion and integration; undertaking fulfilment and authorised acceptance; lifecycle terminality and migration safety; applicable governance and the availability of its provider; execution versus coordination and event recording; lifecycle legality versus record continuity and integrity; higher-level coordination versus individual execution and delegation. "A merge is evidence of integration, not universal fulfilment" | [Crossroads and Saving Grace context](../../context/architect-handover-2026-12-21-crossroads-saving-grace.md), section 1 (Decided, confirmed first-hand); [roadmap](../../plans/roadmap.md#operation-crossroads-the-yardstick-first) | The record often has only the administrative state. About 400 forces record completion after a merge made outside the tool; 352 Missions have every work package terminal and neither acceptance nor merge recorded (largely a format effect); 59 are left open with no ending. The handover's own examples ("PR-landed work with stale administrative state; cancelled but unfulfilled undertaking") are all present in the counted record |

## 5. What a definition must be able to say

"Contract" names the gap in Charter's released contract (`contract-packs-v0.1.0-rc.4`),
as tabled in [the supplying-side record](./supplying-side.md) (G1 to G15), where one applies. Charter's ADRs
are component decisions, accepted by the operator; they are cited as such, not as
domain direction.

### Steps and actions

| # | It must be possible to say… | Class | Route | Evidence | Contract |
|---|---|---|---|---|---|
| S1 | which steps exist, what each is for and who performs it | **Domain** ([D8](../../context/architect-handover-2026-12-21-keystone-consolidated.md#d8--definition-driven-undertaking-execution) table) | Both | Every journey with a definition | Expressible today |
| S2 | what a step entails as a request an executor can act on: the kind of performance (a person, an agent, a deterministic check, an external system), whether once or per unit of work, and what must be provided | **Domain** ([D8](../../context/architect-handover-2026-12-21-keystone-consolidated.md#d8--definition-driven-undertaking-execution): "distinguish declared conditions/actions from implementation of the corresponding capabilities") | Both | J3: an irreversible deletion requested after a guard and a baseline. J4 and J7: publication and merging done by someone outside every step, after which the result exists | G10: decided in part ([Charter ADR-0050](https://github.com/open-kitty/spec-kitty-charter/blob/e36af03d06a7ab1821002e1bf691d39cd3f0ad47/docs/adr/0050-mission-types-and-lifecycles-as-declared-state-machines.md) decisions 15 and 16, a component decision), not built |

**Incidental:** literal CLI command strings in substeps (the definition calls the
executor by verb); step names taken from the software pipeline for research.

### Progression

| # | It must be possible to say… | Class | Route | Evidence | Contract |
|---|---|---|---|---|---|
| S3 | that progression is more than a sequence: an undertaking can go back (re-frame after starting; a challenge sends findings back; residue sends a retirement back; an acceptance is reopened), and can end at its first step (triage finds the work not worth doing) | **Domain** ([D8](../../context/architect-handover-2026-12-21-keystone-consolidated.md#d8--definition-driven-undertaking-execution): "permitted sequences and dependencies") | Both | J1: Saving Grace's specification rewritten the day it was created; a feature Mission accepted twice around a failed mission review. J2: Clockwork and Keystone reopened by dispositions. J7: triage. In the phase record, order differs from the canonical one in only 7 of 718 Missions: the pipeline is run as a line and the loops live below it | G2: decided ([ADR-0050](https://github.com/open-kitty/spec-kitty-charter/blob/e36af03d06a7ab1821002e1bf691d39cd3f0ad47/docs/adr/0050-mission-types-and-lifecycles-as-declared-state-machines.md) decisions 8 to 11), not built |
| S4 | that units of work keep their own pace while others are elsewhere | **Domain** in part ("Progression" on [the work-packages page](../../architecture/domain/work-packages-and-execution.md#execution-attempt); [Charter ADR-0089](https://github.com/open-kitty/spec-kitty-charter/blob/e36af03d06a7ab1821002e1bf691d39cd3f0ad47/docs/adr/0089-the-mission-type-references-its-work-package-lifecycle.md), a component decision). **Unresolved:** whether "the current step" belongs to the undertaking, to each unit, or to both | Journeys | J1: in the feature Mission one package was approved while another was still in review and then sent back; 28.8% of 4,762 work packages were sent back at least once, each on its own. J2: lenses each at their own stage | No decision found |
| S5 | how units of work come to exist: a step creates them, there may be none, more may be added later | **Domain** ("Work Package decomposition is contextual. Do not fix it universally": [ruling 4 of 17 December](../../context/architect-rulings-2026-12-17-event-horizon-executable-lifecycles.md#1-the-six-rulings-as-relayed)) | Both | 36 Missions have no work packages; J3's absence check can find a new liability | G11: no decision found |
| S6 | what each dependency is on, and what satisfies it (R8) | **Domain** (R8). **Unresolved:** how a definition declares it | Both | See R8 | G11: no decision found |
| S7 | when a step is finished | **Unresolved** | Journeys | J2: "sufficient" was a judgement, not a condition. The scratch spike [X-B](./experiments.md) ([record](./evidence/x-b-record.md)): a loop that advanced at first satisfaction silently skipped an optional move | No decision found |

**Incidental:** the strict sequence where it is only the incumbent's default.

### Standing of work and of what it produces

[D8](../../context/architect-handover-2026-12-21-keystone-consolidated.md#d8--definition-driven-undertaking-execution) calls this lifecycle. R2 applies: a definition that gives one state list to "the work
unit" has merged the work, the attempt and the contribution, and should be read with
that in mind.

| # | It must be possible to say… | Class | Route | Evidence | Contract |
|---|---|---|---|---|---|
| S8 | the states, moves and endings that apply, in the definition's own words | **Domain** ([the agreed design of 17 December](../../context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md#3-seven-further-dispositions), item 4, Decided: "State vocabulary belongs to the authored lifecycle definition"; [Event Horizon D-1 and D-4](../../context/architect-disposition-2026-12-17-event-horizon.md#d-1--work-package-lifecycle-definitions)) | Both | J2 and J3 have units that are not work packages (a line of inquiry, a liability) | G1: decided ([ADR-0089](https://github.com/open-kitty/spec-kitty-charter/blob/e36af03d06a7ab1821002e1bf691d39cd3f0ad47/docs/adr/0089-the-mission-type-references-its-work-package-lifecycle.md)), not built; no Charter read serves a lifecycle (G15) |
| S9 | that non-acceptance is followed by a further attempt, a changed Work Package or abandonment, as a decision; and whether the next attempt starts afresh or continues, and who takes it | **Domain** ("Rework is a further attempt, not a new piece of work, unless what is intended has changed", Candidate, on [the work-packages page](../../architecture/domain/work-packages-and-execution.md#endings-and-what-follows); the [Architect's confirmation of 13 December](../../context/architect-confirmation-2026-12-13-option-a.md): "Ordinary, legitimate review rejection should not require exceptional force") | Both | 1,801 rejection moves; 947 carry a verdict, 724 a review reference. 1,065 of them are marked `force` by the tool itself, with a reason it writes ("backward rewind"). Rejections return to the first state far more often (918) than to work in progress (44): one legitimate way to record a fresh attempt and its taker, and a choice a definition makes | Expressible as a lifecycle transition today |
| S10 | that acceptance of a contribution is not the end of the work: accepted work can return to work | **Domain** (I-02, I-03; open vocabulary) | Both | 195 moves out of `approved` back to work, almost all recorded as forced | Expressible |
| S11 | moves that belong to no step: giving work back, withdrawing it, cancelling it, reopening it | **Domain** for ending someone else's attempt (rule 3, Decided); taking on, giving back and withdrawing are Candidate. **Unresolved:** whether a step's declared moves restrict when a move may be made. [Charter ADR-0089](https://github.com/open-kitty/spec-kitty-charter/blob/e36af03d06a7ab1821002e1bf691d39cd3f0ad47/docs/adr/0089-the-mission-type-references-its-work-package-lifecycle.md) question 2 was ruled on 18 December: the contract does not restrict it, and the rule is left to the execution undertaking | Both | J1 and J7. In the control definition written for the experiments, 18 of 27 lifecycle moves are performed by no step | No decision found |
| S12 | what each ending means | **Domain** for the meanings (the endings table on [the work-packages page](../../architecture/domain/work-packages-and-execution.md#endings-and-what-follows): an attempt interrupted, unsuccessful or finished as reported; a Work Package complete or abandoned; an Undertaking fulfilled or ended unfulfilled). **Unresolved:** a shared vocabulary of outcomes in definitions (Keystone research [Q10](../keystone-dispositions-2026-12/README.md#16-questions-requiring-architectural-judgement-d5-to-d9); [ADR-0089](https://github.com/open-kitty/spec-kitty-charter/blob/e36af03d06a7ab1821002e1bf691d39cd3f0ad47/docs/adr/0089-the-mission-type-references-its-work-package-lifecycle.md) question 3) | Both | No Mission is recorded as abandoned; 59 are left open with 304 work packages stranded. `canceled` was entered 12 times. J7's outcomes are land, rescope and close | G6 and G7: direction only, or no decision |
| S13 | that new evidence attaches to work standing where it is, and that a record is corrected by a later entry, without pretending to move | Need shown (**Domain**: "Do not silently rewrite history"). Representation **Unresolved**. [Ruling 5 of 17 December](../../context/architect-rulings-2026-12-17-event-horizon-executable-lifecycles.md#1-the-six-rulings-as-relayed) defers "concrete progression facts, override representations, and continuity and projection contracts" to the execution undertaking; that it covers attaching evidence is this page's reading | Journeys | J2: Clockwork's pages "kept as written", with answers appended. Saving Grace: six forced backward-and-forward moves to re-stamp a submission, four moves to attach one commit stamp to an approval (partly an effect of binding approval to a commit). 101 moves from `done`, `approved` or `for_review` to the same state | No decision found |
| S14 | the standing of a finding (verified, relayed, self-attested, withdrawn, kept as dissent), which changes under challenge | **Specialised** (research) | Journeys | J2 | Not expressible |
| S15 | a validation accepted with stated caveats | **Specialised** (documentation) | Journeys | J4 | Not expressible |

**Specialised** (shown for software delivery): subtasks under a unit (median 5);
requirement identifiers and coverage (no non-software journey used any: the [ADR-0092](https://github.com/open-kitty/spec-kitty-charter/blob/e36af03d06a7ab1821002e1bf691d39cd3f0ad47/docs/adr/0092-a-mission-type-declares-its-requirement-kinds.md)
test passes in the records).

**Incumbent affordance, need not shown:** separate "submitted" and "under review"
points. They were introduced in March 2026 and used in 844 Missions since, which is use
of what is offered. No journey asks to tell the two apart. The nearest sourced need is
R7 applied to a reviewer taking a review on.

**Incidental:** a separate `claimed` state (R7 is the need); one shared `blocked` state
(R9 is the need; the evidence that it is unneeded as a state is weak); a state list
shared by every kind of undertaking.

### Guards

| # | It must be possible to say… | Class | Route | Evidence | Contract |
|---|---|---|---|---|---|
| S16 | which condition applies to which move, per kind of undertaking | **Domain** ([D8](../../context/architect-handover-2026-12-21-keystone-consolidated.md#d8--definition-driven-undertaking-execution)). **Unresolved:** whether guards bind the arrangement that runs the definition, and whether a closed built-in list is part of the contract (Keystone research [Q11](../keystone-dispositions-2026-12/README.md#16-questions-requiring-architectural-judgement-d5-to-d9)) | Both | No guard was shared across J1 to J4: review with evidence; zero callers; absence of a removed thing; issue verdicts terminal. Charter's contract fixes six built-in guards, three of them about review | Guards on lifecycle moves expressible; on undertaking-level moves, no place to put them |
| S17 | a condition on a fact about the world, and what the guard is given to judge it | **Domain** (guards). **Unresolved:** the guard's input (G9) | Journeys | J3: "zero callers" before an irreversible step; completion as absence that fails on reintroduction | G9: prose only |
| S17a | for an executable asset (a guard's code, for instance), that registration, adoption, trust, authorisation and execution are distinct, and that the outcomes unavailable, unauthorised, failed and passed are kept apart | **Domain** ([rulings of 21 December](../../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md), section 3, Decided: "one does not intrinsically confer the next"; "If a required guard cannot execute, truthfully distinguish unavailable, unauthorised, failed and passed"; [on the reference](../../architecture/logical-architecture.md#executable-assets-trust-and-authority)). **Unresolved:** where the consequences of a required guard that cannot run are declared (Keystone research Q11) | Direction | The scratch spike X-B refused a pack-supplied guard the host had not granted with its own outcome, distinct from a failed guard | Pack-code trust: open in Wayfinder |
| S18 | what a built-in condition means | **Unresolved** | Journeys | [X-B](./experiments.md): the software control cannot run without five guard meanings that exist nowhere in the definition; they moved from the executor into the host and did not vanish | Closed list of names, no meaning published |
| S19 | which condition refused, when a move is refused or set aside | **Domain** ([Event Horizon D-5](../../context/architect-disposition-2026-12-17-event-horizon.md#d-5--overrides): an override is an authorised decision with scope and rationale; design quality [D-13](../../architecture/domain/guarantees.md#design-qualities-d-01-to-d-27), operational intelligibility) | Both | Of 2,176 forces a person or agent chose, 298 gave no reason, and 511 of the free-text reasons matched none of the keywords used to group them. The record cannot tell an over-tight guard from carelessness | — |

**Specialised** (review-bearing kinds): independent review with an evidence reference
before approval. The domain prescribes "no mandatory review stage", so it is not
generic. Where established it is a guarantee (section 7).

**Incidental:** the particular arrangement of branches and worktrees the incumbent's
guards assume (R4 is the need they serve); judging review independence by comparing
identity strings, which are unstable (257 string forms over the moves counted) and
unrecorded on 14.6% of moves, so the check can both refuse and pass wrongly.

### Overrides and decisions

| # | It must be possible to say… | Class | Route | Evidence | Contract |
|---|---|---|---|---|---|
| S20 | that an authorised party set a rule aside: who, on what authority, for what scope, why | **Domain** ([Event Horizon D-5](../../context/architect-disposition-2026-12-17-event-horizon.md#d-5--overrides), Decided: "A Boolean force flag is not, in itself, evidence of authority") | Both | `force` today mixes three things: the tool's own marker (at least 2,551 of 4,727 forced moves), rework, and real overrides. Its rate fell from 61% of moves in February to 6 to 9% in October and November | Representation deferred ([ruling 5](../../context/architect-rulings-2026-12-17-event-horizon-executable-lifecycles.md#1-the-six-rulings-as-relayed)) |
| S21 | that a decision by the accountable party during the run changes what follows, and that later moves cite it | **Domain** ([decisions and operational history](../../architecture/domain/decisions-and-operational-history.md)). Running work may move to another definition by an authorised decision, if integrity is preserved ([rulings of 21 December](../../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md), section 2, Decided). **Unresolved:** how a decision binds a running definition, and who authorises the move ([`plans/open-decisions.md`](../../plans/open-decisions.md#whether-work-in-flight-keeps-its-definition), "whether work in flight keeps its definition") | Journeys | Saving Grace took twelve rounds of rulings; they exist only inside free-text reasons | No decision found |
| S22 | that a step is waiting on a question, and that an unanswered question is not an approval | **Domain** ([`operational-coordination.md`](../../architecture/domain/operational-coordination.md#responsibilities), responsibilities) | Both | 258 planning decision points were resolved as "deferred" with no answer; J1 and J2 both continued with a gap stated | Decision points not expressible ([Open Packs issue 433](https://github.com/open-kitty/open-packs/issues/433)) |

### Completion

| # | It must be possible to say… | Class | Route | Evidence | Contract |
|---|---|---|---|---|---|
| S23 | when a step and when the undertaking is complete, over the standing of its work and over facts about the world | **Domain** ([D8](../../context/architect-handover-2026-12-21-keystone-consolidated.md#d8--definition-driven-undertaking-execution); [answer 4](../../context/architect-answers-2026-12-21-keystone-reconciliation.md#4-d8-the-executor-judges-the-definitions-conditions): the executor "judges only the definition's declared completion conditions") | Both | J3: completion is demonstrable absence. [X-B](./experiments.md): after an override into a terminal state, a completion that counts states closed as done while one that re-checked the world refused | G5: decided ([ADR-0089](https://github.com/open-kitty/spec-kitty-charter/blob/e36af03d06a7ab1821002e1bf691d39cd3f0ad47/docs/adr/0089-the-mission-type-references-its-work-package-lifecycle.md) decision 5), not built. G8: only blocking expected outputs ([ADR-0050](https://github.com/open-kitty/spec-kitty-charter/blob/e36af03d06a7ab1821002e1bf691d39cd3f0ad47/docs/adr/0050-mission-types-and-lifecycles-as-declared-state-machines.md) decision 13) |
| S24 | that the result was incorporated or published elsewhere, with a reference | **Domain** (I-03: acceptance does not establish incorporation) | Both | About 400 forces record it as an override in delivery; J4's publication by a merge is the same act in documentation. The merge-to-branch form is **Specialised** | No decision found |
| S25 | nothing about whether the Objective is fulfilled | **Domain** ([answer 4](../../context/architect-answers-2026-12-21-keystone-reconciliation.md#4-d8-the-executor-judges-the-definitions-conditions): fulfilment stays with the accountable party) | Both | J2: "sufficient" was judged after publication. Saving Grace: "not Mission fulfilment" | — |

**Specialised:** ending with stated losses accepted by the accountable party
(retirement); an aggregate review of combined units before acceptance (delivery).

## 6. What must come from whatever carries the work, not from a definition

Abilities, not modules.

| # | Need | Class | Route | Evidence |
|---|---|---|---|---|
| E1 | A place to work with a known scope; isolation available, not imposed; overlapping places serialise the work | **Domain** ([decomposition and execution arrangement](../../architecture/domain/work-packages-and-execution.md#decomposition-and-execution-arrangement)) | Both | Saving Grace ran one package at a time because its places to work overlapped, not because of its dependencies. On released RC9 a two-package Mission settled to one branch with no worktree at all |
| E2 | Custody of half-done work and continuity across interruption, so that another performer or a later session can tell what was done; R6's rules applied | **Domain** (R6) | Direction | No takeover in any record |
| E3 | Attribution of every move: who acted, in what role, stated or verified | **Guarantee** (the Operator's ruling in Saving Grace: "Preserve applicable independent audit and attribution guarantees") | Both | Identity is in effect unrecorded on 14.6% of moves. Notes disclose that the recorded actor is not who did the work ("Fix made by the coordinator under the python-pedro profile") |
| E4 | An append-only history corrected by later entries, not by rewriting; damage to it detected | **Domain** ("Do not silently rewrite history": [the agreed design of 17 December](../../context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md)). Detection is observed behaviour on RC9; reliance on it is not shown | Both | RC9 detects a corrupted status log and refuses; it offers no repair command, only a `git checkout` of the log; derived views regenerate from the log ([the RC9 journeys record](./evidence/rc9-journeys.md)) |
| E5 | Open and forgotten work made visible to someone | **Domain** ([rule 1](../../architecture/domain/work-packages-and-execution.md#silence-takeover-and-exclusivity), Decided; how it applies to unanswered referrals is Candidate). **Unresolved:** who notices | Both | 59 open Missions; an Op open five weeks |
| E6 | References to evidence that outlast the session | **Domain** nearby (history integrity) | Journeys | Op evidence in scratch directories |
| E7 | An undertaking gives rise to others elsewhere and gathers their results; reading another's state without owning it | **Domain** (recursive composition possible, not imposed; independent status consumers intended: the [Operator's answers of 20 December, as relayed](../../context/architect-answers-2026-12-20-clockwork.md), answers 2 and 3, accepted in principle by the [Architect's rulings of the same day](../../context/architect-rulings-2026-12-20-outstanding-decisions.md#108--clockwork)) | Both | J7, J8. Today an actor holds the link in its own context. Outside any one executor |
| E8 | The definition a run was established with stays the one it is read against; a late recording is marked as late. "An underway undertaking ordinarily continues under the executable definition and referenced lifecycle revisions recorded when established"; an authorised decision may move it to another definition "if operational integrity, legitimate existing outcomes, relevant obligations and revision provenance can be preserved" ([rulings of 21 December](../../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md), section 2, Decided; [on the reference](../../architecture/domain/operational-coordination.md#work-in-flight-keeps-its-recorded-definition)). Mechanisms are deferred | **Guarantee** (Wayfinder [ADR-0007 §5](../../adr/0007-core-executes-work-and-consumes-established-governance.md#5-two-principles-that-the-implementation-decisions-serve), accepted; [D8](../../context/architect-handover-2026-12-21-keystone-consolidated.md#d8--definition-driven-undertaking-execution): "recorded-definition continuity"; Saving Grace's requirement FR-010) | Both | J5 |
| E9 | Existing records stay readable when the arrangement that stores them changes, and "any guarantee available only through the earlier arrangement is stated" | **Guarantee** for readability across upgrade (section 7); [AS-06](../../architecture/acceptance-scenarios.md) (Candidate) | Direction | 1,062 Missions and 78,652 log lines exist in today's layout. The layout is not promised; what it carries is data |

## 7. Guarantees promised or relied on today

Both evolutionary options keep these or retire them by an explicit decision.

| Guarantee | Where promised or relied on | Enforcement observed |
|---|---|---|
| Work is not landed as reviewed without an independent review of record | The Operator's ruling in Saving Grace; the disposition on the Orchestrator guide ("review independence not weakened", [as relayed](./commission.md#the-architects-dispositions-of-21-december-as-relayed)) | Partial, both ways. Acceptance on RC9 refused a Mission driven by the Orchestrator ("No attestation lifts this"). The record also has 216 approvals (4.7%) by the same identity string as the implementer and 20 self-approval records; the reference says "A different reviewer label does not by itself establish independence" |
| Recorded-definition continuity (E8) | [ADR-0007 §5](../../adr/0007-core-executes-work-and-consumes-established-governance.md#5-two-principles-that-the-implementation-decisions-serve); [D8](../../context/architect-handover-2026-12-21-keystone-consolidated.md#d8--definition-driven-undertaking-execution) | Saving Grace records a digest |
| A project upgrades from every supported release without silent loss of work or authored material; work in flight is not silently stranded; existing records stay readable (E9) | Saving Grace's preserved guarantees; [Forward Bearings disposition §3](../../context/architect-disposition-2026-12-20-forward-bearings.md) | Not run here |
| An ungoverned project can run; a governed one consumes Charter and does not silently fall back; resolution is reported truthfully (no applicable governance, provider unavailable, incomplete, complete and outright failure are told apart: [rulings of 21 December](../../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md), section 4, Decided) | [ADR-0007 §2](../../adr/0007-core-executes-work-and-consumes-established-governance.md#2-where-a-mission-type-definition-comes-from-d-1a) and [§3](../../adr/0007-core-executes-work-and-consumes-established-governance.md#3-governance-provider-availability-d-3); [D7](../../context/architect-handover-2026-12-21-keystone-consolidated.md#d7--provider-discovery-and-unavailable-governance). For 4.0.0: "Retain #8334's qualified behaviour for 4.0.0 as an explicitly transitional arrangement. Record the discrepancy against Keystone D7 … Do not claim that continuing under `report` establishes governance adherence when required governance information could not be obtained" ([the Architect's disposition of 21 December](../../context/architect-disposition-2026-12-21-unavailable-provider-transitional.md), confirmed first-hand) | Not run here |
| Existing supported guarantees are not silently weakened, and existing behaviour is not ratified indiscriminately | [`architecture/domain/guarantees.md`](../../architecture/domain/guarantees.md#existing-supported-guarantees) (Decided, 11 December) | — |

**Newly committed, not yet relied on:** a dispatched request leaves a record (Saving
Grace FR-015, accepted on 21 December).

**Behaviour observed, reliance not shown:** a damaged status log is detected, and
derived views regenerate from it (RC9).

**Not guarantees on this evidence, although the incumbent provides them:** one state
list for every undertaking; a worktree per work package; the Orchestrator interface's
verb set (one consumer, "not a 4.x commitment yet"). The status store's layout is not a
guarantee; reading what it holds is (E9).

## 8. Unresolved requirements, in one place

Each is needed or asked for, and no record decides how. None is answered here.

| # | Question | What the evidence says | Holder |
|---|---|---|---|
| U-1 | Whose is the step position: the undertaking's, each unit's, or both? | Favours two levels (S3 and S4) | The Architect; the definition contract's owners |
| U-2 | How does a definition declare what a dependency is on and what satisfies it? | The meanings are Decided (R8); the declaration is not | The same |
| U-3 | When is a step finished? | No declared signal (S7) | The same |
| U-4 | Do a step's declared moves restrict when a move may be made? | Moves outside every step are needed (S11) | Left to the definition-driven execution undertaking by Charter's ruling of 18 December on [ADR-0089](https://github.com/open-kitty/spec-kitty-charter/blob/e36af03d06a7ab1821002e1bf691d39cd3f0ad47/docs/adr/0089-the-mission-type-references-its-work-package-lifecycle.md) question 2 |
| U-5 | Which outcomes are shared across definitions? | Abandonment is invisible; landing elsewhere is an override (S12, S24) | Open as Keystone research [Q10](../keystone-dispositions-2026-12/README.md#16-questions-requiring-architectural-judgement-d5-to-d9) and [Charter ADR-0089](https://github.com/open-kitty/spec-kitty-charter/blob/e36af03d06a7ab1821002e1bf691d39cd3f0ad47/docs/adr/0089-the-mission-type-references-its-work-package-lifecycle.md) question 3 |
| U-6 | How is evidence attached to standing work, and how is an override represented? | Both are done by moving backwards and forwards (S13, S20) | The override: deferred by [ruling 5 of 17 December](../../context/architect-rulings-2026-12-17-event-horizon-executable-lifecycles.md#1-the-six-rulings-as-relayed). Attaching evidence: not held anywhere found (this page reads ruling 5 as covering it) |
| U-7 | Do guards bind the arrangement, is the built-in list part of the contract, what does a guard receive, and where are the consequences of a required guard that cannot run declared? | No guard shared across journeys; meanings live nowhere (S16 to S18) | Keystone research [Q11](../keystone-dispositions-2026-12/README.md#16-questions-requiring-architectural-judgement-d5-to-d9); Charter |
| U-8 | How does a mid-run decision bind a running definition, and who authorises moving running work to another definition? | Twelve rounds of rulings sat in prose (S21). The move itself is possible by direction; its authoriser is open for the Architect | [`plans/open-decisions.md`](../../plans/open-decisions.md#whether-work-in-flight-keeps-its-definition) |
| U-9 | Who notices open and forgotten work? | Nothing does (E5) | Not held anywhere found |
| U-10 | What does a research or documentation undertaking need from a definition? | Every recorded instance carried its progression in procedures and dispositions (S0) | Not held anywhere found. It decides how far R13 can be qualified against real practice |
| U-11 | How are the work, its attempts and its contributions each given standing in a definition, if at all? | The record merges them (R2, S9) | Not held anywhere found |

## 9. The yardstick this gives the assessment

The yardstick is the union: the requirements direction holds (section 4), what a
definition must be able to say (5), what must come from whatever carries the work (6)
and the guarantees (7). For each, the assessment asks the same four questions of the
surviving Core and of a reconstruction:

1. Is it met, by what, and is that enforced or advised?
2. Is the way it is met generic, specialised in a way a definition or a capability
   could carry, or incidental? Where a mechanism is incidental, is the need it serves
   still met?
3. If it is a guarantee, what keeps it true, and would it survive a change of
   mechanism?
4. If it is unresolved (section 8), does the realisation assume an answer? An
   incumbent that has silently chosen one is not thereby right or wrong, but the choice
   has to be visible before it is carried forward.

The provisional list in [the preparation record](./evidence/prior-art.md) (24 capabilities, 9 journeys, 12
guarantees) was drawn from the reference before any journey was read. Its Decided items
are now rows of section 4; the rest remains a cross-check on coverage.

## 10. Limits and bias check

- **Selection.** Section 2.
- **Status quo.** The main evidence for J1 is the incumbent's own logs, in the
  incumbent's vocabulary. The six main-path moves carry 80% of recorded moves (30,510 of 38,050), which
  partly reflects that the main path was the only well-tooled one. (The delegate's record
  says 96%; the verifier could not reproduce that figure from any script.) The [D8](../../context/architect-handover-2026-12-21-keystone-consolidated.md#d8--definition-driven-undertaking-execution) grouping and the word "unit" carry
  delivery's shape into the other journeys.
- **Novelty.** The force findings are easy to over-read. The record shows that `force`
  carries no authority meaning; it does not show that the lifecycle is mis-shaped. The
  force rate fell tenfold in ten months, which is evidence of a mechanism that was being
  corrected. The first version of this page demoted five mechanisms to incidental and
  lost the need each served; the review caught it (section 11).
- **Recency.** Saving Grace dominates J1, J3 and J5 and is atypical (a deletion under
  twelve rounds of rulings). 44% of recorded moves are from October and November 2026.
- **Confirmation.** Keystone's [candidate semantics](../keystone-dispositions-2026-12/README.md#144-d8-definition-driven-undertaking-execution) and the [scratch spike](./experiments.md) framed what was
  looked for (back-edges, dependencies, step position). Where the journeys did not bear
  a framing out, it is said: no case was found for a step with its own lifecycle
  ([ADR-0089](https://github.com/open-kitty/spec-kitty-charter/blob/e36af03d06a7ab1821002e1bf691d39cd3f0ad47/docs/adr/0089-the-mission-type-references-its-work-package-lifecycle.md) question 5).
- **Counts.** Force reasons were grouped by keyword; a spot check of 30 put about 20 in
  the right theme. Treat those counts as orders of magnitude. "Declared" moves were
  judged against the lane graph in Core's current code, read only to decode the record;
  the graph changed during the period.
- **Not independent.** The delegates and reviewers were briefed by the lead and share
  its harness and model family. The lead re-counted Mission Types from the meta files
  (1,032 software-dev of 1,059 without Saving Grace's Mission, against the delegate's
  1,033 of 1,062 with it).

## 11. What the review changed

An opposed reviewer (a delegate of this session, profile `reviewer-renata`) made twenty
findings on the first version: eight tilting toward replacing the incumbent, seven
toward keeping it, five neither; three blocking. Its verdict: fit as the yardstick only
after the blocking findings were fixed. Every finding has one disposition.

| Finding | Disposition | Where |
|---|---|---|
| F1 (blocking): journey evidence gated entry, so Decided requirements fell to a cross-check | Accepted | Section 1 (two routes); section 4 added; section 9 (the union) |
| F2 (blocking): three Decided distinctions had no row | Accepted | R2, R5, R6; U-11 |
| F3 (blocking): topology guards classed incidental and the need they serve dropped | Accepted | R4; the Incidental note under Guards |
| F4: `blocked` demoted on weak evidence; waiting had no row | Accepted | R9 |
| F5: the need behind `claimed` had no row | Accepted | R7 |
| F6: rejection to the first state framed as a cost | Accepted | S9 |
| F7: S0 read "used no definition" as "needs none" | Accepted | Section 3 |
| F8: the store layout dismissed without the data it carries | Accepted | E9; section 7 |
| F9: non-software needs missing; [D8](../../context/architect-handover-2026-12-21-keystone-consolidated.md#d8--definition-driven-undertaking-execution)'s grouping taken as given | Accepted | S14, S15, S3 (triage), S12 (land, rescope, close), S2; section 2 |
| F10: "submitted" and "under review" classed legitimate on use alone | Accepted | "Incumbent affordance, need not shown" |
| F11: two guarantees were observed behaviour or brand-new | Accepted | Section 7 |
| F12: dependencies framed inside one undertaking; Clear Deck understated; an implementation finding in a needs row | Accepted | R8, S6; the [issue 8382](https://github.com/open-kitty/spec-kitty/issues/8382) point moved to the assessment |
| F13: classes missing or under-claimed on four rows | Accepted | S11, S12, S13, S19 |
| F14: [Charter ADR-0089](https://github.com/open-kitty/spec-kitty-charter/blob/e36af03d06a7ab1821002e1bf691d39cd3f0ad47/docs/adr/0089-the-mission-type-references-its-work-package-lifecycle.md) cited as domain standing | Accepted | Section 5 preamble; S4 |
| F15: review independence read from the friction side only | Accepted | Section 7, enforcement column |
| F16: "173 plans started with no completion" may be format drift | Accepted | Removed from S7 |
| F17: "no recognisable guard" was a property of the keyword list | Accepted | S19 |
| F18: landing elsewhere classed specialised | Accepted | S24 |
| F19: restamping evidenced only by an incumbent workaround | Accepted | S13 (J2 cited) |
| D1 (dissent): a yardstick should not say what the executor is for | Accepted | The sentence is removed |

**Re-check.** The same reviewer read this version and found the three blocking findings
resolved. It asked for two citation fixes (R5, R9), for the Candidate items in section 4
to be marked as expectations, and for that section's right-hand cells to be labelled as
observations for the assessment, because only the incumbent has a record that can fail.
All four are applied.

The reviewer's concessions stand as written in its record: a separate `claimed` state
is incidental (measured over 5,585 pairs); no row designs a format, a field or a
notation; the two-class rows on the step position, dependencies and guards are honest.

**Verification.** A second delegate (profile `reviewer-renata`, cast as verifier)
checked 94 claims on the first version: 50 numbers and 44 quotations or statements of
standing. It re-ran the mining scripts and recounted the main figures independently
from the raw files. The main figures reproduced. Fourteen differences were found and
are corrected in this version: among them the "96% of moves on the main path" (80% on
recount; the larger figure came from no script), the median age of swept Ops (about 14
days), the count of tool-marked rejections (1,065), the Op overstatement (six-fold, not
five-fold), three misattributed sources, and one sentence quoted as the Architect's
that is [the dispatcher's summary](./commission.md#the-architects-dispositions-of-21-december-as-relayed). It also qualified four statements of standing, which
are reworded above. Not reached by the verifier: the monthly actor shares, the evidence
table, and most claims that rest only on narrative in [the journeys record](./evidence/journeys.md).

**Direction recorded after the review.** On 21 December, after both reviews, further
direction was recorded in Wayfinder and confirmed first-hand: the
[rulings on definition continuity, execution trust and API semantics](../../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md)
and the [Crossroads and Saving Grace context](../../context/architect-handover-2026-12-21-crossroads-saving-grace.md).
A [note from the Root Dispatcher](./commission.md#the-root-dispatchers-note-of-21-december)
relayed it before it landed; it was read at its source on Wayfinder `main` at `bda2dd1`.
It changed rows E8, S21, U-7 and U-8, the governance row of section 7, and added rows
R14 and S17a. Those changes were made by the lead and were not reviewed.
