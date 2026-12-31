---
title: Information ownership and worked collaborations
description: "Who is the authority for each operational fact, who may change it and where it lives, with three worked collaborations as sequence diagrams."
doc_status: draft
updated: 2026-12-31T00:00:00Z
type: Architecture
kind: Reference
tags: [domain-architecture, information-ownership, authority, collaboration, sequence-diagrams, intended-architecture]
related:
  - architecture/domain
  - architecture/logical-architecture
  - architecture/arrangement-statements
  - architecture/domain/collaboration-catalogue
  - architecture/domain/work-packages-and-execution
  - architecture/domain/placement-and-lifetimes
  - architecture/domain/guarantees
  - plans/open-decisions
  - context/architect-answers-2026-12-12-first-assembly
  - context/architect-disposition-2026-12-11-clear-deck
sidebar:
  order: 11
---

# Information ownership and worked collaborations

*View: domain decomposition (information ownership).*

A builder's first question is usually: whose fact is this, who may change
it, and where do I look for it? This page answers that for the operational
facts of work, and then shows the facts moving in three collaborations.

The whole page is **Candidate** except the sentences marked **Decided**,
each with its source. It names responsibilities, not components: the
[logical responsibilities](../logical-architecture.md#the-responsibilities)
may be carried together by one actor, tool or store. A row of the table is
a fact someone must be able to state. It is not a record that must exist,
a schema or a store. In a directly invoked Governed Operation most rows
are one line of one record, or are absent. Terms such as operation intent,
need, hold, takeover, replacement report and presence are in the
[glossary](../../context/glossary.md).

## Who is the authority for what

How to read the table:

- **Authority** is the responsibility whose statement the fact is. There
  is one per fact. Who keeps it is not a column: it depends on a reading
  of custody that is not decided
  ([who keeps coordination records](#who-keeps-coordination-records)).
- **Destination role** is the
  [placement role](./placement-and-lifetimes.md#placement-roles) the fact
  lives in. Co-located means one place plays all three roles and is
  written "the one place". Separated names the role.

| Operational fact | Authority | Who may establish or change it | Derived representations | Lifetime | Role: co-located / separated |
|---|---|---|---|---|---|
| Undertaking: Objective, scope, accountable party | The accountable party (answering for an Undertaking) | Whoever is entitled to establish it; changed by that party or by an authorised transfer | Metadata of a Mission; any readout | Independent of the coordination arrangement; implicit in a direct request until something must name it | The one place / Coordination |
| Arrangement state: approach, recipe revision and its force here, decomposition, steps left out, placement binding | Coordinating work | The coordinator, within the delegation given | A board, a "next step" cursor, a plan document | As long as the arrangement; several may follow one another under one Undertaking | The one place / Coordination. Never local to one working copy |
| Work Package: statement and identity | Coordinating work; the requester, for content, in direct work | Whoever coordinates. A changed intent is a decision, not an edit | Task files, prompts, copies in a recipe's own records | Until complete or abandoned; outlives its attempts | The opening record or a statement in the one place / Coordination |
| Work Package standing: who has taken it on and how, the constraint in force, complete, abandoned | Coordinating work, for the constraint in force, complete and abandoned. The performer, for taking on, declining or giving back (X-51) | The coordinator, which may refuse a taking on that would break the constraint. The performer, for its own taking on, declining or giving back | State names of a recipe, a board | With the Work Package | The one place / Coordination |
| Attempt: identity, work served, who in fact performed, start, reference to what applied | The performer, as evidence | Opened once, in a direct request by the record written with the request; never amended | "Who implemented" readouts; staleness indicators | One occurrence; permanent as history | The one place / Coordination |
| Attempt ending: how it ended and who established the ending | The performer; coordinating work when someone else ends it | Established once. A later report is evidence, not a second ending | Status readouts | Permanent | As the attempt |
| Outcome report: findings, deviations, reliance on earlier partial work | The performer | The performer only | Summaries | Permanent as evidence | As the attempt |
| Contribution: its identity, and that it is held | Custody of the destination that holds it | Handed in by a performer through a conditional effect; removed only by authorised retirement | Every reference to it in a record, which says whether it resolved when written | Its own; independent of attempt and environment | The one place / Contribution, later Target |
| Assessment | The assessor, as performer of an assessment attempt | The assessor | Review summaries | Permanent as evidence | Beside the attempt / Coordination |
| Disposition: accepted, not accepted, not selected, naming the content identity and the basis of authority | The disposition holder, as "who may decide" establishes | The holder only. Never edited; followed by a later decision | A state called "approved"; a Work Package shown as "done" | Permanent as history; says nothing about the present | Beside the attempt / Coordination |
| What the Target holds: that a contribution is present in it | Custody of the Target. Presence in it is derived | Custody, by applying an effect only if the place is as expected. Presence is recomputed on asking (X-64) | The answer to a presence query | The moment it names | The Target is its own witness |
| Incorporation recorded, per contribution: incorporated at a Target identity, or accepted and not present | The incorporating party, on the witness of the Target | The incorporating party or a recovery actor, only on that witness | "Done"; a summary per landing | History; presence is asked again when relied on | Fact in Coordination, witness in Target |
| Operation intent, an outstanding obligation until discharged | Author: the performer of the operation. Holder: whoever coordinates now; last, the accountable party | Discharged per effect by the performer, by a named recovery actor on witness, or by a decision. Never expires; never deleted | A lock; a "landing in progress" indicator | From before the first effect until discharged | The declared place of work, if the arrangement has one / Coordination |
| Need: what dependent work requires, from whom, under which conditions | Coordinating work of the dependent Undertaking | Stated and withdrawn by the dependent | "Waits for" in a readout | Until discharged, transferred, substituted or resolved | The one place / Coordination of the dependent |
| Hold: the provider's undertaking to keep a named thing available | Custody of the destination holding the thing | Established when the custodian answers "held"; released as on [dependencies](./work-packages-and-execution.md#dependencies) | A list of dependants, where the arrangement can give one | As the need | Beside what it protects: Contribution or Target |
| Referral: question, alternatives, who was asked and why, what waits on it | Whoever refers, usually coordinating work | The referrer; withdrawn or superseded by it | A blocked-step indicator | Open until decided, withdrawn or superseded | The one place / Coordination |
| Decision, with its provenance and scope | The holder. Who the holder is: the organisational domain | The holder only | Any relayed copy | Permanent; its applicability may lapse | The one place / Coordination |
| Answer on what applies: items with source, force and standing, and its reference | Establishing what applies. Force: whoever adopted the item | Changes only as the governance in force changes. An exception is a decision by, or under, whoever made the item binding | Guidance in a performer's native form; local copies; the reference kept with an attempt | Valid until governance changes; stays referable | Governing content lives in its own source. Only the reference is in the one place / Coordination |
| Takeover: someone else's attempt ended, by whom, with a reason. What becomes of the work is a separate decision of coordination | Whoever allocated the work, else the accountable party; recorded through coordinating work | That party only; never inferred from silence | "Taken over" in a readout | Permanent | The one place / Coordination |
| Replacement report, and the divergence it opens | Author: the reconciler. Holder: coordinating work; decided by the disposition holder of the replaced content | The reconciler states it; only that holder closes it | A kept working line with a reason code | Until decided, then history | Coordination; kept against the Target where no Work Package can be established |
| Fulfilment judgement | The accountable party, unless the context names another | That party; may be revised | Any "Mission accepted" marker | Stated once, or revised | The one place / Coordination |
| Retirement report: what was retired, where its content went, how to get it back | The custody that carried it out | That custodian | Clean-up output | Outlives the resource | Never in the retired place |
| Presence answers and "where things stand" | Nobody: they are derived. Custody answers presence; awareness shows standing | Recomputed on asking | They are themselves the derived representations | The moment they name | Nowhere authoritative |

**Candidate.** The holders of a decision or of a disposition are actors
outside the ten responsibilities. They are entitled through *Establishing
who may decide*, and the record holds their statements as their holder's
statements. The "authority" column names the holder for these two rows and
does not add a responsibility.

Cells that restate **Decided** direction are not proposals of this page:
[ADR-0005](../../adr/0005-problem-space-direction-and-authority-over-meanings.md),
decisions 1 and 3; [Clear Deck disposition](../../context/architect-disposition-2026-12-11-clear-deck.md),
sections 2.2 and 2.4; the [invariants](./guarantees.md#semantic-invariants-i-01-to-i-08);
and, for takeover, the [answers of 12 December 2026](../../context/architect-answers-2026-12-12-first-assembly.md#2-silence-takeover-and-exclusivity).

Two rules are read off the table.

1. **One authority per fact.** Where a fact is represented twice, exactly
   one representation is its authority, and the
   [arrangement statement](../arrangement-statements.md#what-an-arrangement-declares)
   names the witness against which a divergence is found. A design with
   two stores each declared authoritative for one fact, and no witness
   between them, is excluded. A need and a hold are not such a pair: they
   are two facts with two authors, and the guarantee of
   [continued availability](./guarantees.md#continued-availability)
   attaches to the hold. *Alternative:* one dependency record with one
   owner. It is simpler to state, and leaves either the dependent or the
   custodian relying on a fact it does not author.
2. **Nothing in the table moves current operational authority.** An
   existing ledger or log that holds one of these facts today remains the
   operational authority until an authorised transition establishes its
   successor and preserves the applicable guarantees. Intended authority
   is distinct from current operational authority (**Decided**,
   [disposition of Operation Clear Deck](../../context/architect-disposition-2026-12-11-clear-deck.md),
   section 3; [ADR-0006](../../adr/0006-component-contracts-and-semantic-authority.md));
   this page proposes no such transition.

Work and attempt are two identities, which one value may carry; the rule
is on
[Work Packages and execution](./work-packages-and-execution.md#execution-attempt).

The same four parties are applied to the facts around ways of working
(what a practice says, what is in force, the answer on what applies and
its reference) on
[knowledge, establishment and guidance](./knowledge-establishment-and-guidance.md#information-ownership).
**Candidate.**

## Author, holder, keeper, witness

Every operational fact has up to four parts. Most confusion about "who
owns" a fact comes from merging them.

| Part | The question it answers | Example: an operation intent |
|---|---|---|
| **Author** | Whose statement is it, and so who has authority over what it means? | The performer of the operation |
| **Holder** | For an obligation: who is to see it resolved? | Whoever coordinates now; last, the accountable party |
| **Keeper** | Who preserves it and answers for what was recorded? | See the two readings below |
| **Witness** | What can it be checked against? | What each destination in fact holds |

What follows from keeping them apart:

- The keeper does not acquire the meaning. Whoever stores an acceptance
  cannot redefine acceptance, and whoever stores a Work Package's standing
  does not decide it.
- The holder is a role, not a person or a sitting. When a coordinator is
  replaced, the successor reads what is open from the Coordination role:
  open intents, pending referrals with what waits on them, needs and
  their holds, who has taken on what. When no one coordinates, and when an
  arrangement or the Undertaking ends, what is open is held by the
  accountable party. Ending discharges nothing.
- A witness is independent of the record, or the arrangement says it is
  not, as where one store carries both the facts and the results.
- Being able to write a destination is none of the four and establishes
  no authority.

### Who keeps coordination records

Custody is seated in work context and is distinct from recording and
preserving operational facts (**Decided**,
[who is concerned with what](./placement-and-lifetimes.md#who-is-concerned-with-what)).

For the operational facts Events records this is settled: "Events owns
persistence and its filesystem structure" (**Decided**,
[rulings of 25 December 2026](../../context/architect-rulings-2026-12-25-events-persistence-and-checkout-independence.md#2-confirmed-reading-and-immediate-boundary)).
That allocates them to a component; whether it also chooses the three-way
split below is the Architect's to say. The authored
material of an Undertaking, such as its specification and plan, is content
held by custody, in the work-context seat (**Decided**,
[answers of 28 December 2026](../../context/architect-answers-2026-12-28-left-luggage.md)).
The rest of the Coordination role, such as review narratives and Op records,
is not decided. This is the one statement of the two readings. Both are **Candidate**; the
Architect left the question open for the first implementation to test. The
reference writes the three-way split as the working Candidate, with the
alternative beside it
([answers of 12 December 2026](../../context/architect-answers-2026-12-12-first-assembly.md#1-custody-and-the-operational-record)).
The question is on the
[worklist](../../plans/open-decisions.md#custody-the-operational-record-and-the-coordination-destination)
for the first implementation to test.

| | Three-way split | Custody covers all three places |
|---|---|---|
| Meaning of an entry | Stays with its author | Stays with its author |
| Keeping the facts: accepting an entry, preserving it, checking it against witnesses, answering what was recorded | The operational record | Custody, in work context. The operational record only says what must be kept |
| The place: resolving which destination plays the Coordination role, keeping it reachable, refusing to retire it while something established depends on it | Work context, as for every place | Work context, as for every place |
| Custody proper | Contributions and results, in the Target and Contribution roles | Everything in all three roles, coordination records included |
| Consequence | Two responsibilities attend the Coordination destination. Where one store carries both, the record's witness is not independent of its place, and the arrangement says so | Ownership is simpler. The duty of [history integrity](./guarantees.md#history-integrity) then sits with the custodian |

A builder can proceed under either: the table of facts changes only in
who keeps. In both, the place that plays the Coordination role is guarded
like any other place, no entry's meaning moves to whoever stores it, and
work context becomes the concern that outlives coordination arrangements
and execution environments. Whether the keeper of facts needs to judge
whether an entry is admissible, and which reading places that judgement
more naturally, is among what the first implementation should test.
Narrowed since: the keeper establishes the consistency of the recorded
history and does not independently determine whether a move is
permitted (**Decided**,
[direction of 18 December 2026](../../context/architect-direction-2026-12-18-event-horizon-reconciliation.md),
as relayed and confirmed;
[legality and the consistency of the record](./decisions-and-operational-history.md#legality-and-the-consistency-of-the-record)).

## Worked collaborations

Three collaborations, drawn as meanings and decisions. No transport,
process boundary or component is shown. Participants are responsibilities,
with the actor's role beside them where one actor plays several. The
exchange kinds are those of the
[collaboration catalogue](./collaboration-catalogue.md#kinds-of-exchange),
and an X-nn prefix names the
[exchange](./collaboration-catalogue.md#principal-interactions) a message
is an instance of.
A message without a prefix has no exchange in the catalogue yet: in the
second collaboration, the decision on replaced content (step 21) and the
fact that the reconciled result is a new identity (step 22); in the third,
the conflict notification and the fact that follows it (steps 24 and 25)
and the coordinator's own decision (step 19). Whether they need contracts
of their own is open.

The diagrams draw the three-way split. Under the other Candidate reading,
the participant "Operational record" is custody of the Coordination
destination; no step changes otherwise
([who keeps coordination records](#who-keeps-coordination-records)).

### A directly invoked Governed Operation that grows into review

One place plays all three roles. Custody and the operational record are
two responsibilities carried by that one place.

```mermaid
sequenceDiagram
    autonumber
    actor R as Requester - answers for and coordinates
    participant APP as Establishing what applies
    actor P as Performer - performing work
    participant CUS as Custody - the one place
    participant REC as Operational record - same place
    participant AUT as Who may decide
    actor V as Assessor and disposition holder
    R->>APP: X-29 query: what applies to this work, here, now
    APP-->>R: X-16 what applies, with source and force, or not established
    R->>REC: X-59 fact: request recorded - W, reference to what applied - opens A1 for P
    R->>P: X-08 command: perform W - with guidance complete for P
    P->>CUS: X-21 conditional effect: keep contribution C1 naming W and A1
    CUS-->>P: kept - here also incorporated - or X-60 refused with reason
    P->>REC: X-20 fact: A1 ended, finished as reported - C1, findings
    P-->>R: X-20 report: done, left alone, noticed
    Note over R,REC: Resting state - finished as reported, no disposition stated
    Note over R,V: Growth - the result needs someone else's judgement
    R->>AUT: X-52 query: who may accept C1
    AUT-->>R: X-52 a holder with scope, or no one, or not established
    R->>V: X-08 command: assess C1 - a new attempt A2 that concerns A1
    V->>CUS: X-63 query: C1 as produced - the whole change of A1
    V->>REC: X-70 fact: assessment of C1 recorded - by whom, relation to performer
    V->>REC: X-53 authorised decision: C1 not accepted - reason, authority
    R->>P: X-08 command: further attempt A3 serves W - not a new Work Package
    P->>CUS: X-21 conditional effect: keep C2 naming W and A3
    P->>REC: X-20 fact: A3 ended, finished as reported - C2 referenced
    V->>REC: X-70 fact: assessment of C2 recorded - by whom, relation to performer
    V->>REC: X-53 authorised decision: C2 accepted - naming C2, authority
    Note over REC: A1 is never rewritten - A2 and A3 point at it
    Note over V,REC: An assessment attempt is recorded through X-70, not as a performed attempt
```

- **Steps 1 to 4** are one act for the requester. Only the reference to
  the answer on what applies is kept with the attempt. The opening record
  is also the first statement of the work, and it serves as the
  operation's intent only if it is kept where a successor will look.
- **Steps 5 to 8.** The performer's close is a report. The work rests at
  "finished as reported, no disposition stated", an ordinary place to
  rest. Having asked for the work, or using the result, is not
  acceptance. *Alternative:* the requester accepts unless governance says
  otherwise; every direct operation then reads as accepted.
- **Steps 9 to 19.** Growth adds acts that point at the earlier record:
  an assessment *concerns* attempt A1, and a further attempt *serves* the
  same work. Nothing is restarted, copied or rewritten. "No disposition
  stated", "not accepted" and "acceptance authority not established" are
  never reported as one another.

*As non-software work.* A facilities manager asks an electrician to
replace a failed emergency light; the electrician isolates the circuit as
the building rules require, fits the light and writes one line in the
fire-safety log. Later the fire officer must sign the fitting off, finds
the test record missing and declines; the electrician tests it and adds a
second line, and the officer signs against that line, with the first line
left as written.

### Incorporation in a coordinated Mission under separated placement

Coordination facts, contributions and the Target are in three
destinations. The Mission is drawn from its establishment to the
judgement of fulfilment. WP-1 was performed, accepted and incorporated
before WP-2's attempt; its steps are not drawn.

```mermaid
sequenceDiagram
    autonumber
    actor A as Accountable party - answers for the Undertaking
    actor K as Coordinator - coordinating work
    actor P as Performer of WP-2 - performing work
    actor V as Disposition holder of WP-2
    actor I as Incorporating party - performing work
    participant REC as Operational record - Coordination destination
    participant CC as Custody - Contribution destination
    participant CT as Custody - Target destination
    actor H1 as Disposition holder of WP-1
    A->>K: X-02 authorised decision: Undertaking established - a Mission, K coordinates
    K->>REC: X-69 fact: WP-1 and WP-2 stated - WP-2 ordered after WP-1
    Note over K,CC: WP-1 performed, accepted and incorporated - not drawn
    K->>CC: X-56 fact: WP-2 needs the accepted content of WP-1 - until the Mission ends
    CC-->>K: X-56 held
    K->>P: X-08 allocation: WP-2 - constraint exclusive
    P->>REC: X-51 fact: WP-2 taken on by P - a second taker is refused
    K->>A: X-10 referral: which of two layouts - WP-2 waits on it
    A-->>K: X-15 decision given: layout B, with its scope
    P->>CC: X-21 conditional effect: keep c2 naming WP-2 and its attempt
    P->>REC: X-20 fact: attempt ended, finished as reported - c2 referenced
    V->>CC: X-63 query: contribution c2 - the whole change of the attempt
    V->>REC: X-53 authorised decision: c2 accepted - naming c2, authority
    K->>I: X-71 authorised decision: incorporate c2 into the Target
    I->>REC: X-67 fact: operation begun - c2 - expected-before, will-leave
    I->>CT: conditional effect: incorporate c2 if the Target is as expected
    alt Target as expected
        CT-->>I: applied - c2 at Target identity t
    else Target moved or c2 overlaps accepted content of WP-1
        CT-->>I: X-60 refused - what was found, and the remedy
        I->>I: reconciliation asked for by the operation - result c2r
        I->>K: X-68 fact: replacement report - WP-1 content replaced by c2r
        K-)H1: X-68 notification: replacement report
        H1->>K: authorised decision on what was replaced: restore, superseded, or reopen WP-1
        I->>REC: fact: c2r is a new identity - acceptance of c2 does not name it
        V->>REC: X-53 authorised decision: c2r accepted, or not accepted
        alt c2r accepted
            I->>CT: conditional effect: incorporate c2r
            CT-->>I: applied - c2r at Target identity t
        else c2r not accepted
            Note over I,REC: c2r is not applied - the intent stays open for that effect, or K discharges it by decision (X-72)
        end
    end
    I->>CT: X-64 query: presence of WP-2 and of WP-1 accepted content in t
    CT-->>I: X-64 WP-2 present, or absent - WP-1 present as accepted, or changed since
    I->>REC: X-54 fact per contribution: WP-2 at t - WP-1 unchanged, or not present
    I->>REC: X-72 fact: intent discharged for each effect witnessed - by I, on the witness of the Target
    K->>CC: X-57 authorised decision: retire the working place of WP-1
    CC-->>K: X-60 refused - a hold stands for WP-2, which needs it until the Mission ends
    K->>CT: X-56 fact: WP-2 needs WP-1 content as held at t - a substitute
    CT-->>K: X-56 held
    K->>CC: X-56 fact: hold released - substituted
    K->>CC: X-57 authorised decision: retire the working place of WP-1 - asked again
    CC-->>K: X-58 fact: retired - content preserved in the Target, how to recover
    K->>A: X-06 fact: Mission ended - what it produced, what is outstanding
    A->>REC: X-07 authorised decision: fulfilment - Objective reached, or not
```

- **Stating, taking on and waiting** (steps 1 to 10). The Work Packages
  are stated with their identities and their order. The need is stated
  by the dependent's coordinator and answered "held" by custody of what
  is depended on. WP-2 is taken on under an exclusive constraint; whether
  a second taker can be refused is the arrangement's to declare
  (**Decided**,
  [silence, takeover and exclusivity](./work-packages-and-execution.md#silence-takeover-and-exclusivity)).
  The referral says what waits on it. The attempt hands in its own
  contribution, naming its work and attempt, so no separate intent is
  written.
- **Incorporation has three parts** (steps 13 to 16): coordination
  decides, an incorporating party performs, and custody of the Target
  applies the effect only if the place is as expected
  ([incorporation in three parts](./placement-and-lifetimes.md#incorporation-in-three-parts)).
- **Intent before effect** (step 14). Nothing spans two destinations in
  one act, so the intent is kept in the Coordination role first, with
  what each place is expected to hold and will be left holding.
- **The reconciliation is inside the operation** (steps 17 to 25).
  **Decided:** a supported operation includes any reconciliation it asked
  for, and reports what it replaced to whoever holds that work's
  disposition
  ([answers of 12 December 2026](../../context/architect-answers-2026-12-12-first-assembly.md#3-silent-overwrite-and-undo)).
  Candidate detail: the reconciled result is a new identity,
  so the earlier acceptance does not name it. *Alternative:* the
  incorporating party may judge the difference and report it. If the
  reconciled result is not accepted, it is not applied; the intent stays
  open for that effect, or is discharged by decision (X-72).
- **Recorded on the witness of the Target** (steps 26 to 29). "Accepted
  and not present" is a legitimate record. A Work Package whose accepted
  content was replaced is not recorded complete until its disposition
  holder decides (step 21).
- **Retirement consults holds** (steps 30 to 36). The refusal is custody's
  to give. The hold moves to the Target by substitution, the dependent
  judging adequacy, and the retirement report says where the content went.
- **Outcome and fulfilment** (steps 37 and 38). The Mission's outcome is a
  fact about the arrangement. Whether the Objective was reached is the
  accountable party's judgement; every Work Package reading complete does
  not establish it.

*As non-software work.* An editor accepts an essay and asks the designer
to set it into the print master kept by the publisher; setting it clashes
with a caption the curator had already approved, so the designer resolves
the clash, tells the curator what was replaced and takes the changed
essay back to the editor before it goes in. The registrar will not clear
out the working object list until the second author's need for it is met
by the copy now in the print master.

### Recovery by a successor from a half-done operation

The incorporating party is stopped after the Target moved and before
recording the outcome. Nobody is told.

```mermaid
sequenceDiagram
    autonumber
    actor P2 as Performer 2 - attempt A2
    actor S as Successor - attempt A3, named recovery actor
    actor K as Coordinator - allocated WP-2
    participant AUT as Who may decide
    participant REC as Operational record - Coordination destination
    participant CT as Custody - Target destination
    participant CC as Custody - Contribution destination
    P2->>REC: X-67 fact: operation begun by A2 - WP-2 - expected-before, will-leave
    P2->>CT: conditional effect: incorporate
    CT-->>P2: applied - Target at the will-leave state
    Note over P2: stopped before recording - no report
    Note over K,REC: silence establishes nothing - the open intent is the report
    K->>REC: X-55 query: what is open for WP-2 - a moment of looking
    REC-->>K: X-55 one intent, begun by A2, not discharged
    K->>AUT: X-52 query: who may end A2
    AUT-->>K: X-52 K as allocator, else the accountable party, or not established
    K->>REC: X-66 authorised decision: takeover - A2 ended as interrupted, by K
    K->>S: X-08 command: recover WP-2 as attempt A3
    S->>CT: X-63 query: what is held for WP-2 - is the Target at will-leave
    CT-->>S: X-63 yes, with basis and moment
    S->>CC: X-63 query: what is held for WP-2
    CC-->>S: X-63 contribution of A2 present, one residue not attributable
    alt every effect witnessed
        S->>CT: X-64 query: presence, per contribution the operation named
        CT-->>S: X-64 present as accepted
        S->>REC: X-54 fact per contribution: present, witnessed by recovery actor S
        S->>REC: X-72 fact: intent discharged by recovery, per effect, on witness - not completion, not acceptance
    else an effect absent or ambiguous
        S->>REC: X-61 fact: not established for that effect - intent stays open
        K->>K: decides: resume, compensate, abandon, or refer
    end
    P2->>K: X-65 query: is A2 current
    K-->>P2: X-65 ended by takeover, by K, on this date
    P2->>CC: X-21 late contribution naming A2
    CC-->>P2: X-60 refused - A2 was ended by takeover - or kept as conflict
    CC-)K: notification: late contribution of A2 kept as conflict, after the takeover
    K->>REC: fact: late contribution of A2 - its disposition is a decision
```

- **Discoverable without the performer** (steps 1 to 5). The open intent
  does the reporting that the stopped performer cannot. No background
  process finds it: whoever next takes up the work, or relies on its
  record, looks. *Alternative:* each effect names its work and attempt
  and no intent is kept; this works when the Coordination role cannot be
  reached, and the successor must then ask every destination.
- **Takeover** (steps 6 to 8, 20 to 25). **Decided:** silence establishes
  nothing; ending someone else's attempt is an explicit, attributed
  decision by whoever allocated it, else the accountable party; a
  taken-over attempt's late effects are refused or arrive as conflict,
  never as progress
  ([answers of 12 December 2026](../../context/architect-answers-2026-12-12-first-assembly.md#2-silence-takeover-and-exclusivity)).
  Candidate detail: giving the work to a successor is coordination's
  separate decision (step 9); if entitlement is "not established" the
  matter is referred, and anyone may meanwhile preserve what is found; a
  returning performer asks its attempt's standing before acting.
- **Recovery by witness** (steps 9 to 19). The successor records only what
  the destinations witness, as a named recovery actor. It reports neither
  completion nor acceptance on the first performer's behalf. Residue that
  cannot be attributed is reported, not tidied. Where an effect is absent
  or ambiguous the intent stays open and what follows is coordination's
  decision. Withdrawing an already-published effect is a decision, not an
  automatic undo (**Decided**, same answers, section 3).

*As non-software work.* The production editor replaces a chapter in the
published handbook and is called away before marking the editorial
schedule; days later the managing editor finds the open line, asks a
colleague to take the job over, and the colleague compares the handbook
with the note of what was to be replaced and marks only what she can see.
When the first editor returns with "my chapter", it is kept as a late
copy for someone to decide on and changes nothing in the schedule.

## Sources

- [Architectural disposition of Operation Clear Deck](../../context/architect-disposition-2026-12-11-clear-deck.md),
  11 December 2026: sections 2.2 to 2.4 and 3 (accountability, custody
  and operational records, established dependencies, operational
  authority) and section 6 (the outputs this page gives).
- [Architect's answers to the First Assembly referral](../../context/architect-answers-2026-12-12-first-assembly.md),
  12 December 2026: the two readings left as Candidate; the rules on
  silence and takeover; the reporting duty and undo.
- [ADR-0005](../../adr/0005-problem-space-direction-and-authority-over-meanings.md)
  and
  [ADR-0006](../../adr/0006-component-contracts-and-semantic-authority.md):
  the shared semantics of work; technical contract and semantic meaning.
- The design record, kept as written:
  [Operation First Assembly](https://github.com/open-kitty/wayfinder/blob/main/docs/research/first-assembly/README.md).
  It holds the scenario walks behind the table and the diagrams, and
  each scenario told in full as non-software work. It decides nothing.
