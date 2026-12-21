---
title: Knowledge, establishment and guidance
description: "The problem around ways of working - knowledge and offerings, establishment, applicability, authority and judgement, with responsibilities, capabilities and ownership."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Architecture
kind: Explanation
tags: [domain-architecture, charter, knowledge, establishment, applicability, suitability, environmental-forces, intended-architecture]
audience:
  - profile: architect
    guidance_text: Everything not marked Decided is a Candidate proposed for your approval. Three places lean on decisions you have left open (where force comes from, the semantic contracts, workflow artefacts); each says so and gives the alternative.
  - profile: kitty-maintainer
    guidance_text: A description of the problem, with no component in it. Nothing here asks for a field, a schema or an endpoint. What exists today is on the realisations page.
  - profile: software-engineer
    guidance_text: Read "Deterministic mechanism or judgement" and the capability map. They say which parts a machine may carry and which stay with a person or an agent.
  - profile: innocent-bystander
    guidance_text: How shared know-how gets written down, chosen, put in force and used, and who decides what along the way. The examples have no software in them.
related:
  - architecture/domain
  - architecture/domain/charter-domain
  - architecture/domain/contextual-governance
  - architecture/domain/organisational-domain
  - architecture/domain/guidance-collaborations
  - architecture/candidate-realisations
  - context/sense-making-meta-model
  - context/glossary
  - context/architect-direction-2026-12-12-sense-making-and-charter-boundary
  - context/architect-rulings-2026-12-12-applicable-environment-semantics
  - plans/open-decisions
  - context/architect-direction-2026-12-14-cartographers-compass
  - context/architect-answers-2026-12-21-keystone-reconciliation
sidebar:
  order: 6
---

# Knowledge, establishment and guidance

*View: domain decomposition.*

This page describes one part of the problem space more closely than the
[Charter domain](./charter-domain.md) page does: how knowledge about ways
of working comes to bear on a piece of work. It starts from the problem
and names no software. The collaborations that follow from it are on
[collaborations around ways of working](./guidance-collaborations.md), and
what exists today is on
[realisations of the Charter responsibilities](../candidate-realisations.md#charter-realisations-against-the-guidance-responsibilities).

Statements marked **Decided** are the Architect's direction, with the
source. Everything else is **Candidate**: proposed, and waiting for the
Architect's approval. The marks are explained on the
[domain hub](./README.md#standing-of-statements). Terms are in the
[glossary](../../context/glossary.md#environmental-forces-and-judgement).

## The problem

People who work together know things about how to do it well. Some of it
is written down: practices, rules, procedures, reusable recipes for kinds
of work, vocabulary. For any piece of work four questions arise.

1. What is known that could help here?
2. Which of it have we agreed to work by, and how strongly?
3. Which of that pertains to this work, in these circumstances?
4. Of what pertains, what is the right thing to do now?

The first three can be answered from what has been written and decided.
The fourth needs judgement. Keeping the fourth apart from the first three
is the main thing this page does.

## A library, as a way of seeing it

*Direction, as relayed.* This section and others so marked follow two
debriefs by the Architect's delegate on the Architect's clarification of
12 December 2026 (see [Sources](#sources)). The words quoted are the
delegate's. Nothing so marked is a ruling, and none of it adds a step of
approval to anyone's work.

The purpose is "to solve actual problems in agent-enabled and human
collaborative development, and to provide a sensible way of distributing
organisational knowledge, ways of working and governance to heterogeneous
actors". The investment is in capabilities, "not pledging allegiance to
their current implementations".

The Architect's example is a library.

| In the library | Here |
|---|---|
| Books: "independently authored collections of recommendations, recipes, ways of working and suggested governance" | Packs, and what their authors wrote (R1, R2) |
| The library that offers the books | Charter, as offering (R2) |
| A patron chooses which books to take, "and decides to live according to their teachings" | Selecting, then establishing (R4, R5) |
| The patron consults "the relevant teachings as activities change" | Asking what pertains, during work (R6, R8) |
| "The librarian does not decide how the patron lives" | The deterministic part judges nothing; suitability is the actor's |
| "Borrowing a book does not make every sentence a binding obligation" | Adoption is not normative force, and is not applicability to every activity |

The analogy tells five acts apart: publishing, offering, selection,
establishment and consultation during work. It has a stated limit:
"Actual authority determines who can establish obligations or grant
exceptions; the analogy does not grant every consumer such authority."
Who may establish is still located by the
[organisational domain](./organisational-domain.md).

*Direction, as relayed* (the delegate's fuller afternoon response; see [Sources](#sources)): "The publisher's books, the library's offering, the adopter's
composition and the actor's operational use are not the same concern."
Publishing, offering, composing and using are kept as four concerns
here, with "independent publication and consumer-authored cross-pack
relationships" preserved.

Two things follow for this page. The knowledge "must remain useful beyond
software engineering and beyond Spec Kitty", so nothing here may depend on
one field or one tool. And "a problem domain does not automatically imply
a dedicated service": the responsibilities below are not a list of things
to deploy.

## Philosophy, practice and procedure

*Architect-endorsed direction, relayed.* This section, and others so marked, follow a
design transfer by the Architect's delegate (see [Sources](#sources)).
The Architect endorsed the distinctions; the words quoted, the tables and
the examples are the delegate's. None of it is a ruling or a
specification.

**Knowing a technique is not a reason to use it.** A way of working has a
philosophy behind it, practices that realise the philosophy, and
procedures that prescribe how a practice is carried out. The three come
apart. The Architect "explicitly endorses establishing when NOT to use a
technique, when to adapt it, and when to retain its philosophy without
its procedures".

The reference case is test-driven development, on experience the
Architect reports and nobody has reproduced. For some coding tasks,
writing the test first "is excellent". During a refactoring, agents
asserted the removal of private methods, and the resulting structural
coupling "obstructed the intended removal". Writing documentation under a
universal rule, agents "invented unit tests asserting that the document
contained the document they were trying to write". "The lesson is not
that TDD is bad. It is that the desired outcome, recommended practice and
prescribed mechanism were conflated."

One orientation, "establish expectations early, make assumptions explicit,
seek feedback, assess evidence and adapt", is realised differently by
kind of work. The delegate's illustration:

| Activity | A realisation | Meaningful evidence |
|---|---|---|
| New software behaviour | Test-first behavioural development | Expected behaviour demonstrated |
| Refactoring | Existing behavioural tests; characterisation tests where needed | Behaviour preserved and the intended structural improvement achieved |
| Documentation | Audience needs, learning objectives, editorial criteria | Accuracy, completeness, intelligibility, useful review |
| Architecture | Quality attribute scenarios, intended guarantees | Design assessment and relevant evidence |
| Research | Questions, competing hypotheses, assessment criteria | Corroboration, counterevidence and explicit uncertainty |

"Illustrative intellectual relationships, not normative inheritance."
Fidelity to a philosophy may mean declining its usual technique.

### Kinds of knowledge

"Do not invent a replacement taxonomy merely because current
formalisation has lost nuance" (*Architect-endorsed direction, relayed*,
the design transfer of 12 December 2026). The existing vocabulary is
kept. Four of its concepts now have the direction's wording and are kept
apart (
[direction of 14 December 2026](../../context/architect-direction-2026-12-14-cartographers-compass.md#preserve-conceptual-distinctions),
as amended by its [first supplement](../../context/architect-direction-2026-12-14-cartographers-compass.md#supplement-1-principles-and-axioms)):

| Concept | Meaning, in the direction's words |
|---|---|
| Value | "Something considered important or desirable." |
| Principle | "A foundational proposition guiding reasoning and behaviour." |
| Creed | "A formal expression of beliefs, values and tenets, including principles adhered to." |
| Paradigm | "A coherent collection of intellectual material expressing a way of thinking or working." |

**Axiom is not a concept of the Charter domain model** (**Decided**,
first supplement). The commission's table had a fifth row, Axiom, "a
foundational assumption or proposition upon which reasoning rests". The
Architect's clarification of the same day withdraws it: "Do not retain
Axiom as a separate first-class concept in the Charter domain model.
Foundational beliefs and assumptions may be expressed through Creeds,
principles or supporting intellectual material where appropriate." The
[Sense-making meta model](../../context/sense-making-meta-model.md#what-the-model-recognises-and-what-charter-represents)
still recognises axioms and fundamental laws; what a way of thinking
recognises and what Charter must represent are different lists.
[What the simplification keeps](#foundational-assumptions-without-axiom)
is set out below.

The other kinds keep the working meanings of the design transfer, which
are the delegate's words:

| Concept | Working meaning, in the transfer's words |
|---|---|
| Directive | "Guidance or prescription concerning behaviour" |
| Procedure | "Described or prescribed manner of performing an activity" |
| Example | "Concrete illustration" |
| Anti-pattern | "Recognisable detrimental approach or recurring misapplication" |
| Template | "Reusable form supporting production of an artefact" |
| Profile | "Reusable description of actor competencies, behaviour and ways of working" |

These are "conceptual descriptions, not an exhaustive type hierarchy".
The direction of 14 December also names tactics and patterns among the
material that relates to principles, without defining them.

**Principle is a first-class intellectual concept** (**Decided**,
[same direction, section 3](../../context/architect-direction-2026-12-14-cartographers-compass.md#3-principle-as-a-first-class-intellectual-entity)).
"A Principle is a foundational proposition guiding reasoning and
behaviour, expressing the philosophy underlying practices, techniques or
ideologies." The first supplement adds paradigms to that list:
"expressing the philosophy underpinning practices, techniques, paradigms
and ideologies". It can be:

- "Independently authored."
- "Independently identified and referenced."
- "Composed with other intellectual material."
- "Directly adopted into established governance without requiring the
  adoption of an associated directive, procedure, tactic or paradigm."

Four things follow, in the direction's words or close to them.

- **Stating a principle in place stays legitimate.** "Locally expressed
  principles within other artefacts remain legitimate. Do not require
  compulsory extraction of every principle into a standalone artefact."
- **Other material relates to principles; it is not derived from them.**
  "Directives, tactics, patterns, procedures and other intellectual
  artefacts may express meaningful relationships to principles", for
  example "a directive may support a principle, be informed by it or
  express a particular realisation of it". "A Paradigm may compose
  principles, directives and other related intellectual material."
- **Holding a principle adopts nothing else.** "Adherence to a principle
  does not automatically adopt every practice that supports it."
- **A principle is not a directive or a glossary definition.** The
  commission's sentence reads "Principles must not be conflated with
  axioms, directives or glossary definitions"; with Axiom no longer a
  Charter concept, the two that remain are the ones that matter for
  representation.

```mermaid
flowchart LR
    FB["Foundational beliefs<br/>and assumptions<br/>stated in a Creed, a principle<br/>or supporting material"]
    VA["Values<br/>what is considered<br/>important or desirable"]
    PR["<b>Principles</b><br/>each identifiable and<br/>adoptable on its own"]
    subgraph PM["Practice material"]
        DI["Directives"]
        TA["Tactics and patterns"]
        PC["Procedures"]
    end
    PA["Paradigm<br/>a coherent collection"]

    FB -.->|"may inform"| PR
    VA -.->|"may inform"| PR
    DI -.->|"supports, is informed by,<br/>or realises"| PR
    TA -.->|"may relate to"| PR
    PC -.->|"may relate to"| PR
    PA -->|"composes"| PR
    PA -->|"composes"| PM

    classDef principle fill:#2f6fb5,color:#fff,stroke:#24588f
    class PR principle
```

*How the intellectual concepts relate. Dashed lines are relationships
someone stated between pieces of knowledge: none is a derivation that
must exist, and none carries force, so holding a principle adopts
nothing at the other end of a dashed line. Solid lines are composition:
a paradigm gathers its members by relationship and need not contain
them. What adopting a paradigm brings with it is a matter of
establishment and is not drawn. The labels are examples from the direction, not a
vocabulary; the vocabulary is open. There is no Axiom box: foundational
beliefs and assumptions are not a kind of artefact, and the box at the
top left says where they may be written.*

**What stays open** (same direction): "The exact relationship
vocabulary, technical representation and schema remain undecided." So
the conceptual identity of a principle is decided and its carrier is
not. Two matters are referred on the worklist:
[principle identity and local expression](../../plans/open-decisions.md#principle-identity-and-local-expression)
and the
[relationship vocabulary](../../plans/open-decisions.md#the-vocabulary-of-intellectual-relationships).

**Evidence, not intended architecture.** In the existing Charter service
a principle is a `{name, description}` entry inside a paradigm or a
styleguide and is not a kind of artefact
(`open-kitty/spec-kitty-charter` at `0d08a18`,
`docs/adr/0067-paradigms-and-styleguides-state-named-principles.md`). The
discussion package merged by Charter pull request 762
(`docs/plans/engineering-notes/open-book-d-discussion-package-2026-12-13.md`,
item D.1, to which its P-1 points) sets out three representations:
principles stay fields and are cited by `kind:artifact-id#name`; a
dedicated `principle` kind; or a glossary term per shared principle. It
recommends the first "now", as a proposal, and says of the concept that
its "representation is open". Read against the direction above: the
first option gives a principle a citable name inside its host, and
leaves it unable to be authored, shared between packs or adopted without
that host; the third makes it a glossary term, which the direction says
a principle is not. Neither is the conceptual direction. Whether the
first remains acceptable as an interim representation is part of the
referral.

#### Foundational assumptions, without Axiom

**Decided** ([closeout decisions of 14 December 2026](../../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#10-q10--cartographers-interpretations)):
"removal as a separate Charter concept does not remove the ability to
express or distinguish foundational assumptions, adopted beliefs and
propositions through intellectual material." An author who wants to say
that a proposition is taken to hold whether or not anyone adopts it says
so in the material: in a Creed's beliefs and tenets, in a principle, or
in supporting prose. What Charter does not have is a separate kind for
it. An earlier revision of this section described that as a loss; the
decision is that the ability remains, and the section is corrected.

- "A paradigm may be composed through relationships, not necessarily
  physical containment. Principles can be shared across paradigms;
  competing paradigms may coexist in the offering" (*Architect-endorsed
  direction, relayed*).
- What material may express, none of it mandatory: "intent, rationale,
  benefits, enabling and resisting forces, contraindications, adaptations,
  alternatives, misapplications and evidence". "Preserve rich prose where
  it communicates distinctions better than machine-evaluable structure"
  (*Architect-endorsed direction, relayed*).

## Composing knowledge, adopting it, applying it

*Architect-endorsed direction, relayed.* "Intellectual knowledge should be composable
independently of adoption, and adoptable independently of operational
application." Five acts are told apart: "authorship (express knowledge),
composition (connect material), adoption (establish expectations),
activation and operational consultation".

- **Authors cannot foresee every reader.** "Authors cannot anticipate every
  future publication or every organisation's needs." An organisation that
  takes five independently published collections may need to connect
  them. Adding relationships between material one did not write is "a
  first-class composition use case, not an incidental administrative
  feature".
- **Whose relationship it is stays visible.** "Preserve source provenance
  and distinguish publisher relationships from adopter-authored
  relationships." The adopter connects "without forking all source
  material".
- **Connection is not authority.** "Do not make mere graph connectivity a
  source of authority." "Adopting a principle does not automatically
  adopt every derived practice; adopting a practice does not automatically
  prescribe every associated procedure. Intellectual relationships do not
  themselves imply normative inheritance. Explicit dependency and
  governance semantics may carry legitimate consequences."
- **Not every composition is valid.** "Explicit constraints, incompatible
  identities and conflicts must remain intelligible."

Open, by the transfer's own account: the layering and persistence of an
adopter's relationships, who may add them and with what scope, and what
they do to resolution.
*Since 21 December 2026:* what relationships do to resolution, for packs,
is decided: see [composing packs](#composing-packs). The layering and
persistence of an adopter's relationships, and who may add them, stay
open.

### Four acts on material, as a candidate

**Candidate**, and the delegate's proposal
([dispatch of 14 December 2026](../../context/architect-direction-2026-12-14-cartographers-compass.md#supplement-3-charters-conceptual-centre),
section 4): "This distinction is a candidate for further architectural
discussion. Its exact relationship vocabulary, normative consequences
and representation have not yet been ratified."

| | In the dispatch's words |
|---|---|
| **Composition** | "bringing independently identifiable intellectual material together" |
| **Specialisation** | "expressing a more specific interpretation of intellectual material" |
| **Replacement** | "deliberately substituting intellectual material or an established expectation" |
| **Normative qualification** | "establishing the circumstances and expectations under which particular material informs or binds an actor" |

The point of the fourth: "an adopter may wish to qualify the operational
expectation concerning a directive without modifying, copying or
replacing the directive itself". Its example has a principle (obtain
empirical feedback early), a directive (prefer test-driven development),
a supporting directive (property-based testing for complex invariants)
and a contextual qualification (documentation-only changes do not
require a test-first approach) coexisting in one established Charter,
and "the contextual qualification need not create a specialised version
of the original TDD directive".

*A reading, for the discussion the dispatch asks for.* The first three
act on intellectual material. The fourth does not: saying when material
informs or binds an actor is establishment, the second of the five
things kept separate in the next subsection. Listed as a fourth kind of
relationship between artefacts, it would put normative force back on a
graph edge, which the direction of the same day rules out. One of the
review sessions adds that the example's qualification exists today as
an author's applicability condition on a published directive, not as an
adopter's qualification; that was not checked here.
Nothing is settled on this basis: "Do not prematurely settle RS1–RS4,
P2–P3 or statement-level force". It is recorded with the referrals on
[relationship vocabulary](../../plans/open-decisions.md#the-vocabulary-of-intellectual-relationships)
and
[statement-level force](../../plans/open-decisions.md#statement-level-normative-force).

*Since 21 December 2026:* replacement and specialisation are read with
Keystone ruling Q8, which tells an explicit replacement apart from a permitted
enhancement and from a granular edit ([composing packs](#composing-packs)).
Whether "specialisation" and "enhancement" name one concept is not
settled ([still open](#composing-packs), below).

### Relationships are not governance

The [direction of 14 December 2026](../../context/architect-direction-2026-12-14-cartographers-compass.md#7-intellectual-relationships-versus-operational-governance)
asks that five things be kept fundamentally separate. The table sets
each beside where these pages already describe it.

| | Kept separate | Whose act | Described under |
|---|---|---|---|
| 1 | "Relationships among intellectual artefacts" | Authors and composers (R1, R4) | [Kinds of knowledge](#kinds-of-knowledge); composition, above |
| 2 | "Establishment of governance for a particular operational context" | Whoever may establish (R5) | [Conditional obligations, and adoption](#conditional-obligations-and-adoption) |
| 3 | "Deterministic resolution of applicable governance" | Resolution (R6) | [Deterministic mechanism or judgement](#deterministic-mechanism-or-judgement) |
| 4 | "Delegation of authority and discretion to actors" | Whoever holds the authority; not Charter | [Organisational domain](./organisational-domain.md#decision-authority) |
| 5 | "Application, verification and enforcement during execution" | The actors and their controls (R8) | [What Charter answers for](./charter-domain.md#what-charter-answers-for-and-what-it-does-not) |

"An intellectual relationship does not inherently establish normative
force." The direction's example says four different things about one
practice:

| Statement | Which of the five it belongs to |
|---|---|
| "TDD supports empirical feedback." | 1: a relationship between pieces of knowledge |
| "TDD may be applicable to a particular class of development work." | 1 as an author's condition; 3 when it is evaluated for a piece of work |
| "An adopting authority may establish TDD as recommended, expected by default or mandatory." | 2: establishment, which is where force comes from |
| "An actor may have discretion to deviate, or require an authorised exception." | 4: delegation |

The dispatch of 14 December on
[Charter's conceptual centre](../../context/architect-direction-2026-12-14-cartographers-compass.md#supplement-3-charters-conceptual-centre)
cuts the same practice a third way, into four concerns: intellectual
("TDD provides early empirical feedback"), normative ("An established
Charter requires TDD for specified changes"), operational ("An actor
applies TDD while performing a change") and historical ("Evidence
establishes whether TDD was applied"). The first two are Charter's
([from intellectual material to practice](./charter-domain.md#from-intellectual-material-to-practice)).

"These statements describe different relationships and must not collapse
into one graph-edge semantic." The column on the right is this page's
placement (*Candidate*). Whether force attaches to a whole artefact or
to a statement within it is
[open](../../plans/open-decisions.md#statement-level-normative-force).

### Composing packs

This is the one place in the reference that states how packs compose. Each
rule is **Decided**, by the Keystone dispositions confirmed as the
Architect's direction ([handover of 21 December 2026](../../context/architect-handover-2026-12-21-keystone-consolidated.md), D3, D5, Q1 to
Q4 and Q8), the [Architect's rulings A to C of 21 December](../../context/architect-rulings-2026-12-21-keystone-gaps.md) and the
[Architect's answers of the same day](../../context/architect-answers-2026-12-21-keystone-reconciliation.md). The wording is this page's;
quotations are the sources'. How Charter realises each rule, in fields,
checks and endpoints, is Charter's.

**A pack is a pack** (D3). Built-in, organisational, project and personal
designations are "historical artefacts of CLI-bundled distribution". They
may describe a pack, but "must not intrinsically determine authority,
ownership, access, registration, mutability, precedence or governance
resolution". Provenance, ownership, explicit authority, mutability and the
provisioning lifecycle are separate concerns. An authorised install,
replacement or retirement of a read-only offering is distinct from
ordinary consumer editing. Conforming published offerings are registered
through Charter's ordinary capabilities, without reclassification.

**Precedence follows dependency** (Q1, ruling A, answers 1 and 5).
- A dependent's permitted overrides win over its dependencies. Dependency
  is a partial order, not a global rank: two packs that neither depends on
  the other are incomparable.
- Where several packs hold the same item, "The winner is the holder that
  builds on every other holder", subject to inherited integrity.
  "Unordered holders are a contest settled only by an overrides entry from
  a common dependent. No depth or order tie-breaks." Registration date,
  load order, location and author decide nothing.
- A whole replacement is an explicit override that names its target and
  the version it was authored against. "A bare same-id redefinition in a
  dependent is refused or surfaced, not silently winning" (answer 1).
- Where two `overrides` entries would each settle the same contest, for
  example two dependents both overriding the same item, ruling A applies
  to them in turn: "The settlers are themselves a contest: the one that
  builds on the other wins; if unordered, the composition is refused and
  surfaced until a common dependent settles it. No new rule" (**Decided**,
  [the Architect's answer 5 of 21 December 2026](../../context/architect-answers-2026-12-21-keystone-reconciliation.md#5-two-settling-overrides-ruling-a-applied-recursively)).

**Authored integrity** (Q3). The existing vocabulary is kept, with kind
defaults, per-artefact exceptions and protections inherited and tightened,
never loosened:

| Integrity | Meaning |
|---|---|
| **Open** | Replacement and valid enhancement are permitted under applicable policy. |
| **Extendable** | Legitimate kind-specific enhancement is permitted; wholesale replacement is not. |
| **Locked** | Cannot be replaced, enhanced or deactivated through downstream composition. |

Authors and organisations can protect a whole pack or selected parts of
it, including its sine-qua-non elements, "to prevent nominal subscription
followed by replacement of the essential guidance". Charter honours
protections "inside the adopted dependency closure and established
selection". Ceasing to adopt an offering, or changing an activation, is a
separate, authorised act; "A lock is not a means to police unrelated
consumers who never adopted that offering."

**Required presence** (Q3, ruling B). A governing preset establishes an
obligation to retain applicable material; that is a separate question
from whether the material may be modified. "The required-presence floor is
the union across the closure." This changes Charter's incumbent behaviour,
in which a child's copy could drop its parent's must-have items; it does
not preserve it ([ruling B's record](../../context/architect-rulings-2026-12-21-keystone-gaps.md)).

**Replacement, enhancement and editing are three things** (Q8, Q2).
- A **replacement** wholly substitutes an artefact by an explicit
  semantic override.
- An **enhancement** extends it in a permitted, kind-appropriate way.
- A **granular edit** changes an artefact in the pack that owns it.

There is "No generic implicit field merge". Dependency precedence and
authored integrity apply to each relationship.

**Registering and editing** (Q2, ruling C). Registering a pack as a
coherent unit is the default; changing individual artefacts or
relationships stays possible for authoring and legitimate hotfixes. "A
hotfix must not masquerade as an unchanged upstream publication": a pack
modified since it was registered shows as such, and restoring the
release is allowed.

**Revisions** (Q4, Q8). Publishing a revision does not adopt it. The
consumer's update preference (following the latest, a permitted range, or
a pin) is an authorised selection policy, "not implicit authority
conferred by the upstream author"; automatic adoption suits most consumers,
with no approval on every update. Automatic adoption of guidance "does not
by itself authorise swapping a running undertaking's recorded executable
definition".
Three facts are kept apart:

| Fact | Why it matters |
|---|---|
| The source pack, by stable identity, and the version an artefact was authored against | The basis of the author's relationship and intent |
| The permitted resolution constraint, if any | Which revisions may be selected |
| The revision actually selected | What applies now |

Selecting a later revision does not rewrite what the artefact was
authored against. A newer upstream revision is notified to the consumer or
author; it may or may not invalidate the relationship. Wayfinder records
only that guarantee: who gives the notice, and how, is Charter's to
decide, and "the mechanism is wholly Charter's" (**Decided**,
[the Architect's answer 8 of 21 December 2026](../../context/architect-answers-2026-12-21-keystone-reconciliation.md#8-notice-of-an-upstream-revision-is-charters-to-decide)). Structural
invalidity is refused according to the contract; unclear intent is
surfaced, "rather than invented away". *Evidence, not direction:* Charter's
pack descriptor records a dependency's pack and version range, and no
authored-against version
(`open-kitty/spec-kitty-charter@f9f1d88`, `contracts/packs/schemas/pack-descriptor.schema.json`).

**Relationships** (D5). A relationship's identity follows its meaning,
"not occupancy of a graph-edge slot". Several meaningful relationships
between the same artefacts, reciprocal ones included, are legitimate; no
universal one-per-pair or one-per-direction rule applies. Cardinality,
symmetry and acyclicity need a justification in the relationship's
meaning; a traversal's need to avoid cycles is not one. Obsolete
constraints are investigated for deletion before validation is added.

**Still open** ([worklist](../../plans/open-decisions.md#provisioning-the-foundation-pack-and-product-composition)):
- proving that a registered pack is the upstream release (Charter #773's
  digest), which "waits";
- deactivating an extendable artefact, on which Charter's records
  disagree (Charter's to resolve);
- whether dependency order also decides preset precedence, and whether
  ruling B's union reaches presets an activation never applied
  (Charter's detail unless referred);
- whether "specialisation" (the four acts) and "enhancement" (ruling Q8)
  name one concept.

*Since 21 December 2026*, two matters once listed here are decided: which
of two `overrides` entries prevails (answer 5, above) and who notifies an
upstream revision (Charter's, answer 8, above).

## Who this is for

**Decided** ([the Architect's revised rulings of 12 December 2026](../../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md#9-governing-purpose), section 9, "Governing purpose"; see
[Sources](#sources)). "The ecosystem must support organisations that
establish their preferred ways of working using Charter, document them
using Doc Kitty, and distribute the resulting material through their own
infrastructure or proprietary AI systems, without requiring Spec Kitty."
"Preserve meaningful user journeys and guarantees, not historical
interface or implementation equivalence."

**Decided** ([the Architect's revised rulings of 12 December 2026](../../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md), section 9, "Governing purpose"). "Enable
purposeful collaborative work through accessible intellectual knowledge,
contextual governance and delegated judgement, whilst reducing
unnecessary coordination and administrative burdens." "Independent
utility and optional composition are success criteria."

So the reader of this page is not assumed to use any coordinating tool.
An organisation that writes down how it works, establishes it and hands
it to its own people and systems is a complete case.

## Six concerns

The problem divides into six concerns. They are concerns of the problem,
not parts of a system.

| Concern | What it is about | Seated with | Its nature |
|---|---|---|---|
| **Intellectual knowledge and offerings** | Knowing how to do work well, writing it down, keeping it true, and making it available to others. | Authors and publishers; the [Charter domain](./charter-domain.md) for what an offering is. | Knowledge. People write it. |
| **Establishing governance expectations** | Choosing which ways of working a group will work by, deciding how strongly each binds, and putting that in force. | Whoever holds the authority, located by the [organisational domain](./organisational-domain.md); the Charter domain keeps what was established. | Authorised decisions. |
| **Applicability and operational guidance** | Finding, for a piece of work, what pertains to it among what is in force, and giving it to whoever does the work. | The Charter domain. | Deterministic, from what was written and established. |
| **Organisational authority and delegated judgement** | Who may establish, relax or waive an expectation; how much discretion an actor has; where a question goes when it exceeds that. | The organisational domain. | Allocation by people. |
| **Values, creeds and environmental forces** | What a group holds important; what it states it believes; the circumstances that favour or hinder an approach. | Values and creeds: whoever holds them, with the Charter domain keeping what is declared. Environmental forces: the world, as actors read it. | What is declared is a fact; what it means for this work is a judgement. |
| **Collaboration with coordination and performing actors** | How those who coordinate and perform work ask, are told, keep a reference, use discretion and say what they did. | [Operational coordination](./operational-coordination.md) and [collaborative execution](./collaborative-execution.md). | Work. |

A problem domain, a bounded context, a logical responsibility, a
capability and a deployed component are five different things
([logical architecture](../logical-architecture.md#semantic-boundaries)).
This page describes concerns of the problem and proposes responsibilities
and capabilities. It draws no bounded context and names no component.

## The foundation: how people come to act

The Architect's
[Sense-making meta model](../../context/sense-making-meta-model.md) is the
conceptual foundation (**Decided**,
[direction of 12 December 2026](../../context/architect-direction-2026-12-12-sense-making-and-charter-boundary.md),
part 1). In it, circumstances, values and fundamental laws drive what
people believe and do, and effects follow from behaviour, circumstances
and laws together. Three things in that model shape this page.

- **Written guidance is not yet behaviour.** An offering holds guidelines,
  practices and procedures as descriptions. They become behaviour when an
  actor acts.
- **Values and circumstances act on behaviour directly**, and not only
  through what has been written or agreed. So an account of what applies
  is never the whole account of what an actor should do.
- **Effects are not chosen.** Following a practice does not by itself bring
  its benefit. A practice can say what benefit it intends, and only the
  work shows whether it came
  ([Purpose before proxy](../../context/architect-direction-2026-12-08-purpose-before-proxy.md)).

## Seven things kept apart

**Decided**
([direction of 12 December 2026](../../context/architect-direction-2026-12-12-sense-making-and-charter-boundary.md),
parts 1 and 2): environment, environmental forces, applicability,
suitability, values and preferences, normative force and enforcement are
distinct, and are not used interchangeably. Their meanings are in the
[glossary](../../context/glossary.md#environmental-forces-and-judgement).

**Candidate:** for each, who states it, and how it is settled for a piece
of work.

| | Who states it | How it is settled for this work |
|---|---|---|
| **Environment** | Nobody; it is the case. | An actor describes the part that matters. |
| **Environmental forces**, enabling and resisting | An author says which forces favour or hinder an approach in general. An actor says which are present. | By the actor's reading of the circumstances. |
| **Applicability** | An author, as the conditions under which the material pertains. Whoever establishes, as the scope of what they adopt. | Where the condition is explicit, by evaluating it against what was established and what the actor stated. Where that cannot be done, it is undetermined, and the actor resolves it or refers it. |
| **Suitability** | Nobody states it in advance. An author may give considerations that bear on it: forces for and against, benefits, disadvantages, rationale, qualifications, alternatives. None is required. | By the actor's judgement, within their delegated authority. The considerations are made available and not interpreted. |
| **Values and preferences** | Whoever holds them: an organisation, a project, a profile's author. | They inform the actor's judgement. A declared preference may be used in a [stated calculation](#values-creeds-and-what-may-be-calculated). |
| **Normative force** | Whoever establishes the expectation, with the authority to do so. | It is read from what was established. It is not judged. |
| **Enforcement** | Whoever operates a control, and whoever may respond to a deviation. | By participants, coordinators, reviewers and external controls ([external controls](./charter-domain.md#external-controls)). |

Four consequences are **Decided**: applicability and suitability are
distinct; suitability does not imply obligation; unfavourable
circumstances do not automatically imply prohibition; recommendations do
not independently confer authority.

### Five normative concerns

*Architect-endorsed direction, relayed.* "Distinguish five concerns: authorial
recommendation; adopter-established normative force; operational
applicability; actor discretion; verification/enforcement. An author's
strong conviction does not itself establish governance authority over
consumers."

The same subject can be said five ways, and they are different
statements. The delegate's illustration:

| Statement | What it is |
|---|---|
| "TDD can improve design and feedback." | Intellectual guidance |
| "Prefer TDD for new behaviour." | Preference |
| "Normally use TDD; explain material departures." | Expectation with discretion |
| "Demonstrate intended behavioural correctness." | Outcome obligation |
| "Write a failing behavioural test before implementing designated new functionality." | Procedural obligation |

- **An obligation governs an outcome or a manner.** The last two "can be
  equally binding while governing different things. A strictness score
  alone cannot express this distinction." A manner is prescribed "when it
  serves an identifiable purpose, including legitimate safety, legal,
  security or independent approval requirements"; procedural requirements
  are not undesirable as such.
- **An author's "do not" is a reason, not a ban.** "An authorial
  contraindication is not automatically an adopter prohibition. A
  resisting force reduces suitability; a contraindication supplies a
  reason to avoid a practice in particular circumstances."
- **Neither side overwrites the other.** "Preserve authorial position and
  adopter decisions without silently overwriting either."

This gives the direction for the matter the Architect left open as
"normative force, contextual preferences and requester discretion":
force is established by whoever adopts, and an author's conviction is not
force. How each of the five is represented, and what a person asking for
work may say about strictness, remain
[open](../../plans/open-decisions.md#charter-matters-left-open-on-12-december-2026).

*Since 21 December 2026* (**Decided**, Keystone D6,
[handover](../../context/architect-handover-2026-12-21-keystone-consolidated.md)): three things are distinguished in every statement: the
author's normative intent (obligation, recommendation, default or
discretionary guidance); authority established by adoption and contextual
applicability; and communicative purpose (instruction, rationale,
background or example). "Examples are not weak requirements. An author
labelling an instruction REQUIRED does not establish its authority over a
consumer." The universal five-value statement-authority taxonomy of
Charter #516 is not introduced at present; structured statement semantics
return when a concrete consumer journey needs them. This is "not a
prohibition on structured governance".

### Four questions an actor asks

*Direction, as relayed.* The transfer's provenance section does not list
this distinction among those the Architect endorsed; the dispatching
session's relay does. It is given here as the delegate's. Reading a book
that teaches a technique does not make the technique right for the
moment. The delegate's table, from the
Architect's example of a self-defence manual:

| Assessment | Question |
|---|---|
| Applicability | "Does this material pertain to the circumstances?" |
| Suitability | "Would the approach serve the intended purpose under prevailing forces and values?" |
| Permissibility | "Is the action allowed under established authority and constraints?" |
| Competence | "Can the actor perform it effectively?" |

Permissibility and competence are "useful additional conceptual
distinctions, not mandated schema fields". Only the first can be settled
by evaluating explicit conditions. The third is read from what was
established. The second and fourth are the actor's. Charter "does not
infer a licence to act from the presence of a technique".

### From finding to being bound

The [direction of 14 December 2026](../../context/architect-direction-2026-12-14-cartographers-compass.md#6-emergent-intellectual-discovery-and-situated-judgement)
asks that six things be distinguished: "Discoverability. Applicability.
Suitability. Permissibility. Adoption. Binding obligation." It does not
define them; the questions below are this page's (*Candidate*), and
three of the six are already defined above.

| | The question | Settled by |
|---|---|---|
| **Discoverability** | Can this material be found from here? | What is offered and how it is related. A fact about the offering |
| **Applicability** | Does it pertain to these circumstances? | Evaluating explicit conditions, where there are any; else undetermined |
| **Suitability** | Would it serve the purpose here? | The actor's judgement |
| **Permissibility** | May this actor do it? | What was established and what was delegated |
| **Adoption** | Has this group made it part of what it works by? | An authorised decision |
| **Binding obligation** | Must it be done here? | The force given at adoption, where the item is applicable and no authorised exception stands |

None implies the next, and they are not steps in an order: an adopted
item may be inapplicable today, and an item an actor finds suitable may
never be adopted. "Discovering intellectual material does not
automatically adopt it or make it binding."

**Principles are a way in.** "Established principles may provide
starting points for discovering relevant intellectual material. New
tactics, patterns or practices can become discoverable through their
relationships to existing principles without requiring an organisation
to re-establish its entire Creed." A newly published tactic that states
its relation to a principle a group already holds can be found by that
group the next day. It is found, and nothing more.

**The direction's worked scenario.** An organisation has expressed
values of flexibility and modularity. An actor is told to make a
tactical bug fix. Through the established principles and what relates to
them, it comes to a question it puts to whoever asked:

> The requested local correction is feasible. However, the failure may occur elsewhere, and a shared correction might better serve our established preferences for flexibility and modularity. Would a bounded examination of similar occurrences be worthwhile before implementing the change?

```mermaid
flowchart TD
    IN["Instruction:<br/>a tactical bug fix"]
    HELD["<b>Held by the organisation</b><br/>Values of flexibility and modularity, and principles adopted with them"]
    DISC["<b>Discovered through relationships</b><br/>Practices that relate to those principles. Found. Not adopted, not binding"]
    subgraph J["The actor's assessment: judgement"]
        C1["Objective and scope<br/>of the undertaking"]
        C2["Circumstances and forces"]
        C3["Benefits and disadvantages<br/>of each course"]
        C4["Existing architectural<br/>commitments"]
        C5["Delegated authority"]
        C6["Whether broader investigation<br/>is warranted"]
    end
    A1["<b>Make the local correction</b><br/>Small and certain. The same failure may remain elsewhere"]
    A2["<b>Examine similar occurrences first, within a bound</b><br/>Costs time. May show a shared correction, or none"]
    A3["<b>Make a shared correction now</b><br/>May serve modularity. May add speculative abstraction or coupling"]
    Q{"Within the actor's<br/>delegated authority?"}
    ACT["The actor chooses<br/>and says why"]
    ASK["The actor puts the question<br/>to whoever may decide"]

    IN --> J
    HELD -.->|"starting points"| DISC
    DISC -.->|"informs"| J
    J --> A1
    J --> A2
    J --> A3
    A1 --> Q
    A2 --> Q
    A3 --> Q
    Q -- "yes" --> ACT
    Q -- "no, or not established" --> ASK
```

*The scenario of the direction of 14 December 2026, section 6. Dashed
lines are discovery and information; nothing on them selects. The three
courses are alternatives the actor weighs, each with a cost: no course
is preferred by the diagram, nothing is scored, and the local correction
may be the right answer. Which course needs a decision by someone else
depends on what the actor was entrusted with.*

"Do not assume generalisation inherently serves flexibility. A local
correction may be more suitable than introducing speculative abstraction
or unnecessary coupling." "The objective is to support informed
judgement, not to impose a preferred outcome."

### Prescription and discretion

**Decided**
([direction of 14 December 2026, section 8](../../context/architect-direction-2026-12-14-cartographers-compass.md#8-prescription-discretion-and-trust)).
"Principle-oriented governance and prescriptive governance are
complementary." "The ecosystem must support both judgement-oriented and
prescription-oriented ways of working." Prescription is not a lesser
form to be grown out of: it is "desirable in many circumstances,
including" mandatory security checks, application security guidelines,
required publication stylesheets, explicit verification requirements and
prescribed operational procedures. It "may also serve regulatory,
integrity, coordination or accountability purposes", which have nothing
to do with how far an actor is trusted. The quotations in the rest of
this subsection are from the direction's "Worked counterexample: TDD",
which illustrates the direction and is not itself marked.

Seven things are distinguished: "Intended outcome. Applicability.
Normative force. Required or permitted means. Delegated discretion.
Verification. Enforcement." They extend the
[seven things kept apart](#seven-things-kept-apart) and the
[five normative concerns](#five-normative-concerns) above; the first and
fourth are the outcome and the manner that an obligation may govern.

**The same material, established differently.** The direction's
counterexample, again on test-driven development: "A capable actor with
delegated discretion may autonomously omit TDD when its application
would introduce unnecessary cruft without serving the objective. Another
authority holder may deliberately prescribe TDD for every code change
within an established scope, because reliable autonomous actor judgement
cannot be assumed." Both are legitimate establishments of one piece of
knowledge. What differs is what was adopted and what was delegated, not
the knowledge.

- **Seeing that a rule does not suit is not being free of it.** "An
  actor may correctly identify that a prescribed practice is unsuitable
  without having the authority to disregard it." What the actor does
  then is report and refer
  ([exceptions](./contextual-governance.md#exceptions-and-failure)).
- **Inapplicable and unsuitable are different findings.** "Do not
  confuse genuinely inapplicable guidance with guidance that is
  applicable under an established rule but judged unsuitable by an
  actor." The first is a result of resolution and needs no one's leave.
  The second is the actor's judgement, and where the rule binds it needs
  an authorised exception.
- **Competence and authority are independent.** "Competence does not
  imply authority. Authority does not establish competence." "Trust may
  inform delegation but is not its sole determinant."

```mermaid
quadrantChart
    title Competence and delegated discretion
    x-axis "Limited competence" --> "High competence"
    y-axis "Restricted discretion" --> "Extensive discretion"
    quadrant-1 "Trusted autonomy"
    quadrant-2 "Potentially misplaced autonomy"
    quadrant-3 "Controlled execution"
    quadrant-4 "Restricted expertise"
```

*An explanatory model, reconstructed from the direction's table. The
two dimensions vary independently, and each quarter names a situation
that an arrangement of work can be in for some matter at some time. It
is not a scheme for classifying actors: nothing places an actor on
either axis, and the same actor may sit in different quarters for
different decisions. "Do not introduce a mandatory trust-scoring or
competence-classification system."*

"Restricted expertise" is the publishing house's copy editor, well
placed to see a libel risk that is not theirs to clear
([organisational domain](./organisational-domain.md#example)).
*A reading, not the direction's:* "potentially misplaced autonomy" has
a relative in the
[Airlock Problem](../assurance.md#the-airlock-problem), where it is the
person in charge who is given a decision without the means to make it.

## Deterministic mechanism or judgement

**Decided** (same direction, part 2): Charter remains a purely
deterministic service, and "Actors, whether human or agent, remain
responsible for interpreting the circumstances, assessing applicability
and suitability where judgement is required, and deciding which approaches
to use within their delegated authority"
([Charter domain](./charter-domain.md#a-deterministic-service-judgement-with-actors)).

*Direction, as relayed* (the delegate's fuller afternoon response; see [Sources](#sources)): deterministic does not mean inert. Charter "may evaluate explicit
conditions and calculate declared value relationships; interpretation of
environmental forces, suitability, competence and discretionary
decisions belong to actors. External consumers may detect and supply
facts." The boundary is not "a ban on deterministic evaluation or on AI
actors exercising delegated judgement".

**Decided** ([the Architect's clarification of 12 December 2026 on AI-assisted establishment, values and Creeds](../../context/architect-clarification-2026-12-12-ai-assisted-establishment.md), sections [1](../../context/architect-clarification-2026-12-12-ai-assisted-establishment.md#1-immediate-correction-of-interpretation), [7](../../context/architect-clarification-2026-12-12-ai-assisted-establishment.md#7-operational-guidance) and [8](../../context/architect-clarification-2026-12-12-ai-assisted-establishment.md#8-requested-reconciliation), and [the image given with it](../../context/architect-clarification-2026-12-12-ai-assisted-establishment.md#the-image-given-with-it); see [Sources](#sources)).
"The deterministic nature of Charter does not imply that AI should be
excluded from the establishment or operational guidance journeys."
"Charter itself does not require an LLM. Its consumers are not subject to
that restriction." The boundary allocates responsibilities; it does not
say who may reason.

| | Whose | What |
|---|---|---|
| Deterministic capabilities | The Charter service | "Knowledge retrieval, graph traversal, explicit calculations, validation, composition and governance records." |
| Contextual reasoning | An intelligent consumer | "Interpretation, adaptive questioning, discovery, assessment, recommendation and authorised action." |
| Decision authority | The appropriate authority | "Independent of whether the participating actor is human, AI-assisted or autonomous within delegated limits." |

"Charter provides structured knowledge and deterministic capabilities.
Consumers exercise intelligence. Legitimate authority governs decisions."
The same holds after establishment: an agent "may use Charter's
deterministic responses alongside its own reasoning to assess
suitability, select techniques, identify alternatives and act within
delegated authority". Charter "should provide the information necessary
to support this judgement. It should not attempt to replace it, nor
require that judgement be performed exclusively by a human." "Actor
independence remains an architectural objective."

**Candidate.** Between what is known and what is done there is an act of
**assessment**, and it is an actor's. It happens twice: when a group
decides what to adopt, and when someone decides how to proceed with a
piece of work. The diagram places it.

```mermaid
flowchart TD
    subgraph KN["Written and declared: facts"]
        OF["The offering<br/>practices, rules, recipes, vocabulary,<br/>with what their authors say of them"]
        RE["Relationships between them<br/>requires, supports, in tension with, excludes"]
        VA["Declared values and creeds"]
    end
    EN["The environment<br/>and its forces"]
    subgraph AC["Actors: judgement"]
        AS1["Assessment at establishment<br/>What should we adopt?"]
        AS2["Assessment during work<br/>How should we proceed?"]
    end
    subgraph AU["Authority: decision"]
        ES["Establishment<br/>in force here, with this force"]
    end
    subgraph DE["Deterministic: evaluation"]
        RS["Resolution<br/>what is in force and pertains<br/>to the stated circumstances"]
    end
    WK["Work performed,<br/>and an honest account of it"]

    OF --> AS1
    RE --> AS1
    VA --> AS1
    EN -- "as the actor reads it" --> AS1
    AS1 -- "a proposal" --> ES
    ES --> RS
    OF --> RS
    EN -- "as the actor states it" --> RS
    RS -- "applicable items, each with its source,<br/>its force and what its author says" --> AS2
    VA --> AS2
    EN -- "as the actor reads it" --> AS2
    AS2 -- "within what binds" --> WK
```

*After the derived assessment model kept as a candidate on the
[Sense-making meta model](../../context/sense-making-meta-model.md#a-derived-model-as-a-candidate)
page, with the four kinds of act told apart. Conceptual relationships: no
box is a component and no arrow is a message. The Architect's own model is
the one on that page.*

What each kind of act may and may not do:

| Kind | May | May not |
|---|---|---|
| **Facts**, written and declared | Say what a practice asks, why, what it intends, what favours and hinders it, what it relates to. | Put anything in force. Decide suitability for a case. |
| **Deterministic evaluation** | Traverse relationships. Evaluate explicit conditions against stated circumstances. Combine what was established by stated rules. Calculate from declared numbers. Say that something cannot be determined. | Read the environment. Weigh forces. Rank approaches by merit. Decide. |
| **Judgement** | Read the circumstances. Weigh forces, benefits, costs and values. Choose among what advises. Propose what to adopt. Report honestly. | Relax what binds. Treat a recommendation as authority. |
| **Authorised decision** | Establish, change, relax or waive an expectation, within the authority held. | Be inferred from permission, silence or a tool's output. |

"Cannot be determined" is a full answer of the deterministic part.
**Decided**
([rulings of 12 December 2026 on applicable-environment semantics](../../context/architect-rulings-2026-12-12-applicable-environment-semantics.md#d3--undetermined-applicability),
D3): "Preserve uncertainty explicitly. Do not silently discard potentially
applicable obligations when information is insufficient. Equally, do not
automatically treat undetermined applicability as established
applicability. Provide sufficient information for actors to resolve
uncertainty or refer decisions where necessary."

### Establishing through an interview

The [direction of 14 December 2026, section 5](../../context/architect-direction-2026-12-14-cartographers-compass.md#5-establishment-through-an-intelligent-interview),
says what an establishment interview is for. It "should help an operator
articulate":

- "Organisational context and intended objectives."
- "Values and principles."
- "Beliefs and relevant assumptions."
- "Operational framework."
- "Existing responsibilities and expectations."
- "Environmental restrictions."
- "Required practices and desired degrees of discretion."

"The interview should not principally be a wizard asking the operator to
select individual directives from an extensive catalogue. Instead, an
intelligent interview assistant may use the expressed intellectual
orientation to discover and propose relevant principles, paradigms,
directives, patterns and practices."

Three roles are kept apart, as the clarification of 12 December already
kept them: "The authorised adopter establishes governance. Charter
represents, records and deterministically resolves the established
governance. The interview assistant may employ intelligent reasoning.
Charter itself does not require an LLM." The orientation comes first and
the catalogue second: the operator says what the group is for and how it
means to work, and material is proposed from that, where the earlier
design material started from a form over the catalogue. "The precise
interview mechanism, question representation and establishment workflow
remain undecided." The collaboration is drawn under
[K-2](./guidance-collaborations.md#with-an-interview).

**Since, Decided** ([G-11 dispositions of 20 December 2026](../../context/architect-disposition-2026-12-20-g11.md),
as relayed). The interview is one instrument among several, "not a
domain concept" (Q1). Charter "retains established governance and the
information necessary to understand and resolve it"; complete
conversations and exhaustive answer or provenance ledgers are not
mandated, while the distinction between supplied information,
interpretation, recommendation and authorised adoption is kept (Q3).
"Authority is contextual", and no universal approval ritual or
organisational authority model is introduced into Charter (Q4).

## Conditional obligations, and adoption

**Decided**
([the same rulings](../../context/architect-rulings-2026-12-12-applicable-environment-semantics.md), D1, D2 and D4). The quoted words are the
rulings'; the rest of each point is this page's reading.

- **An obligation has a scope.** "Applicability conditions may define the
  scope of binding obligations." Five states are kept distinct: an
  applicable obligation; an inapplicable one; one whose applicability is
  undetermined; an authorised exception to an applicable obligation; and
  unauthorised circumvention. "Inapplicability is not an exemption."
- **Saying how things are is not asking for less.** "Providing accurate
  information about the current environment does not inherently constitute
  an attempt to relax governance."
- **Established and operational information are combined.** The ruling
  opens: "Combine established and operational environmental information."
  It then lists what to distinguish: refinement of established
  information, contradiction, and unauthorised alteration of established
  facts or constraints. It adds: "Do not impose a universal rule that
  requester-supplied information may only tighten applicability." How
  established information is protected "remains open". A fourth thing is told apart from these three: deliberate
  circumvention. "Charter must not infer intent from contradictory
  information" (the authorisation of the first increment, section 5), so
  a contradiction is never taken for an attempt to evade.
- **Adopting is not the same as pertaining.** "An adopted artefact may
  remain part of an established Charter without pertaining to every
  activity. Changing activities need not change the activation."

- **Five things about a profile are distinct** (**Decided**,
  [the Architect's revised rulings of 12 December 2026](../../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md#2-scope-and-applicability), section 2, A2). "Distinguish profile availability, adoption,
  operational applicability, suitability and actor allocation. An adopted
  profile may remain part of a Charter whilst being inapplicable to a
  particular activity. Operational candidate selection must respect the
  meaning of the requested operation." That a profile is on offer, that
  it was adopted, that it pertains to this activity, that it suits, and
  that a particular actor was given the work are five facts with five
  different authors. The last is coordination's, not Charter's.

The rulings give the meaning: "Do not interpret these rulings as approval
of a particular schema, facet grammar, migration mechanism or API
change." The contract that follows from them is under
[asking what applies](./guidance-collaborations.md#k-3-asking-what-applies-to-a-piece-of-work).

*Direction, as relayed* (the delegate's fuller afternoon response; see [Sources](#sources)): "Distinguish an established Charter from its operational
activation/consultation; current activation records may combine
responsibilities, but do not assume that this is the intended conceptual
identity." What a group has established and the arrangement through
which it is consulted during work are two things, R5 and R8 here. That
one record serves both today is evidence about the realisation, not the
meaning.

## Representing what is known

**Decided**
([rulings of 12 December 2026 on intellectual representation](../../context/architect-rulings-2026-12-12-intellectual-representation.md),
D5 to D10). The quoted words are the rulings'; the rest of each point is
this page's reading. Three things are kept visibly apart here: approved
direction, candidate mechanisms and compromises for a particular release.

**Approved direction.**

- **The things conditions refer to are declared by those who write the
  knowledge** (D5). "Support pack-declared facets and a domain-independent
  Charter grammar." A facet is a named aspect of the environment that an
  applicability condition may refer to, such as the kind of activity or
  the medium worked in. "Independently authored packs must be able to
  refer to shared facets without inadvertently assigning incompatible
  meanings to identical names", so a facet has an identity, and reuse and
  composition have stated meanings. "Charter must not require
  domain-specific implementation changes whenever a new intellectual
  domain is introduced": a publisher on book production adds its own
  facets without anyone changing the capability.
- **Applicability is general; a language is one case of it** (D6).
  "Generalise language applicability as a particular application of the
  broader applicability capability."
- **Considerations are optional, distinct and uninterpreted** (D7).
  "Support optional actor-interpretable considerations across relevant
  intellectual artefact kinds. Preserve meaningful distinctions, including
  enabling and resisting environmental forces, benefits, disadvantages,
  rationale, qualifications and alternatives. Do not require every
  artefact to populate every intellectual category. Charter makes this
  information available without interpreting its intellectual meaning or
  determining suitability."
- **What an author allows, and what an authority may grant, are two
  things** (D10). Three states of an author's allowances are kept
  distinct: "Unspecified allowances. Explicitly no declared allowances.
  Specified allowances." Authors are not required to declare. "Do not
  interpret the absence of author-declared allowances as establishing that
  no governing authority can authorise an exception. Artefact authorship
  and governance authority are distinct responsibilities, even where
  exercised by the same actor." And the representation is not to become
  "an unverifiable attestation of intellectual diligence": a filled-in
  category shows that something was written, not that it was thought
  through.

**Deferred, by decision.**

- **No deriving of forces** (D8). "Do not introduce automatic force
  derivation, implicit inference or automated suitability judgement in the
  immediate increment. Explicit deterministic relationships may be
  investigated subsequently where they provide meaningful utility." Until
  then an author's account of forces is given to the actor as written and
  is not related to stated facts.
- **No conditional steps and forms yet** (D9), while avoiding
  "unnecessarily restricting subsequent reuse of the applicability
  mechanism".

**Candidate mechanisms, not approved.** The grammar of conditions; how a
facet is identified and shared; how considerations are carried in an
artefact; how the existing language mechanism is replaced. "Require
compatibility and migration evidence before approving the concrete
replacement mechanism. Distinguish intentional behavioural changes from
representation migration."

**Two arrangements first accepted as transitional, and since revised.**
Both were accepted for a first increment on 12 December 2026 as "not the
intended permanent architecture". The Architect's revised rulings of the
same day withdraw that acceptance as a resting place. **Decided**
([the Architect's revised rulings of 12 December 2026](../../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md), sections 1 and 2): "do not deliberately retain known
conceptual inconsistencies merely to achieve a narrower release
increment."

- *The language mechanism converges now.* "Converge language applicability
  with the general environmental facet mechanism within the current
  constructive undertaking, before qualifying the coherent resulting
  capability. Supersede staging B as the intended qualification baseline."
  "Do not preserve the temporary language-specific mechanism for
  hypothetical backwards compatibility." What made it inconsistent with
  the ruling on adoption, as the design of the increment stated it:
  "Language is still a filter inside adoption, set by the activation's
  `languages` and not by the request. A language mismatch therefore makes
  an item not adopted (`language_filtered`), where a mismatch on any other
  facet leaves it adopted but inapplicable. A change of language between
  activities is followed only by changing the activation. Locked and
  floor items bypass the filter silently." The earlier arrangement, kept
  here as history: the first authorisation retained the mechanism
  temporarily, and the first afternoon sheet placed its convergence in a
  second increment. As specified since, relayed by the design of the
  increment and not read at source here: language is an ordinary facet,
  with no language filter in adoption.
- *The limit on overriding is to be investigated, not lived with.*
  "Investigate and reconcile the inapplicable-override limitation L22
  against the intended distinction between replacement and conditional
  applicability. Do not accept it indefinitely merely because it has been
  documented." The limit, as the design of the increment states it: "An
  override is decided at adoption, before the environment is considered.
  So an overriding item that is inapplicable to the current activity
  still hides the item it overrides, and no applicable guidance may
  remain on that point. The same holds for an enhancer that does not
  pertain, which still contributes its fragments, and for a floor item
  satisfied only by such an overrider." It had been accepted "as a
  bounded limitation, not ratified as the intended final semantics".
  A reconciliation is specified in the design of the increment, relayed
  and not read at source here, and it is a specification, not a ruling:
  "An overrider without conditions is a replacement: its target is hidden
  at adoption and never pertains. An overrider with conditions is a
  conditional specialisation: its target stays adopted, and is replaced
  only where the overrider is applicable. Where the overrider is
  inapplicable the target is judged on its own conditions, and where it
  is undetermined so is the target. Adoption still never depends on the
  environment."
- *What the first increment does with request information.* A
  contradiction is reported with both values, and the fact concerned
  counts as undetermined, so neither value wins and no intent is
  inferred. Unauthorised alteration is not detected in it, because no
  mechanism for protecting established information is approved.

D10 bears on [responsibilities](#responsibilities) R1 and R5: what an
author says a practice allows is part of the practice, and granting an
exception is an act of whoever governs. It does not settle where
normative force comes from, which remains open.

## Values, creeds and what may be calculated

**Decided** as direction for the domain's elaboration: Charter supports
selection with values, and "Values inform contextual judgement. They do
not automatically prohibit techniques"
([Charter domain](./charter-domain.md#values-and-creeds)). What follows is
**Candidate**, from the interim results of the strand recovering the
earlier design work on values and creeds. Several points in it are being
referred for a ruling and are marked.

### Creed and Charter

**Decided**
([direction of 14 December 2026, section 4](../../context/architect-direction-2026-12-14-cartographers-compass.md#4-creeds-values-and-intellectual-orientation)).
"A Creed expresses intellectual orientation. A Charter establishes
contextual operational governance. These are closely related concepts,
not synonyms." A Creed may express:

- "Beliefs and tenets."
- "Values, including AMMERSE-based contextual preferences."
- "Principles to which an organisation, project or other relevant
  constituency adheres."

"An organisation may retain a consistent Creed whilst establishing
different operational expectations for different repositories, products,
environments or undertakings."

```mermaid
flowchart TD
    subgraph CR["Creed: intellectual orientation"]
        BE["Beliefs and tenets"]
        VA["Values, with<br/>contextual preferences"]
        PR["Principles adhered to"]
    end
    OF["<b>Intellectual material on offer</b><br/>Paradigms, directives, tactics, patterns, procedures"]
    EST{{"Establishment<br/>by whoever may establish,<br/>once for each context"}}
    subgraph GOV["Charters: contextual operational governance"]
        C1["<b>A product under regulation</b><br/>More prescribed, less left to discretion"]
        C2["<b>An internal prototype</b><br/>Few obligations, wide discretion"]
    end

    CR -.->|"informs"| EST
    PR -.->|"makes discoverable"| OF
    OF -.->|"material proposed"| EST
    EST -->|"establishes"| C1
    EST -->|"establishes"| C2
```

*One Creed, two Charters. The Creed informs each establishment and
decides none of them: what is in force in a context is what was
established there. The two contexts are invented examples. The diagram
shows concepts and says nothing about where a Creed or a Charter is
kept, whether one is derived from or layered on another, or how many
levels there are; those are open.*

Three limits come with the direction. "Do not introduce a mandatory
value-scoring system, a fixed numerical allocation budget or an
automated judgement mechanism." "Attributed value-impact assessments may
inform situated decision-making. They do not replace it." And "the exact
composition, inheritance, revision, scope and representation mechanisms
remain open"
([referred](../../plans/open-decisions.md#creed-composition-and-contextual-inheritance)).

### Preferences, assessments and calculation

What follows predates that direction and is read with it.
The reach of the first limit is **Decided**
([closeout decisions of 14 December 2026](../../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#10-q10--cartographers-interpretations)):
"reject compulsory scoring or centralised judgement as prerequisites for
governance selection. Optional consumer-side decision support remains
legitimate." So numbers, an allocation or a calculation remain something
a holder may choose to use, on the consumer's side; none is a required
step of establishment, and none settles what suits.

**Four things are kept apart**, as the direction of 8 December 2026 asks:
a holder's *value preferences*; an artefact's *impact* on a value;
*interactions between values*; and *relationships between artefacts*. The
third is the least developed and is treated as research.

**A creed is one concept with several holders and two homes.** A creed is
a holder's formal statement of tenets. In the Sense-making meta model both
values and fundamental laws are reflected in it.

| Holder | Who states it | Where it lives |
|---|---|---|
| A profile | The author of the profile | With the profile, as offered content. The existing service calls it an "ethos" |
| A project or repository | Whoever holds authority for it | With what is established for that environment |
| An organisation | Whoever holds authority for it | With what is established for that environment |

Whether a profile's creed may carry numbers as well as tenets is for a
ruling.

**Values and tenets are complementary** (**Decided**, [the Architect's clarification of 12 December 2026 on AI-assisted establishment, values and Creeds](../../context/architect-clarification-2026-12-12-ai-assisted-establishment.md),
section [4](../../context/architect-clarification-2026-12-12-ai-assisted-establishment.md#4-values-and-tenets--v-a)). "Do not interpret the introduction of tenets as a replacement
for value preferences."

| | Expresses |
|---|---|
| Values | "what matters" |
| Value preferences | "relative importance or directional preference" |
| Tenets | "beliefs and positions to which an actor subscribes" |
| Principles | "foundational guidance for reasoning and behaviour" |
| Environmental forces | What "influence the applicability and suitability of particular approaches" |

"Numerical assessments can support deterministic calculations and
comparison. They must not be mistaken for a complete representation of a
Creed." A holder may also say "what an actor is willing to deprioritise
under particular circumstances". No representation follows from this:
the clarification ratifies none.

**Four states of a preference are distinct** (**Decided**, same
clarification, section [5](../../context/architect-clarification-2026-12-12-ai-assisted-establishment.md#5-trade-offs-and-acquiescence)). "Unknown, neutral, conflicting and
deliberately unexpressed preferences are meaningfully distinct. Do not
infer agreement from the absence of an objection." And a creed is not
measured by its length: "tenet coverage must not incentivise the
production of platitudes merely to populate a Creed. A sparse but
considered Creed may be more informative than a comprehensive collection
of agreeable statements."

**Values and fundamental laws are different in kind.** A value is held,
learned and may be preferred more or less. A law is discovered and holds
whatever anyone prefers. A tenet may reflect either. Laws take no
preference and are never weighed.

**An impact is an author's or an assessor's statement**, with its
provenance. It may hold only under a stated condition. No entry means
*unknown*; an explicit zero means *neutral*. The two are not the same.

**Relationships between artefacts** are stated, never derived. Two
artefacts may be in *tension*, may *support* one another, or may
*exclude* one another. A tension warns and never refuses. What an
exclusion does depends on whose it is:

**Decided** ([the Architect's revised rulings of 12 December 2026](../../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md#4-values-creeds-and-principles), section 4, V-B). "Intellectual incompatibility,
organisational preference and established binding exclusion are distinct.
Refusal requires a legitimately established binding constraint applicable
to the attempted composition, not merely an attributed statement." So an
author's statement that two things do not go together is information; an
organisation's preference against combining them is a preference; and
only an exclusion that was established as binding, and that pertains to
this composition, refuses it.

**What may be calculated.** This bounds what the deterministic service
calculates. It does not bound a consumer: recommending "suitable
intellectual material and candidate compositions" is an intended
capability of an interviewing agent (**Decided**, same
clarification, sections [1](../../context/architect-clarification-2026-12-12-ai-assisted-establishment.md#1-immediate-correction-of-interpretation) and [2](../../context/architect-clarification-2026-12-12-ai-assisted-establishment.md#2-intended-incremental-interview)). A calculation by the service is
information for an actor's assessment, and not a recommendation, when
all four hold:

1. it is a function of declared inputs only, by a published formula;
2. its result carries its inputs and their rationales;
3. it never fills in an unknown, derives a relationship, breaks a tie or
   applies a threshold the actor did not state;
4. nothing is put in force, and nothing is ordered by default, because of
   it.

| | Examples |
|---|---|
| **Within the boundary** | For a proposed selection, per value: what enables it, what deters it, what is neutral, what is unknown, with reasons. Whether stated impacts point the same way as stated preferences. Findings of exclusion, tension and support. Whether what binds is still met. Which compositions satisfy constraints the actor stated. Which candidates no other candidate beats on every value |
| **Needs the actor to ask for it** | Ordering candidates by a single score. Permissible only as "sort by the formula and weights I state" |
| **Outside it** | Inferring an impact. Deriving a tension from impacts. Judging suitability |

**A creed is not a set of numbers** (*direction, as relayed*; the
delegate's working meaning).
A creed is a "formal statement of beliefs or tenets, distinct from a
numerical preference vector". Values, creeds and their calculations
"remain prospective capabilities, not delivered functionality", and
values are not "a prerequisite for all composition". "Distinguish unknown
from neutral, alignment from permission, and recommendation from
authorisation."

**A requester's strictness is not a value preference.** How closely a
person asking for work wants a form followed is a statement about
adherence, bounded by what binds. A value preference says what is
worthwhile. The two may be stated in the same way, with a scope, a holder
and a reason, and they have different subjects and different effects.
Where strictness belongs is part of the open matter on normative force.

**An effective preference may be shown, narrowly** (**Decided**,
[the Architect's revised rulings of 12 December 2026](../../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md#4-values-creeds-and-principles), section 4, V-D). "Specificity may determine an effective preference
for a narrowly defined display or calculation policy, provided provenance
and tensions remain intelligible. This does not constitute universal
governance precedence or permission to override obligations." A more
specific preference may stand for the less specific one when something is
displayed or calculated. It is not a rule of precedence between
expectations, and
[neither "most specific wins" nor "most restrictive wins" is universal](./contextual-governance.md#establishing-what-applies).

**Values are optional.** An environment may establish ways of working
with no values declared. Declaring them informs establishment and work;
it is never a precondition of either.

## Responsibilities

**Candidate.** Eight logical responsibilities. None is assumed to be a
service, a repository or a component; one party may carry several, and
each can be done with no software. They do not replace the ten
[responsibilities of the logical architecture](../logical-architecture.md#the-responsibilities),
and they do not all elaborate *establishing what applies*: the
[mapping below](#how-these-relate-to-the-logical-architecture) says which
do, and which are acts of an actor that is not among the ten.

| | Responsibility | Decides | Authority for | Does not own | With no software |
|---|---|---|---|---|---|
| R1 | **Authoring and maintaining** ways of working | What a practice says; its rationale; the benefit intended; the circumstances and forces it is written for and against; alternatives; when it is revised or retired | The content, its revisions, and where it came from | Whether anyone adopts it. Its force anywhere | A handbook and its editor |
| R2 | **Representing and offering** | The form, and what a publisher states for material to be offered | That a given revision was offered, and by whom | The meaning of the kinds and relations, which is the Charter domain's. The material | A shelf of handbooks with a catalogue card each |
| R3 | **Discovering and assessing** what is offered | Nothing; it is a reader's act of judgement | Nothing | Selection | Browsing the shelf |
| R4 | **Selecting and composing** | Which ways of working to propose for an environment, and why; which relationships to add between material from different authors | The proposal, and the relationships the composer added | Putting anything in force. The relationships authors stated | A draft staff handbook, circulated, with cross-references between the manuals it draws on |
| R5 | **Adopting** (putting in force) | That a selection is in force for an environment; the force of each item there; what may relax it; which revision is taken up and when | What is in force where, with the decision and its stated basis | Who holds the authority: the organisational domain locates that | The director signs the handbook into effect from Monday |
| R6 | **Resolving** what pertains | Nothing about the work. How established items combine, by stated rules | The answer for the stated circumstances, and its reference | Content. Force. Suitability. Compliance. Enforcement | Someone who knows the handbook says which chapters concern you |
| R7 | **Keeping history intelligible** | Nothing | Three things with three keepers: see [information ownership](#information-ownership) | Judging past work | Old editions in the archive; the minute book; the job file |
| R8 | **Using** what applies during work | How to do the work; what suits; whether to report a deviation; when to ask again | Its own account of what it asked, was told and did | The answer. Any copy that competes with it | A worker who asks, weighs, acts and says honestly what they did |

R3, R4 and R8 are judgement. R5 is authorised decision. R6 is the only one
that is purely deterministic. R1 is knowledge work, and R2 and R7 are
keeping.

### How these relate to the logical architecture

**Candidate.** Read against the ten responsibilities of the
[logical architecture](../logical-architecture.md#the-responsibilities):

| | Eight responsibilities here | The logical architecture's ten |
|---|---|---|
| R1 | Authoring and maintaining | Not among the ten. An author's work; what it produces is what *Establishing what applies* draws on |
| R2 | Representing and offering | Not among the ten. A publisher's work, the offering that *Establishing what applies* draws on |
| R3 | Discovering and assessing | Not among the ten. A reader's act of judgement |
| R4 | Selecting and composing | Not among the ten. An actor's act of judgement; the proposal puts nothing in force |
| R5 | Adopting (putting in force) | Not among the ten. An authorised decision by whoever may decide, located by *Establishing who may decide*; what is in force is then drawn on by *Establishing what applies* |
| R6 | Resolving what pertains | *Establishing what applies* |
| R7 | Keeping history intelligible | In part *Operational record*; in part *Establishing what applies*, for its references. The other keepers are on [information ownership](#information-ownership) |
| R8 | Using what applies during work | *Performing work*; *Coordinating work* where the asker is a coordinator |

R5 is named *Adopting* so that it is not read as the logical architecture's
*Establishing what applies*, which is R6.

**The tool that uses material need not own or publish it** (**Decided**,
direction of 12 December, part 3). R1 and R2 are therefore not tied to R8:
a recipe followed by one coordinating tool may be written and published by
anyone. Who authors, publishes and may carry over such workflow artefacts
is
[open](../../plans/open-decisions.md#charter-matters-left-open-on-12-december-2026).

## Capability map

**Candidate.** What must be possible, by whom it is needed, and of which
kind it is. The last column relates each to the
[capability view](./capabilities-and-realisations.md#capabilities), which
this map elaborates and does not renumber. A capability need not mean
software.

| Capability | Needed by | Kind | Capability view |
|---|---|---|---|
| Write a practice so that it can be understood alone: what, why, for which circumstances, with which forces for and against, at what cost, instead of what | Authors | Knowledge | UCap-18, for recipes |
| Record where a practice came from and what it replaced | Authors; later readers | Keeping | — |
| Offer a revision of material, identifiably | Publishers | Keeping | — |
| Find and read what is offered, with nothing but the material | Anyone | Judgement, on knowledge | UCap-03 |
| See what a proposed selection would bring into force, what it requires and which stated tensions it contains | Whoever selects | Deterministic | UCap-03 |
| Declare values and creeds, and see stated relationships between them and what is offered | Whoever holds them; whoever selects | Fact; deterministic calculation | — |
| Put a selection in force, stating each item's force and the basis of one's authority | Whoever may establish | Authorised decision | UCap-03 |
| Say what is in force for an environment, and under whose decision | Anyone | Deterministic | UCap-03 |
| Say what pertains to stated circumstances, each item with source, force and its author's account, or say that it cannot be determined | Coordinators; performers; anyone | Deterministic | UCap-03 |
| Surface two binding expectations that cannot both be met | Coordinators; performers | Deterministic to find; judgement and authority to settle | UCap-03 |
| Put what pertains into the form a performer takes | Performers | Deterministic | [Delivering guidance](../logical-architecture.md#the-responsibilities) |
| Take up, hold or schedule a new revision, by decision | Whoever may establish | Authorised decision | — |
| Say what changed, and whose decision it was | Those affected | Deterministic | — |
| Say what a kept reference named, or that it can no longer be said | Later readers | Keeping | UCap-03, "stays knowable in proportion" |
| Weigh what pertains against the circumstances and choose | Performers; coordinators | Judgement | — |
| Relax or waive what binds, for a case | Whoever made it binding | Authorised decision | — |

How an applicable environment is represented, and which conditions are
explicit enough to evaluate, is being designed separately; this map says
only that both kinds of information exist: conditions a mechanism can
evaluate, and an account that supports an actor's judgement.

## Information ownership

**Candidate.** One authority per fact, with author, keeper and witness
told apart as on
[information ownership](./information-ownership.md#author-holder-keeper-witness).

| Fact | Author | Keeper | Witness | A copy elsewhere is |
|---|---|---|---|---|
| What a practice says at a revision, with its author's account of circumstances, forces, benefits and costs | Its author | Wherever its publisher keeps it | The revision's identity | A derived representation |
| Where a practice came from, and what it replaced | Its author | With the practice | — | — |
| That a revision was offered | The publisher | The offering | The published revision | — |
| Declared values and creeds | Whoever holds them | With what is established for that environment | — | Derived |
| A proposed selection | Whoever selects | Whoever holds the draft | None; it binds no one | A draft |
| A relationship between two pieces of material | Its author if stated in the material; whoever composes if added afterwards. The two are told apart | With the material, or with what is established | — | Derived |
| What is in force for an environment, with each item's force | Whoever holds authority to establish | The record of what is established | That record's revision | Derived. It names its revision and claims no currency (**Decided**: a local copy never competes) |
| The basis of an establishment | The same authority holder, as their statement | With what is established | The organisational domain, if asked | — |
| The circumstances of a piece of work | The actor who states them | The record of the work | — | — |
| What pertains to those circumstances | Resolution, derived from the facts above | No one need keep it | It can be derived again from what its reference names | — |
| The reference to that answer | Resolution | The record of the work: with the attempt, and with any acceptance | The reference, if it still resolves | — |
| What the actor judged suitable, and why | The actor | The record of the work, in proportion | — | — |
| What was done, and any deviation | The performer | The record of the work | The work's results | — |

Two rules follow. The answer is derived and only its reference is kept, by
whoever keeps the work's record. And a consumer never becomes the keeper
of what is in force.

## Authoring by synthesis, reviewable change, and revisions

**Decided** ([the Architect's revised rulings of 12 December 2026](../../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md), section 6: N1, N2 and N3, in their refined
wording, which supersedes that of the earlier sheet).

- **Synthesis is authoring, and serves learning.** "Preserve and broaden
  synthesis as an intellectual authoring capability supporting
  organisational learning. Organisational and project packs are possible
  outputs." Drawing an organisation's own knowledge out of what it does is
  part of R1, and its result is knowledge with an author like any other.
- **Changes to what is established can be reviewed and attributed.**
  "Preserve reviewable and attributable governance changes, including the
  Git-based PR-review journey. Distinguish proposals, established
  governance and historical evidence. A committed export is a promising
  realisation, not a universal domain requirement." A proposal, what is
  established and the record of what was established earlier are three
  things; this is the reading R4, R5 and R7 already give.
- **Four things about a revision are distinct.** "Distinguish availability
  of offering revisions, authorised adoption of revisions, operational use
  of established governance and preservation of historical evidence.
  Deployment-level availability control and consumer-level revision
  adoption are complementary responsibilities." That a revision can be
  had, that someone with authority took it up, that work is done under
  it, and that what applied earlier can still be known, are R2, R5, R8
  and R7 in turn. Suitable realisations and how long things are kept are
  to be investigated.
  *Direction, as relayed* (the delegate's fuller afternoon response; see [Sources](#sources)): publication is not
  adoption. "Publication of a third edition does not by itself mean an
  organisation adopted it in place of its second edition. Explicitly
  established live-update policies may legitimately choose that
  behaviour; the architecture must not silently equate publication with
  adoption in every case." And "A pin that silently ceases to hold is
  not a pin."

## Fidelity when knowledge is reorganised

**Candidate**, proposed from the review of an existing collection.
Written knowledge is moved, split, merged and re-expressed over time.
Three kinds of fidelity vary independently, and a successful move of
files establishes only the first.

| Fidelity | Is kept when | An example of losing it |
|---|---|---|
| **Artefact** | The artefact, or a declared successor, persists and can be found. | A practice disappears with no record of where it went. |
| **Semantic** | What it asks, its scope, its conditions and its rationale survive. | A check written for architectural changes comes to apply "to small additions too". |
| **Expressive** | Its register and form survive: may, should or must; a question for reflection or a gate; its examples and voice. | "If five boxes cannot be checked, pause and reassess" becomes "proceed only if five of seven apply". |

The examples are one practice against over-building, traced through two
reorganisations: its artefact was retired with a successor, its scope
widened, and a prompt for reflection became a gate. Expressive fidelity
bears on normative force: a change of register can turn advice into what
reads as an obligation without anyone having decided it.

## Example

A publisher commissions a book on moving a bank's systems from COBOL to
Java. The house has an editorial handbook, a libel policy and a way of
taking a manuscript to print. The author's team has its own practices for
reading old code and for writing new.

- *Knowledge and offerings.* The handbook, the policy, the manuscript
  recipe and the team's coding practices are four collections by four
  authors. None was written for this book.
- *Establishment.* The publishing director put the handbook and the libel
  policy in force for every title, and the policy binds. The team lead
  adopted the coding practices for the worked examples, as advice.
- *Adoption and applicability.* The house and the team adopted all of this
  once. While old COBOL is read, the guidance for reading legacy code
  pertains. While the new Java listing is written, the Java guidance
  does. While chapter 4 is drafted, the editorial guidance does, and
  neither of the others. Nothing was re-established in between: the
  activity changed, and with it what pertains. Each of the three remains
  adopted throughout (**Decided**: adoption and operational applicability
  are separate).
- *Inapplicable is not exempt.* The libel policy's rule on naming living
  people does not pertain to a chapter that names nobody. Nobody waived
  it; it is outside its own scope there. If chapter 7 names the bank's
  former director, it pertains, and leaving the name in without the
  director's clearance would need an exception from the publishing
  director, or be a circumvention.
- *Suitability.* The handbook advises short chapters. Chapter 4 explains
  one long migration and reads worse cut in two. Whether to keep it whole
  is the editor's judgement; the handbook can say what short chapters are
  for and when they do not serve.
- *Force.* The author would like to name the bank. The libel policy binds
  whatever the author prefers; only the director may relax it.
- *Cannot be determined.* A practice for "safety-critical code" may or may
  not pertain to listings in a book. Nothing stated settles it. It goes to
  the editor with what its author wrote, undecided.

The scenario is the representative mixed-domain collaboration named in
the direction of 12 December 2026. It has not been carried out.

## Open

- **The semantic contracts** by which these responsibilities collaborate
  are proposed on [collaborations around ways of working](./guidance-collaborations.md)
  and are open with the Architect.
- **Normative character.** The direction is endorsed: five concerns, with
  force established by whoever adopts. How each is represented, outcome
  against procedural obligations included, and what a requester may say
  about strictness: open.
- **Principle.** That it is a first-class intellectual concept is
  decided (14 December 2026). Its technical representation, how a
  locally stated principle and an independent one are identified as the
  same, and the relationship vocabulary: open. How an adopter's
  relationships are layered, authorised and persisted: open.
- **Creed and Charter.** That they are distinct is decided. How a Creed
  is composed, inherited, revised and scoped, and how value-impact
  assessments are represented and attributed: open.
- **Workflow artefacts**: who authors and publishes a tool's recipes and
  their configuration, and whether they carry over between tools: open.
- **How an applicable environment is represented**, and how established
  information is protected from unauthorised alteration: in design
  elsewhere. The direction is decided, and so is converging the
  language mechanism within the current undertaking; no further
  mechanism is.
- **Values and creeds**: two points are decided (what refuses a
  composition, and a narrow effective preference). Two remain open and
  await a revised conceptual assessment: "Do not prematurely settle
  representation." The first (V-A in the rulings) is the shape of a
  creed: whether it holds tenets only, with value preferences as separate
  statements by the same holder, and whether a profile carries numbers.
  The second (V-C) is where judgements about values are kept: as
  attributed assessment statements, with an author's considerations as
  their prose. The mapping of these labels is as the dispatching session
  relayed it from the values strand's referral.
- All are on the
  [worklist](../../plans/open-decisions.md#charter-matters-left-open-on-12-december-2026).

## Sources

- [Dispatch of 14 December 2026, "Charter's conceptual centre"](../../context/architect-direction-2026-12-14-cartographers-compass.md#supplement-3-charters-conceptual-centre):
  the four concerns (section 2) and the four
  acts on material (section 4, a candidate).
- [Direction of 14 December 2026](../../context/architect-direction-2026-12-14-cartographers-compass.md),
  sections 3 to 8: Principle as a first-class concept and the five
  concepts kept apart; Creed and Charter; the establishment interview;
  discovery and the six things from discoverability to binding
  obligation; relationships apart from governance; prescription and
  discretion. All are **Decided** on the Architect's confirmation of the record;
  the worked scenario of section 6 and the counterexample of section 8
  are illustrations of it.
- Evidence on the representation of principles: `open-kitty/spec-kitty-charter`
  at `0d08a187a71093e9760aeee81e12eaf6552f7d51`, read by a research
  agent of the session that prepared this revision. Pull request 762 was
  read from git (head `c97ad35ccbba2a45756a6fd6902d5a18f0871798`, merged
  as `ac031396d8b187ff80794914e1bbf4aee7ddf17f`); its title, description
  and comments on GitHub were not readable from that session.
- [Direction of 12 December 2026](../../context/architect-direction-2026-12-12-sense-making-and-charter-boundary.md):
  the deterministic boundary, the seven distinctions, environmental forces
  as the term, independent deployment, and that a consuming tool need not
  own what it consumes.
- The Architect's
  [Sense-making meta model](../../context/sense-making-meta-model.md), and
  the derived assessment model kept there as a candidate.
- [The commission of 12 December 2026 for extending the reference](../../context/architect-direction-2026-12-12-operation-enlightened-kitty.md#7-e5--wayfinder-architectural-evolution)
  (Operation Enlightened Kitty, strand E5): the six concerns and the
  artefacts asked for.
- The three kinds of fidelity and their example: the review of Open Packs
  content by strand E3 of the same commission
  (`open-kitty/open-packs`, branch
  `claude/open-packs-content-review` at `f6ed0b7`), relayed by that
  session and not read at source here.
- Values, creeds and what may be calculated: interim results of strand E4
  of the same commission, given as recommendations with their own marks
  of what is documented and what is interpretation; relayed by that
  session on 12 December 2026. Its record is to be on
  `open-kitty/spec-kitty-charter`, branch `claude/e4-values-creeds` at
  `8794627`, `docs/plans/engineering-notes/e4-values-and-creeds-2026-12-12.md`,
  not read here; its section 9 lists nine decisions it refers. It cites the Architect's direction of 8 December 2026 for
  the four things kept apart.
- [The Architect's authorisation of 12 December 2026 to construct the
  first applicable-environment increment](../../context/architect-authorisation-2026-12-12-enlightened-kitty-i1.md), sections 2, 4 and 5.
- [The Architect's rulings of 12 December 2026 on intellectual
  representation](../../context/architect-rulings-2026-12-12-intellectual-representation.md), D5 to D10.
- [The Architect's rulings of 12 December 2026 on applicable-environment
  semantics](../../context/architect-rulings-2026-12-12-applicable-environment-semantics.md), D1 to D4.
- The two transitional arrangements as stated, and what the first
  increment does with request information: the specification by strand
  E1 of the same commission (`open-kitty/spec-kitty-charter`, branch
  `claude/e1-applicable-environments` at `24ec4c3`, and as revised at
  `b1adb45`, sections 3.1 and 3.2, `i1-specification.md`), quoted as
  that session relayed it and not read at source here. The convergence item is Charter issue 712.
- [The Architect's clarification of 12 December 2026, "Architectural
  clarification — AI-assisted establishment, values and Creeds"](../../context/architect-clarification-2026-12-12-ai-assisted-establishment.md), for the
  statements marked with it. Headed "From: Architect, with" the
  Architect's delegate, addressed to the dispatching session and two
  design strands, and given by the Architect directly in the conversation
  of the session that prepared this page. Its own limit: it "establishes
  the responsibility boundary and intended capabilities. It does not
  prematurely ratify unexamined technical representations or calculation
  policies." The linked page is its source record.
- [The Architect's revised rulings of 12 December 2026 on the afternoon
  decision sheet and the journey analysis](../../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md),
  for the statements marked with them. They supersede the
  [earlier afternoon decision sheet](../../context/architect-rulings-2026-12-12-afternoon-decision-sheet.md)
  where the two differ, "notably A1, N1–N3"; the earlier record is cited
  here only as history.
- [The Architect's rulings of 12 December 2026 on the afternoon decision
  sheet](../../context/architect-rulings-2026-12-12-afternoon-decision-sheet.md), for the statements marked with them: section A
  (A1, A2), section B (B1, B3), section C (V-B, V-D), section E (E-D4,
  N1, N2) and the general direction. Prepared by the Architect's delegate
  as proposed rulings and given by the Architect.
- [The design transfer of 12 December 2026 by the Architect's delegate](../../context/design-transfer-2026-12-12-knowledge-composition-and-delegated-judgement.md),
  "Charter: knowledge, composition and delegated judgement", for
  everything marked *Architect-endorsed direction, relayed* or
  *direction, as relayed*. Its own status: "Architect-endorsed conceptual
  direction and design investigation input. Not an implementation
  specification". Its
  [provenance section](../../context/design-transfer-2026-12-12-knowledge-composition-and-delegated-judgement.md#11-provenance-and-status)
  names what the Architect endorsed: the distinction of philosophy,
  practice and procedure, the guidance on avoiding and adapting, the
  normative distinctions, open composition, Principle as a concept and
  the definition of Paradigm. The wording, diagrams and examples are the
  delegate's.
- The fuller afternoon response of 12 December 2026 by the Architect's
  delegate, "Architectural response — Afternoon decision sheet and E7
  journey analysis", for the statements marked *direction, as relayed*
  with it. Its own status: "Consolidated proposed rulings for the
  Architect to relay". The Architect's rulings are the record above;
  this fuller text is the delegate's and is not a ruling. Recorded
  verbatim by the dispatching session on its working branch (wayfinder
  `claude/confident-sagan-5q30br` at `fc97a0b`,
  `dispatch/2026-12-12-[designation]-architectural-response-afternoon-full.md`) and
  read there; the rulings themselves were recorded on the same branch
  at `1cec262`.
- Two debriefs of 12 December 2026 by the Architect's delegate, conveying
  the Architect's clarification of that day, for everything marked
  *direction, as relayed*:
  ["Capability before integration"](../../context/design-debrief-2026-12-12-capability-before-integration.md) and
  ["Recover the purpose"](../../context/operational-debrief-2026-12-12-recover-the-purpose.md). They are the delegate's
  wording; the Architect's own words are not in them.
- [Charter domain](./charter-domain.md) and
  [contextual governance](./contextual-governance.md): the Decided
  statements this page builds on.
- The design preparation this page is drawn from, kept as research and
  not as guidance:
  [Wayfarer](https://github.com/open-kitty/wayfinder/blob/e16f726/docs/research/wayfarer-charter-open-packs/README.md) (evidence on a working branch, at `e16f726`),
  pages 5 and 9 and section F.2. That branch is not merged.
