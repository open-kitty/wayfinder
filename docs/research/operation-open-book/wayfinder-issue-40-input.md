---
okf_version: "0.2"
title: "Open Book, Wayfinder issue 40: input for discussion"
description: "The restated Charter exchanges, the withdrawal of X-75, the eight responsibilities and seven collaborations as worded, and the mapping to the ten, for decision."
doc_status: draft
updated: 2026-12-13T00:00:00Z
type: Context
kind: Reference
tags: [research, open-book, charter, exchanges, semantic-contracts, candidate]
related:
  - research
  - architecture/domain/charter-domain
  - architecture/domain/knowledge-establishment-and-guidance
  - architecture/domain/guidance-collaborations
  - architecture/logical-architecture
---

# Open Book, Wayfinder issue 40: input for discussion

> [!NOTE]
> **Research record, for a discussion.** Prepared on 13 December 2026 for
> Operation Open Book, Workstream D, as the Wayfinder part of one
> discussion package. It answers
> [Wayfinder issue 40](https://github.com/open-kitty/wayfinder/issues/40).
> Everything quoted is from Wayfinder `main` at `dcc4f32` unless a different
> commit is named, and links point to that commit. **Everything here is
> Candidate.** The pages quoted are `doc_status: draft`; that they landed
> is not ratification. The deterministic boundary itself is **Decided**;
> the wordings that try to state it are not. Sections 1 to 5 are the
> preparing session's account; the annexes are the pages' own text,
> copied without change except that links are made absolute and headings
> are set two levels lower.

## What is asked of the Architect

| # | Question | Where |
|---|---|---|
| 1 | Are X-37, X-38, X-39, X-40 and X-42, as restated, the intended exchanges? Confirm, correct or reject each | [Section 1](#1-the-five-restated-exchanges) |
| 2 | Is X-75 rightly withdrawn as the same exchange as X-37? | [Section 2](#2-x-75-why-it-was-withdrawn) |
| 3 | Are R1 to R8 and K-1 to K-7 the intended semantic contracts (D-A)? | [Section 3](#3-d-a-the-eight-responsibilities-and-seven-collaborations), annexes A and C |
| 4 | Is R5 rightly named *Adopting*? | [Section 4](#4-r5-adopting-current-and-prior-wording) |
| 5 | Is the mapping of R1 to R8 onto the ten logical responsibilities right? A separate decision | [Section 5](#5-the-mapping-to-the-ten-logical-responsibilities-a-separate-decision), annex B |

The five can be decided independently. Question 5 was added at landing as
the implementer's reading and has had the least scrutiny.

## 1. The five restated exchanges

**What is decided, and what is not.** Decided: Charter is "a purely
deterministic service", and actors "remain responsible for interpreting
the circumstances, assessing applicability and suitability where judgement
is required, and deciding which approaches to use within their delegated
authority" (the Architect's direction of 12 December 2026, part 2).
Decided since, by the clarification of the same day: the boundary "does
not imply that AI should be excluded" from a consumer's side, and
"Charter itself does not require an LLM. Its consumers are not subject to
that restriction." Direction as relayed, and not a ruling: Charter "may
evaluate explicit conditions and calculate declared value relationships".
Not decided: any of the five wordings below.

**Original** is the catalogue row on `main` at `5722e8f`, before the
restatement. **Restated** is the row on `main` at `dcc4f32`
([Charter domain, composition exchanges](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/architecture/domain/charter-domain.md#charter-composition-exchanges)).

### X-37

| | Name | From → to | Kind | Meaning |
|---|---|---|---|---|
| Original | Candidate Charter | Charter domain → whoever selects | Query: the answer, as advice | "A proposed selection with rationale, alternatives, conflicts and what it would bring into force. Inspectable, not in force." |
| Restated | Consequences of a selection | Charter domain → whoever selects | Query: the answer | "For a selection the asker proposes: what it would bring into force, what it requires, which stated tensions and exclusions it contains, and what would change against what is in force. Deterministic. Inspectable, not in force. The proposal and its rationale are the selector's." |

Substantive differences:

1. **Who composes the proposal.** Originally the Charter domain returned a
   proposed selection. Restated, the asker proposes and the Charter
   domain answers about that proposal. This is the largest change of the
   five.
2. **Rationale and alternatives leave the answer.** They were the Charter
   domain's; they are now the selector's, or an author's stated
   alternatives reached through X-38.
3. **"Conflicts" becomes "stated tensions and exclusions".** Only what an
   author or composer stated is reported; none is derived.
4. **Two things are added:** what the selection requires, and the
   difference against what is in force.
5. **"As advice" is dropped** from the kind.
6. **Unchanged:** direction, and "Inspectable, not in force".

To weigh: the clarification of 12 December says recommending "suitable
intellectual material and candidate compositions" is an intended
capability of a consumer. The restatement is consistent with that only if
a recommended composition is produced by a consumer and is not an
exchange from the Charter domain. If the Architect wants the Charter
domain to offer *deterministic* candidate compositions (for example, every
composition that satisfies constraints the asker stated), the original
name could stand with a narrowed meaning. The knowledge page lists that
calculation as within the boundary; the restated X-37 does not carry it.

### X-38

| | Name | From → to | Kind | Meaning |
|---|---|---|---|---|
| Original | Approach recommendation | Charter domain → whoever selects during work | Query: the answer, as advice | "Which applicable approaches suit the situation, and why, with trade-offs." |
| Restated | Applicable approaches, with their authors' accounts | Charter domain → whoever selects during work | Query: the answer | "The approaches that pertain to the circumstances the asker stated, each with what its author says of where it serves: favourable and unfavourable circumstances, benefits, costs, alternatives and stated relationships. Not ranked, and not a recommendation. Which suits is the actor's judgement." |

Substantive differences:

1. **"Suit" becomes "pertain".** Suitability is the actor's judgement by
   the decided boundary; pertinence to stated circumstances can be
   evaluated from declarations.
2. **"Why, with trade-offs" becomes the authors' accounts.** The answer
   quotes what authors wrote and adds no reasoning of its own.
3. **"Not ranked" is new and stronger than the boundary requires.** A
   ranking by a formula and weights the asker states is deterministic.
   The collaborations page allows it on X-37 when asked for; the restated
   X-38 does not say so. This is a point to settle.
4. **The asker's circumstances are now explicit** as an input.

### X-39

| | Name | Kind | Meaning |
|---|---|---|---|
| Original | Tension explanation | Notification, or part of X-37 and X-38 | "Where selected elements compete, support or exclude one another, and what each choice would cost." |
| Restated | Tension explanation | Notification, or part of X-37 and X-38 | "Where selected elements compete, support or exclude one another, in the words their authors gave. What each choice would cost here is for the actor to weigh." |

Substantive differences:

1. **The cost of each choice leaves the answer.** Costing a choice in a
   particular situation is an assessment; it is the actor's.
2. **"In the words their authors gave"** makes the exchange a report of
   stated relationships.
3. Name, direction and kind are unchanged.

To weigh: where an author stated a cost, it is part of the author's
account and is returned. Where values are declared, what a selection
deters per value can be calculated from declarations. The restated row
does not say either; the reader may take "for the actor to weigh" as
excluding them.

### X-40

| | Name | Kind | Meaning |
|---|---|---|---|
| Original | Reassessment notice | Notification | "A relevant change may make a selection or activation unsuitable. A request for attention." |
| Restated | Reassessment notice | Notification | "Something a selection or activation draws on has changed, and what changed. A request for attention. Whether the selection still suits is the holder's judgement." |

Substantive differences:

1. **The trigger is a fact, not a judgement.** Originally the Charter
   domain judged a change "relevant" and possibly making something
   "unsuitable". Restated, any change to what a selection draws on
   triggers the notice.
2. **The notice now says what changed.**
3. **Consequence to weigh:** more notices. Without a judgement of
   relevance, the filter is whatever the holder declared an interest in.
   No such declaration is designed.

### X-42

| | Name | From → to | Kind | Meaning |
|---|---|---|---|---|
| Original | Selection advice request | Whoever selects ways of working → Charter domain | Query | "\"Which ways of working suit this context?\", when a Charter is established or during work." |
| Restated | Selection information request | Whoever selects ways of working → Charter domain | Query | "\"What is offered that pertains to these circumstances, and what do its authors say of it?\", when a Charter is established or during work. The asker states the circumstances." |

Substantive differences:

1. **Advice becomes information**, in the name and in the question.
2. **"Suit this context" becomes "pertains to these circumstances".**
3. **The asker states the circumstances.** Originally the context was
   implied.

### What the five have in common

The page's own summary: "As first written, three of them gave the Charter
domain a share in that judgement. The rows above are restated to sit
within the boundary: the Charter domain returns what was written and what
follows deterministically from a selection or from stated circumstances,
and the actor assesses."

Three points apply across the five and are for the Architect:

- **The restatement may be narrower than the boundary.** It removes
  judgement, and with it some things that are deterministic: enumerating
  compositions that meet stated constraints, ordering by a stated
  formula, calculating declared value relationships.
- **Advice has no exchange now.** Recommendation is an intended consumer
  capability. Whether a recommendation needs an exchange of its own
  between a consumer and whoever selects, or is simply what a consumer
  says, is not addressed.
- **Only these five were restated.** The other Charter exchanges were
  read by the preparing session and left as written; nobody else has
  checked them against the boundary.

## 2. X-75: why it was withdrawn

**As first proposed** (branch `claude/wayfinder-charter-domain-evolution`
at `3421071`, before landing; that commit is no longer on any branch):

| Id | Exchange | From → to | Kind | Meaning |
|---|---|---|---|---|
| X-75 | Consequences of a selection | Resolution → whoever selects | Query: the answer (X-37, restated) | "For a selection the asker proposes: what it would bring into force, what it requires, which stated tensions and exclusions it contains, and what would change against what is in force. Puts nothing in force. Where values are declared, it may add what can be calculated within the boundary: per value, what the selection enables, deters, leaves neutral or leaves unknown. Unknowns are listed and never filled in. …" |

**As landed** ([collaborations, exchanges](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/architecture/domain/guidance-collaborations.md#exchanges)):
"X-75, is withdrawn as a separate exchange: it is the same exchange as
X-37 (restated), so seven are defined here. Its id stays so that
references to it remain stable."

**Rationale.** The withdrawal was made at landing by the Architect's
landing session, not by the preparing session. Its reasons, as the pages
record them and as the preparing session reads them:

1. **One exchange had two identifiers.** X-75 carried the same name,
   direction and meaning as the restated X-37, and its own kind column
   said "(X-37, restated)". Two identifiers for one exchange make
   references ambiguous.
2. **The duplicate came from sequence.** The collaborations were drafted
   with new identifiers before the Charter domain's rows were restated.
   Once X-37 was restated to the same meaning, X-75 had nothing of its
   own.
3. **The one difference was kept elsewhere.** X-75 added what may be
   calculated from declared values. That now stands as a note, "X-37 as
   used here", under the exchange table.
4. **The identifier is kept, marked withdrawn**, so that earlier
   references do not dangle.

**What remains to decide.** Two small things. X-75 named *Resolution* as
the sender, where X-37 names the *Charter domain*; the landed text takes
the latter, which is the less specific. And the value calculation is now
a note on a page other than the one that defines X-37, so X-37's own row
does not mention it.

## 3. D-A: the eight responsibilities and seven collaborations

D-A asks whether these are the intended semantic contracts for ways of
working. The wording is in the annexes, unchanged:

- **Annex A:** R1 to R8, the table and its one-paragraph reading.
- **Annex C:** K-1 to K-7 in full, with their diagrams, after the
  page's note on how to read them. The page's "Exchanges" section, which
  stands between the two, is not copied.

What a decision on D-A would and would not settle:

- It would settle the *division*: which acts are judgement (R3, R4, R8),
  which is authorised decision (R5), which is deterministic (R6), which
  are knowledge work and keeping (R1, R2, R7); and the seven
  collaborations as the situations a realisation must serve.
- It would not settle the guarantees G-K1 to G-K15, the exchanges X-73 to
  X-80, or any realisation. Each K names guarantees and exchanges that
  are themselves Candidate.
- Each K carries passages marked **Decided** with their source. Those are
  quotations of rulings and are not what D-A asks about. What is
  Candidate is the collaboration's shape: participants, order, what may
  vary and what must hold.

## 4. R5 "Adopting": current and prior wording

**Prior** (branch `claude/wayfinder-charter-domain-evolution` at
`3421071`, no longer on any branch):

| | Responsibility | Decides | Authority for | Does not own | With no software |
|---|---|---|---|---|---|
| R5 | **Establishing** | That a selection is in force for an environment; the force of each item there; what may relax it; which revision is taken up and when | What is in force where, with the decision and its stated basis | Who holds the authority: the organisational domain locates that | The director signs the handbook into effect from Monday |

with this sentence above the table: "They elaborate *establishing what
applies* in the logical architecture and do not replace it."

**Current** (`main` at `dcc4f32`):

| | Responsibility | Decides | Authority for | Does not own | With no software |
|---|---|---|---|---|---|
| R5 | **Adopting** (putting in force) | That a selection is in force for an environment; the force of each item there; what may relax it; which revision is taken up and when | What is in force where, with the decision and its stated basis | Who holds the authority: the organisational domain locates that | The director signs the handbook into effect from Monday |

with this in its place: "They do not replace the ten responsibilities of
the logical architecture, and they do not all elaborate *establishing what
applies*: the mapping below says which do, and which are acts of an actor
that is not among the ten." And, under the mapping: "R5 is named
*Adopting* so that it is not read as the logical architecture's
*Establishing what applies*, which is R6."

**What changed.** The name only; the four descriptive columns are
identical. The rename was made at landing.

**For and against.**

- *For Adopting:* it removes a real collision. The logical architecture's
  *Establishing what applies* is a deterministic responsibility; R5 is an
  authorised decision. One word for both invites the reading that the
  service decides.
- *For Adopting:* it matches ruling D4, "Separate established adoption from
  operational applicability", and the phrase "authorised adoption of revisions" in
  N3.
- *Against, or to reconcile:* the rest of the reference still says
  *establish* for this act: "whoever may establish", "the record of what
  is established", X-30, X-74 and X-78, the glossary's "established",
  and the clarification's "recommendation, confirmation and
  establishment". R5 is now the only place that says *Adopting* for it.
  Either the name is local to this table, or the other uses follow.
- *A distinction that may be wanted:* an organisation *adopts* material
  into its Charter, and a Charter is *established* for an environment.
  If those are two acts, R5 as worded covers both.

## 5. The mapping to the ten logical responsibilities: a separate decision

The mapping is in **Annex B**, unchanged. It was added at landing, "as
the implementer's reading" in the words of issue 40. It can be accepted,
corrected or dropped without touching R1 to R8.

What it claims:

| Claim | Rows |
|---|---|
| Five of the eight are "not among the ten" | R1, R2, R3, R4, R5 |
| One is exactly *Establishing what applies* | R6 |
| One is split between *Operational record* and *Establishing what applies* | R7 |
| One is *Performing work*, or *Coordinating work* for a coordinator | R8 |

Points to decide:

1. **Is "not among the ten" right for five of eight?** If so, the ten do
   not cover authoring, offering, discovery, composition or adoption of
   ways of working, and the logical architecture has a gap or a
   deliberate boundary there. If not, the ten need a reading under which
   they do. The prior text said all eight "elaborate *establishing what
   applies*", which was too broad; the current text may be too narrow.
2. **R5 and *Establishing who may decide*.** The mapping says R5 is "an
   authorised decision by whoever may decide, located by *Establishing
   who may decide*". Locating the authority is among the ten; the
   decision itself is said not to be. Whether an authorised decision
   about what is in force belongs to no logical responsibility is the
   sharpest question in the mapping.
3. **R6 as the whole of *Establishing what applies*.** This makes that
   responsibility purely deterministic resolution. The record of what is
   in force, which R5 is "authority for", then has no home among the ten
   except through R7.
4. **R7's split.** Three keepers are named on the knowledge page. The
   mapping assigns references to *Establishing what applies* and the
   rest "in part" to *Operational record*. The parts are not delimited.
5. **R8 and the consumer.** R8 maps to performing and coordinating work.
   The interviewing or recommending consumer of the clarification of
   12 December is an R3 and R4 actor, and so "not among the ten".

The preparing session's view, as a recommendation and not a finding:
decide R1 to R8 first, and treat the mapping as a question put to the
logical architecture, not as a property of these eight.

## Limits

- Prepared by one agent session from the landed pages and its own earlier
  branch. Nothing was executed.
- The rationale for withdrawing X-75 and for renaming R5 is reconstructed
  from what the landed pages say. Both changes were made at landing by
  another session, whose reasoning beyond the pages was not available.
- "Original" wording is from `main` at `5722e8f`, the baseline of the
  commission; earlier history of those rows was not examined.
- The annexes are copied by script. Links were rewritten to absolute
  addresses at `dcc4f32` and headings lowered; no other change was made.
  The copies were not compared word for word by a second reader.

## Annex A. R1 to R8, as worded

From [knowledge, establishment and guidance](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/architecture/domain/knowledge-establishment-and-guidance.md#responsibilities).

#### Responsibilities

**Candidate.** Eight logical responsibilities. None is assumed to be a
service, a repository or a component; one party may carry several, and
each can be done with no software. They do not replace the ten
[responsibilities of the logical architecture](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/architecture/logical-architecture.md#the-responsibilities),
and they do not all elaborate *establishing what applies*: the
[mapping below](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/architecture/domain/knowledge-establishment-and-guidance.md#how-these-relate-to-the-logical-architecture) says which
do, and which are acts of an actor that is not among the ten.

| | Responsibility | Decides | Authority for | Does not own | With no software |
|---|---|---|---|---|---|
| R1 | **Authoring and maintaining** ways of working | What a practice says; its rationale; the benefit intended; the circumstances and forces it is written for and against; alternatives; when it is revised or retired | The content, its revisions, and where it came from | Whether anyone adopts it. Its force anywhere | A handbook and its editor |
| R2 | **Representing and offering** | The form, and what a publisher states for material to be offered | That a given revision was offered, and by whom | The meaning of the kinds and relations, which is the Charter domain's. The material | A shelf of handbooks with a catalogue card each |
| R3 | **Discovering and assessing** what is offered | Nothing; it is a reader's act of judgement | Nothing | Selection | Browsing the shelf |
| R4 | **Selecting and composing** | Which ways of working to propose for an environment, and why; which relationships to add between material from different authors | The proposal, and the relationships the composer added | Putting anything in force. The relationships authors stated | A draft staff handbook, circulated, with cross-references between the manuals it draws on |
| R5 | **Adopting** (putting in force) | That a selection is in force for an environment; the force of each item there; what may relax it; which revision is taken up and when | What is in force where, with the decision and its stated basis | Who holds the authority: the organisational domain locates that | The director signs the handbook into effect from Monday |
| R6 | **Resolving** what pertains | Nothing about the work. How established items combine, by stated rules | The answer for the stated circumstances, and its reference | Content. Force. Suitability. Compliance. Enforcement | Someone who knows the handbook says which chapters concern you |
| R7 | **Keeping history intelligible** | Nothing | Three things with three keepers: see [information ownership](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/architecture/domain/knowledge-establishment-and-guidance.md#information-ownership) | Judging past work | Old editions in the archive; the minute book; the job file |
| R8 | **Using** what applies during work | How to do the work; what suits; whether to report a deviation; when to ask again | Its own account of what it asked, was told and did | The answer. Any copy that competes with it | A worker who asks, weighs, acts and says honestly what they did |

R3, R4 and R8 are judgement. R5 is authorised decision. R6 is the only one
that is purely deterministic. R1 is knowledge work, and R2 and R7 are
keeping.

## Annex B. The mapping to the ten, as worded

From [the same page](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/architecture/domain/knowledge-establishment-and-guidance.md#how-these-relate-to-the-logical-architecture).

##### How these relate to the logical architecture

**Candidate.** Read against the ten responsibilities of the
[logical architecture](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/architecture/logical-architecture.md#the-responsibilities):

| | Eight responsibilities here | The logical architecture's ten |
|---|---|---|
| R1 | Authoring and maintaining | Not among the ten. An author's work; what it produces is what *Establishing what applies* draws on |
| R2 | Representing and offering | Not among the ten. A publisher's work, the offering that *Establishing what applies* draws on |
| R3 | Discovering and assessing | Not among the ten. A reader's act of judgement |
| R4 | Selecting and composing | Not among the ten. An actor's act of judgement; the proposal puts nothing in force |
| R5 | Adopting (putting in force) | Not among the ten. An authorised decision by whoever may decide, located by *Establishing who may decide*; what is in force is then drawn on by *Establishing what applies* |
| R6 | Resolving what pertains | *Establishing what applies* |
| R7 | Keeping history intelligible | In part *Operational record*; in part *Establishing what applies*, for its references. The other keepers are on [information ownership](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/architecture/domain/knowledge-establishment-and-guidance.md#information-ownership) |
| R8 | Using what applies during work | *Performing work*; *Coordinating work* where the asker is a coordinator |

R5 is named *Adopting* so that it is not read as the logical architecture's
*Establishing what applies*, which is R6.

**The tool that uses material need not own or publish it** (**Decided**,
direction of 12 December, part 3). R1 and R2 are therefore not tied to R8:
a recipe followed by one coordinating tool may be written and published by
anyone. Who authors, publishes and may carry over such workflow artefacts
is
[open](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/plans/open-decisions.md#charter-matters-left-open-on-12-december-2026).

## Annex C. K-1 to K-7, as worded

From [collaborations around ways of working](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/architecture/domain/guidance-collaborations.md).

#### Reading the diagrams

Participants are responsibilities and people. No arrow is a call, a
transport or a process boundary, and none need be an asynchronous event.
Three participants recur.

| In the diagrams | Is |
|---|---|
| **The offering** | What has been published to choose from (R2), holding what authors wrote (R1). |
| **Record of what is established** | The keeper of what is in force for an environment, with each item's force and the decision behind it (R5). |
| **Resolution** | The deterministic part (R6): it evaluates and combines, and judges nothing. |

The page's participants and the
[collaboration catalogue's](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/architecture/domain/collaboration-catalogue.md) are the same
things under different names. The exchange tables below use this page's
names.

| On this page | In the catalogue |
|---|---|
| Resolution | The Charter domain, in its deterministic part |
| The record of what is established | The Charter domain, as keeper of what is in force |
| The offering | The offering, with its authors (X-31, X-46) |
| Whoever may establish; whoever made the uptake decision | Whoever holds authority over the governance in force |
| The asker | Any participant (X-29) |
| Whoever selects | Whoever selects |
| Whoever composes | An actor: whoever selects, when composing a proposal |
| Whoever holds the draft | An actor: the selector, or whoever the composer hands the draft to |
| Whoever coordinates; the performer | Operational coordination; performers |
| Those affected; anyone holding a reference | The same |

**Decided:** resolution is deterministic, and actors interpret
circumstances, assess suitability and decide
([Charter domain](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/architecture/domain/charter-domain.md#a-deterministic-service-judgement-with-actors)).
In every diagram a note marks where an actor judges.

In the terms of the library example on
[knowledge, establishment and guidance](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/architecture/domain/knowledge-establishment-and-guidance.md#a-library-as-a-way-of-seeing-it)
(*direction, as relayed*): K-1 is browsing the shelves; K-2 is choosing
books and deciding to live by them; K-3 and K-7 are consulting the
relevant teachings as activities change; K-4 is asking whoever has the
authority when two teachings that bind cannot both be followed; K-5 is a
new edition arriving; K-6 is finding out which edition someone was
working from. In none of them does the librarian decide how the patron
lives.

#### K-1. Reading what is on offer, with nothing but the material

*Purpose.* A person or an agent decides whether a collection of ways of
working is worth adopting, and learns from it, before anything is
installed, registered or selected.

*Takes part.* A reader (R3). Authors and a publisher (R1, R2), through
what they wrote.

*What the material says for itself.* For each practice: what it asks; why,
and the benefit intended; the circumstances it pertains to; the forces
that favour it and those that work against it; what it costs; what could
be done instead; how it goes wrong; what it relates to. For each
collection: what it is for, whom it is for and what it presumes.

**Decided** (rulings on intellectual representation, D7): such
considerations are optional, are kept distinct from one another, and not
every artefact need have every one; they are made available "without
interpreting [their] intellectual meaning or determining suitability".

This is a description of what a reader must be able to learn. It is not
a list of fields: any of it may be carried in prose, and no concern needs
a dedicated place in a form. Cost and "how it goes wrong" are often one
thing. "The circumstances it pertains to" is two things: a small part is
applicability that a mechanism can evaluate, such as a language or an
activity; most is information about suitability, for the reader to weigh.

*Worked examples, as evidence.* Three draft revisions of existing
artefacts show what this looks like in practice. They are proposals in
another repository, not adopted content. A practice against
over-building states its forces, its consequences and its rationale, and
shows how a prompt for reflection had become a gate. A practice of
experiments that are allowed to fail separates applicability that a
mechanism can evaluate (the activity) from suitability (enabling and
resisting forces), and records that a safety-critical or regulated
setting "is not a prohibition" and changes the form of the experiment to
a simulation or a sandbox. A rule on handling credentials shows an author
who forecloses discretion, so that "did not say" and "says there is no
exception" read differently. Each marks what was recovered from a source,
what is the reviser's, and what is not known.

*Before and after.* Before: nothing. After: the reader can say which
practices pertain to their kind of work, what adopting each would ask, and
what each author says about where it serves.

*Judgement.* All of it is the reader's.

*Fails when.* The reader cannot tell what a practice is for, or where it
serves, without a tool that interprets it, or without reading the
relationships around it. That is a failure of authoring and offering. It
is not repaired by resolution.

*Guarantee asked.* The material is intelligible on its own. No exchange
with any service is needed to read it. Where an author did not say whether
a force matters, that is told apart from saying it does not.

*May vary.* File form, site, index, search.

#### K-2. Establishing what a group will work by

*Purpose.* Ways of working are chosen for an environment, looked at, and
put in force by someone entitled to.

*Takes part.* Whoever selects (R4). Resolution (R6). Whoever may establish
(R5), located by the organisational domain. Those affected.

```mermaid
sequenceDiagram
    autonumber
    actor S as Whoever selects
    participant O as The offering
    participant R as Resolution
    actor A as Whoever may establish
    participant K as Record of what is established
    actor P as Those affected

    S->>O: query X-42: what is offered that pertains to these circumstances, and what do its authors say of it?
    O-->>S: the material, with stated relationships and authors' accounts
    Note over S: The selector reads the environment, weighs forces, values and trade-offs, composes a proposal, and may connect material from different authors (X-80, held with the draft)
    S->>R: query X-37: what would this selection bring into force?
    R-->>S: its consequences, or "cannot be composed" with the reason
    S->>A: command: request for a decision, with the proposal and its trade-offs
    alt the holder adopts it
        A->>K: command X-30 with X-74 (and any X-80 held with the draft): in force here, each item's force, my basis
        K-->>A: recorded, with its reference
        K-)P: fact X-18 with X-77: what is now in force and what changed
    else the holder declines or asks for changes
        A-->>S: decision: not adopted, with the reason
    else nobody can be identified who may decide
        Note over S,A: "Who may establish" is not established. Nothing is in force.
    end
```

*Composition.* *Architect-endorsed direction, relayed.* Whoever composes may add
relationships between material from different authors, which is how five
independently written collections become one body of knowledge for an
organisation. The added relationships are the composer's and are told
apart from the authors'. Connecting two things confers no authority, and
adopting a principle does not adopt every practice derived from it.

*What the selector intends* (**Decided**, [the Architect's revised rulings of 12 December 2026](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md), section
7, J2 and J3). "Prefer explicit adoption over implicit universal
inclusion. Distinguish omitted update fields from explicitly empty
selections." "Preserve unmentioned selections unless replacement is
explicitly intended. Establishment, modification and scoped replacement
are meaningful consumer intentions." So establishing for the first time,
changing part of what is established and replacing a stated part of it
are three intentions, and saying nothing about something is not the same
as selecting none of it. Starter selections may make a first
establishment convenient.

*An interview belongs to whoever conducts it* (**Decided**, J1). "The
interaction belongs to a consumer, not necessarily Core. Charter should
independently provide the deterministic knowledge, relationship,
value-assessment and establishment capabilities that support an
incremental interview."

*The interview is intelligent and adaptive* (**Decided**, [the Architect's clarification of 12 December 2026 on AI-assisted establishment, values and Creeds](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/context/architect-clarification-2026-12-12-ai-assisted-establishment.md),
sections [1](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/context/architect-clarification-2026-12-12-ai-assisted-establishment.md#1-immediate-correction-of-interpretation) to [3](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/context/architect-clarification-2026-12-12-ai-assisted-establishment.md#3-authored-interview-material--i-a) and [8](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/context/architect-clarification-2026-12-12-ai-assisted-establishment.md#8-requested-reconciliation); see [Sources](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/architecture/domain/guidance-collaborations.md#sources)). Questions chosen by a model
and AI-assisted selection of aligned material are "intended
capabilities, not departures required by the deterministic boundary".
An interviewing agent should be able to interpret earlier answers and
choose follow-up questions; discover relevant values, principles,
paradigms, directives and supporting material; retrieve relationships,
environmental considerations and attributed impact assessments; identify
ambiguities, competing preferences and inconsistent positions; present
scenarios and explore trade-offs; recommend material and candidate
compositions, and revise them; and assist with establishing and later
reassessing a Creed and a Charter. "The interview is not merely an
extraction mechanism for pre-existing preferences. It should help the
interviewee develop, challenge and articulate an informed position." "Do
not reduce this capability to a fixed questionnaire."

*Authored interview material.* **Decided**, same clarification, section
[3](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/context/architect-clarification-2026-12-12-ai-assisted-establishment.md#3-authored-interview-material--i-a): "An authored question bank is a useful addition to the intellectual
offering." Questions, scenarios and exercises may be associated with
values, principles, paradigms and environmental forces, and serve
"human-led, AI-assisted or otherwise automated interviews". It is not
"an exhaustive script" and does not "prevent an interviewing agent from
formulating additional questions". "Explore reuse of the existing
intellectual artefact and relationship mechanisms before introducing a
dedicated interview subsystem."

**Candidate**, a reading of the above and not part of it: X-36 offers
material to draw on; it does not fix what is asked.

*Ways of eliciting.* **Decided**, section [5](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/context/architect-clarification-2026-12-12-ai-assisted-establishment.md#5-trade-offs-and-acquiescence): "Forced-choice exercises,
constant-sum allocation, comparative scenarios and explicit
deprioritisation are useful elicitation techniques. They should remain
available without becoming universally prescribed interview procedures."
Their purpose is "to reveal meaningful preferences and tensions, not to
manufacture a complete numerical profile".

*Whose statement it is.* **Decided**, section [6](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/context/architect-clarification-2026-12-12-ai-assisted-establishment.md#6-provenance-and-establishment--cr-6). Five things are told
apart and attributed: "Statements made directly by the interviewee";
"Interpretations inferred from their answers"; "Recommendations
generated by an interview agent"; "Inherited organisational or project
material"; and "Statements confirmed or established by an appropriately
authorised actor". "An AI-generated interpretation must not silently
become an established belief attributed to the interviewee." "An agent
may prepare and, where authorised, establish material on behalf of
another actor. Its contribution and authority must remain intelligible."
"Preserve the distinction between recommendation, confirmation and
establishment."

**Candidate**, a reading of the above and not part of it: this sharpens
X-43 and G-K3; provenance says which of the five a statement is.

*Authority.* A proposal carries none. The establishment carries the
decider's. The record states the basis as the decider gave it and does not
verify it.

*Judgement.* The selector's, for what to propose. The holder's, for
whether to adopt it. Resolution returns consequences only: it does not
propose, rank or recommend.

*Before and after.* Before: an offering can be read. After: either
something is in force for the environment, with its decider and basis
recorded and those affected told, or nothing changed.

*Fails or is interrupted when.*

- *The selection cannot be composed* (a required item is missing, or a
  binding exclusion applies to it): the answer says so. Nothing is
  recorded. **Decided** ([the Architect's revised rulings of 12 December 2026](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md#4-values-creeds-and-principles), section 4, V-B): "Refusal requires a
  legitimately established binding constraint applicable to the attempted
  composition, not merely an attributed statement." An author's statement
  that two things are incompatible, and an organisation's preference
  against combining them, are reported and refuse nothing.
- *The decider is not established*: nothing is in force. A pending request
  is not an approval.
- *The establishment is interrupted while being recorded*: afterwards
  either the earlier state is in force or the new one is, with its
  reference. There is no third state, and the decider can find out which.
- *Those affected were not told*: the establishment stands. Whoever next
  asks what applies learns of the change from the answer's reference.

*Guarantees asked.* Selecting puts nothing in force (**Decided** as to the
distinction of selection from activation, in the
[direction of 8 December 2026](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/context/architect-direction-2026-12-08-charter-cartography.md#offering-selection-and-activation);
that selecting therefore puts nothing in force is this page's reading, a
**Candidate**). What is
in force is attributable to a decider and a stated basis. A change says
what changed.

*May vary.* Whether an interview helps the selector; whether the proposal
is a document or a conversation; how those affected are told.

#### K-3. Asking what applies to a piece of work

*Purpose.* Anyone establishes which expectations pertain to a piece of
work, and how strongly, without following a recipe or invoking anything.

*Takes part.* An asker (R8): a coordinator when work is stated, a
performer when an attempt starts, or a person at any time. Resolution.

```mermaid
sequenceDiagram
    autonumber
    actor Q as The asker
    participant R as Resolution
    participant K as Record of what is established
    participant O as The offering

    Note over Q: The asker reads the circumstances and states what it knows of them
    Q->>R: query X-29 with X-73: what applies to this work, in these circumstances, now?
    R->>K: what is in force for this environment, with each item's force
    R->>O: the content at the revisions in force
    alt something pertains
        R-->>Q: X-16: these apply. Each item: source, force, why it pertains, its author's account. A reference.
    else nothing pertains
        R-->>Q: X-16: nothing applies. A reference.
    else binding items cannot both be met, or nothing is established here
        R-->>Q: X-16: not established, and why. X-19: what would settle it, and who may.
    else a source could not be read
        R-->>Q: could not answer, and why. Not "nothing applies".
    end
    Note over Q: The asker keeps the reference, weighs what advises against the circumstances, and decides how to proceed within what binds
```

*What the asker states (X-73).* The environment the work is in, and what
it knows of the forces that bear on the work: the kind of activity
(analysis, implementation, review, drafting, revision); the medium worked
in (a language, a kind of document); the performer's role; characteristics
of the Undertaking, such as its expected life or a regulatory regime; and
a recipe and a step, if one is being followed. Each but the first is
optional. A fuller statement gets a narrower answer; an emptier one gets a
wider answer, and never a wrong one. A preference is not a circumstance
and is never stated as one.

*Established and operational information are combined* (**Decided**,
[ruling D2](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/context/architect-rulings-2026-12-12-applicable-environment-semantics.md#d2--environmental-information)). Whoever establishes states what holds for the environment as
a whole. Whoever asks states what holds for this work. The answer uses
both. Four things are told apart (**Decided**, ruling D2 and the
authorisation of the first increment, section 5):

| | What it is | What follows |
|---|---|---|
| **Refinement** | A statement that adds to what was established, or makes it more exact for this work | It is used. It may narrow the answer or widen it |
| **Contradiction** | A statement that cannot be true together with something established | It is surfaced, not silently resolved in either direction. It is not, by itself, anything more than a contradiction |
| **Unauthorised alteration** | A change to an established fact or constraint by someone with no authority to change it | It has no effect |
| **Deliberate circumvention** | Evading an applicable obligation on purpose | It is a matter of conduct, for people to judge on evidence |

"Charter must not infer intent from contradictory information"
(**Decided**, [the authorisation of the first increment](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/context/architect-authorisation-2026-12-12-enlightened-kitty-i1.md), section 5). The first three can be told from the information itself.
The fourth cannot: it is never concluded by the deterministic part, and a
contradiction is never reported as one.

There is no universal rule that what an asker states may only tighten
what applies: "Do not impose a universal rule that requester-supplied
information may only tighten applicability" (**Decided**, ruling D2).
"Providing accurate information about the current environment does not
inherently constitute an attempt to relax governance" (ruling D1). "The concrete mechanism for protecting established information remains
open. Protected and releasable facets are candidate mechanisms, not
approved architectural requirements."

*What each item of the answer carries.* Where it comes from: the material
and its revision. Its force here, and who made it so. Why it pertains: by
which stated circumstance, or because another item requires it or merely
points to it, and whether that relationship is an author's or was added
by whoever composed. Its author's account of where it serves, unjudged.
Where it binds, what it binds: an outcome, or a manner of reaching one
(*Architect-endorsed direction, relayed*).

*Applicability has two sources.* The author's conditions, and the scope
that whoever established the item gave it. Both are explicit, and either
can narrow the answer.

*Five states of an obligation are kept distinct* (**Decided**,
[ruling D1](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/context/architect-rulings-2026-12-12-applicable-environment-semantics.md#d1--conditional-obligations)). "Applicability conditions may define the scope of binding
obligations."

| State | Means | Who establishes it |
|---|---|---|
| **Applicable** | Its conditions are met by what is established and stated. It binds this work | Evaluation |
| **Inapplicable** | An explicit condition is unmet. It is outside its own scope here | Evaluation |
| **Undetermined** | A condition cannot be evaluated from what is known | Evaluation says so; an actor resolves it or refers it |
| **Authorised exception** | It is applicable, and someone with authority over it decided that it need not be met in this case | A decision ([K-4](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/architecture/domain/guidance-collaborations.md#k-4-competing-expectations)) |
| **Unauthorised circumvention** | It is applicable and was evaded, with no such decision | People, on evidence. It is never inferred from the information supplied |

"Inapplicability is not an exemption." An inapplicable obligation was
never owed for this work; an exception relaxes one that is. The two are
recorded differently and by different parties.

*What the answer does with each item.* Each item is judged on its own
conditions only. The same three outcomes hold for an item that advises.

- An *applicable* item is in the answer. An item that declares no
  condition is applicable wherever it was adopted.
- An *inapplicable* item is not in the answer. That it was left out, by
  which condition and on which fact, can be learned, so that nothing
  disappears without a trace.
- An *undetermined* item is in the answer, marked, with the open condition
  and what its author wrote. **Decided**
  ([ruling D3](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/context/architect-rulings-2026-12-12-applicable-environment-semantics.md#d3--undetermined-applicability)):
  "Preserve uncertainty explicitly. Do not silently discard potentially
  applicable obligations when information is insufficient. Equally, do not
  automatically treat undetermined applicability as established
  applicability. Provide sufficient information for actors to resolve
  uncertainty or refer decisions where necessary."

"Binds" here means normative force. It does not mean that an item may
not be deselected, which is a different fact. *Architect-endorsed direction, relayed.*
Force is established by whoever adopts: "An author's strong conviction
does not itself establish governance authority over consumers." A
relationship between items carries no force by itself. How force is
represented is open.

An author's account of enabling and resisting forces is not matched
against the stated facts. It is given to the actor as written.
**Decided** for now (rulings on intellectual representation, D8):
deriving forces, implicit inference and automated judgement of
suitability are deferred, and explicit deterministic relationships "may
be investigated subsequently".

The conditions that are evaluated refer to facets that those who write
the knowledge declare, under a grammar that knows nothing of any domain
(**Decided**, D5). A facet shared between collections means one thing.

A binding item is never left out because its suitability is in doubt:
suitability does not remove an obligation, and the absence of suitability
does not create a prohibition. **Decided** ([direction of 12 December 2026](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/context/architect-direction-2026-12-12-sense-making-and-charter-boundary.md), part 1):
"Suitability does not imply obligation. Unfavourable circumstances do not
automatically imply prohibition." That suitability does not remove an
obligation is this page's reading of it (**Candidate**).

*Adoption and operational applicability are separate* (**Decided**,
[ruling D4](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/context/architect-rulings-2026-12-12-applicable-environment-semantics.md#d4--adoption-and-operational-applicability)). "An adopted artefact may remain part of an established
Charter without pertaining to every activity. Changing activities need
not change the activation." Scenario S-3 below and the
[worked example](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/architecture/domain/knowledge-establishment-and-guidance.md#example) show
it.

The rulings settle meaning. **Decided**
([applicable-environment semantics](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/context/architect-rulings-2026-12-12-applicable-environment-semantics.md),
closing instruction): "Do not interpret these rulings as approval of a
particular schema, facet grammar, migration mechanism or API change." How
the existing service's behaviour changes, where it admits without a mark an
item whose condition it cannot evaluate, is a matter for the design of the
capability.

*Three answers and one failure.* *These apply*, *nothing applies* and
*not established* are answers. *Could not answer* is a failure and is
never reported as any of them.

*Fails or is interrupted when.*

- *Could not answer.* What the asker then does is not resolution's to say.
  For work on which binding expectations may bear, the cautious reading is
  to treat it as *not established* and refer it. For light work an asker
  may proceed on the last answer it holds, naming its revision. Which
  reading holds is governance for the environment.
- *The asker is interrupted after asking.* Nothing is owed. Asking changed
  nothing.
- *An attempt is taken over.* The successor asks again: a new attempt and a
  new answer. The earlier attempt keeps the reference it had.
- *The answer is a copy.* It names the revision it was copied from and
  claims no currency.

*Guarantee asked.* The
[applicable expectations](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/architecture/domain/guarantees.md#applicable-expectations)
guarantee, with two clauses added: an item that is in the answer only
because another points to it says so and is never presented as selected;
and a requirement that is not met is said, not passed over.

*May vary.* Depth; whether text travels with the answer; caching; how the
reference is computed; whether the asker is a person reading a page.

#### K-4. Competing expectations

*Purpose.* Where two expectations that bind cannot both be met, the
conflict reaches someone who may judge it. It is not settled by the
performer, by a tool or by reading order (**Candidate**). **Decided**
([disposition of 11 December 2026](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/context/architect-disposition-2026-12-11-hidden-treasure.md),
section 3.2): "Surface unresolved conflicts for appropriate judgement."

```mermaid
sequenceDiagram
    autonumber
    actor P as Performer
    participant R as Resolution
    actor C as Whoever coordinates
    participant G as Establishing who may decide
    actor H as Whoever made an item binding
    participant K as Record of what is established

    P->>R: query X-29 with X-73: what applies?
    R-->>P: not established: items A and B bind and cannot both be met
    P->>C: fact: I cannot establish what applies to this work, and here is why
    C->>G: query: who may relax A, and who may relax B?
    alt a holder is established
        G-->>C: a holder, with scope
        C->>H: command: request for a decision, with both items and what waits
        alt the holder decides
            H->>K: command X-30 with X-74: an exception for this case, or a change
            K-)C: fact X-18 with X-77
            C->>P: what may continue
            P->>R: query X-29, again
        else no answer
            Note over C,H: Silence establishes nothing. The work stays as it was.
        end
    else no one is established
        G-->>C: not established
        Note over C: The accountable party for the Undertaking holds the open question
    end
```

*Meaning.* An exception is a decision by someone with authority over the
expectation, for a stated case, with a reason. **Decided** (rulings on
intellectual representation, D10): what an author declares as allowances
and what a governing authority may grant are distinct. An author who
declared none, or said nothing, has not thereby barred an authority from
authorising an exception. "Unspecified", "explicitly none" and
"specified" are three different things an author may have said. It is recorded with what is
established, because it changes what applies to that case. A preference
never produces this collaboration: a binding item holds over a preference
whoever holds the preference.

*What is deterministic.* Finding that two established binding items
cannot both be met, where that is stated or follows from stated
exclusions. Nothing else.

*What may continue meanwhile* is coordination's decision. Work that
neither item touches is not held.

*Fails or is interrupted when.* The referral is not answered: authority
stays where it was. The coordinator goes away: the open question is an
outstanding obligation and passes with the role
([information ownership](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/architecture/domain/information-ownership.md#who-is-the-authority-for-what)).

*Guarantee asked.* No performer is left bound by two expectations it
cannot both meet without the conflict having been stated to someone who
may judge it.

*Limit.* It rests on the one scenario behind the
[rules of combination](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/architecture/domain/contextual-governance.md#rules-of-combination).

#### K-5. What applies changes while work is under way

*Purpose.* Work continues under what applies now, and what applied earlier
can still be told apart from it.

```mermaid
sequenceDiagram
    autonumber
    actor Au as Author and publisher
    participant O as The offering
    participant K as Record of what is established
    actor A as Whoever may establish
    actor C as Whoever coordinates
    actor P as Performer

    Au->>O: fact X-31: a new revision is offered, with what changed
    O->>K: fact X-31: the revision, with what changed
    K-)A: notification X-40: a revision exists of something you established
    alt uptake was decided in advance as "at once" (the default)
        K-)C: fact X-18 with X-77: in force now, what changed, under whose standing decision
    else the holder decides for this revision
        A->>K: command X-78: at once, at a stated boundary, or held
        K-)C: fact X-18 with X-77, when it takes effect
    else a hold cannot be kept
        K-)A: notification X-79: the held revision is no longer available
        Note over K,A: Nothing is taken up in its place until someone decides
    end
    Note over C: The coordinator judges what this means for work in flight
    C->>P: what continues, what is reassessed
    Note over P: At the next attempt the performer asks again (K-3)
```

*Order.* The record of what is established learns of a revision (X-31)
before it says anything: it sends the notice X-40 and the fact X-18, and
the offering sends neither.

*Meaning.* **Decided**
([interview of 1 December 2026](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/context/architect-interview-2026-12-01.md), question 5:
"Intended: governance is live"; [direction of 8 December 2026](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/context/architect-direction-2026-12-08-charter-cartography.md), work package D:
"Do not assume universal revision pinning or universal immediate
adoption."). Read here as: taking a
revision up at once is a standing decision that an authority holder may
make in advance, and it is the default. Holding is also a decision.
Neither happens by nobody deciding.

*Judgement.* Whether a new revision still suits is the holder's to judge;
the notice says that a revision exists and what changed, and says nothing
about suitability. What a change means for work in flight is the
coordinator's.

*A change has a scope.* Work the change does not touch is not reassessed.
Evidence gathered earlier remains evidence of what it showed.

*Four things about a revision* (**Decided**, [the Architect's revised rulings of 12 December 2026](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md), N3).
"Distinguish availability of offering revisions, authorised adoption of
revisions, operational use of established governance and preservation of
historical evidence. Deployment-level availability control and
consumer-level revision adoption are complementary responsibilities."
X-31 concerns the first, X-78 the second, K-3 the third and K-6 the
fourth.
*Direction, as relayed* (the delegate's fuller afternoon response; see
[Sources](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/architecture/domain/guidance-collaborations.md#sources)): "Publication of a third edition does not by itself
mean an organisation adopted it in place of its second edition.
Explicitly established live-update policies may legitimately choose that
behaviour; the architecture must not silently equate publication with
adoption in every case."

*Recipes.* Whether work in flight keeps the recipe revision it began with
is [open](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/plans/open-decisions.md#recipes-and-binding-governance-in-charter).
"At a stated boundary" is where that question would be answered.

*Fails or is interrupted when.* Nobody was told: the next answer carries a
new reference, and a consumer that compares references notices. The change
arrives mid-attempt: the attempt keeps the reference it started with.

*Guarantee asked.* Nothing is silently switched and nothing is silently
held. A hold that cannot be kept is reported to the holder (X-79). A
broken hold leaves the environment on its prior revision, or with nothing
in force, until X-78 is decided again.

#### K-6. Reading an old decision

*Purpose.* Someone looking at earlier work, a decision or a piece of
assurance evidence can tell what applied when it was done.

```mermaid
sequenceDiagram
    autonumber
    actor Rd as A later reader
    participant W as Record of the work
    participant K as Record of what is established
    participant O as The offering, at earlier revisions

    Rd->>W: query: what was done, and under what?
    W-->>Rd: the attempt, its outcome, the circumstances as stated then, and the reference it kept
    Rd->>K: query X-76: what did this reference name?
    alt still retrievable
        K->>O: the content at those revisions
        K-->>Rd: what was in force then, each item with its force then
    else partly retrievable
        K-->>Rd: what is still known, and what is no longer retrievable, with the reason
    else not retrievable
        K-->>Rd: no longer retrievable. The reference still shows that something was named.
    end
    Note over Rd: Whether the old evidence assures anything now is a separate judgement
```

*Meaning.* Four things stay distinct (**Decided**, [direction of 1 December 2026](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/context/architect-direction-2026-12-01-wayfinder-and-charter.md#3-live-governance-and-historical-reproducibility),
section 3): what applies now, what applied then, the evidence of what was
done, and the recipe the work followed. The direction's fourth is "The
definition of the Mission being undertaken"; reading it as the recipe is
this page's (**Candidate**).

*Proportion.* What applied "stays knowable in proportion". A correction of
six misprints needs a reference and no more. A regulated release may need
the content kept. How long and by whom is governance for the environment.
**No mechanism is chosen** (**Decided**, same direction: "Do not
prematurely select mechanisms for historical reconstruction."). The collaboration asks one thing of any mechanism: an honest
answer to X-76, including "no longer retrievable".

*Fails when.* A reference is presented as reproducibility while what it
names is gone. The breach is the silence, not the loss.

#### K-7. A coordinator and a performer using what applies

*Purpose.* Those who coordinate and perform work, under any arrangement,
use applicable governance without reproducing it.

```mermaid
sequenceDiagram
    autonumber
    actor C as Whoever coordinates
    participant R as Resolution
    participant D as Delivering guidance to the performer
    actor P as Performer
    participant W as Record of the work

    C->>R: query X-29 with X-73, when the work is stated
    R-->>C: the answer and its reference
    C->>W: the Work Package, with the reference
    C->>P: command: request to perform
    P->>R: query X-29 with X-73, when the attempt starts
    R-->>D: the answer
    D-->>P: the answer in this performer's form, complete, or saying what was left out
    P->>W: the attempt, with its reference
    Note over P: The performer weighs what advises against the circumstances, and decides how to proceed within what binds
    P->>C: report, with any deviation stated honestly
    C->>W: what follows, and any acceptance names the reference it was judged under
```

*What a coordinator or performer supplies.* Its reading of the
circumstances (X-73). Its own record of the reference. Its judgement.

*What it relies on.* The answer, with source and force. The change facts.
Recipes, with the force governance gave them.

*What it does not do.* It does not resolve; a copy it holds names its
revision. It does not turn applicability into compliance. It does not ask
that the answer be shaped around its own lifecycle, state names, storage
or start-up. It does not treat "could not ask" as "nothing applies". It
need not own or publish what it consumes. **Decided** ([direction of 12 December 2026](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/context/architect-direction-2026-12-12-sense-making-and-charter-boundary.md), part 3): "Do not assume that the tool consuming an intellectual artefact must own or publish that artefact."

*What resolution does not do.* It does not know the coordinator's
arrangement. It does not read the environment, judge suitability, progress
work, block it or record it. It does not need the coordinator to exist.

*Guarantee asked.* For each kind of governance information a consumer
keeps, it can be told which representation is authoritative
([INV-03](https://github.com/open-kitty/wayfinder/blob/dcc4f32c7c65c433d609ceddb9f68e92ab39988a/docs/architecture/invariants.md)), and it is never the consumer's copy.
