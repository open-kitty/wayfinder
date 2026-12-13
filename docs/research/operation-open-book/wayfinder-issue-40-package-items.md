---
okf_version: "0.2"
title: "Open Book, Workstream D: items W40 and D.2"
description: "Wayfinder issue 40 as decision items in the form of the Open Book discussion package: wording, alternatives, decision required, consequences."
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
---

# Open Book, Workstream D: items W40 and D.2

> [!NOTE]
> **Research record, for a discussion.** The Wayfinder part of the Open
> Book discussion package, in that package's item form. The fuller
> account, with the pages' text in annexes, is the
> [input for discussion](./wayfinder-issue-40-input.md). Wording is quoted
> from Wayfinder `main` at `dcc4f32` unless another commit is named.
> **Every item is Candidate**: the pages are drafts, and landing them
> ratified nothing. Labels used: *documented* (on a landed draft page),
> *historical* (earlier wording), *interpretation* and *recommendation*
> (the preparing session's), *approved direction* (the Architect's, with
> its source).

*Approved direction* that frames every item: Charter is "a purely
deterministic service"; actors assess "applicability and suitability where
judgement is required" (direction of 12 December 2026, part 2). "Charter
itself does not require an LLM. Its consumers are not subject to that
restriction" (clarification of 12 December 2026). The boundary is
established. Its formulations below are open.

## Section 7. Wayfinder issue 40: the exchanges

Source for all wording: `docs/architecture/domain/charter-domain.md`,
"Charter composition exchanges"; *historical* wording from `main` at
`5722e8f`.

### W40-1. X-37

**Wording.**
- *Historical:* "Candidate Charter", kind "Query: the answer, as advice":
  "A proposed selection with rationale, alternatives, conflicts and what
  it would bring into force. Inspectable, not in force."
- *Documented, Candidate:* "Consequences of a selection", kind "Query: the
  answer": "For a selection the asker proposes: what it would bring into
  force, what it requires, which stated tensions and exclusions it
  contains, and what would change against what is in force.
  Deterministic. Inspectable, not in force. The proposal and its
  rationale are the selector's."

*Interpretation:* the composer of the proposal changed from the Charter
domain to the asker. Rationale and alternatives left the answer. Requires
and the difference against what is in force were added.

**Alternatives.**
- **(a) Confirm as restated.** Charter never proposes. Cost: a consumer
  must compose every candidate itself. Example: an interviewing agent
  drafts a selection, then asks X-37 what it would bring into force.
- **(b) Restated, plus deterministic enumeration.** Charter may also
  return the compositions that satisfy constraints the asker states. No
  judgement, and more useful to a simple consumer. Cost: a second
  meaning in one exchange, or a new exchange. Example: "every selection
  that includes the security floor and excludes nothing I named".
- **(c) Keep the historical name with a narrowed meaning.** Cost: "as
  advice" reads as judgement.

**Decision required.** (a), (b) or (c). *Recommendation:* (a) now; (b)
as a separate exchange if a consumer needs it.

**Consequences.** Under (a) and (b), recommending a composition is a
consumer's act and has no Charter exchange. K-2 depends on this item.

### W40-2. X-38

**Wording.**
- *Historical:* "Approach recommendation", "as advice": "Which applicable
  approaches suit the situation, and why, with trade-offs."
- *Documented, Candidate:* "Applicable approaches, with their authors'
  accounts": "The approaches that pertain to the circumstances the asker
  stated, each with what its author says of where it serves: favourable
  and unfavourable circumstances, benefits, costs, alternatives and
  stated relationships. Not ranked, and not a recommendation. Which suits
  is the actor's judgement."

*Interpretation:* "suit" became "pertain"; reasons became the authors'
own accounts; "not ranked" is new.

**Alternatives.**
- **(a) Confirm as restated**, unranked always. Simple. Cost: a consumer
  orders long answers itself.
- **(b) Unranked by default; ordered when the asker supplies the
  formula.** Deterministic, and matches what the collaborations page
  allows on X-37. Cost: a formula becomes part of the contract. Example:
  "order by my stated weights for speed and safety".

**Decision required.** Whether "not ranked" is absolute.
*Recommendation:* (b).

**Consequences.** K-3 uses X-38 for discretion. Under (a) the phrase is
stricter than the boundary requires.

### W40-3. X-39

**Wording.**
- *Historical:* "Where selected elements compete, support or exclude one
  another, and what each choice would cost."
- *Documented, Candidate:* "Where selected elements compete, support or
  exclude one another, in the words their authors gave. What each choice
  would cost here is for the actor to weigh."

**Alternatives.**
- **(a) Confirm as restated.** Costs are never Charter's.
- **(b) Restated, and say what may still be returned:** a cost an author
  stated, and what a selection deters per declared value. Cost: longer
  wording. Example: an author wrote "slows first delivery"; that is
  returned as the author's.

**Decision required.** Whether the row must name those two things.
*Recommendation:* (b); without it the row can be read as excluding
stated costs.

**Consequences.** Bears on the open value-calculation policy (V-C).

### W40-4. X-40

**Wording.**
- *Historical:* "A relevant change may make a selection or activation
  unsuitable. A request for attention."
- *Documented, Candidate:* "Something a selection or activation draws on
  has changed, and what changed. A request for attention. Whether the
  selection still suits is the holder's judgement."

*Interpretation:* the trigger was a judgement of relevance; it is now the
fact of change.

**Alternatives.**
- **(a) Confirm as restated.** Every change to what is drawn on notifies.
  Cost: more notices.
- **(b) Restated, filtered by declared interest.** The holder says which
  kinds of change it wants. Deterministic. Cost: an interest declaration
  to design. Example: "notify on changed force or withdrawn items, not on
  rewording".

**Decision required.** (a) or (b). *Recommendation:* (a) now; record (b)
as a need under N3.

**Consequences.** K-5 opens with this notice. Ruling N3 ("publication is
not adoption", as relayed) relies on it being a notice and not an update.

### W40-5. X-42

**Wording.**
- *Historical:* "Selection advice request": "Which ways of working suit
  this context?"
- *Documented, Candidate:* "Selection information request": "What is
  offered that pertains to these circumstances, and what do its authors
  say of it?", with "The asker states the circumstances."

**Alternatives.**
- **(a) Confirm as restated.**
- **(b) Merge X-42 with X-38's request side**, since both ask what
  pertains to stated circumstances. Cost: renumbering. Example: one
  query, used at establishment and during work.

**Decision required.** (a) or (b). *Recommendation:* (a); (b) is tidying
that can wait.

**Consequences.** None beyond naming.

### W40-6. X-75, withdrawn

**Wording.**
- *Historical* (branch `claude/wayfinder-charter-domain-evolution` at
  `3421071`, no longer on any branch): "Consequences of a selection", from Resolution, kind "Query:
  the answer (X-37, restated)", with the same meaning as restated X-37
  and one addition: "Where values are declared, it may add what can be
  calculated within the boundary: per value, what the selection enables,
  deters, leaves neutral or leaves unknown."
- *Documented, Candidate* (`guidance-collaborations.md`): "X-75, is
  withdrawn as a separate exchange: it is the same exchange as X-37
  (restated), so seven are defined here. Its id stays so that references
  to it remain stable."

*Interpretation of the rationale* (the withdrawal was made at landing by
another session): one exchange had two identifiers; the duplicate arose
because the collaborations were drafted before X-37 was restated; the
one addition survives as a note, "X-37 as used here".

**Alternatives.**
- **(a) Confirm the withdrawal**, and move the value-calculation note
  into X-37's own row. One exchange, one place.
- **(b) Reinstate X-75 for the value calculation only.** Keeps X-37
  minimal. Cost: two exchanges for one question.

**Decision required.** (a) or (b). *Recommendation:* (a).

**Consequences.** Under (a), X-37's row on the Charter domain page gains
a sentence.

## Section 6. D.2: the semantic contracts (D-A)

### D.2-1. The eight responsibilities, R1 to R8

**Wording.** *Documented, Candidate*
(`knowledge-establishment-and-guidance.md`, "Responsibilities"):

| | Responsibility | Decides | Does not own |
|---|---|---|---|
| R1 | "**Authoring and maintaining** ways of working" | "What a practice says; its rationale; the benefit intended; the circumstances and forces it is written for and against; alternatives; when it is revised or retired" | "Whether anyone adopts it. Its force anywhere" |
| R2 | "**Representing and offering**" | "The form, and what a publisher states for material to be offered" | "The meaning of the kinds and relations, which is the Charter domain's. The material" |
| R3 | "**Discovering and assessing** what is offered" | "Nothing; it is a reader's act of judgement" | "Selection" |
| R4 | "**Selecting and composing**" | "Which ways of working to propose for an environment, and why; which relationships to add between material from different authors" | "Putting anything in force. The relationships authors stated" |
| R5 | "**Adopting** (putting in force)" | "That a selection is in force for an environment; the force of each item there; what may relax it; which revision is taken up and when" | "Who holds the authority: the organisational domain locates that" |
| R6 | "**Resolving** what pertains" | "Nothing about the work. How established items combine, by stated rules" | "Content. Force. Suitability. Compliance. Enforcement" |
| R7 | "**Keeping history intelligible**" | "Nothing" | "Judging past work" |
| R8 | "**Using** what applies during work" | "How to do the work; what suits; whether to report a deviation; when to ask again" | "The answer. Any copy that competes with it" |

"R3, R4 and R8 are judgement. R5 is authorised decision. R6 is the only
one that is purely deterministic. R1 is knowledge work, and R2 and R7 are
keeping." The table's two further columns ("Authority for", "With no
software") are in the input's annex A.

**Alternatives.**
- **(a) Accept the eight as the division.** A stable vocabulary for
  Charter, Open-Packs and consumers. Cost: eight more names beside the
  ten.
- **(b) Accept the division by kind only** (judgement, authorised
  decision, deterministic, keeping), without eight named
  responsibilities. Lighter. Cost: the collaborations cite R-numbers.
- **(c) Fold R3 into R4 and R7 into its three keepers.** Fewer items.
  Cost: loses "reading what is on offer with no software" as a
  responsibility in its own right. Example: independent utility of a
  pack depends on R3 standing alone.

**Decision required.** (a), (b) or (c). *Recommendation:* (a).

**Consequences.** Settles who judges, who decides and what is
deterministic. Does not settle realisations, guarantees G-K1 to G-K15 or
exchanges X-73 to X-80.

### D.2-2. The seven collaborations, K-1 to K-7

**Wording.** *Documented, Candidate* (`guidance-collaborations.md`). The
purpose of each, in full; the complete text with diagrams is annex C of
the input.

- **K-1. Reading what is on offer, with nothing but the material.** "A
  person or an agent decides whether a collection of ways of working is
  worth adopting, and learns from it, before anything is installed,
  registered or selected."
- **K-2. Establishing what a group will work by.** "Ways of working are
  chosen for an environment, looked at, and put in force by someone
  entitled to."
- **K-3. Asking what applies to a piece of work.** "Anyone establishes
  which expectations pertain to a piece of work, and how strongly,
  without following a recipe or invoking anything."
- **K-4. Competing expectations.** "Where two expectations that bind
  cannot both be met, the conflict reaches someone who may judge it. It
  is not settled by the performer, by a tool or by reading order".
- **K-5. What applies changes while work is under way.** "Work continues
  under what applies now, and what applied earlier can still be told
  apart from it."
- **K-6. Reading an old decision.** "Someone looking at earlier work, a
  decision or a piece of assurance evidence can tell what applied when it
  was done."
- **K-7. A coordinator and a performer using what applies.** "Those who
  coordinate and perform work, under any arrangement, use applicable
  governance without reproducing it."

**Alternatives.**
- **(a) Accept the seven as the situations a realisation must serve.**
  Gives qualification scenarios a source. Cost: each K names Candidate
  guarantees and exchanges that are then presumed.
- **(b) Accept purposes only; leave participants, order and guarantees
  Candidate.** Smaller commitment. Example: K-5's purpose stands while
  its uptake mechanics wait on N3.
- **(c) Accept a subset.** K-1, K-2 and K-3 are the ones the first
  applicable-environment increment exercises; K-4 to K-7 wait.

**Decision required.** (a), (b) or (c). *Recommendation:* (b).

**Consequences.** Under (b), the collaborations become the stated intent
that journeys J1 to J12 are checked against, with no contract detail
ratified.

### D.2-3. R5, named "Adopting"

**Wording.**
- *Historical* (branch at `3421071`, no longer on any branch): "R5 | **Establishing**", under "They
  elaborate *establishing what applies* in the logical architecture and
  do not replace it."
- *Documented, Candidate:* "R5 | **Adopting** (putting in force)", with
  "R5 is named *Adopting* so that it is not read as the logical
  architecture's *Establishing what applies*, which is R6." The four
  descriptive columns are unchanged.

**Alternatives.**
- **(a) Keep "Adopting".** Removes the collision with *Establishing what
  applies*, and matches ruling D4, "Separate established adoption from
  operational applicability". Cost: the rest of the reference says "establish" for
  this act ("whoever may establish", X-30, X-74, X-78; the
  clarification's "recommendation, confirmation and establishment").
- **(b) Return to "Establishing".** One word throughout. Cost: the
  collision returns.
- **(c) Two acts:** *adopting* material into a Charter, and
  *establishing* a Charter for an environment. Example: an organisation
  adopts a security pack once and establishes its Charter for each
  project. Cost: R5 splits.

**Decision required.** (a), (b) or (c). *Recommendation:* none; (c)
deserves a hearing because the Architect's own wording uses both verbs.

**Consequences.** Under (a) or (c), wording elsewhere follows. Under (c),
the glossary gains a distinction.

### Proposed mapping (not a domain contract)

**Wording.** *Documented, Candidate*; added at landing "as the
implementer's reading" (issue 40). From
`knowledge-establishment-and-guidance.md`, "How these relate to the
logical architecture":

| | The logical architecture's ten |
|---|---|
| R1 | "Not among the ten. An author's work; what it produces is what *Establishing what applies* draws on" |
| R2 | "Not among the ten. A publisher's work, the offering that *Establishing what applies* draws on" |
| R3 | "Not among the ten. A reader's act of judgement" |
| R4 | "Not among the ten. An actor's act of judgement; the proposal puts nothing in force" |
| R5 | "Not among the ten. An authorised decision by whoever may decide, located by *Establishing who may decide*; what is in force is then drawn on by *Establishing what applies*" |
| R6 | "*Establishing what applies*" |
| R7 | "In part *Operational record*; in part *Establishing what applies*, for its references." |
| R8 | "*Performing work*; *Coordinating work* where the asker is a coordinator" |

**Alternatives.**
- **(a) Accept the mapping.** Five of eight then lie outside the ten;
  the logical architecture has a stated boundary there.
- **(b) Drop the mapping; keep R1 to R8 unmapped.** Nothing false is
  asserted. Cost: readers map for themselves.
- **(c) Treat it as a question to the logical architecture:** do the ten
  cover authoring, offering, composing and adopting ways of working, and
  where does the authorised decision of R5 belong? Example: if
  *Establishing what applies* includes keeping what is in force, R5's
  record has a home.

**Decision required.** (a), (b) or (c), independently of D.2-1.
*Recommendation:* (c).

**Consequences.** Under (a), *Establishing what applies* is read as
purely deterministic resolution. Under (c), a design question is added
to the logical architecture and R1 to R8 stand on their own.
