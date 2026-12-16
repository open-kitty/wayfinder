---
title: Representative scenarios
description: Ten scenarios that put the domain distinctions under load, four of them with sequences, and an index of the journeys UJ-01 to UJ-17.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Explanation
tags: [domain-architecture, scenarios, journeys, validation, intended-architecture]
audience:
  - profile: innocent-bystander
    guidance_text: Start with scenario 10, the packing line. It shows what each domain is for with no software in it.
  - profile: architect
    guidance_text: Each scenario says which distinction held and where it strained. Open matters are linked to the worklist.
  - profile: software-engineer
    guidance_text: The sequences show meanings and responsibilities, not calls or events. Scenario 9 cites one software observation as evidence.
related:
  - architecture/domain
  - architecture/domain/undertakings-and-coordination
  - architecture/domain/work-packages-and-execution
  - architecture/domain/contextual-governance
  - architecture/domain/placement-and-lifetimes
  - architecture/domain/collaboration-catalogue
  - architecture/acceptance-scenarios
  - context/untangled-kitty-acceptance-material-2026-12-11
sidebar:
  order: 12
---

# Representative scenarios

*View: domain decomposition.*

Ten short stories that put the distinctions of the
[domain architecture](./README.md) under load, and an index of the seventeen
journeys that the design is probed with.

## How to read a scenario

Each scenario gives a situation, what happens, what it shows and the
journeys it exercises. "What it shows" names the distinction that held, and
says plainly where the story needed a choice that the architecture does not
make.

The scenarios are illustrations. They prescribe no procedure, no record and
no message. In the four sequences an arrow is something one party asks of or
tells another, by whatever means: a conversation, a note, a form. A
participant named "Charter" or "Organisation" stands for wherever that
answer comes from, which may be a page or a person.

All are set outside software, on purpose; scenario 9 also cites one
software observation as evidence. The journeys' source says:
"If our model works only for Git repositories, we have probably modelled the
wrong domain."

The scenarios of the logical architecture, AS-01 to AS-10, are a separate
set on [acceptance scenarios](../acceptance-scenarios.md).

## 1. A direct correction: six misprints in a catalogue

**Situation.** A museum is about to print an exhibition catalogue. The
curator has marked six misprints on the proofs and asks a copy-editor to
correct them.

**What happens.** The curator hands over the proofs, the six marks and the
expectation that nothing else changes. The editor corrects five. The sixth,
an odd spelling, sits inside a quotation from an eighteenth-century letter.
The editor leaves it, says why, and returns the proofs. The curator checks
the letter, decides the spelling stays, and sends the proofs to print.

```mermaid
sequenceDiagram
    participant Cu as Curator
    participant Ed as Copy-editor
    participant Ch as Charter
    Cu->>Ed: six marked corrections, the proofs, change nothing else
    opt if the editor does not already know
        Ed->>Ch: what applies to correcting these proofs
        Ch-->>Ed: house style advised, quotations are never altered
    end
    Ed->>Ed: corrects five
    Ed-->>Cu: five corrected, the sixth left, with the reason
    Cu->>Cu: decides the sixth is a quotation and stays
    Note over Cu,Ed: Sending the proofs to print is the acceptance
```

*Direct governed invocation. Asking what applies is optional and may be done
by either party. Nothing is written beyond the proofs and the editor's
note.*

**What it shows.** Work this small needs no plan, no recipe and no
scaffolding, and it is still governed and still accountable. The request is
a Work Package, the editor's sitting is one Execution attempt, the corrected
proofs are the Contribution and sending them to print is its disposition.
One note carries all of it
([three things kept apart](./work-packages-and-execution.md#three-things-kept-apart)).
The decision on the sixth mark was the curator's and not the editor's. Had
the editor changed the quotation, no mechanism would have stopped it: the
safeguard was the expectation and the editor's judgement. How applicable
expectations reach an actor who is invoked directly is
[left to solution design](../../plans/open-decisions.md#left-to-solution-design).

**Journeys.** UJ-01; UJ-14 by its setting.

## 2. Coordination added to a small undertaking: the lecture hall

**Situation.** A university department decides to hold a public lecture.
The administrator asks the facilities office to book a hall: one request,
one actor, one bounded piece of work.

**What happens.** The hall is booked by an exchange of two emails. A week
later the speaker asks about travel, the accessibility officer asks about
step-free access, and the press office asks who is doing publicity. The
administrator now holds four pieces of work, and publicity cannot go out
until the access arrangements are known. A month later a colleague takes
over the coordination and writes the four pieces down on one page.

| | Under the first request | After coordination was added |
|---|---|---|
| The Undertaking | The department's commitment to hold the lecture | The same one |
| The hall booking | One Work Package, done | The same Work Package, still done. It is not redone or described again |
| Coordination | None beyond the request | Four Work Packages and one ordering between two of them |
| What exists about the booking | Two emails | The same two emails, and one line on the colleague's page pointing to them |

**What it shows.**
[Progressive formalisation](./undertakings-and-coordination.md#progressive-formalisation):
coordination was added without restarting the Undertaking, duplicating its
history or changing the identity of work already done. Nobody can name the
moment the lecture stopped being a direct request, and nothing needs it
named. The strain: when finance later asks why the larger hall was chosen,
the two emails say who asked and who booked, not why. That trace was
proportionate when it was made. Earlier work is not brought up to a later
standard
([proportionate traceability](./decisions-and-operational-history.md#proportionate-traceability)).

**Journeys.** UJ-01 for the first request; UJ-14 by its setting.

## 3. Shared work on one result: the grant application

**Situation.** Two researchers must submit one grant application by Friday.
The head of the group asks them both to write it.

**What happens.** They write in one shared document, at one table, for two
afternoons. They talk through the argument and each rewrites the other's
sentences. On Thursday, with the budget section still moving, they agree
that only one of them touches the budget from then on. The head of the group
reads the finished application and submits it.

**What it shows.** One Work Package was allocated to two people, and one
Execution attempt had two participating actors. No separate working copies
were needed, and no individual pieces were produced only so that there was
something to coordinate. The result was assessed as one thing. Protection
against interference was added where it was needed, by agreement, and only
there. There is no universal rule that a Work Package has one performer or
that each performer works in isolation
([decomposition and execution arrangement](./work-packages-and-execution.md#decomposition-and-execution-arrangement)).
Pair programming has the same shape.

**Journeys.** UJ-03; UJ-15 in part.

## 4. An interrupted inspection, completed by someone else

**Situation.** A facilities manager asks an inspector to carry out the
annual fire-safety inspection of a five-storey office building. That is one
Work Package: its result is one inspection of one building.

**What happens.** The first inspector finishes two floors and is called
away to an emergency elsewhere. The notes for the first floor are complete.
The notes for the second are a half-filled checklist. The manager gives the
same inspection to a second inspector, with the notes and the reason for
the handover.

```mermaid
sequenceDiagram
    participant M as Facilities manager
    participant A as First inspector
    participant B as Second inspector
    M->>A: inspect the building, five floors
    Note over A: First attempt begins
    A-->>M: called away, floor one complete, floor two partly noted
    Note over A: Attempt interrupted. The Work Package is neither finished nor abandoned
    M->>B: the same Work Package, the notes, the reason for the handover
    Note over B: Second attempt begins
    B->>B: judges floor one usable, floor two not, inspects floor two again
    B-->>M: five floors inspected, floor one on the first inspector's notes
    Note over M: Completion reported. Acceptance is a separate judgement
```

*Illustrative. The interruption need not be announced by the interrupted
actor, and the second attempt need not be by a different one.*

**What it shows.** An interrupted Execution attempt does not end the
intended work. There was one inspection and two attempts, and it stays clear
who made each, why the first stopped and which part of the result came from
which
([Execution attempt](./work-packages-and-execution.md#execution-attempt);
[endings and what follows](./work-packages-and-execution.md#endings-and-what-follows)).
Without the distinction the record would show either two inspections or one
inspector. The strain: a half-filled checklist does not say what was not
looked at, so floor two was done again. An interruption is only as
intelligible as what the performer left behind. And the report is signed by
the second inspector while resting, for one floor, on what the first one
saw. Who may say that a partial result can be relied on is not settled
here.

**Journeys.** UJ-08 in part (an attempt is interrupted, not an
incorporation); UJ-14 by its setting.

## 5. A finding that needs an authorised change of direction

**Situation.** A charity commissions a report to show that its mentoring
programme reduces school exclusions. The director who commissioned it holds
authority over what the report is to establish. A coordinator organises the
work. A researcher analyses three years of records.

**What happens.** The researcher finds no difference in exclusions between
mentored pupils and others. Establishing that is within the researcher's
allocation. The coordinator assesses what it means: two planned chapters no
longer hold. The coordinator may reorder and reallocate Work Packages. It
may not decide that the report will now argue something else.

```mermaid
sequenceDiagram
    participant D as Director
    participant Co as Coordinator
    participant Ch as Charter
    participant Org as Organisation
    participant R as Researcher
    R-->>Co: finding, the records do not support the hypothesis
    Co->>Co: assessment, two chapters no longer hold
    Co->>Ch: what kind of authority a change of objective needs
    Ch-->>Co: authority over the objective, named as a kind
    Co->>Org: who holds it, and does my delegation cover it
    Org-->>Co: the commissioning director, not delegated
    Co->>D: referral, with the finding and the assessment
    Note over D,Co: Ten days without an answer. Pending is not approval
    D-->>Co: decision, the report will examine why no effect was found
    Co->>R: chapters reallocated within the decision
```

*Illustrative. Charter and the organisation need not be asked on every
referral, the researcher could refer directly, and a decision need not
arrive as one message.*

**What it shows.** A finding does not authorise a change of objective, and a
referral is not approval
([decisions and referrals](./decisions-and-operational-history.md#decisions-and-referrals)).
Three questions had three different answers: what kind of authority the
change needs (Charter), who holds it (the
[organisation](./organisational-domain.md#decision-authority)), and when
the question arose (the work). The questions to Charter and the organisation
were requests for information; the referral was a request for a decision.
The finding stood throughout and did not wait on the decision. Two other
endings are as likely as the one drawn. The director may end the pursuit:
the Undertaking then ends unfulfilled, the reason is known, and the finding
is still a result worth keeping. Or the director may never answer. What may
continue while a referral is pending, and what follows silence, is an
[open decision](../../plans/open-decisions.md#refusal-lapse-and-concurrent-attempts).
Whether the changed report amends this Undertaking or establishes another is
for the authorised actors to say.

**Journeys.** UJ-10; UJ-11 as one of its endings.

## 6. Expectations change during the work: the hospital leaflets

**Situation.** A hospital publishes leaflets for patients. Any text that
states a dose is checked by a pharmacist before it is issued: binding,
whatever the size of the change. A new leaflet follows the hospital's
leaflet recipe, which includes a plain-language review: required for new
leaflets, not for corrections. This month a ward sister asks an editor to
fix a misprinted dose in an existing leaflet, and a team is half-way through
a new leaflet on the same medicine.

**What happens.** The medicines committee revises the rule: a dose for
children now needs a second pharmacist. The committee decides that the
revision applies at once to everything not yet issued, and says so. The
coordinator of the new leaflet works out what that means: the adult section,
checked last week, stands; the children's section needs the second check.
The editor of the correction learns of the change the same way, because the
rule is about the work and not about how the work is coordinated.

```mermaid
sequenceDiagram
    participant Au as Authors of the rule
    participant Ch as Charter
    participant A as Authority holder
    participant Co as Coordinator
    participant P as Participant
    Au->>Ch: a revised rule is published
    Ch-->>A: notice that a revision exists and what changed
    alt Live adoption, the default
        Note over Ch: The revision applies as the standing decision says
    else Revision selected explicitly
        A->>Ch: decision on which revision is in force, and from when
    end
    Ch-->>Co: the governance in force changed
    Ch-->>P: the governance in force changed
    Co->>Co: works out which work in flight is affected
    Note over Co,P: Earlier work is judged by what applied then
```

*A candidate sequence with both branches. It does not settle which applies
where: that is a governance decision. Here the medicines committee is both
the author and the authority.*

**What it shows.** Which revision is in force, and from when, is decided by
whoever holds the authority, and those affected are told
([evolution and applicability](./charter-domain.md#evolution-and-applicability)).
The check made last week is accurate historical evidence. Whether it still
gives assurance under the new rule is a separate question, answered here
section by section and in proportion to what the rule protects
([when expectations change during work](./contextual-governance.md#when-expectations-change-during-work)).
Unrelated work was not invalidated. The dose rule bound the direct
correction exactly as it bound the coordinated leaflet. The recipe is a
Mission Type that governance requires for one kind of work; elsewhere it
would be advice
([Mission Types](./undertakings-and-coordination.md#mission-types)). The
strain: an editor who does not know the rule can make the correction and
issue it. The lightest arrangement has the least room to carry governance to
the actor.

**Journeys.** UJ-12.

## 7. A deviation reported honestly, and a proportionate response

**Situation.** A laboratory expects a protocol to be written before an
experiment is run. A researcher ran a quick trial first, to see whether the
idea was worth a protocol at all.

**What happens.** The notebook says so, in order: trial, then protocol, then
the experiment repeated under the protocol. The researcher does not backdate
the protocol. The group leader reads the account, accepts it, and asks for
one thing that bears on the benefit the practice is for: that the repeated
run is the one reported. Nothing is re-enacted.

**What it shows.** Prescribed conduct, observed adherence, meaningful
verification and realised benefit are four different things, and an honest
account of a deviation is a legitimate response
([proportionate enforcement](./charter-domain.md#proportionate-enforcement)).
The practice was a recommendation; the response weighed its purpose and not
its ritual. In software the same holds for tests written after a fix: they
are reported as such, not staged afterwards as test-first.

**Where strictness is right.** In the same laboratory, work with a
controlled substance requires a second signature before the cabinet is
opened. A researcher who opens it alone and reports it honestly has still
broken a binding rule, and the right response is to stop the work and refer
it. A warning alone is not containment. Proportion can also mean a stronger
or better-placed check: a dose that is checked only after the leaflet has
been issued is checked at a point where the check can no longer protect
anyone. The aim is expressiveness about what binds and why, not a preference
for weak governance.

**Journeys.** None directly; it probes the Charter domain.

## 8. A resource retired while someone still depends on it

**Situation.** A research group has run a survey from a rented project
office. The interviews are finished. The paper response forms are in the
office's cabinet, and an analyst is still coding them. The lease is the
office manager's to end.

**What happens.** The coordinator had recorded, when the analysis began,
that the analyst needs the forms until coding is complete. Before ending the
lease the office manager asks what is still needed from the office. The
forms are moved to the department archive, the analyst is told where they
now are, and the office is given up. The survey continues elsewhere.

A second researcher had been using the office's reference binders without
telling anyone. They went back to the supplier with the furniture. Because
the closure was announced, that researcher finds out what happened and
orders copies.

**What it shows.** An established dependency was preserved by transfer, not
by keeping the original resource
([custody and continued availability](./placement-and-lifetimes.md#custody-and-continued-availability)).
The authority to retire the office was not the authority to accept the
analysis, and outstanding needs were asked about before retirement
([retirement and deletion](./placement-and-lifetimes.md#retirement-and-deletion)).
A need that was never established was not protected; reporting the
retirement is what let its holder recover. Had the forms been lost in the
move, the analyst would need to know which dependency is no longer met and
whether the loss is permanent. A substitute, such as the scanned copies,
might do; if scans are less complete, the changed risk goes to whoever may
accept it, and unaffected work continues
([dependencies](./work-packages-and-execution.md#dependencies)).

**Journeys.** UJ-07; UJ-09.

## 9. Partial success, and work recorded as done that is no longer present

**Situation.** A publisher is producing a legal handbook. Chapters are kept
in the production folder, which is where the book is assembled. The
production schedule, a separate sheet kept by the production manager, says
which chapters are corrected, checked and approved.

**Partial success.** A copy-editor files the corrected chapter 4 and tries
to mark it "corrected" on the schedule. The sheet is locked. The editor
reports exactly that: the chapter is filed, the schedule is not updated. The
production manager updates the sheet the next morning. Nobody files the
chapter a second time, and nobody who sees the blank entry starts correcting
chapter 4 again.

**Recorded as done, no longer present.** Chapter 6 carries a paragraph of
wording that the publisher's lawyer has approved, and the schedule says
"legal: approved". Later an editor working on chapter 7 replaces a block of
shared text that runs across both chapters, and with it the approved
paragraph. Chapter 7 is checked and approved; its checker was shown chapter
7. The schedule still says, correctly, that chapter 6 was approved by the
lawyer. The assembled book no longer contains what the lawyer approved.

**What it shows.** In the first story the Contribution reached its
destination and the coordination record did not. That is intelligible and
recoverable only because the accomplished effect was told apart from the
outstanding obligation, and because trying again neither duplicated nor
overwrote anything. Keeping the two records together would have avoided this
failure and not others: neither arrangement makes every change atomic
([partial success, reconciliation and recovery](./placement-and-lifetimes.md#partial-success-reconciliation-and-recovery);
[co-located and separated arrangements](./placement-and-lifetimes.md#co-located-and-separated-arrangements)).

In the second story every record is true and the reader is still misled. A
record that work was completed or accepted does not establish that its
contribution is still present or applicable in the current result. The
history must stay as it is, and an answer to "is chapter 6 approved?" must
not claim more than the history supports
([historical evidence and current applicability](./decisions-and-operational-history.md#historical-evidence-and-current-applicability)).
An independent contribution was overwritten without anyone being told, which
is what
[protection against silent overwrite](./guarantees.md#protection-against-silent-overwrite)
is for; the check on chapter 7 covered chapter 7's own scope, so it could
not see the loss.

The second story has been observed in software, once, as research evidence
and not as a description of intended behaviour. In a probe of the existing
tool (Core `open-kitty/spec-kitty` at `b7b31ece`, finding F7 of the
[operational evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/hidden-treasure/operational-evidence.md)),
one work package's change outside its declared scope replaced another's
reviewed change on the target, and both stayed recorded as done.

**Journeys.** UJ-17; UJ-13 by its setting; UJ-04 and UJ-08 in part.

## 10. The packing line, walked through every domain

**Situation.** A plant that packs glass bottles has had four lost-time
injuries on its packing line in a year. The Goal is a safer workplace. One
Objective is a number: no lost-time injuries on the line for twelve months.
A second is a condition that can be checked on the day: every operator can
demonstrate the lockout procedure unprompted.

| Domain | In this scenario |
|---|---|
| [Strategic coordination](./strategic-coordination.md) | The plant manager and the safety committee consider three undertakings: retraining every shift, fitting new guards to two machines, and redesigning the line. They establish the first two and defer the redesign. It was considered and never committed to, so it is not a suspended Undertaking. |
| [Organisational domain](./organisational-domain.md) | The plant manager is accountable for the injury rate. The safety officer is responsible for the retraining and may set its schedule. Any operator may stop the line; only the shift supervisor may restart it. Concerns about the procedure itself go to the safety committee. |
| [Charter domain](./charter-domain.md) | The lockout procedure, the rule that guards are never bypassed, the standard way a training course is run and signed off, and the plant's vocabulary. The rule says a restart "needs supervisor approval". It does not say who tonight's supervisor is. |
| [Operational coordination](./operational-coordination.md) | The retraining is one Work Package per shift. The night shift's session depends on the revised procedure being signed off. A trainer is allocated. Attendance and the practical test are the evidence for each session. |
| [Collaborative execution](./collaborative-execution.md) | The trainer runs the sessions with an experienced operator demonstrating, reports who attended and who passed, and notes that two operators struggled with the new guard. |
| [Work context](./work-context.md) | Machine manuals, last year's incident reports, the floor plan. The work leaves attendance sheets and a revised procedure, and the safety office keeps them. |
| [Operational awareness](./operational-awareness.md) | A board on the shop floor shows which shifts are done. The safety officer is told that the night-shift session is blocked by an unsigned procedure. |
| Back to strategic coordination | Twelve months later the committee compares the injury record with the Objective. |

**What it shows.**

- **Ending and fulfilment come apart.** The programme ended when the last
  session was held. Whether the first Objective was reached cannot be known
  for another year. The second can be judged on the day.
- **One sentence splits three ways.** "Restarting needs supervisor approval"
  is the rulebook's. Who the supervisor is, is the organisation's. The
  moment the line stands still waiting for a restart is in the work.
- **Autonomy is not authority.** An operator works alone all night and still
  may not restart the line.
- **A notification is not a decision.** The note to the safety officer asks
  for attention. It does not sign the procedure.

The strain: the retraining's own records can show completion and cannot show
a year without injuries. Who assesses fulfilment, and where a year of
watching belongs, is part of the open decision on
[who answers for an Undertaking](../../plans/open-decisions.md#who-answers-for-an-undertaking-and-who-accepts-a-result).

**Journeys.** UJ-02 in part (sessions per shift proceed independently);
UJ-14 by its setting.

## The journeys UJ-01 to UJ-17

The seventeen journeys and their 85 acceptance criteria are held, unchanged,
in the
[acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md#5-user-journeys).
They are agreed design direction and candidate criteria: design probes, not
a feature inventory and not a gate. No criterion is copied here.

The journeys are read under the current terms.

| Journey | What it probes | Scenario | Semantics on |
|---|---|---|---|
| [UJ-01](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-01--a-simple-individual-undertaking) A simple individual undertaking | Small work can be done and reported without scaffolding, and stay intelligible. | 1, 2 | [Coordination arrangements](./undertakings-and-coordination.md#coordination-arrangements) |
| [UJ-02](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-02--parallel-independent-contributions) Parallel independent contributions | Contributors progress independently; contributions keep their provenance. | 10, in part | [Contribution and disposition](./work-packages-and-execution.md#contribution-and-disposition) |
| [UJ-03](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-03--collaborative-work-in-a-shared-environment) Collaborative work in a shared environment | A shared result without isolating each participant. | 3 | [Decomposition and execution arrangement](./work-packages-and-execution.md#decomposition-and-execution-arrangement) |
| [UJ-04](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-04--incorporating-concurrent-contributions) Incorporating concurrent contributions | Incorporation without harm to unrelated work; conflicts stay intelligible. | 9, in part | [Partial success, reconciliation and recovery](./placement-and-lifetimes.md#partial-success-reconciliation-and-recovery) |
| [UJ-05](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-05--contradictory-research-findings) Contradictory research findings | Two findings that disagree can both stand; disagreement is not failure. | none | [Contribution and disposition](./work-packages-and-execution.md#contribution-and-disposition) |
| [UJ-06](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-06--selecting-one-of-several-valid-alternatives) Selecting one of several valid alternatives | A contribution can satisfy its Work Package without being selected. | none | [Endings and what follows](./work-packages-and-execution.md#endings-and-what-follows) |
| [UJ-07](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-07--continued-work-after-resource-retirement) Continued work after resource retirement | Retiring a resource without disrupting work that continues. | 8 | [Retirement and deletion](./placement-and-lifetimes.md#retirement-and-deletion) |
| [UJ-08](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-08--interrupted-incorporation-and-concurrent-modification) Interrupted incorporation and concurrent modification | Recovery that loses no independent work, and may refuse. | 4 and 9, in part | [Partial success, reconciliation and recovery](./placement-and-lifetimes.md#partial-success-reconciliation-and-recovery) |
| [UJ-09](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-09--dependency-failure-and-substitution) Dependency failure and substitution | Continuing when something needed becomes unavailable. | 8 | [Dependencies](./work-packages-and-execution.md#dependencies) |
| [UJ-10](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-10--asynchronous-decision-referral) Asynchronous decision referral | Obtaining a decision; pending is not approval. | 5 | [Decisions and referrals](./decisions-and-operational-history.md#decisions-and-referrals) |
| [UJ-11](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-11--ending-an-undertaking-without-fulfilment) Ending an undertaking without fulfilment | Ending is not fulfilment; partial results and the reason are kept. | 5, as one ending | [Endings and what follows](./work-packages-and-execution.md#endings-and-what-follows) |
| [UJ-12](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-12--changing-expectations-during-ongoing-work) Changing expectations during ongoing work | Adapting to changed governance without redoing completed work. | 6 | [When expectations change during work](./contextual-governance.md#when-expectations-change-during-work) |
| [UJ-13](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-13--separate-product-and-coordination-records) Separate product and coordination records | Coordination records kept apart from the result, still discoverable. | 9, by its setting | [Co-located and separated arrangements](./placement-and-lifetimes.md#co-located-and-separated-arrangements) |
| [UJ-14](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-14--coordination-without-version-control-infrastructure) Coordination without version-control infrastructure | Coordination on whatever storage suits the work. | all, by their setting | [Placement roles](./placement-and-lifetimes.md#placement-roles) |
| [UJ-15](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-15--alternative-execution-arrangements) Alternative execution arrangements | Shared or separate places of work; isolation available, never mandatory. | 3, in part | [Characteristics that vary independently](./undertakings-and-coordination.md#characteristics-that-vary-independently) |
| [UJ-16](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-16--user-managed-placement-reconfiguration) User-managed placement reconfiguration | A user rearranges where things are kept; no competing record is silently created. | none | [Co-located and separated arrangements](./placement-and-lifetimes.md#co-located-and-separated-arrangements) |
| [UJ-17](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-17--partial-success-across-destinations) Partial success across destinations | A contribution persists and its coordination update fails. | 9 | [Partial success, reconciliation and recovery](./placement-and-lifetimes.md#partial-success-reconciliation-and-recovery) |

"By its setting" means that the story happens to satisfy the journey without
testing it. Three journeys are not told by any scenario: UJ-05, UJ-06 and
UJ-16. The journeys state those cases themselves, with criteria, and no
scenario is added only to fill the column. In the other direction, the
journeys have nothing on coordination that grows (scenario 2), on governance
bearing on directly invoked work (scenario 6) or on proportionate
enforcement (scenario 7). The two sets are complements. Neither covers the
design.

## Sources

- [Acceptance material of 11 December 2026](../../context/untangled-kitty-acceptance-material-2026-12-11.md):
  the journeys UJ-01 to UJ-17 and their criteria.
- [Reconciliation commission of 11 December 2026](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md):
  the scenarios it asked for, from which scenarios 1, 2, 4, 5 and part of 6
  come.
- [Commission of 8 December 2026](../../context/architect-direction-2026-12-08-charter-cartography.md),
  section 7: the Charter scenarios and counterexamples, from which scenarios
  6 and 7 come.
- [Disposition of 11 December 2026](../../context/architect-disposition-2026-12-11-hidden-treasure.md),
  Decisions 3 and 4 and sections 3.1 and 3.4: what scenarios 3, 8 and 9
  illustrate.
- [Handover of 7 December 2026](../../context/architect-direction-2026-12-07-operation-cartography.md):
  the walk through every domain.
- Evidence for scenario 9:
  [Hidden Treasure, operational evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/hidden-treasure/operational-evidence.md),
  finding F7 and probe P-5, at Core `open-kitty/spec-kitty`
  `b7b31eceeb1a84342a4707726191bd95f5b69356`. Observed once, by execution,
  in one arrangement.
- The fuller sets these were drawn from are in the historical record, as
  written:
  [nine coordination scenarios](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/coordination-scenarios.md)
  and
  [twelve Charter scenarios](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/charter-scenarios.md).
  The earlier text of this page, with a walk through the extraction of the
  Charter service, is at [revision `173498b`](https://github.com/open-kitty/wayfinder/blob/173498bd30d69848b4d85212b89c3be2acd74178/docs/architecture/domain/scenarios.md).
