---
title: Charter domain
description: The domain of established ways of working - intellectual material, provision, establishment and consultation, what Charter answers for, evolution and collaboration.
doc_status: active
updated: 2026-12-31T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Architecture
kind: Explanation
tags: [domain-architecture, charter, governance, values, enforcement, responsibility-boundary, intended-architecture]
audience:
  - profile: architect
    guidance_text: Statements marked Candidate are proposed readings, not decisions. Open matters are linked to the worklist and not argued here.
  - profile: kitty-maintainer
    guidance_text: This is the problem-space concern, not a description of the existing service. Observations of the service are research and are linked under Sources.
  - profile: software-engineer
    guidance_text: Read the boundaries and the external-controls section. Charter says how work ought to be done; it does not coordinate work, model the organisation or itself enforce.
  - profile: innocent-bystander
    guidance_text: Charter is a shared catalogue of ways of working and help with choosing among them, not a rulebook machine. The examples have no software in them.
related:
  - architecture/domain
  - architecture/domain/contextual-governance
  - architecture/domain/organisational-domain
  - architecture/domain/undertakings-and-coordination
  - architecture/domain/collaboration-catalogue
  - architecture/domain/knowledge-establishment-and-guidance
  - architecture/domain/guidance-collaborations
  - architecture/domain/scenarios
  - architecture/logical-architecture
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
  - plans/charter-composition
  - context/glossary
  - context/architect-direction-2026-12-08-charter-cartography
  - context/architect-direction-2026-12-01-wayfinder-and-charter
  - context/architect-direction-2026-12-12-sense-making-and-charter-boundary
  - context/sense-making-meta-model
  - context/architect-direction-2026-12-14-cartographers-compass
  - context/architect-direction-2026-12-15-operation-open-door
  - context/architect-direction-2026-12-16-open-door-reconciliation
  - context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers
sidebar:
  order: 5
---

# Charter domain

*View: domain decomposition.*

"A Charter is an established way of working pertaining to a particular
organisational or operational context, made available as governance and
guidance to actors undertaking work within that context." That sentence
is the conceptual centre of this domain (**Decided**,
[closeout decisions of 14 December 2026](../../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#9-q9--established-selected-and-in-force);
it supersedes the definition of 8 December). The Charter domain is the concern of knowing how work ought
to be done: what intellectual material is on offer, what way of working
has been established for a context, and what of it informs or binds a
piece of work there.

"Packs offer intellectual material. Charters establish ways of working.
Actors put them into practice." (same dispatch). In the second sentence
the Charter is what is established and not who establishes: "The
authorised adopter establishes governance"
([glossary](../../context/glossary.md#words-with-more-than-one-sense)).

"Charter" is used in four senses, and a page says which it means when that
matters: this domain; the Charter responsibility of the
[logical architecture](../logical-architecture.md); the existing repository
and service of that name; and *a* Charter, an established way of working
for a context. This page is about the first and says "a Charter" for the
last. Terms are defined in the [glossary](../../context/glossary.md).

Statements marked **Decided** are the Architect's direction; **Candidate**
marks a proposed reading. The marks are explained on the
[domain hub](./README.md#standing-of-statements).

## Purpose and scope

People who work together carry knowledge about how to do it well: rules they
must follow, practices they have found useful, procedures for particular
situations, the words they use and the values they hold. They also carry
reusable descriptions of whole kinds of work, such as how a book goes from
manuscript to print. For any piece of work the practical question is which
of all this applies here. That question exists in every organisation,
written down or not.

Charter exists to share ways of working and to let actors choose the
approaches that suit their context. It is not primarily a compliance engine:
governance constrains legitimate discretion and does not replace contextual
judgement (**Candidate**, after the
[direction of 8 December 2026](../../context/architect-direction-2026-12-08-charter-cartography.md)).
It is "an independently useful intellectual library and a means of
representing, establishing, deterministically resolving and retrieving
governance" (**Decided**,
[direction of 14 December 2026](../../context/architect-direction-2026-12-14-cartographers-compass.md#9-charters-responsibility-boundary);
see [what Charter answers for](#what-charter-answers-for-and-what-it-does-not)).
In practice, different levels of an organisation set guidelines, mandatory
practices and the freedom of choice that remains.

Charter gives know-how for doing work, as Wayfinder gives knowledge about
the architecture. It stays useful on its own, to any client, agent or
human, without a particular execution tool or coordination arrangement.
The test of that is a scenario and not a list of features: "can this be used
to achieve my goal/describe how to do it?" (**Decided**,
[interview of 1 December 2026](../../context/architect-interview-2026-12-01.md)).

Charter is one source of what governs work, not the only one. Expectations
also come from the organisation, the place where work is done, the
Undertaking and the work itself. Combining expectations from several
contexts belongs within the Charter problem space (**Decided**,
[disposition of Operation Clear Deck](../../context/architect-disposition-2026-12-11-clear-deck.md),
section 2.5); what is distinguished, and the limits on any resolution
rule, are on
[contextual governance](./contextual-governance.md#establishing-what-applies).

A Mission Type is a reusable coordination recipe, never a prerequisite for
undertaking work (**Decided**; the concept is on
[undertakings and coordination](./undertakings-and-coordination.md#mission-types)).
**Decided:** "A governed project obtains its applicable definition through
Charter" ([ADR-0007](../../adr/0007-core-executes-work-and-consumes-established-governance.md),
section 2), and Charter "establishes and supplies applicable governance and
executable definitions"
([consolidated handover](../../context/architect-handover-2026-12-21-keystone-consolidated.md), section 1).
**Candidate:** Charter holds and offers Mission Types beyond that, and a
recipe is advisory unless governance requires it.
Whether recipes and binding governance should be told apart inside Charter
is an
[open decision](../../plans/open-decisions.md#recipes-and-binding-governance-in-charter).

## From intellectual material to practice

From the [dispatch of 14 December 2026](../../context/architect-direction-2026-12-14-cartographers-compass.md#supplement-3-charters-conceptual-centre),
sections 1, 2 and 5, whose definition and product composition the
[closeout decisions](../../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md) confirm. "Charter is not primarily an artefact-selection
system, pack-management system or execution governance engine. Those
descriptions either concern supporting capabilities or extend beyond its
intended responsibilities." Selecting, registering and composing packs
are how a way of working comes to be established. They are not what the
domain is for.

Six things are told apart, as the dispatch asks. The first four are the
Charter domain's; the last two are not.

| | What it is | Whose |
|---|---|---|
| **Intellectual material** | Principles, values, creeds, paradigms, directives, patterns and the rest: what is known and written about ways of working. | Its authors |
| **Intellectual provision** | Making material available: publishing it in packs, registering a pack where it can be drawn on, and being able to find it. "Registration and availability of intellectual material do not automatically establish normative standing." | Publishers offer it. Charter is responsible for "accepting, validating, registering and establishing governance", and holds what is registered ([disposition of 19 December 2026](../../context/architect-disposition-2026-12-19-provisioning-and-product-composition.md)). Product composition "may initiate offering registration through Charter's supported capabilities. It is not the exclusive means of doing so" ([answers of the same day](../../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md), B5) |
| **Governance establishment** | An authorised act: someone entitled establishes a way of working for a context, by selecting and composing material and stating the expectations attached to it. | Whoever may establish. Charter represents and records it |
| **Contextual consultation** | Asking what the established Charter says for this work in these circumstances. The answer is "informing and binding guidance to consuming actors". | The actor asks; Charter resolves, deterministically |
| **Operational application** | Doing the work by it: applying, adapting within discretion, verifying, enforcing. | The actor and its controls. Not Charter |
| **Historical evidence** | What shows afterwards that it was or was not applied. | The record of what occurred. Not Charter |

```mermaid
flowchart TD
    IM["<b>Intellectual material</b><br/>Principles · Values · Creeds<br/>Paradigms · Directives · Patterns"]
    OP["<b>Available offerings and packs</b><br/>Provision · Registration · Discovery"]
    AE{{"<b>Authorised establishment</b><br/>Selection · Composition · Expectations"}}
    EC["<b>Established Charter</b><br/>An intended way of working<br/>for a context"]
    CC["<b>Contextual consultation</b><br/>Informing and binding guidance<br/>for actors"]
    OA["<b>Operational application</b><br/>Actors put it into practice"]
    HE["<b>Historical evidence</b><br/>What shows it was applied"]

    IM -->|"offered in"| OP
    OP -->|"drawn on by"| AE
    AE -->|"establishes"| EC
    EC -->|"consulted through"| CC
    CC -.->|"informs and binds"| OA
    OA -.->|"leaves"| HE

    classDef charter fill:#c18a32,color:#fff,stroke:#986c26
    classDef outside fill:none,stroke-dasharray: 4 3
    class EC charter
    class OA,HE outside
```

*Redrawn from the image given with the dispatch, as transcribed, with
the last two boxes added from its list of six. Solid lines are within
the Charter domain; the dashed boxes and lines are outside it and are
drawn to show where Charter's part ends. Being available is not being
established: nothing above the hexagon has normative standing. The
diagram shows what gives rise to what. It is not a pipeline that every
Charter passes through in order, and no box is a component.*

The same practice appears under four concerns, in the dispatch's
example:

| Concern | Example | Whose |
|---|---|---|
| Intellectual | "TDD provides early empirical feedback." | Charter |
| Normative | "An established Charter requires TDD for specified changes." | Charter |
| Operational | "An actor applies TDD while performing a change." | The actor |
| Historical | "Evidence establishes whether TDD was applied." | The record |

"Charter principally addresses the intellectual and normative concerns."

Two consequences for the rest of this page.

- **A Charter is more than its selection.** "An established Charter
  expresses an intended way of working, not merely a selection of
  artefacts." The sections below on
  [offering, selection and activation](#offering-selection-and-activation)
  and on [composition exchanges](#charter-composition-exchanges) describe
  how a Charter is arrived at and kept; they are supporting capabilities.
- **Reading the material is a complete use.** Someone who reads what is
  on offer and establishes nothing has used Charter fully
  ([K-1](./guidance-collaborations.md#k-1-reading-what-is-on-offer-with-nothing-but-the-material)).
- **Provision is not establishment** (**Decided**, closeout decisions,
  sections [5](../../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#5-q5--foundational-offering-registration)
  and [8](../../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#8-q8--initial-charter-establishment)).
  "Registration, intellectual ownership, normative standing and
  mutability are distinct concerns." "Registration of the foundational
  pack does not automatically establish all its material as applicable
  or binding governance." A first Charter is established by adopting "a
  coherent, prepared Charter arrangement that an authorised adopter can
  deliberately adopt", which a pack may offer as intellectual material;
  what a starter arrangement contains is an open design question. A
  project's own collection is a pack like any other.

## Boundaries

In one line: the organisation supplies authority and context; Charter
supplies ways of working and help with selecting them; coordination and
execution apply them (**Candidate**).

| | |
|---|---|
| **Included** | What is available (the offering), what has been selected from it, what has been established (a Charter) and what is in force where (activation). Composing, selecting, activating and resolving guidance for a context. Support for choosing among ways of working. Principles, values and creeds as intellectual material, and the assessed effect of a way of working on a value. The adherence expected and the kind of enforcement a way of working calls for, as statements. Reusable recipes, the roles a recipe asks for, and vocabulary. |
| **Excluded** | Who holds a role or an authority, and what has been delegated to whom: the [organisational domain](./organisational-domain.md#decision-authority). A rule may say that a restart "needs supervisor approval"; it does not say who tonight's supervisor is. What to pursue: [strategic coordination](./strategic-coordination.md). Coordinating or performing work, including following a recipe for work in progress: [operational coordination](./operational-coordination.md) and [collaborative execution](./collaborative-execution.md). Finding that work complied, and observing or enforcing conduct: applicability is not compliance. Applying, verifying and enforcing what applies: the consumer's. |

Charter does not model the organisation. Packs are not tiers of
governance: "A pack is a pack", and precedence follows declared dependency,
not a pack's level or its place in an organisation (**Decided**, Keystone
D3 and ruling Q1, [handover of 21 December 2026](../../context/architect-handover-2026-12-21-keystone-consolidated.md);
[composing packs](./knowledge-establishment-and-guidance.md#composing-packs)).
Charter needs awareness of the context it is consulted for, "not ownership
or modelling of it" (D2).

*Superseded, kept for its history:* "A hierarchy of packs expresses tiers
of governance; it need not match the organisation's hierarchy", a
**Candidate** reported as a clarification of 1 December 2026 only by the
[founding solution pages](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/coordination-semantics.md).

## A deterministic service, judgement with actors

In this section "Charter" is the logical responsibility and the service
that realises it. The statements quoted are the Architect's
([direction of 12 December 2026](../../context/architect-direction-2026-12-12-sense-making-and-charter-boundary.md),
part 2, section 2, and part 3, section 2) and are **Decided**.

"Charter shall remain a purely deterministic service. It shall not contain
an AI or reasoning component responsible for interpreting environmental
forces, determining practical suitability or exercising judgement."

Charter may provide:

- intellectual offerings and their relationships;
- deterministic graph traversal and resolution;
- explicit applicability conditions;
- established selections and obligations;
- structured information supporting assessment;
- deterministic calculations and constraint evaluation.

"Actors, whether human or agent, remain responsible for interpreting the
circumstances, assessing applicability and suitability where judgement is
required, and deciding which approaches to use within their delegated
authority."

Four distinctions follow (**Decided**):

- applicability and suitability are distinct (part 2, section 2);
- suitability does not imply obligation (part 1, and part 2, section 2);
- unfavourable circumstances do not automatically imply prohibition (part 1);
- recommendations do not independently confer authority (part 1).

The terms are in the
[glossary](../../context/glossary.md#environmental-forces-and-judgement).
On resolution (**Decided**, part 1): "Environmental forces, values and
artefact relationships may inform establishment and operational
resolution." That the judgement they inform is the actor's is a reading
(*Candidate*). The Architect's
[Sense-making meta model](../../context/sense-making-meta-model.md) is the
conceptual foundation for this reading, not a design of it.

On deployment (**Decided**, part 3, section 2): "Independent Charter
deployment is endorsed. The deployer should determine the service
lifecycle. Core-managed startup may remain a supported deployment
arrangement, but must not be an architectural prerequisite." And: "Do not
assume that the tool consuming an intellectual artefact must own or publish
that artefact." *Since:* the operator directed on 18 December 2026 that
"Core no longer installs, launches or manages Charter"; how that sits with
this direction is on the worklist, under
[who starts the Charter service](../../plans/open-decisions.md#who-starts-the-charter-service).

What this leaves open, including the semantic collaboration contracts and
where normative force comes from, is on the
[worklist](../../plans/open-decisions.md#charter-matters-left-open-on-12-december-2026).

## What Charter answers for, and what it does not

In this section "Charter" is again the logical responsibility and the
service that realises it. **Decided**: the Architect's direction of
14 December 2026 gives this boundary under the heading "Ratified"
([section 9](../../context/architect-direction-2026-12-14-cartographers-compass.md#9-charters-responsibility-boundary)).
The quoted words are the direction's.

"Charter is an independently useful intellectual library and a means of
representing, establishing, deterministically resolving and retrieving
governance. Charter does not enforce how consuming actors use that
governance. Operational adherence, application, verification and
enforcement remain client-side responsibilities for now."

| Charter's own responsibility | With the consumer, "for now" | What Charter "must not become" |
|---|---|---|
| "Access control." | Adhering to what applies | "a universal organisational authority service" |
| "Authority to establish or modify its records." | Applying it to the work | "an intelligent governance decision engine" |
| "Information integrity." | Verifying that it was applied | "a mandatory execution coordinator" |
| "Deterministic resolution." | Enforcing it | "a universal governance and organisational context aggregator" (second supplement) |
| "Intelligibility of returned governance." | | |

The first column is not enforcement of conduct. It is Charter keeping
its own house: who may read and write, who may establish, that what is
returned is what was established, that the same question gets the same
answer, and that the answer can be understood by whoever must act on it.
The second supplement names the same duties as Charter's "own access
controls, information integrity, governance establishment authority,
revision history and deterministic resolution guarantees", which adds
revision history to the list.

**What Charter owns, what it may say, and what it does not thereby own.**
The [second supplement](../../context/architect-direction-2026-12-14-cartographers-compass.md#supplement-2-responsibility-boundaries-and-prevention-of-domain-leakage)
states the boundary from both sides, because "the Architect particularly
wishes to prevent organisational authority, operational coordination and
Events responsibilities from leaking into Charter". It is **Decided**: the Architect confirmed the supplement as recorded.

"Charter owns the representation, establishment and deterministic
contextual resolution of intellectual governance. It may express
expected behaviours, restrictions, required practices, verification
expectations and intellectual guidance concerning operational
lifecycles. It does not thereby own":

| "It does not thereby own" | Whose it is, on these pages |
|---|---|
| "Organisational accountabilities and responsibility assignments." | The [organisational domain](./organisational-domain.md) |
| "Delegation of operational decision authority." | The organisational domain; exercised by whoever holds the authority |
| "Trust assessment or actor competence assessment." | Nobody's as a system. Whoever delegates judges it; no scoring is introduced |
| "Operational decision routing or approval workflows." | [Operational coordination](./operational-coordination.md), for referral within work; the organisational domain, for who is asked |
| "Execution of prescribed practices." | [Collaborative execution](./collaborative-execution.md) |
| "Operational adherence verification or enforcement." | The consumer and [external controls](#external-controls) |
| "Mission progression." | Operational coordination |
| "The historical record of operational occurrences." | The operational record ([operational history](./decisions-and-operational-history.md)) |

The delegate's own record of the discussion puts the same point in one
line: a domain may express a requirement without owning its fulfilment
(Operation Parallax architectural source export, 14 Dec 2026, `wayfinder.md`, "14 December — Intellectual relationships,
contextual governance and delegated decision authority"; a paraphrase of
a supplementary source that is not held in this repository).

The word that carries the boundary is *thereby*. Charter may hold a
recipe that describes a lifecycle, a rule that names the kind of
approval a step needs, and a statement of what verification a practice
expects. Saying those things is representation. It makes Charter neither
the place where the lifecycle advances, nor the router of the approval,
nor the verifier. Where the existing service's declarations come close
to that line is examined on the
[worklist](../../plans/open-decisions.md#responsibility-leakage-into-charter-what-the-evidence-shows).

**"Serving an enforcement expectation is not the same responsibility as
executing enforcement."** An answer to "what applies" carries each
item's force and the kind of response a deviation calls for
([proportionate enforcement](#proportionate-enforcement)). Stating that
is Charter's. Acting on it is the consumer's, or an
[external control's](#external-controls).

```mermaid
flowchart LR
    subgraph ACT["A consuming actor"]
        DC["Declared circumstances<br/>the actor's own reading<br/>of its work and environment"]
        USE["Applies what binds,<br/>weighs what informs,<br/>verifies, enforces, reports"]
    end
    subgraph CH["Charter: deterministic"]
        EG["Established governance<br/>what was adopted here,<br/>with each item's force"]
        RES["Resolution"]
    end
    ORG["Authoritative delegation<br/>information, where needed<br/>held outside Charter"]
    ANS["The answer<br/>binding material · informing material<br/>inapplicable · undetermined<br/>each with its source"]

    DC -->|"stated, not verified"| RES
    EG --> RES
    ORG -.->|"may be consumed, never owned"| RES
    ORG -.->|"consulted directly"| USE
    RES --> ANS
    ANS --> USE
```

*Contextual governance resolution. The actor's declaration narrows or
widens what pertains; it is the actor's statement, and it grants the
actor nothing. Established governance and delegation information are
authoritative because of who established them, not because they were
supplied. Dashed lines are optional: resolution needs delegation
information only where an item's applicability or an allowance turns on
it, and the actor's own route to it does not pass through Charter ("Do
not assume Charter must mediate access to this information"). No box is a service and no line is a call; the sequence with its
exchanges is [K-3](./guidance-collaborations.md#k-3-asking-what-applies-to-a-piece-of-work).*

**Resolution is not verification** (**Decided**,
[closeout decisions](../../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#12-contextual-information-and-consultation),
section 12). Four kinds of contextual information are told apart:
"actor-declared circumstances, authoritative contextual information,
information derived from operational observations and undetermined
circumstances". "Charter resolves governance from supplied information.
It is not responsible for investigating whether the actor's declarations
are true." "An actor must not circumvent established obligations merely
through an inaccurate declaration of its circumstances", and where
trustworthy context matters, "the appropriate consumer or organisational
capability bears responsibility for establishing" it. No centralised
verification system follows from this.

**Presentation is the consumer's** (**Decided**, same decisions,
[section 13](../../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#13-progressive-disclosure-and-governance-volume)).
"Progressive disclosure is legitimate, provided the actor can identify
and retrieve additional relevant material. Never silently truncate
governance or misrepresent incomplete information as complete." A
separate question is whether the volume established as governance is
proportionate to the undertaking: "Do not mistake presentation
optimisation for a remedy to excessive governance adoption."

*Since 21 December 2026* (**Decided**, [rulings](../../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md),
section 4): "Charter owns truthful resolution." Where meaningful
partial resolution is possible, Charter returns what it resolved and
reports explicitly what is unresolved and why; consumers judge
sufficiency. The one account is
[incomplete resolution](../logical-architecture.md#incomplete-resolution).

Two statements of the direction of 14 December
([section 7](../../context/architect-direction-2026-12-14-cartographers-compass.md#7-intellectual-relationships-versus-operational-governance))
bear on the left of the diagram. "An actor may supply operational
context or environmental properties to Charter to obtain relevant
governance", with the applicable, inapplicable and undetermined answers
kept distinct. And "An actor's declaration of its operational
circumstances must not grant it additional authority." The second
completes rulings already made: a statement of circumstances may
legitimately narrow or widen what pertains
([K-3](./guidance-collaborations.md#k-3-asking-what-applies-to-a-piece-of-work),
ruling D2), and it never changes what the actor may decide.

**What this settles on these pages.** Two statements marked Candidate
on this page said the same and are now Decided: that Charter "does not
find that work complied, and it does not apply the response"
([below](#proportionate-enforcement)); and, within the Candidate
[boundaries table](#boundaries), the exclusion of "observing or
enforcing conduct" from the domain. The
[logical architecture](../logical-architecture.md#authority-over-meanings-and-contracts)
already placed what is enforced on work with "the consumer that
enforces", as a Candidate.

**What it leaves.** "For now" is the direction's phrase: the allocation
of enforcement to consumers is the present boundary, not a statement
that it can never move. And the existing service's own vocabulary uses
"enforce" for several things that are not all the same; they are set
against this boundary on the
[worklist](../../plans/open-decisions.md#charters-existing-enforcement-vocabulary-against-the-boundary).

## Consulting a Charter, with or without an Undertaking

**Decided** ([commission of 15 December 2026](../../context/architect-direction-2026-12-15-operation-open-door.md)):
"Actors undertaking work within that context must be able to consult it
regardless of how their work is coordinated." "Mission types and steps
are legitimate contextual inputs, but must not be prerequisites for
governance resolution." Asking what applies is not a step of an
Undertaking's coordination: a person reading before deciding how to
proceed, an engineer correcting a defect directly and an agent working
under a recipe all ask the same question of the same Charter, and none
needs a synthetic Mission to ask it.

The [reconciliation direction of 16 December 2026](../../context/architect-direction-2026-12-16-open-door-reconciliation.md)
gives the shape (**Decided**): "a coherent contextual resolution capability
in which mission type, action, profile, environment and other relevant
contextual dimensions can be combined where appropriate. Mission
participation must not be a prerequisite." The dimensions are
"complementary contextual dimensions, not necessarily separate resolution
mechanisms" (commission): one resolution, asked with whatever the actor
can state. A recipe and its step are one statement among others. That
the answer for a step is the answer any other way of asking gives for
the same circumstances is this page's reading (**Candidate**), from
"should not require parallel implementations of the same domain
semantics".

Four further statements of the direction bound what a stated dimension
may do (**Decided**):

1. "Activities and other relevant contextual dimensions may qualify the
   scope of established governance. Contextual declarations do not
   independently establish, revoke or relax obligations." This completes
   [resolution is not verification](#what-charter-answers-for-and-what-it-does-not)
   and ruling D2 on [K-3](./guidance-collaborations.md#k-3-asking-what-applies-to-a-piece-of-work).
2. "Artefact standing should be intelligible across relevant artefact
   kinds, without requiring exhaustive reporting in every response."
3. "Roles may inform consultation and contextual resolution. Charter does
   not thereby acquire responsibility for organisational role assignment
   or authority verification." Who holds a role stays with the
   [organisational domain](./organisational-domain.md#decision-authority).
4. "Authored profile material and structured relationships should be
   semantically congruent. Mere textual references do not automatically
   imply normative graph relationships."

**What an answer lets the actor tell apart.** The commission asks that
"consumers can distinguish applicable governance from merely available
intellectual material"; the direction names what is to be preserved
(**Decided**): "Mission-independent resolution", "Combined mission and
profile context", "Intelligible artefact standing", "Identification of
relevant unadopted requirements" and the "Distinction between governance
scoped elsewhere and governance that is not in force". Read with the
[five distinctions](#offering-selection-and-activation), the standings an
item may have toward one consultation are, as this page reads them
(**Candidate**). They are named in those distinctions' terms, and in
ruling D1's for an item whose conditions are evaluated; the
Architect asked on 16 December 2026 that the terms be Wayfinder's, and
two qualified ones are proposed where none fits.

| Standing | What it means for the actor |
|---|---|
| **Applicable** | In force, a stated circumstance reaches it, and it pertains: it is in the answer, with its force and why it pertains |
| **Inapplicable**, **undetermined** | In force and reached, and its own condition is unmet, or cannot be evaluated, in the stated environment ([ruling D1](./guidance-collaborations.md#k-3-asking-what-applies-to-a-piece-of-work)). It stays in force; inapplicability is not an exemption |
| **Available, suggested** | Something in the answer points to it, and it was not adopted: advice to consider, binding nothing. *Proposed* qualification |
| **In force elsewhere** | Established and in force, for work the actor did not state, such as another recipe's step. It binds that work; whether the actor's work is that work is the actor's judgement. *Proposed* qualification |
| **In force** | Established and in force, and nothing the actor stated reaches it |
| **Available** | Offered and selectable, not established here. It binds nothing |
| **Not available** | Nowhere on offer here |

Separately from any one item's standing, an answer names each
**unadopted requirement**: something in the answer requires it and it
is not in force. The requirement is said, not passed over; adopting it
is a decision for whoever may establish.

*Selected* and *established* have no standing of their own here: the
existing service records selection and activation in one act
([where definitions disagree](../../context/glossary.md#where-definitions-disagree)).

In force elsewhere binds other work; available binds none ("Distinction
between governance scoped elsewhere and governance that is not in force",
**Decided**). Neither is a verdict
on the work.

**No exhaustive inventories by default** (**Decided**): "Do not
automatically return exhaustive inventories of excluded material.
Consider ordinary consumption costs and explicit inspection needs." With
the rule of 14 December, "Never silently truncate governance or
misrepresent incomplete information as complete"
([section 13](../../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#13-progressive-disclosure-and-governance-volume)),
the reading is (**Candidate**) that an answer says how much it leaves out
and how to retrieve it, and gives the inventory when asked.

**Consulting material is not resolving governance** (**Decided**):
"Preserve the distinction between consultation of intellectual material
and resolution of applicable established governance." An actor may ask
how one named piece of material stands here; the answer is its standing,
and asking adds nothing to what applies. Reading material with nothing
established remains a complete use ([K-1](./guidance-collaborations.md#k-1-reading-what-is-on-offer-with-nothing-but-the-material)).

**Evidence, not intended architecture.** Charter's service has one
realisation in its ADR-0088 (*Accepted*, 16 December 2026), first proposed
on pull request 780 of `open-kitty/spec-kitty-charter`
(evidence: spec-kitty-charter `docs/adr/0088-a-charter-is-consulted-without-a-mission.md`
at `b04bc71`). Run over 19 Open Packs packs, it showed three things about the
material rather than the service (evidence: spec-kitty-charter
`docs/plans/engineering-notes/open-door-open-packs-evidence-2026-12-16.md`
at `b04bc71`): every directive the shipped minimal preset establishes is
scoped to recipe steps, so an actor outside a recipe who states only
its circumstances is told that nothing applies; profiles carry most of
the guidance for ordinary work; and they require 12 to 18 artefacts
that the presets do not adopt. What follows from that is
[referred](../../plans/open-decisions.md#referred-by-operation-open-door-on-16-december-2026).

*Since 29 December 2026* Charter's `main`, not yet in a release, also says
which relationship reached an item, with the condition and reason its author
wrote, and leaves judging the condition to the reader. An activation can name
adopted items that hold for all of a project's work, so that an ordinary
question lists them; naming an item lists it and adopts nothing (evidence:
spec-kitty-charter pull requests
[912](https://github.com/open-kitty/spec-kitty-charter/pull/912) and
[913](https://github.com/open-kitty/spec-kitty-charter/pull/913), its
ADR-0098).

## Responsibilities

What the domain must accomplish. No service, store or file layout is
implied.

- Say what applies to a piece of work in its context, with the adherence
  expected and the kind of enforcement it calls for, however the work is
  coordinated and whether or not a recipe is followed. Saying is the whole
  of it: Charter serves the expectation and does not execute it.
- Say why each item applies: where it came from.
- Hold reusable recipes for kinds of work, so that a new kind of work needs
  a new recipe and not new machinery.
- Let ways of working be composed from several sources without the sources
  having to know each other.
- Support selection, at establishment and during work, with what the authors
  say of trade-offs, the stated relationships and their deterministic
  consequences. Recommending is the actor's
  ([above](#a-deterministic-service-judgement-with-actors)).
- Make changes to what is in force known, and keep what applied earlier
  reconstructible.
- Stay useful on its own, to a person with no tooling at all.

The decisions it concerns are what a rule or recipe says and what a
deviation from it calls for. It does not decide whether work may progress,
whether work complied, or who may approve. The capabilities that follow from
these responsibilities are in the
[capability view](./capabilities-and-realisations.md#capabilities).

## Offering, selection and activation

**Activation and consultation** (**Decided**, Keystone D2,
[handover of 21 December 2026](../../context/architect-handover-2026-12-21-keystone-consolidated.md)). "An activation identifies an
established governance arrangement." Different projects can hold distinct
activations while drawing on the same offerings. A consultation supplies
the activation and the relevant local work context, such as the kind of
work, the technology, the role, the task and the circumstances: "These are
illustrative dimensions, not a universal schema." "Consultation does not
implicitly modify the activation." Selection, establishment, activation
and applicability "are conceptual distinctions, not required separate
commands or persistence stages", and no organisational hierarchy is
needed now. How packs compose within an activation is on
[composing packs](./knowledge-establishment-and-guidance.md#composing-packs).
Project-authored material enters through the same ordinary offering,
registration and establishment as any other (D9); an interview is an
instrument for it, not a domain concept.

Five things are kept apart (**Decided**,
[closeout decisions of 14 December 2026](../../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#9-q9--established-selected-and-in-force)):

| Concept | Meaning, in the decision's words |
|---|---|
| **Available** | "Intellectual material can be discovered and retrieved." |
| **Selected** | "Material has been chosen for an arrangement." |
| **Established** | "An authorised decision has given a way of working standing within a specified context." |
| **In force** | "The established arrangement presently governs that context." |
| **Applicable** | "Particular guidance pertains to the circumstances of the work." |

"These distinctions do not prescribe five lifecycle states or a
particular storage model." A Charter is the third: what has been
established. The same decision says "the current Charter definition
supersedes the narrower 8 December definition", which had a Charter as
"ways of working deliberately selected and identified from an offering"
and kept three things apart: the offering, the selected Charter and its
activation. Those three are now *available*, *selected* and *in force*,
with *established* between the last two. A selection that nobody
entitled has established is a proposal, not a Charter.

Selecting puts nothing in force. That is why the distinctions matter: a
selection can be inspected and discussed before anyone with authority
establishes it, and a different party may have to act.

Two kinds of selection are distinguished (**Decided**):

- **Establishment-time selection.** Choosing the ways of working that make
  up a Charter for an organisation or project, with an interview where that
  helps. The interview starts from what the group is for and how it means
  to work, not from a catalogue of directives
  ([establishing through an interview](./knowledge-establishment-and-guidance.md#establishing-through-an-interview)).
- **Operational selection.** Choosing, during work, which applicable
  material suits the situation at hand.

Both are decision support, not a prescribed algorithm or an automatic
authorisation (**Candidate**). Neither a recommendation nor an answer to an interview
question activates anything.

```mermaid
flowchart LR
    subgraph OF["Charter Offering"]
        EL["Offering elements<br/>practice, rule, guideline,<br/>procedure, paradigm, recipe"]
        AN["Annotations<br/>impact on values,<br/>relationships"]
    end
    VC["Values and creeds"]
    CH["Charter<br/>established for a context"]
    AC["In force<br/>presently governs the context"]
    CX["Context of the work"]
    AG["Applicable guidance<br/>with expected adherence"]

    EL --- AN
    AN -.->|"assessed against"| VC
    EL -->|"selection, then establishment<br/>by an authority"| CH
    VC -.->|"inform"| CH
    CH -->|"takes effect"| AC
    AC -->|"resolution"| AG
    CX --> AG
    VC -.->|"inform operational selection"| AG
```

*Conceptual relationships. It is not a data model, a runtime dependency or a
sequence. Dashed lines are optional: no annotation is mandatory.*

Whether a context narrower than a project has an activation of its own, and
whether an established Charter is kept as a thing apart from its being in force, are
[left to solution design](../../plans/open-decisions.md#left-to-solution-design).

## Authority and local copies

This section concerns the software realisation of the domain.

What is in force for a context is authoritative in one place. "The Charter
service is authoritative." A local copy "may serve discrepancy detection,
recovery, comparison, or offline availability. It does not constitute a
competing source of authority" (**Decided**,
[direction of 1 December 2026](../../context/architect-direction-2026-12-01-wayfinder-and-charter.md)).
*Since 21 December 2026*, Keystone D7 and ruling Q5 (**Decided**,
[correct the provider](../logical-architecture.md#correct-the-provider-do-not-rebuild-it)):
an established provider that is unavailable is reported, never treated
as absent, and an operation that requires the unavailable input is
refused under current integration semantics; D7 also lets "A recorded
executable definition … permit progression without a fresh Charter call
if no applicable obligation requires one". *Wayfinder's reading, not
decided:* a copy kept for offline availability does not stand in for an
unavailable established Charter as a fallback. Whether serving from such
a copy counts as requiring unavailable input is not ruled.
This is one case of the general rule that authority over a meaning follows
domain responsibility, and that a consumer's copy is a derived
representation
([ADR-0005](../../adr/0005-problem-space-direction-and-authority-over-meanings.md)).

**Decided** ([disposition of Operation Clear Deck](../../context/architect-disposition-2026-12-11-clear-deck.md),
section 3). This is intended architectural authority, and it is
distinguished from current operational authority. A decision about the
intended authority of the Charter service does not itself transfer
operational authority from an existing Core ledger. The current authority
remains in effect until an authorised transition establishes its successor
and preserves the applicable guarantees. Architectural reconciliation is
not authorisation to perform that transition
([ADR-0006](../../adr/0006-component-contracts-and-semantic-authority.md)).

**Decided** ([closeout decisions](../../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#4-q4--existing-project-transition),
section 4). A temporary transition arrangement is legitimate, and
"during transition, each project must have an unambiguous authoritative
governance provider": no indefinite parallel implementations and no
competing authorities for the same project.

Four things are kept apart:

| | |
|---|---|
| Authority over the applicable Charter | The Charter service |
| Responsibility for maintaining local copies | Not allocated |
| Responsibility for detecting and communicating discrepancies | Not allocated |
| Authority to decide how to respond to a discrepancy | The operator |

Deciding how to respond is not choosing which copy is authoritative.
Possible responses "include investigating the discrepancy, accepting an
intentional change, restoring an earlier configuration through an authorised
operation, or suspending affected work". Not every client has to keep a
local copy. Who carries the two unallocated responsibilities is
[left to solution design](../../plans/open-decisions.md#left-to-solution-design).

Charter publishes an intended, governed contract, and Core adapts to it
(**Decided**,
[ADR-0004](../../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md);
see
[the direction of adaptation](../logical-architecture.md#contracts-and-the-direction-of-adaptation)).
Adapting is not blind compliance: a consumer may show, with evidence, that
the contract has a real defect. These statements say where authority lies
and which way adaptation runs. They do not say that any existing
implementation already delivers the responsibilities on this page.
*Since 21 December 2026:* Charter owns and publishes the authoritative
technical contract of each release, and consumers adopt the supported
published contract (**Decided**, Keystone D1,
[handover](../../context/architect-handover-2026-12-21-keystone-consolidated.md); [who holds which contract](../logical-architecture.md#who-holds-which-contract)).
The earlier open decision on the standing of the existing service as that
contract is answered in direction by D1.

## Values and creeds

A Creed is not a Charter. "A Creed expresses intellectual orientation. A
Charter establishes contextual operational governance. These are closely
related concepts, not synonyms" (**Decided**,
[direction of 14 December 2026](../../context/architect-direction-2026-12-14-cartographers-compass.md#4-creeds-values-and-intellectual-orientation);
described under
[Creed and Charter](./knowledge-establishment-and-guidance.md#creed-and-charter)).
Both are the Charter domain's concern: it holds the one as intellectual
material and the other as what is established.

Charter supports selection with values (**Decided** as direction for the
domain's elaboration, commission of 8 December 2026):
creeds for an organisation, a project and a profile; value preferences;
offering elements annotated with their impact on chosen values; and
relationships between elements such as tension, mutual support and
exclusivity. "Values inform contextual judgement. They do not automatically
prohibit techniques." Binding governance is a different thing, and a value
preference does not displace an obligation (**Candidate**). Numbers are
inputs to advice, not decisions: neither a score nor an interview answer
activates anything. "Do not introduce a mandatory value-scoring system, a
fixed numerical allocation budget or an automated judgement mechanism"
(**Decided**, direction of 14 December 2026, section 4). The closeout
decisions settle its reach: compulsory scoring and centralised
judgement are rejected "as prerequisites for governance selection", and
"optional consumer-side decision support remains legitimate". How values are scaled, annotated and combined is
Charter product design, held in
[preference-driven Charter composition](../../plans/charter-composition/README.md).

## Practice expressiveness

A practice can say more than what to do (**Candidate**, after the
commission of 8 December 2026): why it exists and what benefit it intends,
when it applies, how it goes wrong, what adherence is expected, what
response a deviation calls for, and what evidence would show the benefit
and not merely the ritual. Not every practice requires a change to the
deliverable. Five things are distinguished, and none implies the next:
desirable conduct; obligation; observed adherence; meaningful verification;
realised benefit. Procedural compliance is not by itself evidence of
fulfilment
([purpose before proxy](../../context/architect-direction-2026-12-08-purpose-before-proxy.md)).
The aspects a practice may carry are design material in
[terms and boundaries](../../plans/charter-composition/terms-and-boundaries.md).

## Proportionate enforcement

Desirability, obligation and enforcement are kept apart, and actors keep
discretion over the cost of retrospective remediation unless binding policy
requires otherwise (**Decided**, 8 December 2026). A deviation from
preferred conduct does not by itself warrant blocking work or redoing it.

Charter *expresses* the adherence expected and the kind of response a
deviation calls for. Others observe conduct and respond: participants,
whoever coordinates, reviewers, and guards realised in tools or
infrastructure. Charter does not find that work complied, and it does not
apply the response (**Decided**, 14 December 2026:
[what Charter answers for](#what-charter-answers-for-and-what-it-does-not)). The force of an expectation is therefore
part of the answer to "what applies": the answer says what binds and what
advises. The kinds of influence, from guidance to mechanical enforcement,
are on
[contextual governance](./contextual-governance.md#kinds-of-influence).

Responses to a deviation include: no intervention, observation, advice, a
request for justification, referral to whoever may decide, and blocking.
These are examples, not a ladder to be climbed in order. Choosing among them
weighs scope, timing, authority, exceptions and the cost of remediation.

- **Discretion.** Guidance should say *when* exercising discretion is
  appropriate, not merely that discretion exists.
- **Honest accounts.** A participant who reports a deviation honestly has
  responded legitimately. Evidence of process is never fabricated after the
  fact.
- **Declared is not done.** What governance declares, what participants take
  it to mean, what mechanisms enforce and what was actually done can each
  differ from the others. Nor is shown done: listing applicable guidance
  makes it no more binding and does not show that it was read, and reading
  it does not show good judgement (*this page's reading*).
- **Strictness has its place.** The aim is contextual expressiveness, not a
  preference for weak governance. Prescription and judgement are
  complementary (**Decided**, 14 December 2026:
  [prescription and discretion](./knowledge-establishment-and-guidance.md#prescription-and-discretion)). Scenario 7 of the
  [representative scenarios](./scenarios.md) shows both sides.

Who chooses the response to a given deviation, and who may waive an
obligation, belong with
[how expectations combine](../../plans/open-decisions.md#how-expectations-from-several-contexts-combine).

## External controls

"Verification, enforcement and checks and balances may be provided by
external actors, systems, services or infrastructure." (**Decided**,
8 December 2026). Six things are kept apart:

| | Question it answers | A fire door | A protected main branch |
|---|---|---|---|
| Subject of guidance | Whose conduct, or what, is concerned? | Everyone who uses the corridor | Contributors merging changes |
| Intended guarantee | What must be true? | The escape route is passable | Nothing reaches main unreviewed |
| Evidence provider | What shows it? | The fire marshal's weekly round | The hosting platform's review record |
| Enforcement mechanism | What makes it so? | A door alarm | Branch protection |
| Responsible authority | Who may decide, waive or change it? | The building's safety officer | Whoever the organisation entrusts with repository governance |
| Actor exercising judgement | Who weighs it in the moment? | The person about to prop the door open | The reviewer and the person merging |

Existing guarantees are assessed before a new mechanism is proposed. A
practice that is already met elsewhere needs to be able to say so, and a
capability
[need not mean new software](../../handbook/evolutionary-assessment.md#a-capability-need-not-mean-new-software).
The responsible authority is located by the organisational domain, not by
who operates the mechanism.

## Live governance and historical provenance

"Live governance remains the intended direction." (**Decided**,
1 December 2026); universal immediate adoption is not assumed
(8 December 2026). Being able to say what applied to earlier
work is a second capability beside it: "Historical reproducibility and live
governance are complementary capabilities, not mutually exclusive
alternatives."

```mermaid
flowchart TD
    G["Live governance<br/>Applicable guidance now"]
    D["Decision or action<br/>At a particular moment"]
    E["Work evidence<br/>What happened"]
    P["Governance provenance<br/>What applied then"]

    G --> D
    D --> E
    D --> P

    classDef governance fill:#7953b0,color:#fff,stroke:#9971d0
    classDef work fill:#16877d,color:#fff,stroke:#12665f
    classDef provenance fill:#c18a32,color:#fff,stroke:#986c26

    class G governance
    class D,E work
    class P provenance
```

*The Architect's diagram. It shows conceptual information relationships. "It
does not prescribe a persistence model, responsibility allocation, or
execution sequence."*

Four things are distinct:

- the governance that applies now;
- the governance that applied when an earlier decision or action occurred;
- the evidence of that decision or action itself;
- the recipe that the work is following.

"We should be able to reconstruct the relevant governance that applied to
historical work without requiring that governance remain frozen throughout
an undertaking." A fingerprint is not enough for that: it "does not provide
reproducibility unless the referenced information remains retrievable". No
mechanism for reconstruction is chosen. Work done under earlier guidance is
judged against what applied then
([historical evidence and current applicability](./decisions-and-operational-history.md#historical-evidence-and-current-applicability)).

## Evolution and applicability

Ways of working change while work is under way. "Revision selection is a
governance concern, not merely a version-management operation. Do not assume
universal revision pinning or universal immediate adoption" (**Decided**,
8 December 2026).

| Change | What it raises |
|---|---|
| A new revision of an offering is published | Does a Charter selected from the earlier revision change? Who is told? |
| The selected ways of working change | Is the change a new selection, needing the same authority as the first? |
| An activation changes | What happens to work in flight under it? |
| Guidance is revised during an Undertaking | Does it apply at once, at a boundary, or only when adopted? |
| Guidance an Undertaking relies on is withdrawn | It stays available, is replaced, or is explicitly renegotiated. |
| A transition period or an exception is wanted | Who may grant it, and how it is recorded. |
| Values, the offering, evidence or context change | Reassessment, including retiring practices that no longer serve. |

The reading that holds these together is a **Candidate**. Live adoption is
the default. Which revision is in force, and whether it is taken up at once,
at a boundary or only on adoption, is a governance decision by whoever holds
the authority, and may differ by context. Those affected are told that a
revision exists and what changed. Nothing is silently switched and nothing
is silently held.

A building authority that revises its regulations while a house is under
construction decides whether the new edition applies to work already
permitted, and says so. The builder does not guess.

What a participant and a coordinator then do is on
[contextual governance](./contextual-governance.md#when-expectations-change-during-work),
and scenario 6 of the [representative scenarios](./scenarios.md) walks
through a case. Whether work in flight keeps the revision of a recipe it
started with is part of the open decision on
[recipes and binding governance](../../plans/open-decisions.md#recipes-and-binding-governance-in-charter).

*Since 21 December 2026* (**Decided**, Keystone ruling Q4,
[handover](../../context/architect-handover-2026-12-21-keystone-consolidated.md)):
publishing or making a revision available does not adopt it; the
consumer's update preference decides, and automatic adoption of guidance
"does not by itself authorise swapping a running undertaking's recorded
executable definition". See
[composing packs](./knowledge-establishment-and-guidance.md#composing-packs).
Later the same day (**Decided**, [rulings](../../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md),
section 2): running work ordinarily keeps its recorded executable
definition while the guidance that applies to it stays live
([work in flight](./operational-coordination.md#work-in-flight-keeps-its-recorded-definition)).
*Wayfinder's reading:* a recipe is a Mission Type, so whether work in
flight keeps its recipe's revision is answered with it.

## Collaboration

These are semantic collaboration contracts: what one party asks of another,
what the exchange means and who decides. They are not endpoints, schemas or
deployment interfaces, and decision authority does not come from who carries
a message or who can technically act. The rows and their meanings are in the
[collaboration catalogue](./collaboration-catalogue.md#principal-interactions),
chiefly under asking what applies and under changing what applies while
work is under way.

| Neighbour | Contributes to Charter | May rely on Charter for |
|---|---|---|
| [Organisational domain](./organisational-domain.md) | Who may select, activate, declare values, grant exceptions and decide referrals. Charter "may consume authoritative contextual information without owning the source of organisational authority" (14 December 2026). | Naming the *kind* of authority a rule requires, never the holder. |
| [Strategic coordination](./strategic-coordination.md) | Direction; the authority to establish an Undertaking when a rule requires an investigation. | Guidance on how to plan and choose; reusable recipes. |
| [Operational coordination](./operational-coordination.md) | What a change means for work in flight. | Recipes, applicable guidance with its force, and notice of changes. |
| [Collaborative execution](./collaborative-execution.md) | Questions about what applies; preference answers; honest accounts of deviations. | Applicable guidance and explanations, with the discretion each leaves. |
| [Work context](./work-context.md) | The context a question is asked in; the things guidance refers to. | Vocabulary for the organisation and its field. |
| [Operational awareness](./operational-awareness.md) | Observed conduct and signals, as evidence for reassessment. | Knowing what applied when, so that an observation can be read against it. |

The exchanges fall into the catalogue's four kinds:

- **Queries.** What applies here; what bears on a selection. The answers are
  information and put nothing in force.
- **Commands that are authorised decisions.** Selecting a Charter;
  activating it or changing what is in force; declaring values. Each rests
  on an authority that the organisational domain locates.
- **Facts.** The governance in force changed; a recipe was revised; an
  offering was revised.
- **Notifications.** Why guidance resolved as it did; a notice that a change
  may make a selection unsuitable.

Two distinctions carry most of the weight. A request for attention asks
someone to look; a request for a decision asks someone entitled to decide,
and should carry enough context and trade-offs for the choice to be made. An
observation says what was seen; an obligation says what must be done and
rests on binding governance. An obligation to consider information does not
imply an obligation to follow its recommendation (**Candidate**).

### Charter composition exchanges

The exchanges by which a Charter is composed, selected, annotated and
reassessed. All are **Candidate**. They belong with the catalogue's
interactions "asking what applies" and "changing what applies while work is
under way".

| Id | Exchange | From → to | Kind | Meaning |
|---|---|---|---|---|
| X-36 | Interview definition | Charter domain → whoever selects; a facilitator | Query: the answer | The questions relevant to establishing a Charter here, with permitted answers, defaults and unanswered states. |
| X-37 | Consequences of a selection | Charter domain → whoever selects | Query: the answer | For a selection the asker proposes: what it would bring into force, what it requires, which stated tensions and exclusions it contains, and what would change against what is in force. Deterministic. Inspectable, not in force. The proposal and its rationale are the selector's. |
| X-38 | Applicable approaches, with their authors' accounts | Charter domain → whoever selects during work | Query: the answer | The approaches that pertain to the circumstances the asker stated, each with what its author says of where it serves: favourable and unfavourable circumstances, benefits, costs, alternatives and stated relationships. Not ranked, and not a recommendation. Which suits is the actor's judgement. |
| X-39 | Tension explanation | Charter domain → whoever selects or activates | Notification, or part of X-37 and X-38 | Where selected elements compete, support or exclude one another, in the words their authors gave. What each choice would cost here is for the actor to weigh. |
| X-40 | Reassessment notice | Charter domain → whoever selected or activated; the authority holder | Notification | Something a selection or activation draws on has changed, and what changed. A request for attention. Whether the selection still suits is the holder's judgement. |
| X-42 | Selection information request | Whoever selects ways of working → Charter domain | Query | "What is offered that pertains to these circumstances, and what do its authors say of it?", when a Charter is established or during work. The asker states the circumstances. |
| X-43 | Preference answers | The person whose preferences they are → Charter domain | Query: an answer supplied by its owner | Answers to an interview, each with its provenance. Unanswered stays unanswered. |
| X-44 | Charter selection decision | Whoever may establish the Charter → Charter domain | Command: authorised decision | Ways of working are selected from the offering and identified as a Charter. Puts nothing in force. |
| X-45 | Value or creed declaration | Whoever may declare them → Charter domain | Command: authorised decision | Values and creeds that inform selection were declared or changed. Who may declare is not settled. Each declared statement records who stated it and how: expressed by the holder, inferred by a model and confirmed by the holder, or a default the holder accepted. An inferred statement the holder has not confirmed is not a declaration. (Provenance wording added 12 December 2026, as a proposal.) |
| X-46 | Offering annotation | Offering authors or assessors → Charter domain | Fact | An impact assessment, or a relationship between offering elements, changed. May be a form of X-31. |

**Candidate**, a note on X-36: read with [the Architect's clarification of 12 December 2026](../../context/architect-clarification-2026-12-12-ai-assisted-establishment.md#3-authored-interview-material--i-a), X-36 offers material to draw on; it does not fix what is asked.

**Restated on 12 December 2026, as a proposal.** X-37, X-38, X-39, X-40
and X-42 were written before the Architect confirmed that Charter is a
purely deterministic service and that actors judge suitability
([above](#a-deterministic-service-judgement-with-actors)). As first
written, three of them gave the Charter domain a share in that judgement.
The rows above are restated to sit within the boundary: the Charter domain
returns what was written and what follows deterministically from a
selection or from stated circumstances, and the actor assesses. The
restatement is a **Candidate** for the Architect to confirm. The earlier
wording, kept so that the change is visible:

| Id | Earlier name | Earlier meaning |
|---|---|---|
| X-37 | Candidate Charter (kind: "the answer, as advice") | "A proposed selection with rationale, alternatives, conflicts and what it would bring into force. Inspectable, not in force." |
| X-38 | Approach recommendation (kind: "the answer, as advice") | "Which applicable approaches suit the situation, and why, with trade-offs." |
| X-39 | Tension explanation | "Where selected elements compete, support or exclude one another, and what each choice would cost." |
| X-40 | Reassessment notice | "A relevant change may make a selection or activation unsuitable. A request for attention." |
| X-42 | Selection advice request | "\"Which ways of working suit this context?\", when a Charter is established or during work." |

A Charter that is proposed and not yet in force is still a thing: it is
the selector's proposal (X-44 identifies it). What changed is who composes
it. The collaborations these exchanges take part in, with sequence
diagrams and eight further candidate identifiers (X-73 to X-80, of which X-75 is withdrawn as the same exchange as X-37), are on
[collaborations around ways of working](./guidance-collaborations.md); the
problem they belong to is on
[knowledge, establishment and guidance](./knowledge-establishment-and-guidance.md).

A Charter may be established with an interview. The person owns their
answers; a facilitator, human or agent, helps by asking and explaining and
never owns the answers or the decision. If no authority holder is
identified, nothing is selected, and a candidate can be inspected without
being in force. The sequence is design material in
[discovery and elicitation](../../plans/charter-composition/discovery-and-elicitation.md).

## Example

A plant that packs glass bottles. Its lockout procedure, the rule that
guards are never bypassed, the standard way a safety course is run and
signed off, and its vocabulary ("near miss", "lost-time injury") are all
Charter concerns. The rule says that restarting a line needs a supervisor's
approval. Who tonight's supervisor is belongs to the organisation, and the
moment the line stands waiting belongs to the work. The same plant is walked
through every domain in scenario 10 of the
[representative scenarios](./scenarios.md).

A publishing house. "How we take a book from manuscript to print" is a
reusable recipe. The libel policy applies to every memoir; whether this
memoir was cleared is a different question, and not Charter's.

Wayfinder itself. Its ratified
[ways of working](../../operations/ways-of-working.md) are a set of ways of
working held as a page, useful with no tooling at all.

## Sources

- [Commission of 8 December 2026](../../context/architect-direction-2026-12-08-charter-cartography.md),
  sections 6 and 8: offering, selection and activation; values and creeds;
  practice expressiveness; proportionate enforcement; external controls;
  evolution and applicability.
- [Direction of 1 December 2026](../../context/architect-direction-2026-12-01-wayfinder-and-charter.md),
  sections 2 and 3: authority and local copies; live governance and
  historical reproducibility. The
  [interview of 1 December 2026](../../context/architect-interview-2026-12-01.md),
  answer 3: usable on its own.
- [Disposition of 11 December 2026](../../context/architect-disposition-2026-12-11-hidden-treasure.md),
  Decisions 1 and 2, and
  [ADR-0005](../../adr/0005-problem-space-direction-and-authority-over-meanings.md):
  Mission Types as recipes; authority over meanings.
  [ADR-0004](../../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md):
  the direction of adaptation.
- [Handover of 7 December 2026](../../context/architect-direction-2026-12-07-operation-cartography.md),
  sections 3.2, 3.7 and 8: the domain's concerns and its boundary with the
  organisation.
- [Purpose before proxy](../../context/architect-direction-2026-12-08-purpose-before-proxy.md).
- [Closeout decisions of 14 December 2026](../../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md),
  sections 4, 5, 8, 9, 12 and 13: the definition of a Charter and the
  five distinctions; provision apart from establishment; one
  authoritative provider during transition; resolution is not
  verification; presentation and volume.
- [Dispatch of 14 December 2026, "Charter's conceptual centre"](../../context/architect-direction-2026-12-14-cartographers-compass.md#supplement-3-charters-conceptual-centre),
  sections 1 to 3: the definition of a Charter; the six things told
  apart; the four concerns; provision apart from establishment.
- The [second supplement](../../context/architect-direction-2026-12-14-cartographers-compass.md#supplement-2-responsibility-boundaries-and-prevention-of-domain-leakage)
  to the same direction: what Charter owns, may express and does not
  thereby own.
- [Direction of 14 December 2026](../../context/architect-direction-2026-12-14-cartographers-compass.md),
  sections 4, 7, 9 and 10: Creed and Charter; declared circumstances and
  authority; the responsibility boundary; consuming organisational
  information without owning it.
- [Direction of 12 December 2026](../../context/architect-direction-2026-12-12-sense-making-and-charter-boundary.md):
  the deterministic boundary, the distinctions of judgement and independent
  deployment; the [Sense-making meta model](../../context/sense-making-meta-model.md).
- [Preference-driven Charter composition](../../plans/charter-composition/README.md):
  design material on interviews and candidate guarantees.
- How this page was reconciled, the earlier Charter pages and the
  correlation with the existing service (research evidence, not intended
  architecture):
  [Operation Clear Deck](https://github.com/open-kitty/wayfinder/blob/main/docs/research/clear-deck/README.md)
  and the
  [cartography record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/README.md).
