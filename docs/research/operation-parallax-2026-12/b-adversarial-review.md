---
title: "Operation Parallax, commission B: a high-scrutiny review of the intended architecture"
description: "An adversarial review of the intended architecture at c390458 and of the direction of 14 December 2026: findings, alternatives and roadmap consequences. Advice only."
doc_status: draft
updated: 2026-12-14T00:00:00Z
type: Context
kind: Reference
tags: [research, review, parallax, charter, principle, creed, authority, events, coordination, ocdd, roadmap]
audience:
  - profile: architect
    guidance_text: Read the assessment, then the three tables near the end - recommendations, decisions for you, and roadmap consequences. Each finding says what kind of thing it is and what would change if you accepted it.
  - profile: kitty-maintainer
    guidance_text: Sections 3 and 6 hold what was read in Charter and Open Packs at pinned commits. It is evidence about the realisation, not intended architecture.
related:
  - research
  - plans/roadmap
  - plans/open-decisions
  - architecture/domain/charter-domain
  - architecture/domain/knowledge-establishment-and-guidance
  - architecture/domain/contextual-governance
  - architecture/domain/organisational-domain
  - architecture/domain/decisions-and-operational-history
  - context/sense-making-meta-model
  - context/methodology
  - context/architect-rulings-2026-12-14-roadmap-and-integration
---

# Operation Parallax, commission B: a high-scrutiny review of the intended architecture

This page is the report of commission B of Operation Parallax, given on
14 December 2026 by the dispatching session of the architectural stack
for the Architect and [the Architect's delegate]. The commission asked
for a constructive adversarial review of Wayfinder's own intended
architecture: whether it is coherent, useful, intelligible and
proportionate to the problems it means to solve, with the reasoning
challenged and not only the divergence of implementations.

It is evidence and advice. Nothing in it is an architectural decision,
nothing is approved, and no page of the reference is changed by it. Where
it disagrees with established direction it proposes an explicit
amendment and says so.

> [!NOTE]
> **How to read a finding.** Each finding names its kind, because the
> commission asked that five things be kept apart: an *actual
> contradiction* between two statements; an *unresolved question*; an
> *alternative reading* of something that is not wrong as it stands; a
> *practical limitation*; and an *implementation divergence*, where what
> exists differs from what is intended. A sixth mark, *holds*, is used
> where a hypothesis was examined and the architecture stood up.
> Statements about Charter and Open Packs are evidence at the commits in
> [section 2](#2-what-was-read-and-at-which-revisions), not intended
> architecture.

## 1. Assessment

**The core of the architecture is sound, and it is smaller than the
reference that describes it.** Six ideas carry almost all the weight,
and each survived the scenarios this review put to it:

1. Offering, selection and what is in force are three things, and
   adopting something is not the same as it pertaining to an activity.
2. Applicability can be evaluated; suitability is judged; force is
   established by someone entitled to. A deterministic library serves
   the first and third and leaves the second to actors.
3. Authority is held, not produced: permission, competence, assignment,
   a label and a record confer none of it.
4. A pursuit keeps its identity whatever coordinates it, and small work
   stays small.
5. A record of what happened is evidence about the past. It grants
   nothing and it does not establish the present.
6. A responsibility moves by capability, with its callers, and the
   mechanism it replaces is retired.

The realisation agrees with the second and third more closely than the
review expected. At the pinned commit the Charter service holds no
waiver, approver, approval routing or decider, says of applicability
that "Charter emits no permission", and passes an author's force through
"as authored" while judging "no outcome". The boundary the Architect
ratified on 14 December is already the service's own position.

**The significant weaknesses are four.**

- **The words for the central acts are unstable.** "Establish" is used
  for an authorised act and for finding something out; "adopt",
  "activate", "select", "compose" and "put in force" overlap; and at
  least five three-way answers name their third value differently. This
  is the largest avoidable cost to a reader, and it produced one of the
  open decisions ([finding 10](#finding-10-one-verb-per-act-and-one-name-for-not-known)).
- **Where force comes from is said three ways.** The direction says the
  adopter establishes it. Open Packs says the author supplies a default
  and the adopting charter decides. The service serves the author's
  token and gives the adopter no way to change it. Fifty of 63
  directives carry `required` as that default
  ([finding 5](#finding-5-force-is-said-three-ways-and-the-middle-level-is-missing)).
- **Adoption still travels along relationships.** Eleven of twelve
  paradigms `requires` other material, a cascade follows six relations,
  and the path by which an item came into force is not kept. This is the
  mechanism behind the failures the direction describes in prose
  ([finding 4](#finding-4-relationships-need-consequences-not-more-names)).
- **The reference grows faster than the things it describes.** Sixteen
  days produced about 103,000 words of canonical pages, 242 glossary
  rows and twelve identifier series, while the direction check found
  that no responsibility had moved and that what stood in the way was a
  missing owner and a missing baseline
  ([finding 20](#finding-20-the-cost-of-the-reference)).

**One item bears on the next integration increment**: how an unreadable
pack is reported on an offering read
([section 9](#9-roadmap-consequences-for-commission-c)). Everything else
in this review can follow the increments or stay open.

## 2. What was read, and at which revisions

| Source | Revision | How |
|---|---|---|
| Wayfinder `main` | `c390458e21f4` (pull requests 49 and 50 merged) | Read directly: the domain pages on Charter, knowledge and guidance, contextual governance, the organisational domain, history and decisions, undertakings, strategic coordination; the logical responsibilities; assurance; the methodology; the Sense-making meta model; the roadmap; the rulings of 14 December; the worklist in part; the glossary in part |
| The commission of Operation Cartographer's Compass and its two supplements | Wayfinder branch `claude/cartographers-compass` at `e698d2a`, `docs/context/architect-direction-2026-12-14-cartographers-compass.md` | Read in full, after this review's own findings were formed. Of that branch's draft pages only the headings and recommendations of its eleven referrals were read |
| Charter pull request 762, the Open Book discussion package | head `c97ad35ccbba`, merge base `2f2e178fe164` | Read in full, by git |
| Charter `main` | `0d08a187a710` (14 December, 11:56 UTC) | Eight questions put to a sub-reader with a neutral brief; every passage quoted on this page re-read here at source |
| Open Packs `main` | `fbc03a45e9cb` (13 December, 22:11 UTC) | Eight questions put to a second sub-reader; six of its answers re-run here at source ([limits](#10-limits)) |

Not read: the Events repository; Core; Charter issue 768 and any
discussion on pull request 762 (this session could reach Charter by git
only); commission A's reference; the findings of [the Architect's
delegate]'s laboratory. The last two were left unread on purpose until
this page was written, as the commission asked, and have not been
compared since. [Section 10](#10-limits) says what follows from that.

Counts about the reference were made in the repository and can be
repeated: words with `wc -w` over `docs/architecture` and the glossary;
identifiers with `grep -rhoE` for each series; glossary rows with
`grep -cE '^\| \*\*'`.

## 3. The intellectual model

### Finding 1. Principle is worth having, for one demonstrated reason

*Unresolved question, with a missing distinction.*

The direction of 14 December makes Principle a first-class concept that
can be "directly adopted into established governance without requiring
the adoption of an associated directive, procedure, tactic or paradigm",
and keeps local expression legitimate.

**What it is good for.** One use is demonstrated and one is plausible.

- *Purpose survives where a practice does not pertain.* Test-first
  development is now scoped in Open Packs to source code and machine
  output, so it is inapplicable to a chapter of prose. Without a
  principle that pertains to both, the answer for the chapter is silent,
  and an actor may conclude that nothing was meant. With one, the actor
  is told what the practice was for and finds another realisation. This
  is the case the reference already tells as S-7.
- *A way in.* A principle someone holds is a place to start looking for
  practices, with no adoption implied.

**What is not yet said.** What does adopting a principle put in force?
Three answers are possible: it informs; it binds an outcome and leaves
the means; it brings related practices. The direction excludes the third
("Adherence to a principle does not automatically adopt every practice
that supports it") and does not choose between the first two. The second
is legitimate and is what principle-oriented governance means. But a
principle adopted as binding is then hard to tell from an outcome
obligation, and at consultation the kind does little work: what an actor
needs of each item is its force, whether it binds an outcome or a
manner, and whose statement that is.

**A distinction the content forces.** Open Packs holds 400 entries in a
field named `principles`: 71 on twelve paradigms and 329 on 41
styleguides. The paradigm entries are propositions ("The model is the
product", "Protect change"). The styleguide entries are mostly
conventions of a language or a medium ("Naming conventions", "f-strings
only", "Tables have headers"); the schema requires at least one on every
styleguide. They are not principles in the direction's sense, and
promoting them would create several hundred identities that nobody would
adopt. The direction's "do not require compulsory extraction" protects
against this; the reference should also say that the two share a word
and not a meaning.

**The identity problem is smaller than it looks.** Of 396 distinct
names, three recur, all in language conventions ("Quad-A test
structure"). The package's examples of one idea in several packs are
worded differently each time, so no identifier would have joined them.
Equivalence across publishers is therefore something an adopter asserts
when composing, which the reference already treats as a first-class act,
and not something a registry could have known.

**Alternative, and what it would change.** Keep Principle first-class as
decided, with three economies stated beside it:

1. A principle is identified where it is published. Sameness across
   publishers is a relationship a composer adds, attributed to them.
   No shared registry, and no agreement between packs, is needed.
2. A principle takes the force its adopter states, like any item, and
   brings nothing with it.
3. A styleguide's stated conventions are local expression and are not
   candidates for extraction.

Accepted, this leaves the first-class kind to be introduced when a
consumer needs one, removes the need to settle identity now, and makes
option 1 of the package an interim citation convention, as the Compass
draft also recommends. *No decision is needed before any increment on
the roadmap*: the answer contract already carries kinds without knowing
them.

### Finding 2. Dropping Axiom is economical, and it protects something

*Holds, with one consequence to carry through.*

The first supplement removes Axiom as a separate concept of the Charter
domain model. Three things support it.

- **It was never the Architect's term.** The glossary records that
  "Permissibility, Competence and Axiom are the delegate's terms and are
  not among" those the Architect endorsed on 12 December.
- **Charter could do nothing with it.** No resolution, adoption or
  calculation would differ for an axiom, except to exempt it from being
  weighed. That exemption is the danger: a kind that means "this holds
  regardless" would let an author place a statement beyond an adopter's
  choice by classifying it. The direction already says that "An author's
  strong conviction does not itself establish governance authority over
  consumers."
- **Charter cannot know.** Whether a proposition is discovered or chosen
  is an epistemic claim by whoever states it.

A rule that keeps what matters and costs nothing: **Charter holds
statements, not truths.** Every proposition in it is someone's, and
whether it reflects a law or a preference is part of what its holder
says of it, as a tenet "states its basis".

*What would be lost* is small: the model's difference between what is
held and what holds regardless. It stays in the Sense-making meta model,
which is unchanged, and in an author's or holder's own account.

*To carry through.* One Candidate passage on the knowledge page says
that laws "take no preference and are never weighed", which describes a
behaviour Charter could only have if it could tell a law from a
principle. The roadmap's sentence "principles and axioms are distinct"
is true of the model and no longer of Charter's concepts. And the model
lists "principles" as a facet of Axioms and Fundamental Laws, so the
word has two senses across the two; the Compass draft has already raised
that. All three are editorial once the supplement is confirmed.

### Finding 3. Creed and Charter are distinct by use, and one sentence keeps them so

*Holds.*

The worry was that a Creed, which may name "principles to which an
organisation … adheres", becomes a second way of putting things in
force. It does not, on one reading that the direction supports: a Creed
is constant across an organisation and has no force; a Charter
establishes force for a context. "An organisation may retain a
consistent Creed whilst establishing different operational expectations
for different repositories."

The two are used at different moments. Established governance answers
what pertains and what binds. A Creed is what an actor weighs when
judging suitability among what advises, or when guidance is silent. An
actor needs to be told which is which, and that is all.

*One sentence to add:* naming a principle in a Creed puts nothing in
force; force comes only from establishment for a context. With it, the
exchange that records a creed "with what is established" cannot be read
as a second route.

*On values.* The direction forbids a mandatory scoring system and a
fixed budget, and the roadmap leaves creeds and values as data off the
plan until a consumer needs them. Against that, the reference and
Charter's notes between them carry eight creed invariants, six
assessment invariants, four conditions on a calculation, four states of
a preference and several classes of provenance, for a capability nobody
consumes. Three of these are load-bearing: a creed never binds; unknown
is not neutral; Charter never derives an assessment. The rest can wait
where they are. Two
glossary rows are stale against rulings already made: a value preference
defined as "a signed number from -1 to 1", and a "hard incompatibility"
that "rules out having both", which the ruling V-B replaced with refusal
only by an established binding constraint.

### Finding 4. Relationships need consequences, not more names

*Implementation divergence, and the best-evidenced finding here.*

The direction says an intellectual relationship "does not inherently
establish normative force" and that different statements "must not
collapse into one graph-edge semantic". The realisation does collapse
them, in a specific place.

| Observed | Where |
|---|---|
| Thirteen authored relation types | Charter `RelationType`, contract `Relation.yaml` |
| An activation cascade follows six of them: `requires`, `suggests`, `refines`, `scope`, `instantiates`, `enhances` | Charter `CascadeRules`, ADR-0059 |
| When a cascade is asked for, depth is unlimited unless stated | Contract `SelectionRequest.yaml` |
| The path by which an item was adopted is not recorded: an applied change holds kind, id and added or removed | Contract `AppliedChange.yaml`; "per-entry provenance" is excluded from the stored document by a ruling of 31 October |
| One cascade adopted 125 artefacts against 16 without it | Package, RS-2, from an earlier run, not repeated here |
| In content: 649 `suggests`, 508 `requires`, 331 `scope`, 301 `rejects`, 26 `refines`, 0 `overrides` | Open Packs graph files |
| Eleven of twelve paradigms carry `requires` edges, 49 in all; ten require directives | Open Packs graph files |

Three things follow.

**The names are not the problem.** What an actor and an adopter need to
know of any relation is which of three things it can do: bring an item
into force; change which item answers; or only inform. A relation that
only informs is never walked to decide what is adopted or what binds.
The Compass draft recommends the same rule. Stated once, it lets the
vocabulary of relations stay open indefinitely, because a new relation
must only declare which of the three it is.

**`requires` is doing two jobs.** It is the one relation that is both an
intellectual statement ("this presupposes that") and an operational one
("adopting this adopts that"). A paradigm is defined in Open Packs as a
"worldview-level framing" whose members "are not executable step
recipes themselves", and in the direction
as something that "may compose" material. In content it is an adoption
bundle. A bundle for adoption already exists and is explicit: the
preset, of which there are eight. *Alternative:* paradigms compose and
never adopt; presets adopt. Accepted, this is a content change in Open
Packs and removes the commonest path by which a way of thinking becomes
a set of obligations.

**The one provenance an actor needs is the one not kept.** Of everything
the reference asks to be attributable, "why is this item in force here"
has the most use at a decision and is the only one the service cannot
answer for a cascaded item.

*On the package's RS-1 and RS-4,* replacement against conditional
specialisation and the shape of a removal: `overrides` is unused in
Open Packs at the pinned commit. The reading the package recommends is
right on its merits, since an overrider's own conditions already say
where it replaces, and the fourth combination a declared mode would add
is the known defect. But neither needs the Architect's time before
content uses the relation.

*On the default where nothing was selected.* The reference records that
the existing ecosystem "applies the whole catalogue where nothing was
selected". With an unlimited cascade this is adoption by default twice
over. It matters at the consultation increment, not before.

### Finding 5. Force is said three ways, and the middle level is missing

*Actual contradiction between sources, and an implementation divergence.*

| Source | Who establishes force |
|---|---|
| The reference, as endorsed direction | "force is established by whoever adopts, and an author's conviction is not force" |
| Open Packs glossary and its decision record of 18 November | "A directive's `enforcement` field is the pack-supplied default level; which level applies in a project is the adopting charter's decision" |
| The Charter service | "The directive's normative force, as its author states it … Charter passes the token through as authored"; an activation holds packs, selections, deactivations and environment, and nothing that sets an item's force |

The first two agree. The third has no place for the adopter's decision,
and no record of who established anything: the stored activation is an
id, a document and a revision. So today the force an actor is served is
an author's default presented as the force in effect, for 50 of 63
directives as `required`.

**The levels do not match the direction either.** The direction gives
three: "recommended, expected by default or mandatory". The tokens are
`required`, `lenient-adherence` and `advisory`, and Open Packs defines
the middle one as meaning "the same" as `required` with at least one
listed allowance. *Expected by default* (do it, or say why not) has no
token. It is the level that lets most departures be decided by the
actor, with a sentence of reasons and no referral, and so the one that
keeps ordinary work out of ceremony
([finding 13](#finding-13-who-may-depart-is-the-missing-table)).

**Statement-level force is a real problem with a cheap answer.** All
four mismatches the package lists stand in Open Packs: a directive
declared `lenient-adherence` whose text says "FAIL … regardless of
findings"; a tactic that says "(block)" under a lenient directive; a
`required` directive that binds a punctuation mark; an unconditional
procedure under an `advisory` directive. A field for the force of each
statement would answer them and would be the heaviest mechanism in the
model. *Alternative:* the unit of force is the unit of adoption. Where
one artefact needs two forces it is two artefacts, as the package itself
recommends for two of the four cases; and text stronger than the
declared force is a defect of fidelity in the content, which is how it
treats the other two.

Wayfinder is evidence for the alternative. Its own pages carry
statement-level standing, with at least ten marks in use
([finding 20](#finding-20-the-cost-of-the-reference)), and the cost is
visible on every page. Its decisions, by contrast, live in a few
records that pages point to.

**One self-declared precedence.** `DIRECTIVE_056` says in its own scope:
"Where other doctrine contradicts it, this directive prevails." In
Wayfinder that precedence was established by the Architect, which is the
adopter's act. In the pack it is the item's own claim on every adopter,
which the worklist's Candidate answer to D-D excludes: "precedence is
stated by whoever establishes." An observation for Open Packs, not a
defect of the directive's substance.

### Finding 6. Material can be found without a ranking

*Holds, with a practical limitation.*

A consumer can find relevant material today without adopting it, without
inheritance and without a score: the offering lists it, facets and
conditions say where it pertains, relations point onward, and
considerations are served as their authors wrote them. Principles as a
way in strengthen this.

The limitation is volume. Open Packs holds about 730 artefacts, 267 of
them anti-patterns. An unranked list of all that pertains is long. The
answer is not ranking by merit, which the boundary forbids, but
narrowing by what the asker states and ordering by a formula the asker
supplies, which the reference already allows.

## 4. Domain decomposition and collaboration

### Finding 7. Charter's boundary holds; the leaks are in the reference

*Holds for the service. Unresolved allocation in two places in the
reference.*

The second supplement lists eight things Charter does not own. At the
pinned commit the service owns none of them. There is no representation
of an exception for a piece of work, no reviewer or approver, no
approval routing and no principal: "a token is known by the name it is
configured under and the scopes it holds." Its own authority is four
token scopes for publication, composition, modification and
consultation, which is the access control the ratified boundary leaves
with it.

Two places in the reference would move it over the line if built as
written.

**A case exception recorded with what is established.** The
collaboration on competing expectations sends the holder's decision, "an
exception for this case, or a change", to the record of what is
established, "because it changes what applies to that case". A standing
change belongs there. A decision about one piece of work does not: its
lifetime is the work's, its authority is organisational, and keeping it
would give Charter a record of operational decisions keyed to work it
does not know about.

The five states the Architect ruled on show the split. *Applicable*,
*inapplicable* and *undetermined* are answers a resolver can give.
*Authorised exception* and *unauthorised circumvention* are states of
the work against an obligation, known to whoever holds the decision and
the work's record. Charter's answer for excepted work stays "applicable";
the exception is a fact kept with the work.

*Alternative allocation:* Charter records changes to what is in force
for a scope, however narrow, made by whoever may establish. A decision
to except one piece of work is recorded with that work, by whatever
records it. Accepted, the collaboration loses one arrow and Charter
stays a library.

**"Client-side" read as "performer-side".** The boundary says
application, verification and enforcement "remain client-side
responsibilities for now". For a security obligation, enforcement by the
performer it binds is no enforcement. The reference already has the
answer in its table of external controls, where the mechanism, the
evidence provider and the responsible authority are three parties. The
boundary should be read, and worded on the Charter page, as *consumer-side
and not necessarily performer-side*.

**Two representations to watch, not to move.** The service selects an
agent profile for an operation by filtering and ranking to one candidate
where one is left, does not break ties, and calls the result "a
deterministic proposal" that "grants no permission". That is
representation and consultation; allocation stays with whoever
coordinates. And the service holds mission types, guards, a lifecycle
and step enhancements as kinds. Holding guidance about a lifecycle is
within the boundary; the test is whether anything in Charter must know
where a piece of work stands. Nothing found does.

### Finding 8. Events can record without granting, with one sentence added

*Holds in the reference. Not examined in the Events repository.*

The reference already keeps three questions apart when a change of
standing is recorded: whether the domain allows it, whether this actor
may make it, and whether it fits what is recorded now. Its sentence
"Exceptional authority does not make stale information current" is the
clearest statement of why the third is not the second.

Two things would make it safe to build on.

- **A report is not a move.** Some entries *are* the change: recording
  them is the act. Others report something that happened elsewhere, with
  or without authority. Admissibility as "fits what is recorded now"
  applies to the first. The second must never be refused for being
  irregular, or the history becomes false by omission. The Compass draft
  reaches the same point: "what occurred is recorded whether or not it
  was authorised."
- **Name the holder of legality in direction.** The worklist records
  that two components each hold the rule for changes of standing and
  each names the other as its source. On the reference's own terms the
  meaning belongs where the fact comes to be true: with whoever
  coordinates, per arrangement, stated by a recipe where one informs it.
  The record checks admissibility against what it holds; it does not
  decide what moves a domain allows.

Neither is needed while Events integration is deferred. Both are cheap
to say now, and saying them prevents the evidence store from becoming
the place where decisions are refused.

### Finding 9. The organisational concern and higher-level coordination are distinct, and neither needs a service

*Holds.*

The test is whether one can change without the other. A reorganisation
changes who decides and leaves objectives alone; a change of priority
does the reverse. They are two concerns.

Both are realised today by people and documents, and Wayfinder is the
case. Authority is a decision record and a page on who may instruct a
merge. Higher-level coordination on 14 December was a set of rulings, a
roadmap page, an epic in a tracker and commissions given in
conversation. Operation Parallax itself ran as three commissions beside
two undertakings it was told not to block, with no portfolio system.

The risk is not a service being commissioned; the direction forbids it.
The risk is a diagram. Sequence diagrams in the reference draw
"Establishing who may decide" as a participant that is queried, and
implementers build what is drawn. *A first realisation of the
organisational concern is a page a person wrote, and "not established,
ask the person who asked for the work".* That is worth one caption.

### Finding 10. One verb per act, and one name for "not known"

*Practical limitation, with a contradiction of usage behind one open
decision.*

**"Establish" has two senses.** It occurs about 650 times in the
architecture pages and the glossary, and neither "establishment" nor
"adoption" has a glossary entry.

| Sense | Examples |
|---|---|
| To constitute, by authority | "whoever may establish the Charter"; "an established Charter"; "the authorised adopter establishes governance" |
| To find out | "participants should be able to establish five things"; the logical responsibilities "Establishing what applies" and "Establishing who may decide", neither of which decides anything about the work |

The answer "not established" then carries both: nobody constituted it,
or it could not be found out. The open decision on naming the fifth
knowledge responsibility ("Adopting", so as not to collide with
"Establishing what applies") is this ambiguity surfacing.

**The acts have more names than there are acts.** Selecting, composing,
adopting, establishing, activating and putting in force are used for
what the reference elsewhere shows to be three acts: proposing a
composition; an authorised decision that puts it in force for a context
with a force for each item; and consulting it for a piece of work.

**"Not known" has five names.** *Not established* (what applies, who may
decide, acceptance authority; 49 occurrences), *undetermined*
(applicability; 16), *cannot be determined* (6), *no disposition
stated*, and beside them the failure *could not answer*.

*Proposed amendment.*

1. **Establish** means the authorised act, of a Charter for a context.
   An item in an established Charter is **adopted**. **Activation** is
   the service's record of it.
2. Finding out is **resolving** or **determining**. The two logical
   responsibilities become "Resolving what applies" and "Saying who may
   decide".
3. The third answer is **undetermined** everywhere: the information to
   say yes or no is not there. **Unavailable** is the failure to ask.

Accepted, the open decision on the fifth responsibility closes, and five
bespoke triples become one pattern a reader learns once. It touches
wording in Decided statements, so it needs the Architect's word, though
no meaning changes.

### Finding 11. Three decompositions of one area

*Alternative reading.*

The area around ways of working is divided five ways: six concerns,
eight responsibilities R1 to R8, seven collaborations K-1 to K-7, the
ten logical responsibilities, and since 14 December five separations and
a correlation of seven concerns. Each was reasonable when made.

One distinction among them does the work: an act is knowledge, a
deterministic evaluation, a judgement, or an authorised decision. It
says who may carry what, and it is what the boundary rests on.

*Recommendation.* Of the package's alternatives on the eight
responsibilities, take the division by kind as the shared vocabulary and
keep R1 to R8 as labels local to their page. Drop the mapping of the
eight onto the ten rather than add a design question about it: five of
the eight fall outside the ten because they are acts of people who are
not responsibilities of a system, which is an answer and not a gap.

## 5. Authority and human collaboration

### Finding 12. Who states the circumstances is not said

*Missing distinction. The counterexample is concrete.*

The direction says: "An actor's declaration of its operational
circumstances must not grant it additional authority." The reference
adds the Architect's ruling that there is no universal rule that an
asker's information may only tighten what applies.

Neither covers the commoner case. A declaration can *shed an
obligation* without claiming any authority, because applicability is
evaluated against what the asker states.

**Counterexample.** An operator mandates test-first development for all
code changes because, in the direction's words, "reliable autonomous
actor judgement cannot be assumed". `DIRECTIVE_034` is `required` and
pertains where `medium` is source code or machine output. The performer
states the medium. Stated as human-facing text, the obligation is
inapplicable; left unstated, it is undetermined. The actor whose
judgement was not trusted has been given the one judgement that decides
whether the mandate reaches it. Nothing dishonest need occur: a change
to a configuration file is a fair occasion to hesitate.

The reference's answer is accountability: the stated circumstances are
kept with the work, and circumvention is "a matter of conduct, for
people to judge on evidence". That is right and it is not enough for the
restricted-discretion case, where the operator wants the question closed
before the work, not reviewed after.

**The reference already has the mechanism, one level up.** Between what
is established for an environment and what an asker states, it
distinguishes refinement, contradiction and unauthorised alteration. The
same three apply between what is stated *with the work* and what a
performer states *at an attempt*. The reference says the answer is
obtained "for the work when it is stated and for each attempt when it
starts" and does not relate the two askings.

*Proposed clarification.* Circumstances stated with a piece of work by
whoever states the work are, for its performer, established information.
A performer may refine them. A performer's statement that contradicts
them is surfaced as a contradiction, by the rules already decided. No
mechanism is added; an existing distinction is applied at a second
level. It extends a ruling, so it is for the Architect.

### Finding 13. Who may depart is the missing table

*Missing distinction. The parts exist; they are not assembled.*

The commission asked whether context declaration, suitability,
obligations, authority to deviate and enforcement are distinct. Four
are. Authority to deviate is stated in pieces: a binding item is relaxed
only by whoever made it binding; a deviation is reported; discretion is
exercised where "explicitly permitted". The glossary says "No
enforcement taxonomy or algorithm is decided."

No taxonomy is needed. One table is, because it is the thing an actor
consults at the moment of a decision:

| As established | Who may depart | What is owed |
|---|---|---|
| Informs (recommended) | The actor | Nothing |
| Expected by default | The actor, for a reason | The reason, with the work |
| Binds, with stated allowances | The actor within an allowance; otherwise as the next row | Which allowance was used |
| Binds | Only whoever made it binding, or under their authority | A referral, and the decision with the work |

Each row may bind an outcome or a manner; that is a second, independent
property of the item.

This is what answers the direction's counterexample. "An actor may
correctly identify that a prescribed practice is unsuitable without
having the authority to disregard it": the table says what that actor
does, which is to say so and refer, and it says that for the three rows
above it no referral is owed at all.

`DIRECTIVE_056`, Purpose before proxy, was examined as a possible
contradiction here, since it "prevails" over other guidance and says to
use test-first development "where it provides useful feedback". It is
not one. Its own text keeps existing "integrity protections, mandatory
checks and release requirements" in force and limits discretion to what
is "explicitly permitted". It governs how adherence is assessed and how
practices are written. It moves no authority to depart.

### Finding 14. The decision moment works as a practice, not as a pipeline

*Practical limitation, as the direction itself warns.*

The direction's nine steps were traced against the reference and the
realisation.

| Step | Stands on | Weak point |
|---|---|---|
| 1. Commencement recorded | Any record of the work | None; no Events needed |
| 2. Governance obtained | An effective read with stated facts needs only the activation. The read for an action needs a mission type and an action in its path | The reference's Candidate that a recipe is "one stated circumstance among others" is not the contract's shape for that read |
| 3. A consequential tension recognised | The actor's judgement | What counts as consequential ([finding 15](#finding-15-the-trigger-for-ceremony-and-the-default-under-silence)) |
| 4. Rationale raised | Proportionate traceability | None |
| 5. Within delegated authority? | The request or commission that gave the work | The actor judges the reach of its own delegation. Nothing else can, short of a person |
| 6. Decide, record, proceed | The table of finding 13 | Force as served is the author's ([finding 5](#finding-5-force-is-said-three-ways-and-the-middle-level-is-missing)) |
| 7. Otherwise refer | The accountable party as default addressee, a Candidate | The Airlock Problem, by volume |
| 8. Provenance preserved | Whatever keeps the work's record | Events is deferred; a pull request serves |
| 9. Apply and continue | An authorisation bound to the scope understood | Scope and lapse are implicit |

Step 5 is where competence and discretion meet. An unreliable actor
with wide discretion will find that its delegation covers the decision.
The architecture cannot prevent that and should not pretend to. What it
offers are the two levers the direction names: narrow the discretion
(more rows of the table bind, and the work statement fixes the
circumstances), or place enforcement with a party that is not the
performer. An operator may use either or both, and need not justify the
choice to the actor.

*On decision scope and lifetime.* The reference says a decision "is tied
to its context" and an exception is "for a stated case". That is enough
if one default is said aloud: an authorisation covers the case it was
asked for and lapses on a material change. Standing permission is a
delegation, which is a different act.

### Finding 15. The trigger for ceremony, and the default under silence

*Unresolved question, with two counterexamples.*

**The trigger exists and sits in the wrong place.** The reference offers
a test for which decisions are significant, as a Candidate limit on
record-keeping: a decision is significant "when it changes what is
pursued, changes who is responsible, departs from applicable guidance or
would be costly to reverse". It is the right test for a larger job:
whether a decision moment arises at all. Below it, no question is asked
and nothing is recorded. Together with finding 13 it gives the whole
rule: *a decision moment arises when a choice is significant by that
test and the table does not give it to the actor.*

**Counterexample: a repository where nothing is established.** A single
developer, no responsibility matrix, a light Charter. Almost every
question of authority is formally "not established", and the reference
says a participant facing that "may refer the question. It may not
answer it by proceeding." Applied strictly by an agent, this stalls the
work or floods the person with referrals, which is the Airlock Problem
produced by the rule meant to prevent it. The reference's defence is a
set of Candidate defaults: whoever established the undertaking answers
for it, and is the addressee where nothing else is said. Those
Candidates are what make the sparse case workable. They reduce
obligations and are worth deciding.

**Counterexample: the tactical bug fix.** The direction's actor,
finding that a shared correction might serve better, asks before
implementing whether "a bounded examination of similar occurrences"
would be worthwhile. As a default this is a question before every fix.
The reference's own distinctions give a lighter one: a finding is not a
request for a decision. The actor makes the bounded fix it was asked
for and reports what it noticed: three similar occurrences, not
changed. It asks first only where the local fix would foreclose the
shared one or be costly to undo. The direction's caution against
assuming that "generalisation inherently serves flexibility" points the
same way.

**Unreadable governance.** The reference says "could not answer" is
never "nothing applies", gives a cautious reading and a light one, and
says: "Which reading holds is governance for the environment." That last
step has a hole: the policy for when governance cannot be read cannot
live only in the governance that cannot be read. It has to be held on
the consumer's side, in its configuration or in the statement of the
work. A workable default, consistent with the ruling on undetermined
applicability: work that can be undone may continue on the last answer
held, named by its revision; an action whose guarantee depends on the
unknown obligations waits or is referred. This matters at the
consultation increment.

## 6. Objectives and coordination

### Finding 16. References, not a hierarchy

*Holds, with small gaps that can stay open.*

The seven things the commission asked to be told apart are each already
present.

| Asked for | In the reference |
|---|---|
| Objective establishment | Strategic coordination; an Objective stands above any one Undertaking and may outlast them |
| Commissioning | Not a term. Establishing an Undertaking and entrusting it are two acts already kept apart; the Compass draft proposes reading "commissioning" as both together, which needs no new concept |
| Fulfilment | The accountable party judges it; ending is not fulfilment |
| Acceptance | A disposition, stated by whoever may; never inferred from use or from a closed record |
| Terminality | Three endings kept apart: of an arrangement, of an Undertaking, of the Objective |
| Contribution | With its disposition, apart from the work and the attempt |
| Sustained effects | Completing, delivering, realising and sustaining value; rollout and follow-up as Undertakings of their own |

**How relationships are held without a hierarchy.** The reference
implies an answer and does not state it: the narrower pursuit holds a
reference to what it serves, and to more than one thing if it serves
more than one. Nothing above needs to contain it. An issue link, a line
in a commission and a milestone are all realisations. For a single
operator across several repositories, the overview is then a query over
references. For ten people it is the same query, read by more of them.
What Spec Kitty needs for this is small: an Undertaking can carry an
opaque reference to what it is for, and its outcome can be read without
the tool that produced it.

**Restrictions scoped to what they protect.** The roadmap already works
this way: "Freeze obligations, not opportunities", and a release gate
that holds only what bears on the release. Operation Parallax was
commissioned the same way: it writes new research records only, because
the guarantee protected is another session's ownership of the pages it
is revising, and it waits for nothing. The domain pages have the
ingredients (a change "has a scope"; reassessment is "proportionate to
the guarantees that changed") and no general sentence. One could be
added to an existing quality when that page is next touched.

**Recursion** has one bullet: a Work Package may be fulfilled through a
further Undertaking, whose outcome is evidence and not fulfilment. That
is the right rule and it is enough until a case strains it.

*May stay open:* how an established Undertaking is suspended when its
Objective is deprioritised and not changed; when an Objective itself is
retired.

## 7. Practical utility and evolutionary coherence

### Finding 17. Eight scenarios, traced

Each row gives who owns the information, who may decide, what should
happen, and what a failure costs.

| Scenario | Information owned by | Decision right | Expected outcome | Failure, and its consequence | Verdict |
|---|---|---|---|---|---|
| **A book, and what test-first is for** | Authors own the practice and its purpose; the adopter owns its force | The editor, on suitability; the adopter, on anything that binds | Test-first does not pertain to prose; the purpose (expectations early, feedback) does, and is met by editorial criteria | No principle pertains: the answer for prose is silent and the purpose is lost | Works in content today for applicability. The purpose half waits on finding 1 |
| **A tactical fix, or a common correction** | The requester owns the scope; the actor owns its finding | The actor, on how to fix; the requester, on widening the scope | The bounded fix, and a report of what else was seen | Ask-first as a default: a question before every fix | Works with the lighter default of finding 15 |
| **A mandatory security check** | The adopter owns the obligation; a party other than the performer owns the mechanism | Only the adopter may waive | The check runs; a missing mechanism leaves the obligation standing | "Client-side" read as "performer-side": the bound party attests to itself | Works, with the reading of finding 7 |
| **Governance missing or unreadable** | The consumer owns what it does next | The operator, in advance, on the consumer's side | Reversible work continues on a named revision; dependent actions wait | The policy sits in the unreadable source; or "could not ask" becomes "nothing applies" | Half stated. Finding 15 |
| **The first offering reads from Core** | The service, for what is offered; Core, for nothing it used to hold | None moves; reading decides nothing | The command line lists what is offered, from one authority | One unreadable pack: the whole answer is refused, "never partial" | See section 9 |
| **A consumer with no Mission, Events or organisational service** | The organisation, in its own tools | Its people | Offering reads and effective reads with stated facts need none of the three; exceptions are recorded wherever work is | The action-level read asks for a mission type and an action | Largely works. The governing purpose of 12 December is served for artefact-level reads |
| **An ordinary delegated decision** | The actor | The actor | No question, no record beyond the work | Every choice referred | Works if finding 15's trigger is the rule |
| **A required exception** | The adopter, for the obligation; the work's record, for the exception | Whoever made it binding | A referral with the choice made intelligible; the decision kept with the work | Recorded in Charter: a library keeping operational decisions | Works, with the allocation of finding 7 |

A ninth, added by this review, is finding 12's: a mandate whose reach
the mandated actor describes.

### Finding 18. The collaboration contracts say most where the next increment needs least

*Practical limitation.*

The catalogue and the page on collaborations around ways of working hold
80 exchange labels and fifteen gathered guarantees, almost all
Candidate. For the increment now commissioned, an authoritative offering
read through the service, the reference has a collaboration for reading
material "with nothing but the material" and a selection query. It has
no statement of what an offering read means when part of the offering
cannot be read. The service's own contract does, precisely.

That is the right way round for a technical contract, and it shows where
semantic contracts earn their keep: for the exchange about to move, the
question is which guarantees must survive the move and how failure is
told. The roadmap already promises this "for each increment". The
general catalogue does not need to grow ahead of it.

*Recommendation.* Stop adding exchange identifiers in advance of a
consumer. Write the semantic contract for exactly what an increment
moves, when it is scoped.

### Finding 19. OCDD is useful as a commission, and unproven as more

*Alternative reading of its own evidence.*

The methodology page is candid about its limits: no outside validation,
one ecosystem, one Architect, a retrospective demonstration, and a risk
of becoming "the checklist it rejects". This review adds an operational
reading.

**The part that changes what an actor does is one artefact: the
commission.** A statement of the objective, the boundary, the authority
given and the decisions reserved, the governance that applies, what is
to be handed back, and when to stop. Every element of the definition
appears in it, and the commissions in this repository, this one
included, have that shape. An actor given one can work without asking at
each step. An actor given seven adjectives cannot.

**Its own evidence, read against its own test.** The page lists what
would count against the methodology: "small work regularly attracts the
apparatus of large work". And it lists what would count for it: actors
"given an objective and a contract meet the objective". The direction
check of 14 December found that in three days of heavy work on both
sides no responsibility moved, and that what was missing was "no
integration undertaking with an owner" and no named baseline. Those are
the first two elements of the methodology, and they were supplied the
same day by a ruling of a few lines. What the work lacked was not more
description. It was an objective with an owner.

That is evidence *for* the core of OCDD and *against* the weight carried
around it.

*Recommendation.* Retain the methodology. Say plainly that its
operational form is the commission. Do not elaborate its vocabulary
further until someone outside the ecosystem has tried it. The motto at
the front door, "Collaborate through events", now needs its gloss to be
understood, since event-mediated collaboration is a candidate mechanism
by decision; that is the open methodology question UK-43, and an easy
one to close.

### Finding 20. The cost of the reference

*Practical limitation, measured.*

| Measure, at `c390458` | Count |
|---|---|
| Days from the first source record (29 November) to this review, counting both | 16 |
| Words in the architecture pages and glossary | about 103,000, in 29 pages |
| Glossary rows | 242 |
| Identifier series in the canonical pages | 12: exchanges (80), design qualities (27), capabilities (28), journeys (17), guarantees G-K (15), invariants (13), quality attributes (13), acceptance scenarios (10), semantic invariants (8), responsibilities R (8), collaborations K (7), methodology questions |
| Marks of standing in use | Decided, Candidate, Open; "direction, as relayed"; "Architect-endorsed direction, relayed"; and on the roadmap Accepted (with two qualifiers), Dispatch, Observed and Triage |
| Words of source records, plans and research | about 124,000, 61,000 and 658,000 |
| The Compass draft, as it stood when read | 2,601 lines added, 75 removed |

Three observations, none of them about diligence.

**Every page is a draft that holds Decided statements.** The
architecture pages hold about 230 Decided marks and 200 Candidate marks.
A reader must take standing from each sentence, which is the
statement-level force problem of finding 5 in Wayfinder's own house.

**The intermediate marks create an intermediate authority.** "Direction,
as relayed" and "Architect-endorsed direction, relayed" mark a delegate's
wording that the Architect endorsed in substance. Readers, and agents
especially, are likely to work to them as rulings. Either they are the
Architect's and can be marked Decided by one ruling that names the
distinctions endorsed, or they are Candidate with a source. Two marks
could go.

**The reference appends.** The Compass commission asks for "coherent
revisions over append-only accumulation". Its draft, read when
incomplete, adds thirty-five lines for each it removes. That may be
right for new material. It is also the pattern of the fortnight.

*Recommendation.* A page earns a distinction by a scenario in which an
actor does something different because of it. The six ideas of section 1
pass. Much of the surrounding apparatus has not been asked.

### Finding 21. What should never be built

Each is already implied by a decision. They are gathered because a list
of refusals is cheaper to hold than the reasoning behind each.

- A component inside Charter that ranks approaches by merit, scores
  suitability or recommends. Ordering by a formula the asker states is
  not this.
- A compliance verdict from Charter, or any Charter record of whether
  work conformed.
- An approval workflow, reviewer assignment or record of per-work
  exceptions in Charter.
- An organisational authority service, or an authority lookup, as a
  prerequisite for governed work.
- A registry of principle identities across publishers, or any derived
  equivalence, tension or force between artefacts.
- A field for the force of each statement in an artefact.
- A classification of actors by trust or competence.
- An evidence store that refuses a report of what happened because the
  thing reported was not allowed.
- An event for every exchange in the catalogue, or the bus as the medium
  of all collaboration.
- A portfolio system or a fixed tree of goals, and any rule that work be
  sorted into a kind of arrangement before it may be done.
- A permanent shadow or proxy between a consumer and an authority.

## 8. Recommendations

By what is asked of the material. "Clarify" means a sentence or a table
in an existing page; none of these asks for a new page or a new concept.

| | Recommendation | Finding |
|---|---|---|
| **Retain** | The six ideas of section 1, as they stand | Section 1 |
| Retain | Charter's ratified boundary; the service already keeps it | 7 |
| Retain | The three questions on a change of standing | 8 |
| Retain | Principle as a first-class concept, with local expression | 1 |
| Retain | OCDD as the methodology | 19 |
| **Clarify** | One verb per act; one name for "not known" | 10 |
| Clarify | Who may depart, as one table | 13 |
| Clarify | Circumstances stated with the work are established for its performer | 12 |
| Clarify | A case exception is kept with the work; a standing change with what is established | 7 |
| Clarify | Consumer-side is not performer-side | 7 |
| Clarify | Naming a principle in a Creed puts nothing in force | 3 |
| Clarify | A report of what happened is never refused as irregular | 8 |
| Clarify | The policy for unreadable governance is held on the consumer's side | 15 |
| Clarify | A relation declares whether it adopts, changes which item answers, or informs | 4 |
| **Simplify** | Take the four kinds of act as the shared vocabulary; keep R1 to R8 local; drop their mapping onto the ten | 11 |
| Simplify | Two marks of standing fewer, by one ruling | 20 |
| Simplify | The significance test as the single trigger for a decision moment | 15 |
| Simplify | The bounded fix and a report as the default; ask first only where the fix forecloses | 15 |
| **Reconsider** | Paradigms that `requires` directives: compose in paradigms, adopt in presets | 4 |
| Reconsider | Force served as the author's token with no adopter's decision | 5 |
| Reconsider | The missing level "expected by default" | 5 |
| Reconsider | An item declaring its own precedence | 5 |
| **Defer** | The representation of Principle, until a consumer | 1 |
| Defer | Replacement against specialisation, and the shape of a removal: the relation is unused in content | 4 |
| Defer | Creed and value representation, the question bank, value calculations | 3 |
| Defer | The holder of legality as a decision, while Events is deferred; state the direction | 8 |
| **Drop** | Axiom as a Charter concept, as the supplement directs | 2 |
| Drop | Statement-level force as a mechanism | 5 |
| Drop | Further exchange identifiers ahead of a consumer | 18 |
| Drop | Permissibility and Competence as glossary terms; keep the distinctions in prose, as their source asked | 2 |

### Decisions, corrections and questions

**For the Architect.** In order of what they unblock.

| | Decision | When it is needed | Why it is the Architect's |
|---|---|---|---|
| 1 | How an unreadable pack is reported on an offering read (the package's RS-3) | Before the compatibility commitment for the first increment | A guarantee a consumer will rely on |
| 2 | Circumstances stated with the work as established information for its performer | Before consultation | Extends ruling D2 |
| 3 | Who may depart, as a table, with "expected by default" as a level | Before consultation | Settles part of the open matter on force |
| 4 | Whose statement a served force is, and how an adopter states one | Before consultation serves force to a consumer | Three sources disagree |
| 5 | The policy for unreadable governance sits with the consumer | Before consultation | A failure guarantee |
| 6 | A relation's consequence is declared; `suggests` and an unmet `requires` at adoption (RS-2) | Before establishment and activation | Changes activation results |
| 7 | One verb per act; "undetermined" as the one third answer | Before establishment and activation; sooner is cheaper | Touches wording in Decided statements |
| 8 | Case exceptions are kept with the work | Before any design of exceptions | An allocation between domains |
| 9 | The accountable party's defaults, now Candidate | When convenient | They keep sparse settings workable |
| 10 | The endorsed distinctions of 12 December marked Decided | When convenient | Removes two marks of standing |
| 11 | Confirm the three economies for Principle | Not before a consumer | Follows the direction of 14 December |

**Ordinary editorial corrections.** For whoever owns each page. Most
fall on pages the Compass session is revising, and are offered to it,
not made here.

- The knowledge page's Candidate that laws "take no preference and are
  never weighed", once Axiom is dropped.
- The glossary's Axiom row; its value preference as "a signed number";
  its "hard incompatibility rules out having both".
- A glossary entry for "establish" and "adopted", after decision 7.
- The roadmap's "principles and axioms are distinct", to say of what.
- A caption on diagrams that draw "Establishing who may decide" as a
  participant: a person or a page may be the whole of it.
- The Charter page: consumer-side, not performer-side.
- The vision page's motto and its gloss.
- A note that a styleguide's `principles` are conventions, not Principles
  in the direction's sense.

**May remain open** without cost to any increment on the roadmap:
principle identity and the relationship vocabulary; creed composition
and inheritance; value-impact representation; the question bank;
replacement and removal; who holds legality, as a decision; recursion
beyond the one rule; suspension of an Undertaking and retirement of an
Objective; what OCDD excludes.

## 9. Roadmap consequences for commission C

**The order of increments stands.** Nothing found argues for moving a
step or adding one.

**The next increment, offering reads.** One item, and one check.

- *The item.* The service isolates a pack whose closure does not
  compose, serving the others and listing the refusal. A pack file that
  cannot be read, or an input that changes during the read, refuses the
  whole answer: "The answer is never partial." For a command line whose
  first transferred capability is listing what is offered, one damaged
  file anywhere then empties the list. The package's RS-3 proposes
  isolating it in the offering while still refusing a composed read that
  needs it. Of the fourteen items in the package this is the only one
  that bears on an offering read, and so the only one that the ruling
  R-6 would place before this increment.
- *The check.* The ruling R-3 asks of the increment: "Preserve relevant
  guarantees and intelligible failure behaviour". What Core's own
  offering does today with an unreadable pack was not examined here. The
  cheapest way to know whether RS-3 is a regression or already an
  improvement is one damaged pack put to both.

It belongs with the consequential contract changes the roadmap already
lists before the baseline, not as a new stage.

**The consultation increment.** Four semantic points should be settled
before the commitment, because consultation is where a consumer first
relies on applicability and force: decisions 2 to 5 above. Beside them,
two things already on the roadmap gain a reason: the guarantee from Core
issue 7908 (the complete context or an explicit mark that it is not),
and the open matter D-C on where force comes from, which finding 5 shows
to be a disagreement between three sources and not only an open
question. The action-level read's need for a mission type and an action
is a shape to note when consumers other than Core are considered at
step 7.

**The establishment and activation increment.** Decisions 6 to 8, with
the ownership questions the roadmap already places there. The absence of
any decider or basis in an activation is worth knowing when that
increment is scoped: the reference's Candidate guarantee asks for an
attributable decider, and a ruling of 31 October left per-entry
provenance out.

**No increment.** The roadmap's row on Principle, Paradigm, relationship
semantics, Values and Creeds says "None, unless". This review can make
that firmer: none of them, in any form now proposed, is needed by steps
3 to 6. They can be decided when a consumer asks, and the roadmap can
say so without the qualifier, except for the three parts already
assigned above (RS-2, RS-3 and force).

**Future opportunities only.** Findings 8 and 9, on Events and on the
organisational concern, and finding 16 on references between pursuits.

**One thing C might drop.** If the synthesis is deciding what Wayfinder
contributes next, the largest reduction in obligation available is
finding 18: no further semantic contracts ahead of the increment that
needs them.

## 10. Limits

- **One session, with two sub-readers it briefed.** The review, its two
  readers and the two other commissions of Operation Parallax were
  started from one dispatching session. They are not independent
  corroboration of one another. The sub-readers were given neutral
  questions and no hypothesis. Every passage quoted from Charter was
  re-read at source, and so were the Open Packs counts of relations,
  paradigm edges and force tokens, the definition of enforcement, the
  test-first directive and `DIRECTIVE_056`. Taken as reported and not
  re-run: the counts and character of `principles` entries, the four
  mismatches of force and text, and the counts of kinds.
- **Nothing was run.** Every statement about the service is from its
  contract, its decision records and its source as read.
- **Not read:** the Events repository, so finding 8 is about the
  reference alone; Core, so the present behaviour of its offering is
  unknown here; Charter issue 768 and the discussion on pull request
  762; the Charter journeys J1 to J12.
- **Not compared:** commission A's reference and the laboratory's
  findings. Convergence with either would mean less than it seems, for
  the reason in the first point; divergence would be worth more.
- **The Compass draft was read late and in part.** Its commission and
  supplements were read in full after these findings were formed. Its
  referrals overlap with findings 1, 4, 5, 7, 8 and 16; where this page
  cites agreement, it read only the draft's recommendation and not its
  reasoning. The draft was in progress and will have changed.
- **The measures of finding 20 count text, not value.** They show the
  size of what a reader must take in. They say nothing about how much of
  it was needed to reach the six ideas.
- **Scenarios were reasoned, not exercised.** A verdict of "works" means
  that the reference and the contract, read together, give each party
  what it needs. No actor was observed.

## Sources

- The commission of Operation Parallax, commission B, of 14 December
  2026, relayed by the dispatching session; not in this repository at
  the time of writing.
- Wayfinder at `c390458`: the pages named in section 2, and in
  particular the [Charter domain](../../architecture/domain/charter-domain.md),
  [knowledge, establishment and guidance](../../architecture/domain/knowledge-establishment-and-guidance.md),
  [collaborations around ways of working](../../architecture/domain/guidance-collaborations.md),
  [contextual governance](../../architecture/domain/contextual-governance.md),
  the [organisational domain](../../architecture/domain/organisational-domain.md),
  [operational history, evidence and decisions](../../architecture/domain/decisions-and-operational-history.md),
  [Work Packages and execution](../../architecture/domain/work-packages-and-execution.md),
  [strategic coordination](../../architecture/domain/strategic-coordination.md),
  the [logical architecture](../../architecture/logical-architecture.md),
  [assurance](../../architecture/assurance.md), the
  [methodology](../../context/methodology.md), the
  [Sense-making meta model](../../context/sense-making-meta-model.md), the
  [glossary](../../context/glossary.md), the
  [roadmap](../../plans/roadmap.md), the
  [worklist](../../plans/open-decisions.md), the
  [rulings of 14 December 2026](../../context/architect-rulings-2026-12-14-roadmap-and-integration.md),
  the record of [Purpose before proxy](../../context/architect-direction-2026-12-08-purpose-before-proxy.md)
  and the [direction check](../direction-check-2026-12-14.md).
- The commission of Operation Cartographer's Compass with its two
  supplements: Wayfinder branch `claude/cartographers-compass` at
  `e698d2a`, `docs/context/architect-direction-2026-12-14-cartographers-compass.md`.
  The dispatching session's own verbatim record of the same commission
  and supplements is on its record branch `claude/confident-sagan-5q30br`
  at `b3f7b159`, `dispatch/2026-12-14-operation-cartographers-compass.md`.
  It was compared with the first after this page was written: the
  commission and both supplements agree word for word apart from the
  designations and the descriptions of two images. A branch may not
  persist; the hash is the reference.
- Evidence, not intended architecture. `spec-kitty/spec-kitty-charter`
  at `0d08a187a71093e9760aeee81e12eaf6552f7d51`:
  `contracts/charter/paths/offering.yaml`,
  `contracts/charter/responses/OfferingUnreadable.yaml`,
  `contracts/charter/paths/activations_activationId_artifacts.yaml`,
  `contracts/charter/paths/activations_activationId_missionTypes_missionType_actions_action_context.yaml`,
  `contracts/charter/schemas/` (`Relation`, `SelectionRequest`,
  `AppliedChange`, `ActivationConfig`, `Directive`,
  `EffectiveApplicability`, `ExplicitAllowances`, `ProfileSelectionRead`,
  `Principle`), `contracts/packs/schemas/directive.schema.json`,
  `service/activations/…/CascadeRules.java`,
  `service/packs/…/AuditLog.java`, and its decision records 0014, 0020,
  0059, 0067 and 0087. The discussion package:
  `docs/plans/engineering-notes/open-book-d-discussion-package-2026-12-13.md`
  at pull request 762's head `c97ad35ccbba2a45756a6fd6902d5a18f0871798`.
- Evidence, not intended architecture. `spec-kitty/spec-kitty-open-packs`
  at `fbc03a45e9cbad0a26779f30c42131fe9e9ef5ee`: the graph files under
  `packs/`; `packs/foundation/glossaries/spec-kitty-core.glossary.yaml`
  (the definition of enforcement);
  `packs/foundation/directives/034-test-first-development.directive.yaml`
  and `056-purpose-before-proxy.directive.yaml`;
  `docs/architecture/adr/2026-11-18-1-directive-enforcement-is-a-pack-supplied-default.md`;
  `docs/guides/author-a-charter-pack.md`.

## Addendum: after the conceptual-centre dispatch of 14 December 2026

*Added on 14 December 2026, some three hours after the review above was
pushed. Nothing above is changed by it.*

**Read.** A dispatch by [the Architect's delegate], "Charter's conceptual
centre", as the dispatching session recorded it verbatim (Wayfinder
branch `claude/confident-sagan-5q30br` at `42b557bd`,
`dispatch/2026-12-14-k4-charters-conceptual-centre.md`). It gives its
sections 1 to 3 as agreed with the Architect, section 4 as a candidate
and section 7 as a recommendation. One further count was made in Open
Packs at the pin of section 2.

**The centre improves coherence, and it amends two statements.** "A
Charter is an established way of working pertaining to a particular
organisational or operational context, made available as governance and
guidance to actors". This is the sense of "establish" that finding 10
asks to be reserved.

- The direction of 8 December, marked Decided, has a Charter as ways of
  working "deliberately selected and identified from an offering". Under
  the centre that thing is a proposal, and only what is established is a
  Charter. Better; and an amendment to record, not a second definition
  to keep.
- The boundary ratified that morning opens "Charter is an independently
  useful intellectual library". The dispatch gives the library to packs:
  "Packs offer intellectual material." Compatible, but the reference
  needs one headline, and reading the material with nothing established
  must stay a complete use.

One wording: "Charters establish ways of working" makes the Charter the
actor. The authorised adopter establishes; a Charter is what results.

**It exposes historical constraints.** The whole catalogue applying
where nothing was selected (finding 4): "Only the foundational pack is
registered by default", and registering is not establishing. And parity
with Core's present behaviour: "Equivalent offerings, not identical
implementations" withdraws the comparison proposed in section 9 and
leaves RS-3 as a question of the intended guarantee alone.

**It does not yet simplify the realisation; it raises the bar.** An
established Charter "expresses an intended way of working, not merely a
selection of artefacts", and the dispatch's diagram puts "Selection ·
Composition · Expectations" at establishment. The service's activation
holds the first two. The third is what finding 5 found to have no place.

**Normative qualification names that missing place** (section 4;
finding 5 stands and is sharpened). It is the adopter's statement of
where and how strongly an item is expected. Two cautions.

- *It is not a fourth relationship.* Composition, specialisation and
  replacement relate material to material. A qualification is a statement
  in a Charter about an item; placed in the relationship vocabulary it
  would put force back on a graph edge. In finding 4's terms it is
  establishment itself.
- *The example is the author's, not the adopter's.* "Documentation-only
  changes do not require a test-first approach" is today the
  applicability condition its author wrote on `DIRECTIVE_034`. The pair
  to keep apart is where an author says material pertains, and what an
  adopter expects here. Whether a qualification may reach beyond the
  author's conditions is open; one scenario would settle it.

A qualification is standing; an exception is for a case (finding 7).
Statement-level force stays unsettled, as the dispatch asks.

**Section 7 meets a ruling.** Section 9 assumed the first increment is
offering reads, as R-3 rules. The dispatch recommends a fresh-project
journey of establishment and consultation instead. On the merits this
review agrees: finding 17 found that an offering read moves no decision.

- A delegate's recommendation does not supersede the Architect's ruling
  of the same day. R-2's supersession was recorded in the Architect's
  words; this needs the same, and until then R-3 stands.
- The first increment would then meet decisions 2 to 7 of section 8, not
  decision 1. Three impede an honest journey: where an adopter's
  expectations are stated and whose statement a served force is (in the
  pack named `foundation`, 29 of 35 directives carry `required` as their
  author's default, and a first Charter established from it would serve
  those as the project's expectations with nobody having decided them);
  no adoption by cascade at a first establishment unless asked for; and
  a failure policy held by the consumer. The rest is incompleteness that
  can be labelled and left.

## Addendum: after the source export

*Added on 14 December 2026, after the review and the first addendum.
Neither is changed by it.*

**Read.** The Operation Parallax architectural source export of
14 December 2026: working notes kept by [the Architect's delegate]
outside this repository, received from a temporary branch at `bb7780f2`
and not committed. Read: its README; in `wayfinder.md`, "Agreed design:
recursive composition of intent" and everything from "12 December — D-C"
to the end; in `terminology.md`, the entries of 12 to 14 December. The
other two pages were searched, not read, and no diagram was opened. The
notes summarise; they mark much of their own content as reported and not
verified, and they are not rulings.

**Challenged: the premise of section 9.** That section took offering
reads as the first increment and the cleanest seam, on the direction
check's reading of source. The export reports a run
(`wayfinder.md`, "First Contact A–F"): the offering interface is "only
three minor reads", "98 files import activation, direct pack scanning
bypasses seam", and a fresh default activation "returned zero artefacts"
against 38 directives in Core. Reported, not reproduced here; but a run
outweighs a reading, and section 9's one item before the increment loses
its place.

**Challenged more deeply: that adoption is settled.** Section 8's
"when it is needed" column, section 9 and the first addendum all speak
of increments. The export records a later decision
(`wayfinder.md`, "Decision B — single evolving product line"): "Release
RC9 and progress to a sufficiently stable release first; then explicitly
decide whether to incorporate Charter service", which "supersedes … any
implication that commissioning preparation constitutes adoption". So
every "before" in this review is at the earliest *an input to that
decision*, and nothing here is urgent for engineering. Finding 5 becomes
a question for it: can the service hold a Charter, as now defined, with
its expectations? This reads as deliberate evolution, dated in sequence,
and not as inconsistency. The inconsistency is of record: this
repository's roadmap says the integration undertaking is commissioned,
and holds nothing of Decision B.

**Enriched.**

- *Finding 4.* Adoption by default now has a number: 38 directives in
  force in Core with nobody having chosen them. The notes set against it
  preserving "intended intellectual investment, not absent-means-all or
  exact 38-directive output" (same section; whose words is not clear
  from the notes).
- *Finding 10.* The definition this repository lacks exists
  (`terminology.md`, "14 December — Pack and establishment
  clarification"): "Establishment gives an arrangement operational
  standing through authorised decision." Most of the proposed amendment
  is transcription.
- *Finding 16.* "Scope follows threatened guarantee, not enclosing
  arrangement" is on record as "experiential evidence, not universal
  ratified invariant" (`wayfinder.md`, "Release scope and independent
  lifetimes"); the sentence proposed there should carry that standing.
  Recursion was agreed on 29 November without "a fixed hierarchy" or "a
  separate campaign engine".
- *Finding 20.* The standard that finding applies was endorsed on
  12 December (`wayfinder.md`, "E7 review and empirical construction
  posture"): "Think until the problem becomes simpler. Not until the
  documentation becomes longer." It is not in this repository.

**Where the original reasoning deserves challenge.**

- *Two records.* The export is the weightier form of finding 20. One of
  its four pages is larger than this repository's roadmap, worklist and
  glossary together, and it holds decisions the repository does not:
  Decision B, the positioning the roadmap could not find, the maxim
  above. They reach the reference as a delegate's compressed notes,
  relayed, under at least seven verbs of standing (ratifies, endorses,
  confirms, agrees, directs, approves, identifies). The ways of working
  ask for one authoritative home. A decision is the Architect's when it
  is here in the Architect's words; the notes are working memory.
- *Self-description.* "Declared circumstances are not self-granted
  authority" (`wayfinder.md`, "Intellectual relationships, contextual
  governance and delegated decision authority"). The reasoning guards
  authority. The mechanism lets a declaration shed an obligation, which
  needs none. Its own distinction, between "genuinely outside the
  established scope" and "merely unsuitable", presupposes that someone
  other than the actor can tell which. Finding 12 stands as written.
- *The organisational system.* The notes record "a strong case for a
  separate system". They give its origin, an earlier undertaking's
  intent, and not the case. Elsewhere they say a missing capability may
  be "realised manually or externally". Finding 9 stands.
- *The decision moment* rests on an Events capability the notes call
  "reported … not independently inspected". Finding 14 stands.

**For the synthesis.** A roadmap delta written to increments should say
first that incorporation is undecided, and treat this review's eleven
decisions as inputs to that decision, not as gates on work in hand.

## Note: after the First Contact evidence

*Added on 14 December 2026, after the two addenda. Nothing above is
changed by it.*

**Read.** "Operation Parallax — First Contact evidence transfer", sent
by the dispatching session at the Architect's request; received at
`e485d5f`, held outside this repository and not committed. Read:
sections 1 to 7 and appendix A. It marks each block ORIGINAL (the
observer's words) or INTERPRETATION (the assembler's), and those marks
are kept here. Nothing was run for this note.

**It corrects the second addendum in two places.**

- *"A run outweighs a reading."* The finding about the offering seam is
  not a run. ORIGINAL (§2.1, §6.2): it is a trace of callers, by
  sub-readers and re-checked, whose counts "are grep counts". The runs
  concern establishment and consultation. The conclusion stands, on two
  separate traces (§2.1, §2.2) and on the module's own statement that it
  exists "not as a runtime door" (§6.3). The reason given for it was
  wrong.
- *"38 directives."* ORIGINAL (§3.1): the runner cites the figure from
  an issue and did not measure it. INTERPRETATION (§3.3): it counts one
  kind and is not like for like with the service's counts. What is
  original, and stronger, is the rule: in Core an absent activation key
  means "all of the kind" (§2.1). Finding 4 rests on the rule, not the
  number.

**It closes a gap in section 9.** What Core does with an unreadable pack
was not examined there. ORIGINAL (§4.2): the service refuses the whole
offering, and "Core skips the file and carries on"; of Core's leniency
in general, "The transfer must improve this, not preserve it" (§2.1). So
RS-3 is a real difference of behaviour, and a choice between refusing
and isolating in which neither side's present behaviour is the standard.

**It strengthens finding 4, and shows the first addendum asked too
little.** ORIGINAL (§3.1 to §3.3): under the default preset, an action's
context holds no artefacts; with the foundation pack alone and one
mission type selected, none; under a labelled arrangement that selects
that mission type "with a full cascade", 56 to 88. Between nothing and
88 items stand one selection and a traversal. The first addendum asked
for no adoption by cascade at a first establishment "unless asked for".
Here it was asked for, openly, under a label saying it is no ratified
default. Still nobody chose the items one by one, the service keeps no
reason for any of them, and directives arrive carrying "their
enforcement", which is their authors'. Consent to a cascade is not the
missing thing. An establishment that states its expectations is
(finding 5). The two sides fail in opposite directions: Core, all of a
kind unless told otherwise; the service, nothing unless told. Neither is
yet "an intended way of working".

The 88 items render to "about 76 KB" against a budget of 40 (ORIGINAL,
§3.3): finding 6's limitation, measured.

**B1, and "only the foundational pack is registered by default".** This
review did not challenge that sentence; the first addendum relied on it.
ORIGINAL (§4.3, "verified live"): registering the foundation pack is
refused, since "A built-in pack is read-only; only org and project packs
are registered"; seven of nineteen packs are at that level, and the
development packs depend on them. And "Foundation has no preset"
(App. A.7). So the sentence agreed in the conceptual-centre dispatch
describes what the service refuses by a decision of its own, and the
separate act of establishing has, with that pack alone, nothing to start
from. That strengthens "it raises the bar". It also adds a criticism of
the direction's wording: it says "registered" for how material becomes
available, while Charter's pack level joins two things, who may modify a
pack and how it may enter. The runner's first option keeps the pack
read-only and changes only the means of entry, which separates them; the
choice is the Architect's. The first addendum's count, 29 of 35
foundation directives `required`, bears only once something selects
them.

**It strengthens findings 10 and 15.** ORIGINAL (§3.1): a mission type
not in force "answers 200 with no artifacts and says so only in
`skipped`", and the consumer must read that as not established, "never
as 'nothing applies'". The contract leaves the consumer to reconstruct
the difference. The adapter built for the journey already holds the
failure policy on the consumer's side: no answer is "never an empty
answer" (App. A.8).

**Unchanged:** findings 1 to 3, 7 to 9, 11 to 14 and 16 to 21.
