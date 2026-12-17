---
title: Organisational and accountability domain
description: The supporting domain that makes it intelligible who answers, who decides and who acts, what a delegation covers and what an assurance claim establishes.
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Architecture
kind: Explanation
tags: [domain-architecture, organisational-domain, authority, accountability, assurance, intended-architecture]
audience:
  - profile: architect
    guidance_text: The distinctions, the takeover rule and the statements on labels and assurance are your direction. The accountable party's defaults and the basis of an acceptance are Candidates to check.
  - profile: innocent-bystander
    guidance_text: This is the part that answers "whose call is this?". It is about people and responsibility, not about software permissions.
  - profile: kitty-maintainer
    guidance_text: Technical permission is not decision authority, and a name supplied by a caller establishes neither authority nor independence. This page asks nothing of a component.
related:
  - architecture/domain
  - architecture/domain/contextual-governance
  - architecture/domain/charter-domain
  - architecture/domain/work-packages-and-execution
  - architecture/domain/collaboration-catalogue
  - architecture/assurance
  - operations/ways-of-working
  - ref: context/architect-direction-2026-12-09-organisational-domain
    note: The Architect's direction on this domain.
  - ref: context/architect-disposition-2026-12-11-hidden-treasure
    note: Section 3.3, decision authority and assurance.
  - ref: context/architect-disposition-2026-12-11-clear-deck
    note: Section 2.2, accountability and acceptance.
  - ref: context/architect-answers-2026-12-12-first-assembly
    note: Answer 2, who may end another's attempt.
  - context/architect-direction-2026-12-14-cartographers-compass
sidebar:
  order: 4
---

# Organisational and accountability domain

This domain establishes, and makes intelligible, who is responsible and
accountable for a concern, who may make a particular decision, what authority
has been delegated, and where consultation, referral or escalation is
appropriate.

*View: domain decomposition.*

Standing. **Decided**: the purpose, classification, boundaries,
responsibilities and realisation of this domain
([direction of 9 December 2026](../../context/architect-direction-2026-12-09-organisational-domain.md)),
and the distinctions and the statements on labels and assurance
([disposition of 11 December 2026, section 3.3](../../context/architect-disposition-2026-12-11-hidden-treasure.md#33-decision-authority-and-assurance)).
Two later decisions are marked where they are stated: the accountable party,
and who may end another's attempt. The
[direction of 14 December 2026](../../context/architect-direction-2026-12-14-cartographers-compass.md#10-organisational-authority-and-delegation)
recognises a prospective capability for this domain and is stated under
[a prospective capability](#a-prospective-capability). A statement marked **Candidate** is
proposed and not decided. Open matters link to the
[worklist](../../plans/open-decisions.md).

## Purpose and scope

Whenever people and agents work together, questions of standing arise that
neither the plan nor the rulebook answers. Whose decision is this? Who
answers for it if it goes wrong? May this participant decide alone, or must
it ask? Whom does one go to when stuck? An organisation has answers to these
questions whether or not anyone wrote them down, and whether or not any
software knows them.

The domain is where those answers are established and can be known. It
covers standing responsibilities and accountabilities, who holds a decision
authority and within which limits, delegation and its scope, decisions
reserved to human authority holders, the relationships of consultation,
referral and escalation, and telling others when any of these change. It is
richer than an organisational chart or an access-control model.

It is a **supporting domain**. Organisational accountability enables governed
collaboration and is not what distinguishes the ecosystem. Existing
organisational arrangements, external systems and human practice may realise
it adequately. The domain describes concerns that a future organisational
intelligence capability could serve; it is not that capability, and
personnel management and organisational design are outside its scope.

## Boundaries

The domain does not define ways of working, select objectives, allocate
individual pieces of work, coordinate execution or establish technical
access permissions.

| Question | Whose concern |
|---|---|
| Which expectations apply, and what kind of authority does a decision require? | [Charter](./charter-domain.md) and the other sources of [contextual governance](./contextual-governance.md#three-responsibilities) |
| Who holds that authority here, within which limits? | This domain |
| What is pursued? | [Strategic coordination](./strategic-coordination.md) |
| Who is given, offered or takes up a piece of work in an Undertaking? | [Operational coordination](./operational-coordination.md) |
| Who performs it, on which occasion? | [Collaborative execution](./collaborative-execution.md) |
| Who can operate a system? | Not this domain. Where technical permissions are allocated is [left to solution design](../../plans/open-decisions.md#left-to-solution-design). |

Every other domain relies on this one to know who may decide. It relies on
none of them to exist. It is orthogonal to Charter in particular: governance
may say that a decision "requires architectural approval", and this domain
says who holds that authority. The structure of governance material need not
mirror the structure of the organisation.

Three things meet at the boundary with coordination and are kept apart:
standing organisational responsibility, the allocation of work within an
Undertaking, and a participant's acceptance of that work. They cooperate;
none of the three domains concerned holds all of them. A reusable recipe may
ask for a role, and this domain says who holds a role. How the two are bound
for one Undertaking is
[left to solution design](../../plans/open-decisions.md#left-to-solution-design).

## Who answers, who decides, who acts

**Decided.** Five distinctions are retained. None of the things in the
table implies another, and one situation usually involves several.

| Kept apart | What each is | Why it changes what an actor does | Mainly whose concern |
|---|---|---|---|
| **Responsibility** and **accountability** | Responsibility: who is to see something done. Accountability: who answers for it. | They may rest with different parties. Handing work on moves the doing; it does not by itself move the answering. | This domain, for standing responsibility and for accountability. Operational coordination, for responsibility for a piece of work. |
| **Allocation** and **participation** | Allocation: how a piece of work came to someone, whether given, offered and taken, or noticed and done. Participation: who in fact took part, and in what capacity. | The party a Work Package was allocated to and the parties who performed an attempt can differ. An account of what happened names the second. | Operational coordination; collaborative execution. |
| **Decision authority** | Standing to decide a matter: to approve, waive, accept a risk, change an objective. It is held, within limits, and may be delegated. | A participant without it refers the decision. Nothing else in this table produces it. | This domain. |
| **Technical capability** and **permission** | What an actor is able to do, and what a system lets it do. | Being able to press the button is not being entitled to. An actor that can publish, merge or delete still asks whether the decision is its own. | Each realisation. Neither is authority. |
| **Evidence production** and **assessment** | Producing evidence: saying or showing what was done. Assessing it: judging what the evidence establishes. | A performer's report is evidence. Whether it is enough is a further judgement, which governance may place with someone else. | Collaborative execution produces; whoever is entitled assesses. See [assurance claims](#assurance-claims). |

The same care applies to four neighbouring pairs:

- **Role and role holder.** A role is a part to be played. A holder is
  whoever plays it now. Fulfilling a role does not by itself confer every
  decision right.
- **Competency and assignment.** Being suited to do work confers no
  authority to decide about it, and neither does being assigned it.
  The direction of 14 December 2026 says the same in its worked
  counterexample (section 8): "Competence does not imply authority.
  Authority does not establish competence." "Trust may inform delegation
  but is not its sole determinant." "Do not introduce a mandatory
  trust-scoring or competence-classification system." The two
  dimensions are drawn under
  [prescription and discretion](./knowledge-establishment-and-guidance.md#prescription-and-discretion).
- **Delegation and assistance.** Assistance is not a transfer of authority.
  An agent may relay a human's decision; the decision stays the human's.
- **Operational autonomy and authority.** Working unsupervised and being
  closely supervised both leave the extent of decision authority where it
  was.

No single-responsible-individual assumption is made. Joint work, a
deliberate two-person control and work that is offered and taken up are all
legitimate, and no universal allocation cardinality is prescribed
([Work Packages](./work-packages-and-execution.md#work-package)).

The published model "Chain of Accountability" is a conceptual reference for
this domain, not adopted vocabulary. It maps organisational capabilities
(people, processes and technology that together can do something) to each
step from a goal to a lasting effect, through three relationships: who is
*accountable for* the step, who *influences* it, and who is *impacted by*
it. Responsibility matrices such as RACI or RAPID may realise the same
distinctions and are not mandatory representations either.

## Decision authority

Participants should be able to establish five things:

- who is entitled to make a relevant decision;
- whether their own delegated authority covers it;
- which decisions require consultation or referral;
- who is accountable for a relevant concern;
- whether an allocation of authority or responsibility has materially
  changed.

These are guarantees of meaning between domains, not service-level promises.
Two conditions hold across all five.

**An override is an authorised decision.** **Decided**
([disposition of Operation Event Horizon](../../context/architect-disposition-2026-12-17-event-horizon.md),
17 December 2026, D-5): "An override represents an authorised decision.
Its representation should preserve appropriate attribution, authority,
scope, rationale and evidence. A Boolean force flag is not, in itself,
evidence of authority." How an override is represented is left to
solution design.

**Uncertainty about authority stays distinguishable from its absence.** A
participant who cannot tell who may decide is in a different position from
one who knows that nobody may. **Candidate**: the question "who may decide?"
therefore has three answers, *a holder*, *no one* and *not established*, and
the third is never reported as either of the others. A participant facing
"not established" may refer the question. It may not answer it by
proceeding.

**Nothing but authority confers authority.** Technical permission,
competency, assignment and operational autonomy do not. Nor does a name:
a caller-supplied actor label does not establish decision authority. A
record that says "approved by the architect" because the caller typed
"architect" records an assertion, and is to be read as one.

**Candidate** reading of two words: authority is standing to decide, and an
authorisation is one exercise of it, bound to the decision and scope that
were understood. Related points:

- **Delegation has limits.** A delegate decides within what was entrusted
  and refers the rest. Being able to spawn or instruct another actor is a
  capability, not a delegation.
- **Some decisions are reserved to humans.** Human in Charge is authority,
  not a mandatory step in every piece of work
  ([invariants](../invariants.md)). Authority that is asked for without an
  intelligible choice is hollow
  ([assurance](../assurance.md)).
- **Referral is not approval.** Asking who holds an authority is a request
  for information. Asking the holder is a request for authorisation, and a
  pending one authorises nothing
  ([decisions and referrals](./decisions-and-operational-history.md#decisions-and-referrals)).
- **Authorities are specific.** Authority to accept a contribution is not
  authority to retire what others depend on
  ([retirement and deletion](./placement-and-lifetimes.md#retirement-and-deletion)),
  and who may waive a binding expectation is a further question again
  ([exceptions](./contextual-governance.md#exceptions-and-failure)).
  "A binding obligation requires an appropriately authorised exception"
  (direction of 14 December 2026, section 11).
- **Saying where one stands confers nothing.** "An actor's declaration of
  its operational circumstances must not grant it additional authority"
  (same direction, section 7). A statement of circumstances is the same
  kind of thing as a caller-supplied label: information from the actor,
  to be used as such.
- **A record is not a grant.** "Recording a decision is not granting
  authority. Recording a rationale is not approval." "Accountability and
  decision authority may be related without being identical"
  (same direction, section 11;
  [a decision moment during a Mission](./decisions-and-operational-history.md#a-decision-moment-during-a-mission)).

### Accountability for an Undertaking

**Decided** ([disposition of Operation Clear Deck](../../context/architect-disposition-2026-12-11-clear-deck.md),
section 2.2). An Undertaking should have an identifiable accountable party.
Accountability follows the organisational context, the Objective and the
established scope of the Undertaking. Four things are distinguished:

- accountability for pursuing the Objective;
- responsibility for performing or coordinating work;
- authority to assess a result;
- authority to accept or otherwise determine the disposition of a result.

They may rest with the same actor or with different actors, according to
context. No mandatory separation of duties and no administrative ceremony
is introduced where it serves no applicable purpose. Where authority is not
established, it is not manufactured through technical permissions, actor
labels or convenient assumptions: the answer stays "not established".

**Candidate.** Whoever established the Undertaking answers for it until an
authorised transfer, and delegation does not move answerability. Where the
context names nobody else, four things fall to the accountable party. They
are defaults that a context may override, not duties added to a role.

- **Fulfilment.** It judges whether the Objective was achieved.
- **Replacing a coordinator.** The rule on ending an attempt, below,
  applied one level up: an attributed decision, with a reason.
- **Open obligations.** Whoever coordinates the Undertaking now holds what
  is outstanding. When no one coordinates, and when an arrangement or the
  Undertaking ends, the accountable party holds it. Ending discharges
  nothing.
- **Referral.** "Acceptance authority not established" is referred to it.
  Being asked does not make it the acceptor.

Two alternatives. *Each default is left to the context, and is "not
established" otherwise*: nothing is presumed, and a half-done operation can
become ownerless at the moment an arrangement ends. *An obligation passes
to whoever established it*: faithful to authorship, and useless when that
actor is the one who is gone. The cost of the Candidate is that the
accountable party becomes the last holder of things it did not start. Where
no accountable party can be identified, an obligation is visibly ownerless,
and nothing here cures that.

**Decided**
([answers of 12 December 2026](../../context/architect-answers-2026-12-12-first-assembly.md#2-silence-takeover-and-exclusivity)):
ending someone else's attempt is an explicit, attributed decision by
whoever allocated the work, else the accountable party. **Candidate:**
where neither can be identified, the answer is "not established" and the
work stays as it is. The other rules are on
[silence, takeover and exclusivity](./work-packages-and-execution.md#silence-takeover-and-exclusivity).
Being able to write the record does not make the decision one's own
(**Decided**, [disposition of Operation Clear Deck](../../context/architect-disposition-2026-12-11-clear-deck.md),
section 2.2).

Still open: whether delegating coordination or work moves accountability,
and who the accountable party is where the context does not say. See the
worklist:
[who answers for an Undertaking and who accepts a result](../../plans/open-decisions.md#who-answers-for-an-undertaking-and-who-accepts-a-result).

### The basis of an acceptance

**Candidate.** A disposition exists only when someone states one. An
acceptance names two things:

- **the content it accepts**, by an identity that a later reader can
  compare with what is present;
- **the basis of the acceptor's authority**: a named holder, or a rule and
  who adopted it. Who accepted is marked as asserted or established.

Having asked for the work, having used the result and closing a record of
an attempt are not acceptance. Three resting answers are never reported as
one another: *no disposition stated*, *not accepted* and *acceptance
authority not established*. Most light work rests at the first, and that is
ordinary. An acceptance of one content is not an acceptance of what a later
reconciliation made of it
([contribution and disposition](./work-packages-and-execution.md#contribution-and-disposition)).

The alternatives are presumptions: the requester accepts unless governance
says otherwise, or the accountable party accepts by default. Either makes
every direct request read as accepted. The design judges both close to the
convenient assumption the decision above warns against; that judgement is
Candidate.

## Assurance claims

An assurance claim is a statement that something was checked: "reviewed",
"verified", "approved", "independently reviewed". **Decided**: what such a
claim means, which conditions support it and what limits apply are to be
established, and a different reviewer label does not establish independence.

**Candidate** reading. A claim is intelligible when a reader can tell:

- **what was examined**, and in which state. A review of a draft is not a
  review of what was later published.
- **against what.** The expectations the assessor applied, not expectations
  in general.
- **by whom, in what capacity**, and whether that identity was established
  or only asserted.
- **how the assessment stands to the work.** **Decided** (the Architect's
  definition of 13 December 2026 of
  [proportionate review and corroboration](../../context/architect-definition-2026-12-13-proportionate-review-and-corroboration.md)):
  "Independence is a characteristic of an assessment and its relationship
  to the work being assessed, not an intrinsic characteristic of the
  reviewer." "Separate actors, sessions, profiles, models, organisations
  and evidence sources may contribute to reducing correlated errors,
  anchoring and conflicts of interest. None establishes independence
  merely by being different." *Candidate* reading: a claim says what the
  assessment did, for instance whether it derived its conclusions from the
  evidence, reproduced a result or challenged an interpretation, and what
  limits materially affect confidence in it. Two labels on one actor do
  not create independence, and the same person may legitimately assess
  their own work where the context asks for no more.
- **what it concluded**, and what it did not look at.

This is what a reader needs in order to rely on a claim. It is not a form,
and a context may be satisfied with one sentence.

Conditions and limits:

- **A claim holds for what was examined, as it then was.** It does not
  establish that the contribution is still present or applicable in the
  current result
  ([historical evidence and current applicability](./decisions-and-operational-history.md#historical-evidence-and-current-applicability)).
- **Assessment is not acceptance.** An assessor's competence makes the
  assessment worth having. The decision to accept belongs to whoever holds
  that authority
  ([contribution and disposition](./work-packages-and-execution.md#contribution-and-disposition)).
- **A recorded approval is not proof of informed judgement.** The practice
  of assurance, and the Airlock Problem, are on
  [assurance](../assurance.md).
- **Assurance is proportionate to the context.** **Decided** (same
  definition): "Select review arrangements proportionate to the
  consequences, uncertainty and nature of the work", and "Do not treat
  complete independence as a prerequisite for useful assurance." No
  universal requirement of independent review is imposed, and no review
  stage is mandatory everywhere. Governance in a context says what assurance its work needs;
  a two-person control is one deliberate answer among several.
- **An unsupported claim is worded as what it is.** Where roles are recorded
  and compared and nothing verifies who acted, the honest claim is "recorded
  as reviewed by a party named differently", not "independently reviewed".

Identity is asserted in this design, not verified: the basis of an
acceptance is recorded honestly and nothing checks it. Whether decision
authority and identity are represented in the system, recorded as
assertions, or left to the organisation outside it is open:
[what an assurance claim establishes](../../plans/open-decisions.md#what-an-assurance-claim-establishes).

## Responsibilities

No representation, store or component is implied.

- Establish and communicate standing responsibilities and accountabilities.
- Identify applicable decision authorities.
- Express the scope and limits of delegated authority.
- Identify decisions reserved to human authority holders.
- Establish consultation, referral and escalation relationships.
- Communicate relevant changes to responsibility and authority.

The decisions it concerns are allocations of responsibility and
accountability, delegations, and the answers to escalations. People who hold
authority make them. The domain is where they are established and can be
known; it does not make them.

## Collaboration

The exchanges are in the
[collaboration catalogue](./collaboration-catalogue.md#principal-interactions),
chiefly under the interaction on referring a decision. In outline:

- **Charter and other governance** say what kind of authority a decision
  requires. This domain says who holds it. Charter relies on that when a
  practice names who may accept a deviation.
- **Operational coordination** asks who may decide and whether a delegation
  covers a matter, allocates within what was delegated, refers what it may
  not decide, and accommodates the answer. The two domains collaborate on
  accountability: this domain can say who answers for work only in the
  light of how the work was allocated.
- **Strategic coordination** relies on it for who may establish, amend or
  end an Undertaking, and for who answers for one.
- **Collaborative execution** relies on it to know whether a performer's
  discretion covers a choice, and reports who took part.
- **Work context** relies on it for who may authorise retirement or
  deletion.
- **Every domain** is told when an allocation of responsibility or
  authority changes. A change is a fact about a decision already made.

## Realisation

The domain does not require a dedicated organisational management service.
Responsibilities and authority may be established through organisational
policies, responsibility matrices, external management systems, explicit
human decisions or lightweight contextual configuration. A first capability
should be proportionate to the needs of governed collaboration
([a capability need not mean new software](../../handbook/evolutionary-assessment.md)).

Wayfinder is one small, hand-written realisation. The Architect approves
architectural knowledge
([ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md)),
and who may instruct a merge is recorded on
[repository governance](../../operations/repository-governance.md) and is
not inferred from repository permissions.

Research on the existing ecosystem shows what follows when these
distinctions are not kept: authority to accept a deviation left unnamed, one
account holding both the technical means and the decision, and reviewer
independence established by comparing caller-supplied names. It is evidence,
not intended architecture, and is linked under Sources.

### A prospective capability

The [direction of 14 December 2026](../../context/architect-direction-2026-12-14-cartographers-compass.md#10-organisational-authority-and-delegation)
recognises, under the heading "Prospective problem domain", that "there
is a strong case for an independently useful organisational capability
concerned with":

- "Accountabilities."
- "Responsibilities."
- "Decision-making authority."
- "Delegation."
- "Operational frames."
- "Authority to grant exceptions."
- "Identification of relevant authority holders."

"This section recognises a prospective capability. It does not
commission a new service." The realisation statement above therefore
stands: the domain still requires no dedicated service, and people,
policies and existing systems still realise it legitimately. What is
new is that a capability for these concerns is a recognised prospect
with a case for being useful by itself, to an organisation that uses
nothing else from this ecosystem. *Candidate reading:* this is narrower
than the "future organisational intelligence capability" that
[purpose and scope](#purpose-and-scope) says the domain is not. The
direction does not use that phrase, and the direction of 9 December
keeps broader organisational intelligence out of scope. Whether the two
are related is not stated.

**Where the idea comes from.** "This recovers part of the original
intent of the failed Spaghetti SaaS undertaking: a decision-making and
delegation framework for organisations and teams. The original intent is
relevant intellectual capital. The historical implementation is not
thereby adopted or resurrected." This repository holds no material from
that undertaking, and none was found in the Charter repository; the
sentence above is all that is recorded of it here.

**How it stands beside Charter.** "Distinguish the organisational
problem domain from Charter's governance responsibilities. Charter may
consume authoritative contextual information without owning the source
of organisational authority. Execution actors may also consult
organisational information directly." So there are two routes by which
an answer about authority reaches work, and neither passes ownership to
Charter: Charter may use such information in resolving what applies,
and an actor may ask the organisation itself
([what Charter answers for](./charter-domain.md#what-charter-answers-for-and-what-it-does-not)).
Charter is not to become "a universal organisational authority service".

The [second supplement](../../context/architect-direction-2026-12-14-cartographers-compass.md#supplement-2-responsibility-boundaries-and-prevention-of-domain-leakage)
states the limits from this side. The capability "is distinct from
Charter's intellectual and contextual governance responsibilities". "Do
not assume Charter must mediate access to this information." And "Do not
introduce a mandatory trust-scoring, competence-classification or
organisational hierarchy model": the domain says who may decide, and
does not require an organisation to be drawn as a tree in order to say
it. Until such a capability exists, its absence is not a reason to put
its work elsewhere: "Do not allocate an unrelated responsibility to an
existing service merely because the intended independent capability is
not yet implemented."

Six of the seven concerns are this page's
[responsibilities](#responsibilities) under other words. *Operational
frames* is new and the direction does not define it; a reading is
offered on the worklist and not here. "Exact domain boundaries,
collaboration contracts, representation and technical realisation
remain open"
([referred](../../plans/open-decisions.md#authority-sources-and-delegation-scope)).

## Example

A packing plant. The plant manager is accountable for the injury rate. The
safety officer is responsible for the retraining and may decide its schedule
alone. Any operator may stop a line for a safety concern; restarting it
needs the shift supervisor. A near miss that suggests the procedure itself
is wrong goes to the safety committee. The trainer signs that each operator
attended, which is evidence; whether the retraining worked is the safety
officer's assessment, and "audited" means something only when the auditor
does not report to the officer. None of this is in the training plan, and
none of it is in the safety rulebook.

A publishing house gives the same lesson in one line: an experienced copy
editor is well placed to spot a libel risk, and that does not make the
clearance theirs to give.

## Sources

- [Direction of 14 December 2026](../../context/architect-direction-2026-12-14-cartographers-compass.md),
  section 10 (the prospective capability, its origin and its relation to
  Charter) and sections 7, 8 and 11 (declared circumstances; competence
  and authority; records and grants).
- [Direction of 9 December 2026](../../context/architect-direction-2026-12-09-organisational-domain.md):
  purpose, classification, responsibilities, boundaries, what participants
  can establish, realisation.
- [Disposition of 11 December 2026](../../context/architect-disposition-2026-12-11-hidden-treasure.md),
  section 3.3 (the five distinctions, labels, assurance claims) and
  Decision 3 (no universal allocation cardinality or mandatory review
  stage).
- [Disposition of Operation Clear Deck](../../context/architect-disposition-2026-12-11-clear-deck.md),
  section 2.2: the accountable party and the four things distinguished.
- [Answers of 12 December 2026](../../context/architect-answers-2026-12-12-first-assembly.md),
  answer 2: who may end another's attempt. The accountable party's
  defaults and the basis of an acceptance are Candidates of the design
  recorded under
  [First Assembly](https://github.com/open-kitty/wayfinder/blob/main/docs/research/first-assembly/README.md).
- [Direction of 11 December 2026 on the reconciliation](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md):
  the collaboration with coordination on accountability and authority.
- [Direction of 7 December 2026](../../context/architect-direction-2026-12-07-operation-cartography.md),
  sections 3.6 and 4, and the Architect's responses of that day on standing
  responsibility, allocation and acceptance, and on the deferred
  organisational capability, recorded in the
  [earlier question list](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/questions.md).
- The Architect's clarification of 5 December 2026 on
  [participation and authority](../../plans/charter-composition/participation-and-authority.md).
- "Chain of Accountability", a published model; its earlier correlation
  with the domains is in the
  [historical record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/chain-of-accountability.md).
- Evidence, not intended architecture: the
  [Operation Crime Scene synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/00-synthesis.md)
  (sections 1, 8, 9 and 14) and the
  [Hidden Treasure capability assessment](https://github.com/open-kitty/wayfinder/blob/main/docs/research/hidden-treasure/capability-assessment.md).
- The text of this page before Operation Clear Deck is at revision
  `173498b`.
