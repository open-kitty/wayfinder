---
title: Contextual governance
description: How expectations from several contexts bear on work - the kinds of influence, how what applies is established, who is responsible for what, and exceptions and failure.
doc_status: active
updated: 2026-12-31T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Architecture
kind: Explanation
tags: [domain-architecture, governance, charter, authority, contexts, intended-architecture]
audience:
  - profile: architect
    guidance_text: The contexts, the six kinds and the limits on combination are yours. The six rules of combination, the two policy points beside them and the treatment of exceptions are Candidates to check.
  - profile: kitty-maintainer
    guidance_text: Nothing here designs a resolver. The layered, tighten-only rule the existing ecosystem uses is one realisation of the rules of combination, not the rule.
  - profile: software-engineer
    guidance_text: Read the kinds of influence. Being able to do something, being told how to do it and being entitled to decide it are different things, and a mechanism that blocks is a fourth.
  - profile: innocent-bystander
    guidance_text: Rules and advice reach more than the person doing a job. They also bear on what may be attempted, how it is organised and what happens to the result.
related:
  - architecture/domain
  - architecture/domain/charter-domain
  - architecture/domain/organisational-domain
  - architecture/domain/undertakings-and-coordination
  - architecture/domain/decisions-and-operational-history
  - architecture/domain/guarantees
  - context/glossary
  - ref: context/architect-disposition-2026-12-11-hidden-treasure
    note: Section 3.2, the direction on applicable expectations.
  - ref: context/architect-direction-2026-12-11-untangled-kitty-reconciliation
    note: The established direction on governance and authority.
  - ref: context/architect-disposition-2026-12-11-clear-deck
    note: Section 2.5, combining contextual expectations.
  - context/architect-direction-2026-12-14-cartographers-compass
---

# Contextual governance

Governance bears on everything about work: what may be pursued, how the
pursuit is organised, what a piece of work is expected to meet, who performs
it under which guidance, and what becomes of its results. It comes from
several contexts, and an actor has to be able to establish what applies
here.

*View: domain decomposition.*

Standing. **Decided**: the contexts and the six kinds of influence
([direction of 11 December 2026](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#governance-and-authority)),
the division of responsibilities
([direction of 9 December 2026](../../context/architect-direction-2026-12-09-organisational-domain.md)),
and the direction on establishing what applies
([disposition of 11 December 2026, section 3.2](../../context/architect-disposition-2026-12-11-hidden-treasure.md#32-practicable-guarantees)).
A statement marked **Candidate** is proposed and not decided. Open matters
link to the [worklist](../../plans/open-decisions.md).

## Contexts that govern work

**Decided.** Governance is contextual. It is not solely a characteristic of
an actor's profile. It may derive from organisational, project, repository,
undertaking, coordination and work contexts.

These are read here as examples of contexts, not a taxonomy and not an order
of precedence. A repository with its protection rules is one context bound
to a place; a workshop with its safety rules is another. Whether sources
outside the organisation, such as law, a contract or a client, are contexts
of the same kind is part of an
[open matter](../../plans/open-decisions.md#how-expectations-from-several-contexts-combine).

Charter is one source of governance among several. It holds ways of working
and makes them findable. An organisation may also bind work by means no
Charter content describes, such as a rule configured by hand on a shared
store, and Charter need not own every such control
([external controls](./charter-domain.md#external-controls)).

Governance may influence:

- which Objectives may legitimately be pursued. It limits or informs the
  choice; it does not make it
  ([strategic coordination](./strategic-coordination.md));
- which [coordination arrangements](./undertakings-and-coordination.md#coordination-arrangements)
  are appropriate or permitted, and which
  [Mission Types](./undertakings-and-coordination.md#mission-types) are
  available, recommended or required;
- which practices of deliberation, review and authorisation apply;
- the expectations and constraints on a
  [Work Package](./work-packages-and-execution.md#work-package);
- guidance specific to a role or a profile;
- safeguards and verification during execution;
- the assessment, incorporation, publication and other disposition of
  results.

The list says where governance may bear. It is not closed, and no item
needs a carrier, an annotation or a check of its own.

Three consequences follow.

- **Work is governed, whatever coordinates it.** An expectation whose
  subject is the work bears on it whether the work was invoked directly,
  allocated by a person, dispatched by an agent or taken from a recipe.
  Governance attaches to the work and its circumstances, not to the name of
  an arrangement. Autonomous does not mean ungoverned. What applies can be
  asked in the same way: "Actors undertaking work within that context
  must be able to consult it regardless of how their work is
  coordinated" (**Decided**,
  [Operation Open Door](../../context/architect-direction-2026-12-15-operation-open-door.md);
  [consulting a Charter](./charter-domain.md#consulting-a-charter-with-or-without-an-undertaking)).
- **Proportion is part of governance.** A correction of six misprints may be
  permitted by direct invocation, with a request that names the file, the
  intent and the constraints. A regulated release may require assessments
  and authorisations. Both are governed.
- **Discretion is preserved, not left over.** Expectations and decision
  authority are to remain applicable to the Undertaking, and participants
  are to keep discretion within legitimate constraints
  ([design qualities](./guarantees.md#design-qualities-d-01-to-d-27), D-11
  and D-03). A constraint with no authority behind it narrows nothing.

**Candidate.** The Undertaking is itself a context: it contributes the
approach chosen for this pursuit and the expectations set for it, for
example what must be reviewed before a result is used. A request cannot
waive a binding constraint merely by asking for something else. Whether the
terms of an Undertaking bind is taken up under the
[rules of combination](#rules-of-combination).

A context says where an expectation is meant to apply. It does not say who
had the standing to state it; that is a question of
[decision authority](./organisational-domain.md#decision-authority). A role
and a profile also differ: a binding expectation attached to a role, such as
"the reviewer does not report to the author", is not the same in force as
advice carried in a reusable profile.

## Kinds of influence

**Decided.** Six things are kept apart. None implies another, and one
situation usually involves several.

| Kept apart | What it is | A protected main branch | A packing line | Not to be read as |
|---|---|---|---|---|
| **Guidance** | What is advised: how work is best done here. | "Keep changes small and reviewable." | The trainer's advice on clearing a jam. | An obligation. Ignoring advice may be poor judgement without being a breach. |
| **Obligation** | What binds, because binding governance and legitimate authority say so. | "Nothing reaches main unreviewed." | The line is inspected after any jam before it restarts. | Something that enforces itself, or that names who may waive it. |
| **Decision authority** | Standing to decide a matter. Held, not produced. | Whoever the organisation entrusts with the repository decides whether the rule may be waived. | The shift supervisor decides whether the line restarts. | Competence, assignment or the ability to act. |
| **Delegated discretion** | Latitude, entrusted within limits, to choose how to proceed without referring each choice. | The reviewer judges how deep a review this change needs. | The operator judges how to clear this jam. | Authority beyond its limits. |
| **Technical permission** | Being able to do something in a system: the credentials, the key, the button. | The release account can push to main. | Anyone holding a key can reset the interlock. | Authority. |
| **Mechanical enforcement** | A mechanism that makes an obligation hold, or refuses what breaches it. | Branch protection refuses an unreviewed merge. | The interlock stops the machine while the door is open. | The obligation, or the authority behind it. A mechanism can be absent, misconfigured or bypassed while the obligation stands. |

```mermaid
flowchart LR
    G["Guidance"] -.->|"informs"| J["Judgement within<br/>delegated discretion"]
    O["Obligation"] -->|"bounds"| J
    A["Decision authority"] -->|"delegates"| J
    A -->|"may waive or change"| O
    M["Mechanical enforcement"] -.->|"may realise"| O
    P["Technical permission"] -.->|"makes possible,<br/>authorises nothing"| X["Action"]
    J --> X
```

*Meanings, not components or steps. A dashed edge is one that may be absent:
guidance may not be consulted, enforcement may not exist, and permission may
be held by someone who is not entitled to act.*

Technical capability does not confer legitimate authority
([semantic invariants](./guarantees.md#semantic-invariants-i-01-to-i-08),
I-07). Capability is wider than permission: it includes being able to reach
a destination, to spawn a specialist, or simply being competent. Authority
may come with capability and never from it.

The six are meanings. Nothing asks that each be represented, labelled or
checked for every piece of work. Most of the time a participant tells them
apart by reading, as a person does who knows that a contributing guide
advises and branch protection refuses. Who holds decision authority, and
what a delegation covers, is on the
[organisational domain](./organisational-domain.md#who-answers-who-decides-who-acts)
page.

### Guide, signpost, signal and guard

A second set of four says how an influence reaches a participant, whatever
its standing. The definitions are the Architect's, of 7 December 2026.

| | Definition | What it leaves to the participant | On the packing line |
|---|---|---|---|
| **Guide** | "Knowledge or advice assisting a participant in determining how to conduct work." | Everything. | The lockout procedure in the binder. |
| **Signpost** | "A contextual reference directing a participant towards potentially relevant knowledge, resources or courses of action." | Whether to follow it. | A notice on the machine: "Jam? See procedure 7, or call the shift supervisor." |
| **Signal** | "An indication that something has occurred or that a condition has been observed or measured." | What to do about it. A signal prescribes no response. | The door sensor shows "open". An operator says the conveyor sounds wrong. |
| **Guard** | "A governing mechanism that evaluates signals against established conditions and enforces a prescribed consequence." | How to meet the consequence, where the guard allows. | The interlock. The rule, enforced by a person, that a supervisor signs before the line restarts. |

A guard may prevent an action, require one, or condition whether it is
permitted. It need not prescribe how its consequence is met. It may be
realised by a hook, a build, a check, a protection rule, an analysis of logs
or a human review. A guard on a step of a recipe is one case, not the
definition, and where a particular guard is enforced is a matter for each
realisation.

The two sets answer different questions. The six say what standing an
influence has. The four say how it acts on conduct. A rule that nothing
enforces acts as a guide, whatever it is called; if legitimate authority
made it binding, it is still an obligation, and a breach is still a breach.

Measuring that something is so, signalling it, governing (setting the
condition and the consequence), enforcing and executing are five
responsibilities. One thing may carry several, as the interlock does, and
they do not require separate components. Signals, facts, observations and
evidence are not interchangeable merely because they resemble one another.

## Establishing what applies

**Decided.** Establishing the expectations that apply to a piece of work
needs stated semantics for four things, and unresolved conflicts are
surfaced for appropriate judgement.

| | The question it answers |
|---|---|
| **Selection** | Of everything available, which expectations bear on this work, in this context? Availability, deliberate adoption and applicability are distinct ([offering, selection and activation](./charter-domain.md#offering-selection-and-activation)). |
| **Combination** | How do expectations from several contexts hold together? General principles need not be repeated in every narrower context. |
| **Precedence** | When two expectations bear on the same matter, which prevails, and why? |
| **Conflict resolution** | When precedence gives no answer, who decides, and what does the actor do meanwhile? |

What the direction says about them:

- **Neither rigid inheritance nor last-writer-wins is presumed.** The
  contexts are not presumed to form a chain in which each inherits from the
  one above, and a
  narrower or later source does not replace a wider or earlier one by
  position alone.
- **An unresolved conflict is surfaced.** It goes to whoever may judge. It
  is not settled silently by the actor, by a tool or by the order in which
  texts were read.
- **Applicability is not compliance.** Establishing what applies says
  nothing yet about whether the work met it.

The practicable form of the guarantee, with its enabling conditions and
limits, is on
[guarantees](./guarantees.md#applicable-expectations).

**Decided** ([disposition of Operation Clear Deck](../../context/architect-disposition-2026-12-11-clear-deck.md),
section 2.5). The combination of expectations from several contexts
belongs within the Charter problem space. Five things are distinguished:

- contextual applicability;
- normative strength;
- compatibility and conflict;
- authority to establish, select, interpret or relax expectations;
- the resolution or referral of unresolved conflicts.

A project-level preference cannot silently relax an applicable
organisational obligation. Conversely, a general preference need not
override a deliberately selected contextual preference. Neither "most
restrictive wins" nor "most specific wins" is accepted as a universal
resolution rule. The combination and resolution semantics are to be
developed through representative scenarios, and consequential policy
decisions are referred to the Architect.

*Since 21 December 2026.* Composing packs within an adopted closure has
its own decided precedence: the dependent that builds on every other
holder prevails, subject to authored integrity, and a whole replacement
must be an explicit override (**Decided**,
[consolidated handover](../../context/architect-handover-2026-12-21-keystone-consolidated.md),
Keystone ruling Q1;
[rulings A and B](../../context/architect-rulings-2026-12-21-keystone-gaps.md);
[answer 1](../../context/architect-answers-2026-12-21-keystone-reconciliation.md#1-a-bare-same-id-redefinition-is-not-an-override);
read on [composing packs](./knowledge-establishment-and-guidance.md#composing-packs)).
That is dependency specificity between packs, not "most specific wins"
between contexts, and it leaves this section's statements standing for
combining expectations from several contexts. *Wayfinder's reading:* it
changes how the first of them is kept: a pack carries no precedence for being an
organisation's (Keystone D3), so an organisational obligation is kept
from silent relaxation by authored integrity and required presence in
the closure, and by who may establish or change an activation, not by a
pack level. Whether those together carry all of what "cannot silently
relax" asks is [open](../../plans/open-decisions.md#how-expectations-from-several-contexts-combine).

### Rules of combination

**Candidate**, within those limits. The rules were derived from one worked
scenario, a coordinated Mission under four contexts, and are claimed for
no more than that. The fifth was exercised by no scenario.

"What applies here?" has three answers: *these apply*, *nothing applies*
and *not established*. The third is legitimate and is never reported as
either of the others, and "could not ask" is never "nothing applies".
*Since 21 December 2026* (**Decided**, [rulings](../../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md),
section 4): a resolution may also be *partial*, returned with what is
unresolved and why; see
[incomplete resolution](../logical-architecture.md#incomplete-resolution).
How the five conditions there map onto these three answers is not yet
drawn. To be combined at all, an item carries its source and its force:
where it comes from, and whether it advises or binds. Force is a property of the
item and of the authority behind it, not of where it sits among the
contexts.

1. An item from a context the work is not in is not in the answer.
2. A binding item holds over a preference.
3. A deliberately selected preference holds over a general default.
4. Binding items that are compatible both apply.
5. Binding items that cannot both be met are "not established", and are
   referred.
6. A binding item is relaxed only by, or under the authority of, whoever
   made it binding.

Layers that may tighten and not relax, each item recording the layer it
came from, are one realisation of rules 2 and 6 where contexts are in fact
layered. They presume an order of layers, which the direction does not,
and so are not the rule. The existing ecosystem composes governance in
that way; that is evidence, linked under Sources.

Two policy points stand beside the rules, each a **Candidate** with its
alternatives.

| Question | Candidate | Alternatives |
|---|---|---|
| Do the terms that an accountable party sets for an Undertaking bind? | They bind within the Undertaking, and cannot relax what a wider authority made binding. | They only select among what wider contexts offer. They bind only where a wider context empowers the accountable party to bind. |
| What applies where nothing was selected? | Only what the offering itself scopes to this kind of work. | The whole catalogue applies. "Not established", until someone selects. |

The existing ecosystem applied the whole catalogue where nothing was
selected. That is evidence of behaviour, not intent. *Since 21 December 2026*
Core's `main` no longer resolves governance itself, and a project that names
no Charter activation runs ungoverned; the published 4.0.0rc9 predates that
([evidence](../candidate-realisations.md#what-each-domain-responsibility-uses-today)).

The answer is obtained for the work when it is stated and for each attempt
when it starts. The attempt, and any acceptance, keeps a reference to the
answer, which names the revision of the governing content; it does not
keep the text
([asking what applies](./collaboration-catalogue.md#2-asking-what-applies)).
Establishing what applies is not a component. A person who has read the
organisation's rules, the contributing guide and the request in front of
them has established it.

What the rules do not cover, and the decisions referred with them, are on
the worklist:
[how expectations from several contexts combine](../../plans/open-decisions.md#how-expectations-from-several-contexts-combine).

## Three responsibilities

**Decided.** Three responsibilities are kept apart. They are not all moved
into Charter merely because they influence how actors behave.

| | Establishes | Does not establish |
|---|---|---|
| **[Charter](./charter-domain.md)**, and other sources of governance | Which expectations apply, how strongly they bind, and the *kind* of authority a decision requires. | Who holds that authority. Whether the work complied. What the work is or who does it. |
| **[Organisational domain](./organisational-domain.md)** | Who holds a decision right, the scope and limits of a delegation, which decisions are reserved, and where to refer or escalate. | Ways of working. The allocation of individual pieces of work. Technical permissions. |
| **[Operational coordination](./operational-coordination.md)** | How work is allocated, offered or taken up, and how the Undertaking proceeds once an authorised decision is made. | What applies. Who may decide. The decision itself, unless the coordinating actor holds the authority for it. |

[Collaborative execution](./collaborative-execution.md) performs the work
within those answers. Charter establishes *which* expectations apply; the
authority behind an expectation stays with whoever adopted it.

The three answers are distinct and not independent. Coordination cannot
allocate work responsibly without knowing who may decide, and the
organisational domain can say who answers for work only in the light of how
it was allocated.

One case through all three. A team prepares a release of a product used in
a regulated setting. An agent with delegated authority to organise the work
coordinates it.

| Question that arises | Who answers | The answer here |
|---|---|---|
| Does anything special apply to this release? | Governance | Yes. A safety assessment is required before publication, and publication requires release authorisation. Both bind. |
| What kind of authority may authorise it? | Governance | Release authority. The expectation names the kind and no person. |
| Who holds it, and does the agent's delegation cover it? | Organisational domain | A named quality lead. The decision is reserved to a human, so the delegation does not cover it. |
| Who performs the assessment, and when? | Operational coordination | The agent allocates it as a Work Package to a suitable assessor and arranges that publication waits. |
| May the release be published? | The holder of release authority | The quality lead decides, with the assessment in hand. The referral is not the approval. |
| What happens next? | Operational coordination | It accommodates the decision: publication, rework, or an end without publication. |

The actor that can technically publish is not thereby authorised to. The
assessor's competence makes the assessment worth having and does not make
the release decision the assessor's. If nobody can say who holds release
authority, that is "not established"; coordination can refer the question
and cannot answer it by proceeding. None of the three needs to be software:
the expectation may be a page, the decision right a line in a
responsibility matrix, the allocation a message.

Asking who holds an authority is a request for information; asking the
holder is a request for authorisation, and a pending one is not approval.
The exchange is described under
[decisions and referrals](./decisions-and-operational-history.md#decisions-and-referrals).

## When expectations change during work

Ways of working and governance may change while work is under way. The
intent is to adapt without unnecessary reconstruction of completed work
(journey UJ-12; [scenarios](./scenarios.md), scenario 6).

- **Participants can establish which expectations apply now**, and can tell
  them from those that applied when earlier work was done.
- **Evidence keeps what it showed.** Evidence gathered under the earlier
  expectations remains evidence of that. Whether it assures anything under
  the new ones is a separate judgement
  ([historical evidence and current applicability](./decisions-and-operational-history.md#historical-evidence-and-current-applicability)).
- **A change has a scope.** It does not automatically invalidate work it
  does not touch.
- **Reassessment is proportionate** to the guarantees that changed, not to
  the amount of work that exists.
- **Someone with authority decides** whether to continue as before, to
  adapt, or to grant an exception. The change does not decide for them.

A change of expectations is not a change of Objective. The two can occur
together; they are different events with different authorities. Whoever
holds authority over the expectations that changed is established by the
organisational domain, not by Charter.

## Exceptions and failure

An expectation that binds may still, legitimately, not be met in a
particular case. Three things are then kept apart: an exception, a
deviation and a failure.

**Candidate.**

- **An exception is a decision.** It is made by someone with authority over
  the expectation, for a stated case, with a reason. It is recorded and
  bounded: it names who decided and why, and some things lie outside what
  it can waive. The present ecosystem has a worked
  example: a step may be forced with a named actor and a reason, and a
  force cannot dispense with a required review. How often an exception is
  used is evidence about the rule.
- **A deviation is reported, not hidden.** An actor that could not or did
  not meet an expectation says so. The response is proportionate
  ([proportionate enforcement](./charter-domain.md#proportionate-enforcement);
  [scenarios](./scenarios.md), scenario 7).
- **A failure of governance is a breach of a binding expectation that is
  not surfaced.** A recorded exception is not a failure. Silence is neither
  approval nor breach.

**Decided** (direction of 14 December 2026,
[sections 8](../../context/architect-direction-2026-12-14-cartographers-compass.md#8-prescription-discretion-and-trust)
and [11](../../context/architect-direction-2026-12-14-cartographers-compass.md#11-decision-moments-and-events-collaboration)).
"A binding obligation requires an appropriately authorised exception."
And two findings are not to be confused: "genuinely inapplicable
guidance" and "guidance that is applicable under an established rule but
judged unsuitable by an actor". The first needs no exception, because
nothing bound. The second does, however sound the actor's judgement: "An
actor may correctly identify that a prescribed practice is unsuitable
without having the authority to disregard it." The actor's part is then
to say so and refer
([a decision moment](./decisions-and-operational-history.md#a-decision-moment-during-a-mission)).

Mechanisms and obligations fail separately. A bypassed or missing mechanism
leaves the obligation standing, and a mechanism that blocks does not show
that anyone decided it should. Work carried out under an arrangement that
governance does not permit for it does not thereby become some other
arrangement.

Who may waive what was made binding is rule 6 of the
[rules of combination](#rules-of-combination). **Decided**
([answers of 12 December 2026](../../context/architect-answers-2026-12-12-first-assembly.md#2-silence-takeover-and-exclusivity)):
silence in an attempt establishes nothing. **Candidate:** by analogy, an
unanswered referral leaves authority where it was. What holds when a
binding constraint was never conveyed, when a referral is never
answered, or when a delegation is exceeded is open:
[refusal, lapse and concurrent attempts](../../plans/open-decisions.md#refusal-lapse-and-concurrent-attempts).

## Sources

- [Direction of 14 December 2026](../../context/architect-direction-2026-12-14-cartographers-compass.md),
  sections 8 and 11: authorised exceptions; inapplicable against
  unsuitable.

- [Direction of 11 December 2026 on the reconciliation](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md),
  section 2: the contexts, the six kinds, the collaboration of the
  organisational and coordination domains.
- [Disposition of 11 December 2026](../../context/architect-disposition-2026-12-11-hidden-treasure.md):
  section 3.2 (selection, combination, precedence, conflict resolution;
  unresolved conflicts surfaced) and Decision 1 (arrangements are
  legitimate and non-exhaustive).
- [Disposition of Operation Clear Deck](../../context/architect-disposition-2026-12-11-clear-deck.md),
  section 2.5: the five things distinguished and the limits on a
  universal rule. The six rules of combination and the two policy points
  are Candidates of the design recorded under
  [First Assembly](https://github.com/open-kitty/wayfinder/blob/main/docs/research/first-assembly/README.md),
  which holds the scenario they were derived from.
- [Commission of 11 December 2026](../../context/architect-direction-2026-12-11-untangled-kitty.md),
  section 5: what governance may influence, no rigid inheritance or
  last-writer-wins, the three responsibilities. The
  [design debrief](../../context/design-debrief-2026-12-11-untangled-kitty.md)
  of the same day, an adviser's, is the source of the statements on
  profiles and prompt order, which are Candidate here.
- [Acceptance material of 11 December 2026](../../context/untangled-kitty-acceptance-material-2026-12-11.md):
  D-03, D-11, I-07, journeys UJ-10 and UJ-12. Candidate criteria, not a
  gate.
- [Clarification of 7 December 2026](../../context/architect-direction-2026-12-07-cartography-clarification.md#behavioural-influence):
  guide, signpost, signal and guard; the five responsibilities. The
  Architect's responses of that day on guards and on signals are recorded
  in the
  [earlier question list](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/questions.md).
- [Direction of 9 December 2026](../../context/architect-direction-2026-12-09-organisational-domain.md):
  the earlier statement of the division between Charter, the organisational
  domain, coordination and execution.
- Evidence, not intended architecture: the layered composition and the
  recorded override of the existing ecosystem, in the
  [Hidden Treasure architectural feedback](https://github.com/open-kitty/wayfinder/blob/main/docs/research/hidden-treasure/architectural-feedback.md),
  section 2, and the alternatives weighed in its
  [architectural review](https://github.com/open-kitty/wayfinder/blob/main/docs/research/hidden-treasure/architectural-review.md).
- Historical record: the earlier page on
  [guides, signposts, signals and guards](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/behavioural-influence.md)
  and the
  [reconciliation record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md).
  The text of this page before Operation Clear Deck is at revision
  `173498b`.
