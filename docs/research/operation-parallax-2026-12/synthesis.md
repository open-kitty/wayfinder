---
okf_version: "0.2"
title: "Operation Parallax: synthesis, roadmap delta and decision agenda"
description: "Commission C of 14 December 2026: what commissions A and B found, compared; a proposed delta to the roadmap; a short decision agenda; and what can be removed. Advice only."
doc_status: draft
updated: 2026-12-14T00:00:00Z
type: Context
kind: Reference
tags: [research, roadmap, decisions, synthesis, integration, charter, parallax]
audience:
  - profile: architect
    guidance_text: Read the debrief, the roadmap delta and the decision agenda. Nothing here is decided, and no canonical page is changed.
  - profile: kitty-maintainer
    guidance_text: Section 5 holds what bears on the integration undertaking now, as recommendations and not assignments.
related:
  - research/operation-parallax-2026-12
  - research/operation-parallax-2026-12/inventory
  - research/operation-parallax-2026-12/a-direction-validation
  - research/operation-parallax-2026-12/b-adversarial-review
  - research/operation-parallax-2026-12/issue-dispositions
  - research/direction-check-2026-12-14
  - plans/roadmap
  - plans/open-decisions
  - context/architect-rulings-2026-12-14-roadmap-and-integration
---

# Operation Parallax: synthesis, roadmap delta and decision agenda

*Research evidence and advice. A synthesis by the session given
commission C.*

> [!NOTE]
> **What this page is.** It compares the reports of
> [commission A](a-direction-validation.md) and
> [commission B](b-adversarial-review.md) with the
> [direction check](../direction-check-2026-12-14.md), the
> [roadmap](../../plans/roadmap.md) and the referrals of the session
> that formalised the conceptual direction of 14 December (Wayfinder pull
> request 53), and proposes a delta to the roadmap and a decision agenda.
> It changes no canonical page, decides nothing and approves nothing. The
> issue dispositions are on [their own page](issue-dispositions.md).
>
> **Not yet compared:** the findings of the operational laboratory of
> the Architect's delegate. They were requested and had not arrived when
> this was written ([section 1](#the-laboratorys-findings)).

> [!IMPORTANT]
> **Reassessed the same day.** After sections 1 to 9 were written, a
> dispatch from the Architect's delegate, "Charter's conceptual centre",
> recommended a different first increment from the one those sections
> assume. They are kept as written.
> [Section 10](#10-reassessment-after-the-dispatch-charters-conceptual-centre)
> says what changes: it refers the choice of first increment to the
> Architect with alternatives, and moves four agenda rows earlier under
> two of them.
>
> **And again, with the comparison that was missing.**
> [Section 11](#11-after-the-architectural-source-export) was added when
> a source export from the side of the Architect's assistant arrived. It
> holds the operational findings that sections 1 and 7 say were not
> received, and a decision recorded there that changes what "the next
> increment" means. Section 11 withdraws one recommendation of section
> 10 and puts one item at the head of the agenda.

> [Section 12](#12-after-the-first-contact-evidence) is a short note on
> the operational runner's own record, which arrived last. It corrects
> two statements of section 11 and discharges one recommendation.

>
> **Closed out.** [Section 13](#13-closeout) records the closeout
> dispatch of the evening, which answers the referral and the head of
> the agenda, and says what was then changed on the roadmap page.

**Labels.** **[A]**, **[B]** a finding of that commission, with its
number. **[53]** a referral of pull request 53, by its number there.
**[O]** read by this session at the revision in the
[manifest](#8-sources-and-revisions). **[T]** relayed by the dispatching
session from a tracker this session could not read. **[C]** this
session's reading or recommendation.

## Executive debrief

**The direction stands, the order of the roadmap stands, and no new
stage is warranted.** Two readings made with different briefs, one for
the direction and one against it, reached that separately, and neither
found a contradiction in direction that the rulings of 14 December do
not already resolve. [A] [B]

| | What was found | What follows |
|---|---|---|
| 1 | The first increment is described by a module that Core's command line does not use. `charter.offering.api` has no importer in `src/specify_cli`, and its own text forbids one. What Core consumes is a facade layer of about 160 names held by object identity. [A-1] | Restate step 3 of the roadmap by the reads and callers that move. The integration epic, as relayed, already words it that way. [T] |
| 2 | One contract matter bears on that increment: Charter refuses the whole offering answer when one pack file cannot be read. [B, section 9] | Settle it with the other contract changes before the compatibility commitment. One damaged pack put to Core and to the service says whether it is a regression. |
| 3 | Core issue 7908 was fixed at 10:43 UTC on 14 December, with a test that states the guarantee at the command surface. [A] [T] | The roadmap's sections 2 and 4 are out of date; its candidate guarantee in section 3 now has a stated form. |
| 4 | Three semantic matters are built one way and directed another: where force comes from, what a self-declared circumstance may do, and a relationship that carries adoption. [A-5, A-6] [B-4, B-5, B-12] [53: 2, 3] | None bears on offering reads. Two belong before consultation and one before establishment. They are already places on the roadmap; the delta attaches them there. |
| 5 | Principle, Axiom, Creed and value representation are needed by no increment. [A, section 8] [B, section 9] [53] | The roadmap's "None, unless" can be made firmer. |

**What can be removed or left alone.** The longer list is in
[section 6](#6-work-to-remove-or-leave-alone). The largest items:

- **No further semantic contracts or exchange identifiers ahead of the
  increment that needs them.** Wayfinder writes the contract for exactly
  what an increment moves, when it is scoped. [B-18]
- **No work for Principle, Creed or values before their semantics are
  agreed, and none at all for dropping Axiom.** [A] [B-1, B-2]
- **Nothing for Events.** Four sessions now describe the same open
  question about who holds the legality of a change of standing. It is
  one question, already on the worklist, and it waits. [A-9] [B-8] [53: 4a, 5]
- **No further general investigation.** The rulings ask for none, and
  neither commission found a reason for one.
- **Ten of the eleven open Wayfinder issues** concern this repository's
  own mechanics. None bears on the integration
  ([dispositions](issue-dispositions.md)).

**What needs a decision before the next increment:** one, and it may be
left to the undertaking: what the first increment comprises. The baseline
is already a separate decision under R-4. Everything else on the
[agenda](#4-decision-agenda) can follow.

## 1. The findings compared

Commissions A and B, the session behind pull request 53 and this one
were started by one dispatching session on one day. Agreement among
them is not independent corroboration. Where two of them read the same
source at the same revision and one re-read the other's point at
source, that is said.

### Where they agree

| Matter | A | B | Pull request 53 | Standing of the agreement |
|---|---|---|---|---|
| The order of increments needs no change | "Nothing found asks for new work before the first increment except a correct statement of its scope" | "The order of increments stands" | "None of these holds up the Charter integration undertaking as it is scoped" | Three readings, same day. A ran tests; B and 53 read source |
| Charter's ratified boundary is already the service's own position | A-3: no execution, events, approval or enforcement | Finding 7: owns none of the eight | 4, 4a: "nothing was found that executes, tracks, verifies or records operational work" | All three read Charter at `0d08a187`. The strongest agreement here |
| `requires` carries adoption, against "an intellectual relationship does not inherently establish normative force" | A-6, from the Open-Packs glossary | Finding 4, from the service's cascade rules and from content | 2 | A left open whether the service treats the edge as adoption. B read that it does when a cascade is asked for. B completes A |
| A performer's own statement can mark a required directive inapplicable | A-5, from the contract's scenario | Finding 12, as a counterexample | 6, in part | Same fact, two framings. A asks what a consumer does with the mark; B proposes that circumstances stated with the work are established for its performer |
| The force served is the author's default, not the adopter's decision | A-6, related: 50 of 63 directives `required` | Finding 5 | 3 | Three sources disagree, as B sets out; the open matter D-C is this |
| Principle is worth keeping first-class; a bulk extraction would mis-type most entries; dropping Axiom costs nothing | Section 4 | Findings 1 and 2 | 1 | A counts 393 embedded entries and B 400, from the discussion package; the difference was not reconciled and changes nothing |
| Lane legality is held more than once | A-9: three hand-kept copies, Core's the working authority | Finding 8, from the reference only | 4a: the Events write service claims it | Core issue 8177 is the same question [T]. A fourth statement is Charter's `lifecycle` schema |

### Where they differ, and why

**1. The seam of the first increment.** The direction check and the
roadmap name `charter.offering.api` as "the cleanest place to cut". A
finds that the module has no consumer in the command line. *Why they
differ:* the direction check observed the module and the import boundary
through a sub-reader at Core `4b9b2852` and did not report who imports
it; A re-read the module's own text and its importers at `55a30704`.
A's evidence is the stronger, and the direction check's supporting
facts still hold: the package is sealed and layered. *This session's
reading:* A is right about the description and the direction check is
right that offering reads are the place to begin. The disagreement is
about the size and shape of the callers, not about the order. B did not
read Core and has no view. [C]

**2. Whether Charter's computed selections need a ruling.** A-4 treats
the model recommendation (a weighted sum) and agent profile selection
as an unresolved allocation that needs a ruling "before the
consultation increment consumes profile selection". B's finding 7 calls
profile selection one of "two representations to watch, not to move",
and its list of things never to build allows "ordering by a formula the
asker states". Pull request 53 classes it as a useful shared capability
and asks only that the word "allocation" be qualified. *Why they
differ:* A read the model recommendation and Charter's ADR-0014 on
arithmetic over a creed; B read profile selection only. They are not
weighing the same evidence. *Unresolved.* It does not need resolving
unless the consultation increment is scoped to consume a selection, so
the agenda holds it as conditional. [C]

**3. How far the four concerns around a record can be separated.** The
second supplement to the direction asks to "distinguish event
admissibility, domain legality, actor authorisation and historical
evidence", and pull request 53 offers "four owners" as one alternative.
A answers from the Events source that the first two "are partly
inherent in recording" and that "a reference that drew four equal boxes
would overstate the separation the design can bear". B, without reading
Events, proposes that an entry which *is* the change is checked against
what is recorded, and a report of something that happened elsewhere is
never refused. *This session's reading:* B's distinction and A's
caution are compatible, and together they are narrower than "four
owners". The disagreement with that alternative is real and stays open.
Nothing depends on it while Events integration is deferred. [C]

**4. The weight of the reference.** B's finding 20 measures about
103,000 words of canonical pages in sixteen days and recommends that "a
page earns a distinction by a scenario in which an actor does something
different because of it". On the same day pull request 53 adds 3,034
lines to eighteen files [O], as it was commissioned to. Both follow
their commissions. The tension is between the commissions, and it is
the Architect's to weigh. [C]

### Corrections to earlier assessments

| Earlier statement | Where | Now |
|---|---|---|
| The offering is "read-only behind one module", and step 3 goes "through `charter.offering.api`" | Direction check, note 5; roadmap, sections 2 and 7 | Not the consumed surface [A-1] |
| Core issue 7908 is open, P0, and an improvement to make | Roadmap, sections 2 and 4 | Closed; fixed by Core pull request 8240, merged 2026-12-14T10:43:08Z [T]; its test read at Core `55a30704` [A] |
| Core "imports six value types" from the Events package | Direction check, cluster E | The fold, evidence types and the transition validator, in 27 files [A] |
| "principles and axioms are distinct" | Roadmap, section 5 | Contradicts the first supplement to the direction of 14 December, which drops Axiom as a Charter concept [B-2] [53] |
| "which consumer of Charter integrates first" is left to solution design | Open decisions | Ruled for the initial integration by R-3. Pull request 53 corrects the page [T] |

None changes a ruling.

### The laboratory's findings

Not compared. They were requested from the dispatching session, which
asked the Architect for them, and had not arrived when this page was
written. Commissions A and B had not read them either. What can be said
without them: the integration epic as relayed [T] already names its
first increment without the module name, holds the unavailable-service
behaviour (Charter issue 73) and the move to instance identity (issue
127), and lists three rulings it waits on (issues 130, 133, 724) whose
content this session has not seen. Where the operational plan and these
findings overlap is therefore unknown in detail, and
[section 7](#7-what-the-architectural-stack-contributed) says what that
does to the assessment.

## 2. Roadmap delta

A delta against the [roadmap](../../plans/roadmap.md) at `c390458`, not
a replacement. **It is proposed and not applied.** Pull request 51, on
the Architect's instruction, is rewriting the same page; an edit here
would collide with it. Each item can be made in a few lines once that
has landed, by whoever the Architect asks.

**No change is warranted to:** section 1 (established direction); the
five completion conditions; the order of steps 1 to 7; the six rulings;
"freeze obligations, not opportunities"; the composition experiment's
standing; and what is left off the roadmap.

### Δ1. Restate the first increment by what moves

- **Where:** section 2, the row "The cleanest seam"; section 7, step 3.
- **Objective and guarantee:** R-3's "coherent authoritative
  offering-read capability", with "the responsibility and its callers"
  transferred. Completion conditions can only be written against an
  accurate account of the callers.
- **Evidence:** A-1, read at source at Core `55a30704`. The epic's first
  increment is worded by reads, not by module [T].
- **Alternatives:** leave the wording, and let the undertaking discover
  it; or restate. Leaving it costs a misread completion condition.
- **Authority:** the description is Wayfinder's page. Which reads make
  the capability "coherent" is the undertaking's to propose under R-2,
  unless the Architect wishes to say.
- **Delay or action:** cheap now, before conditions are fixed.
- **Decision before the next increment:** yes, a small one, and it may
  be delegated ([agenda](#4-decision-agenda), 1).

### Δ2. Record that Core issue 7908 is fixed

- **Where:** section 2 (the "one defect" paragraph); section 4 (first
  row); section 3 (the candidate guarantee).
- **Objective and guarantee:** the consumer delivers the complete
  context or marks it explicitly incomplete. It is now stated by a test
  "at the public command surface so it survives a reimplementation".
- **Evidence:** [A], [T].
- **Alternatives:** none worth stating; it is a fact.
- **Authority:** editorial. The guarantee stays a candidate acceptance
  check of the consultation increment.
- **Delay or action:** a reader of the roadmap is told a P0 is open that
  is not.
- **Decision before the next increment:** no.

### Δ3. Add one contract matter to those settled before the commitment

- **Where:** section 3, the list after "Before the compatibility
  commitment".
- **Objective and guarantee:** R-3's "intelligible failure behaviour"
  for a listing of what is offered.
- **Evidence:** [B, section 9], from Charter's contract at `0d08a187`:
  an unreadable pack file refuses the whole answer, "never partial".
  What Core's own offering does with a damaged pack was not examined by
  anyone.
- **Alternatives:** keep the refusal (simple, and one damaged file
  empties a listing); isolate the unreadable pack in the offering while
  still refusing a composed read that needs it (the discussion
  package's RS-3); decide after the comparison below.
- **Authority:** the contract is Charter's. Whether the consumer's
  present guarantee is preserved is a matter for R-3, so the choice is
  put to the Architect.
- **Delay or action:** cheap while unwired, which is the roadmap's own
  argument for step 2. After the commitment it is a breaking change.
- **Decision before the next increment:** before the compatibility
  commitment, not before preparation
  ([agenda](#4-decision-agenda), 2).

### Δ4. Attach three semantic points to the consultation step

- **Where:** section 7, step 4, notes; section 5, the row on D-A, D-C
  and D-M.
- **Objective and guarantee:** consultation is where a consumer first
  relies on applicability and force. What it relies on should be said
  before the commitment for that increment.
- **The three:**
  1. *Whose statement a served force is*, and who may depart from it
     [B-5, B-13] [53: 3, 7]. This is D-C, with evidence that it is a
     disagreement between three sources.
  2. *What a consumer does with an inapplicable mark that rests on the
     performer's own declaration* [A-5] [B-12].
  3. *Where the policy for unreadable governance is held* [B-15]. It
     cannot live only in the governance that cannot be read.
- **Also a note, not a decision:** the rendering, the token budget and
  the local state in Core's `charter.activation` are Core's own
  application of governance and do not move with consultation [A-10].
  "Retire superseded mechanisms" does not mean retiring those.
- **Alternatives:** settle them now (not needed, and the first increment
  will teach something); settle them when consultation is scoped
  (recommended); leave them to the implementation (each then gets
  decided by the first consumer, which is a competing interpretation by
  default).
- **Authority:** the Architect, on domain semantics (R-6: "Only
  decisions materially affecting the capability being integrated need
  precede that increment").
- **Decision before the next increment:** no. Before consultation.

### Δ5. Attach one semantic point to the establishment step

- **Where:** section 7, step 5, notes; section 5, the first two rows.
- **Objective and guarantee:** "what did this adopter adopt" becomes
  Charter's authoritative answer at this step.
- **The point:** what a relation may do: bring an item into force,
  change which item answers, or only inform [A-6] [B-4] [53: 2]. With
  it, two observations for the scoping: an activation records no decider
  and no path by which an item came into force [B]; and the asset tier
  order walks the consumer's own filesystem, which is evidence for the
  reading that it is consumer selection [A].
- **Alternatives:** as for Δ4.
- **Authority:** the Architect, with the ownership questions R-5 leaves
  open.
- **Decision before the next increment:** no. Before establishment.

### Δ6. Make "None, unless" firm, and drop one sentence

- **Where:** section 5, the row on Principle, Paradigm, relationship
  semantics, normative force, Values and Creeds.
- **Change:** say that no form of Principle, Creed or value
  *representation* now proposed is needed by steps 3 to 6, and that the
  three parts that are needed are placed by Δ3, Δ4 and Δ5. Remove
  "principles and axioms are distinct", which the first supplement
  supersedes for Charter's concepts. The session behind pull request 53
  left that sentence for after pull request 51 lands [T].
- **Evidence:** [A, section 8] [B, section 9] [53].
- **Authority:** editorial for the sentence. The firmer wording restates
  R-6 and adds nothing to it.
- **Decision before the next increment:** no.

### Δ7. Narrow what Wayfinder contributes

- **Where:** "What Wayfinder contributes".
- **Change:** to the second bullet add that the semantic contract is
  written for what an increment moves, when it is scoped, and that
  exchange identifiers are not added ahead of a consumer.
- **Objective:** reduce an ongoing production of obligations. The
  catalogue holds 80 exchange labels, almost all Candidate, and says
  least about the exchange now moving [B-18].
- **Alternatives:** continue the general catalogue (the pattern of the
  fortnight); stop it (recommended).
- **Authority:** the Architect, on Wayfinder's own practice.
- **Delay or action:** each further page is one more thing to keep
  true.
- **Decision before the next increment:** no, though it costs nothing
  to say now.

### Considered and not proposed

- **Adding the Events findings.** They are evidence for a question
  already held open [A, section 9].
- **A step for choosing how Core reaches the service.** It is in the
  epic (Charter issues 73 and 127) [T], and Charter's ADR-0086 leaves
  the arrangement to the deployer. The undertaking chooses one for its
  own use.
- **Naming organisational authority and higher-level coordination under
  "Not on this roadmap".** The direction recognises both as prospective
  problem spaces and commissions neither. The roadmap already leaves
  out "any organisational intelligence capability". One more line would
  be harmless and is not needed.
- **Moving or removing the composition experiment.** No evidence either
  way.

## 3. What can stay open, and what prevents a transfer

A question prevents a coherent transfer of authority only where two
parties would otherwise each answer it. By increment:

| Increment | Prevents a coherent transfer if left unsaid | Can stay open through it |
|---|---|---|
| Offering reads | Which reads and callers make up the capability. What a listing says when part of the offering cannot be read. The baseline | Everything semantic about the domain |
| Consultation | Whose statement a served force is. What a request-origin inapplicable mark allows. Where the policy for unreadable governance is held. Whether a computed selection is consumed, if it is | Principle identity; relationship vocabulary; Creed and values; statement-level force as a mechanism |
| Establishment and activation | What a relation may bring into force. Who owns and provisions project material (R-5). Whose the asset tier order is | Creed composition; value-impact representation; the question bank |
| Any increment in which a consumer writes changes of standing | Who holds the legality of a change of standing | Not on the roadmap's present steps; Events integration is deferred |

**May stay unresolved throughout**, at no cost to any step: Axiom; the
decision-moment scenario; authority sources and delegation scope;
objective ownership and commissioning; the naming of the perspective
above Undertakings; what the methodology excludes; and the six
Candidate answers and two residues on the worklist, none of which an
increment relies on.

## 4. Decision agenda

In order of what each unblocks. Rows 1 and 2 are the only ones before
the first increment. The referrals of pull request 53 are on the
worklist of that branch under
["Referred on 14 December 2026"](https://github.com/spec-kitty/wayfinder/blob/437bcf8f29fcb4df8b1e57cbcf69439f54e45991/docs/plans/open-decisions.md#referred-on-14-december-2026)
and are cited, not restated.

| | Decision | Needed | Drawn from | Note |
|---|---|---|---|---|
| 1 | **What the first increment comprises**, or that the undertaking says | Before its completion conditions are fixed | A, question 1; Δ1 | May be delegated under R-2 |
| 2 | **What an offering read says when a pack cannot be read** | Before the compatibility commitment | B, decision 1; Δ3 | Preceded by one comparison on a damaged pack |
| 3 | **Force: whose statement is served, the level "expected by default", and who may depart** | Before consultation | B, decisions 3 and 4; 53: 3 and 7; D-C | One conversation, not three |
| 4 | **Circumstances stated with the work, and a performer's own declaration** | Before consultation | A, question 4; B, decision 2; 53: 6 in part | Extends ruling D2 |
| 5 | **The policy for unreadable governance is the consumer's** | Before consultation | B, decision 5 | A failure guarantee |
| 6 | **What a relation may do; `requires`**, with the ownership questions of R-5 | Before establishment and activation | A, question 3; B, decision 6; 53: 2 | Changes activation results |
| 7 | **A case exception is kept with the work, a standing change with what is established** | Before any design of exceptions | B, decision 8; 53: 7 | An allocation between domains |
| 8 | **Who holds the legality of a change of standing; what a record may refuse** | When Events integration is taken up, or an increment writes changes of standing | Worklist; Core issue 8177 [T]; A-8, A-9; B-8; 53: 4a and 5 | One question, seen from four sides. Not now |

**Conditional.** Whether deterministic retrieval includes deterministic
selection [A, question 2]: only if consultation is scoped to consume
profile selection or model recommendation.

**Confirmations that remove obligations, at the Architect's
convenience.** Each is a sentence, and none is a gate.

- The readings pull request 53 asks to have confirmed: Charter's uses of
  "enforce" (4), the placement of the perspective above Undertakings
  (10), and the two readings of the correlation table (11).
- One verb per act and "undetermined" as the one third answer [B,
  decision 7]. It closes the open naming of the fifth knowledge
  responsibility, and is cheaper sooner because it touches wording in
  Decided statements.
- The endorsed distinctions of 12 December marked Decided, which removes
  two marks of standing [B, decision 10].
- The accountable party's defaults, now Candidate, which keep sparse
  settings workable [B, decision 9].
- Drop the mapping of the eight knowledge responsibilities onto the ten
  logical ones [B-11]. This is half of Wayfinder issue 40
  ([dispositions](issue-dispositions.md)).

**Not asked.** Principle identity and representation, Creed composition,
value-impact representation, authority sources, and objective ownership
[53: 1, 8, 9, 6, 10]: each waits for a consumer or a case.

## 5. For the integration undertaking, and later

**Bearing on the undertaking under Charter epic 768 now.**
Recommendations to its operational owner, who decides what to do with
them. None is an assignment, and none makes the undertaking wait on
Parallax.

1. Scope the first increment by reads and callers. The facade layer and
   its identity guarantee are the callers; section 2 of
   [A's report](a-direction-validation.md) has the counts and paths.
2. Put one damaged pack to Core's present offering and to the service
   before the contract's failure behaviour is committed to.
3. Use the test for Core issue 7908 as the model for "guarantees
   preserved": state the guarantee where the user meets it, so that it
   survives the replacement of what is behind it.
4. For baseline selection, two details: the generated Python client
   could not read an artefact body until Charter pull request 770
   landed on 14 December, and has been exercised only on Charter's own
   example packs; and a recorded fingerprint cannot yet be resolved back
   to the governance it named. [A-2]
5. Core's and Charter's own plan pages still describe retired plans and
   neither mentions the epic [A, section 6]. The roadmap already lists
   them as obsolete; marking them historical is theirs to do.
6. One fidelity error in Open-Packs content, a secure-design tactic
   that attributes nine principles to a paper that gives eight [A,
   section 4, from memory of the paper]. For Open-Packs' maintainers to
   check.

**Later architectural opportunities, none of them a prerequisite.**

- The vocabulary the implementations already have and the reference
  could take: adoption, force and applicability as three facts;
  established against request facts, with attribution [A, section 7].
- A table of who may depart from what, which would replace a good deal
  of prose [B-13].
- Paradigms that compose and presets that adopt, as a content change in
  Open-Packs [B-4].
- References between pursuits, not a hierarchy, for anything above an
  Undertaking [B-16].

## 6. Work to remove or leave alone

| Leave alone or remove | Why | From |
|---|---|---|
| Further exchange identifiers and semantic contracts ahead of a consumer | They say least where the next increment needs most | B-18 |
| Any schema or extraction work for Principle, Creed or Values | Semantics first; a bulk conversion would mis-type most of the 400 or so entries | A; B-1 |
| Any change for dropping Axiom | It exists only in draft notes | A; B-2 |
| Statement-level force as a mechanism | The unit of force can be the unit of adoption | B-5 |
| Draining Core's activation package before offering reads move | Both roadmaps place it later | A |
| Unifying the lane machine now | Events integration is deferred | A; B-8 |
| A compatibility layer or dormant seam in Core | Core has just removed one it kept "for later" | A |
| A trust or competence classification; an authority lookup as a prerequisite; a portfolio system | Each is excluded by direction | B-21 |
| A further general investigation | "No additional general investigation is requested" | The rulings |
| The six Candidate answers on the worklist as things to ratify before integrating | No increment relies on them | Section 3 |
| Triage of the design-session, agenda and composition question lists | The worklist is the list of record; nothing found asks for them | Inventory |
| Ten Wayfinder issues as integration concerns | They are this repository's mechanics | [Dispositions](issue-dispositions.md) |

## 7. What the architectural stack contributed

The commission asks for an honest answer, "even if the answer is
'little'". This is this session's own assessment. [C]

**It cannot be complete,** because the laboratory's findings were not
available to compare. What follows is measured against the direction
check, the rulings and the epic as relayed.

**What was added that the operational record, as far as it is known
here, did not have.**

- *An allocation of semantic questions to increments.* Before today the
  roadmap said "None, unless". It can now say which three points
  precede consultation and which one precedes establishment, and that
  nothing else does. This is the main contribution, and it is a
  reduction: it turns an open-ended list into four placed items.
- *One contract item for the first increment* (the unreadable pack), and
  the cheap test for it.
- *A list of work not to do,* with reasons.
- *A negative result worth having:* an adversarial reading did not move
  the order of the roadmap.

**What was a correction of the stack's own output.** The seam of the
first increment was misdescribed by the stack's direction check and
carried into its roadmap. A found it. The epic, written on the
operational side, was already "closer to the code than the roadmap is".
On the one point that changes the next increment, the architectural
stack caught up with the operational plan; it did not lead it.

**What it did not contribute.** No estimate of the cost of moving the
callers, which the roadmap already says is unmeasured. No reading of
Core by the adversarial review. Nothing exercised beyond the tests A
ran. And no independent corroboration: every session here was started
by one dispatcher.

**What it cost.** On 14 December the stack added to Wayfinder a
direction check, a reconciled roadmap, about 3,000 lines of canonical
revision in pull request 53 and about 2,800 lines of research in this
one [O], in a reference that B measures as already growing faster than
what it describes. In the same window the fix that mattered to a user
today, Core issue 7908, was made on the operational side.

**The answer.** Modest, and mostly confirmation and pruning. The stack
earned its place today where it removed or placed obligations and where
it checked its own earlier claim against source. It did not earn it by
volume. If one thing is taken from the day, it is B's test applied to
the stack itself: a page, a commission or a finding earns its place when
someone does something different because of it. By that test the delta
above is seven small edits and one of them matters before the next
increment.

## 8. Sources and revisions

| Source | Revision or time | Read by | How |
|---|---|---|---|
| Wayfinder `main` | `c390458e21f4fbd7ceb98a85ef6d2712629c257d` | A, B, C | Source |
| Wayfinder pull request 49 (direction check) | Merged 2026-12-14T07:59:43Z as `0f5bf19` | C | API |
| Wayfinder pull request 50 (roadmap) | Merged 2026-12-14T12:03:33Z as `c390458` | C | API |
| The rulings R-1 to R-6 | Source record on `main` at `c390458` | A, B, C | Source, in full |
| Wayfinder pull request 51 (designations) | Open, head `c01f27b6` | C | Description and part of the diff |
| Wayfinder pull request 53 (the direction of 14 December, formalised) | Open draft, head `437bcf8f29fcb4df8b1e57cbcf69439f54e45991` | C | Its referrals in full; its other pages not read |
| The commission of that session, with two supplements | `b3f7b1591741a14d2116d5a20cfb99a9aecbf4af`, `dispatch/2026-12-14-operation-cartographers-compass.md` | A, B, C | In full |
| Commission A's report | Branch `research/parallax-a` at `33b81c18bd437cf34b252c4f33c1a1863d44d898` | C | In full |
| Commission B's report | Branch `research/parallax-b` at `9df89cc8d400014a872bcc8e2328c84548828fb7` | C | In full |
| Wayfinder tracker: eleven open issues, comments, cross-references, labels, the ruleset for `main` | 2026-12-14, about 12:30Z | C | API |
| Core (spec-kitty/spec-kitty) | `55a30704515e71ce613df58826d13754aef7ccee` | A | Source and tests run. C recorded the head only |
| Charter (spec-kitty/spec-kitty-charter) | `0d08a187a71093e9760aeee81e12eaf6552f7d51`; pull request 762 at `c97ad35ccbba2a45756a6fd6902d5a18f0871798` | A, B, 53 | Source by git; A ran tests. C recorded the head only |
| Open-Packs | `fbc03a45e9cbad0a26779f30c42131fe9e9ef5ee` | A, B | Source |
| Events | `86df42496c945afbc9cf9c55063edcb431db72ed` | A, 53 | Source, narrowly. Not B |
| Charter epic 768 and issues 127, 452, 130, 133, 724, 16, 725, 196; Core issues 7908, 8177, 7909 | Fetched by the dispatching session at 2026-12-14T12:15:23Z | Relayed to C | [T]; not read by any Parallax session |
| The dispatch "Charter's conceptual centre" | `42b557bdae4e1993a0ffabf9d5784ee6267f6f23`, `dispatch/2026-12-14-k4-charters-conceptual-centre.md` | C | In full, for section 10 only |
| The laboratory's findings | Not received as such. Those recorded in the source export are compared in section 11 | C | As relayed |
| The closeout dispatch | `82e796a8b97c6379ec61fdd9583b743d57642611`, `dispatch/2026-12-14-k4-first-contact-parallax-closeout.md` | C | In full, for section 13 and the roadmap page |
| "Operation Parallax — First Contact evidence transfer", 14 Dec 2026 | Relayed by the dispatching session in two messages at about 16:40Z; not in this repository | C | In full, for section 12 |
| "Operation Parallax architectural source export, 14 Dec 2026" | Temporary branch `transfer/parallax-source-export` at `bb7780f20d0516e50a55fea94dedb2a7856ed7bc`; not in this repository | C | The sections named in section 11; the rest not read |

## 9. Limits

- **One dispatcher.** Every session cited was started by the same
  dispatching session on the same day. Agreement is not corroboration.
- **This session read no Core, Charter, Open-Packs or Events source.**
  Every statement about them is A's, B's or pull request 53's, at their
  pins and with their limits, which their pages state. This session
  re-read none of their evidence at source.
- **Trackers other than Wayfinder's were not readable here.** Their
  state is relayed.
- **The laboratory's findings were not compared.**
- **Pull request 53 was read for its referrals only,** and was a draft.
  Pull request 51 had not landed. Both change pages the delta refers
  to; section numbers are those of the roadmap at `c390458`.
- **Nothing was run by this session** except the documentation checks.
- **No effort is estimated anywhere.** "Cheap" and "small" on this page
  mean a few lines of text or one comparison, not a measured cost.
- **The assessment in section 7 is one session's judgement** of a body
  of work it is part of.

## 10. Reassessment after the dispatch "Charter's conceptual centre"

Added on 14 December 2026 at about 15:45 UTC. Sections 1 to 9 are
unchanged; where this section alters a recommendation it names the
section and keeps the finding.

### What arrived, and its standing

A dispatch from the Architect's delegate to the dispatching session, for
the session behind pull request 53 and for the three Parallax
commissions. It is recorded verbatim by the dispatching session at
Wayfinder commit `42b557bdae4e`, file
`dispatch/2026-12-14-k4-charters-conceptual-centre.md`, on a branch that
is not `main`, and was read here in full. [O]

Its parts do not have one standing, and it says so.

| Part | What it says | Standing |
|---|---|---|
| 1 to 3 | A definition: "A Charter is an established way of working pertaining to a particular organisational or operational context, made available as governance and guidance to actors undertaking work within that context." Ten consequences. "Equivalent offerings, not identical implementations." A product composition, in which "Only the foundational pack is registered by default" and registering and establishing "are distinct acts" | Described as agreed with the Architect. Relayed: a delegate's account of that agreement, not a source record of the Architect's on `main` |
| 4 | Composition, specialisation, replacement and normative qualification | "a candidate for further architectural discussion". "Do not prematurely settle RS1–RS4, P2–P3 or statement-level force on this basis" |
| 7 | "A meaningful fresh-project establishment-and-consultation journey is now the recommended initial responsibility-transfer increment, rather than replacement of an operationally insignificant offering interface" | **A recommendation of the delegate.** The ruling of record is R-3: "Core CLI is the initial consumer, beginning with a coherent authoritative offering-read capability." The dispatching session has raised the difference with the Architect [T] |

So nothing in this section treats the first increment as changed. It is
referred.

### What the dispatch confirms

- Dropping Axiom, and Principle as first-class with no implementation
  owed now: Δ6 and [section 6](#6-work-to-remove-or-leave-alone) stand,
  and the dispatch itself keeps "the complete Principle and Creed
  implementation" outside the first increment.
- Charter's boundary: adherence, verification and enforcement stay with
  the consumer, and organisational authority, coordination and Events
  stay outside. The strongest agreement of
  [section 1](#where-they-agree) is now also the direction.
- "No session restart, new investigation programme, implementation
  commission or additional release prerequisite is authorised" agrees
  with section 6.

### What it changes

| Earlier assumption | In | What the dispatch does to it | The finding | The recommendation now |
|---|---|---|---|---|
| The first increment is offering reads, and the open matter is only how to describe it | Debrief, row 1; Δ1; agenda, row 1 | Recommends a different first increment. The assumption was R-3's and remains the ruling | A-1 stands, and is the best evidence for the dispatch's phrase "operationally insignificant" as far as the named module goes. It does not support it for offering reads as a whole: those are about 160 facade names in use | Agenda row 1 becomes a choice between three alternatives, [below](#the-referral-which-increment-is-first) |
| Three semantic points precede consultation and one precedes establishment, so none is near | Debrief, row 4; Δ4; Δ5; section 3; agenda, rows 3 to 6 | If the first increment is establishment and consultation, these are no longer later. They precede the first compatibility commitment | The points stand, each convergent between A, B and pull request 53 | Unchanged in content. Their timing depends on the referral |
| Core's present behaviour is the measure of "guarantees preserved" | Δ3; section 5, item 2 | "Equivalent offerings, not identical implementations": historical layouts, "activation mechanisms, resolution algorithms or accidental defaults" are not successor requirements | The comparison on a damaged pack is still worth making | A difference found is information, not by itself a regression. What is owed is the intended failure behaviour and "deliberate user choices" |
| Whether an adopter who decides nothing is bound by fifty `required` directives is unverified | A-6; [where they agree](#where-they-agree) | Answered in direction: "Registration and availability of intellectual material do not automatically establish normative standing", and only the foundational pack is registered by default | A's and B's observations of the default preset and of the whole-catalogue default stand as evidence of what exists | These are the "accidental defaults" the dispatch releases. One fewer thing to preserve |
| How Core reaches the service is the undertaking's to choose | Section 2, considered and not proposed | The product composition gives "service provisioning and initiation of offering registration" to the aggregating product, not to Core | A's observation that nothing in Core anticipates an arrangement stands | Still not a roadmap step. It is now clearer whose it is |
| Who provisions project material is wholly open under R-5 | Δ5; agenda, row 6 | "Project-local intellectual collections use the same Pack concept as other intellectual offerings" | — | One part of R-5 is answered in direction: a project's material is a Pack. Who authors or synthesises it is still open |
| RS-3 is settled with the contract changes before the commitment | Δ3; agenda, row 2 | The caution against settling "RS1–RS4 … on this basis" names it | B's finding stands | Keep row 2, with the caution observed: decide it as failure behaviour on its own evidence, not from the distinctions of part 4 |

### The referral: which increment is first

**What is unclear.** Whether the first responsibility-transfer increment
is authoritative offering reads (R-3) or a fresh-project journey of
establishment and consultation (the dispatch, part 7).

**Why it matters.** It decides which semantic questions come before the
first compatibility commitment, and which of Core's packages the first
increment touches.

**Evidence.** Core's command line imports nothing from the named
offering module, about 160 names from the offering facades, and 349
lines from the activation package, 291 of them from its internals [A-1].
Core's own roadmap places the activation package "post-GA" [A]. The
Charter service's activation holds packs, selections, deactivations and
environment, no force set by the adopter and no decider [B-5]. The
roadmap already says: "Where consultation depends on establishment,
combine the two into one increment rather than allow a competing
interpretation." Nobody has measured the cost of either increment.

**Alternatives and their consequences.**

1. **Offering reads first, as ruled.** Restated by reads and callers
   (Δ1). Nothing about the domain needs settling. It teaches the client,
   the baseline and the failure arrangement on the least contested
   ground. Against it: it moves little that a user would notice, and it
   is less small than the direction check believed.
2. **The fresh-project journey first, in place of offering reads.** It
   moves the responsibility the definition puts at the centre, on a
   project with nothing to migrate, and it avoids a period in which
   consultation and establishment are answered by different parties.
   Against it: agenda rows 3 to 6 come forward (below); it enters the
   package Core is most coupled to; and see the first criticism below.
3. **The journey as the definition of "coherent".** R-3 says "beginning
   with a coherent authoritative offering-read capability" and leaves
   "coherent" unsaid, which is agenda row 1. The reads that a fresh
   project needs in order to see what is offered, establish and consult
   are one answer to it. The first increment is then the offering reads
   of that journey, and establishment and consultation for it follow as
   the roadmap's combined step, without a migration of the existing
   facade consumers in between. R-3 is kept as worded and the dispatch's
   concern is met.

**Decision required now?** Yes, before the first increment's completion
conditions are fixed. It replaces agenda row 1.

**Recommendation.** The third. [C] It needs no ruling to be superseded,
it gives the undertaking a concrete account of "coherent", and it keeps
the first compatibility commitment on reads, where nothing semantic is
unsettled, while the journey shows what consultation and establishment
need before theirs. It is this session's reading and rests on no
measurement.

### Two criticisms of the recommended journey

The dispatch asks that criticism not be suppressed. Both of these apply
to the second and third alternatives.

**1. A fresh-project increment cannot meet the roadmap's own definition
of done.** An increment is done when "its callers have migrated" and
"the mechanisms it supersedes are retired", and Core's rule is "no new
compatibility shims; callers migrate in one change". A journey for
fresh projects leaves existing projects on Core's Python charter, so
both mechanisms stay in Core until those projects are carried over. That
is not a permanent shadow, because each project has one authority. It is
a transition arrangement, which the rulings permit "justified" and which
the roadmap says is "said per increment and not assumed". If the journey
is chosen, the increment's record should say that this is one, what ends
it, and what an existing project is told meanwhile. Otherwise the first
increment redefines done by being unable to meet it.

**2. The definition widens the distance between the concept and the
service at the place recommended first.** "An established Charter
expresses an intended way of working, not merely a selection of
artefacts." At Charter `0d08a187` what is recorded on establishment is a
selection: packs, selected and deactivated items and an environment,
with force as each author stated it [B-5] [53: 3]. A contextual
qualification by the adopter, the dispatch's own example, has no place
in it today. So the journey either transfers establishment as the
service now has it, and says that the definition is ahead of it, or
waits on the semantics of force and qualification, which the dispatch
rules out as a new prerequisite. The honest form is the first, with one
consequence under R-4: the *compatibility commitment* for consultation
cannot be made on a contract in which the served force is the author's,
because that is one of the "consequential changes" R-4 puts before a
commitment. The journey can be built before that; it cannot be committed
to before it.

### Does the definition help?

The dispatch asks whether the conceptual centre improves coherence,
simplifies the realisation and exposes unnecessary historical
constraints. This session's reading, from the findings already here. [C]

- **Coherence: yes.** Provision, establishment and consultation are the
  first of the six ideas B found to carry the weight ("offering,
  selection and what is in force are three things"). The definition puts
  the one that was least prominent, what is established, at the centre.
  It also supplies the test B's finding 20 asks for: a concept earns its
  place by where it sits between material and consultation.
- **Simplification: yes, by release.** "Equivalent offerings" and
  "registration does not establish standing" remove the whole-catalogue
  default, adoption by default and the preservation of historical
  resolution algorithms as obligations. A-6 and B-4 are the evidence that
  those defaults existed.
- **Three costs.**
  - *It leans on the least stable word in the reference.* B's finding 10
    counts about 650 uses of "establish" in two senses. The definition
    makes that verb carry the central act. B's one-verb proposal was a
    convenience this morning; with this definition it is close to
    necessary, and cheap.
  - *"Charter" now names three things:* the domain, the service, and the
    thing established ("an established Charter"). The product
    composition gives the service registration and provision as well,
    which the definition calls supporting capabilities. A reader will
    need to be told which is meant.
  - *It is a fourth restatement in one day* of an area that the
    reference already divides five ways (B, finding 11). Its value
    depends on replacing some of those, not joining them. That is for
    the session revising the canonical pages, and is said here only
    because it is the same finding as
    [section 7](#7-what-the-architectural-stack-contributed).
- **On part 4.** Normative qualification is a third way between force
  for a whole artefact and force for each statement: the adopter
  qualifies an expectation without copying or splitting the directive.
  It bears on agenda row 3 and on B's table of who may depart. In
  Open-Packs today the same effect is reached by a condition the author
  writes on the directive [A-7]; a qualification would let the adopter
  write it. It is a candidate and is not relied on here.

### The delta and the agenda, re-read

| Item | Under alternative 1 | Under alternatives 2 and 3 |
|---|---|---|
| Δ1 | As written | Step 3 is described by the journey's reads. Under 2, steps 3 to 5 change order, which is a change to the roadmap's sequence and needs the Architect's word |
| Δ2, Δ6, Δ7 | As written | As written |
| Δ3 | As written, with the caution on RS-3 | The same |
| Δ4, Δ5 | Notes on later steps | Under 2, conditions of the first commitment. Under 3, notes on the step after the first, as written, with the journey as the place they are learned |
| Agenda row 1 | What the first increment comprises | Replaced by the referral above |
| Agenda row 2 | As written | As written |
| Agenda rows 3 to 5 | Before consultation | Under 2, before the first compatibility commitment. Under 3, unchanged |
| Agenda row 6 | Before establishment | The same movement as rows 3 to 5; its ownership part is narrowed by "the same Pack concept" |
| Agenda rows 7 and 8 | As written | As written |
| Section 5, items 1 to 6 | As written | Item 1 is addressed to whichever increment is chosen; items 2 to 6 stand |
| [Issue 40](issue-dispositions.md#issue-40-in-more-detail) | Confirm the exchanges when consultation is scoped | That moment is the first increment under 2 |

**What does not change under any alternative:** the list of work to
remove or leave alone; the matters that may stay open throughout;
the assessment of section 7; and that the Legacy release, Events and
the undertaking under Charter epic 768 proceed without waiting on any of
this.

### After the addenda

Read after the text above was written, and compared with it.

**Commission A's addendum** ([its section 10](a-direction-validation.md#10-after-the-14-dec-conceptual-centre-dispatch)).

- *It reaches the first criticism above by itself:* a fresh-project
  journey "leaves existing projects on Core's Python charter", and
  whether that is a justified transition mechanism "and what ends it, is
  not said in the dispatch". Two sessions with one dispatcher; not
  corroboration, but neither had read the other.
- *It adds a cost this section missed.* Establishment and consultation
  need "activation writes, scoped tokens, applicable environments and
  body reads through the client", all later than the last release
  candidate, the last of them hours old. The baseline of R-4 has to
  cover more of the unreleased contract for the journey than for
  offering reads. This weighs against the second alternative, and under
  the third it is a reason for the first commitment to stay on reads.
- *It adds evidence for the journey.* It exists on Charter's side
  today: the quickstart and the book-project demonstration are a fresh
  establishment followed by consultation, and both ran in A's session.
  "Nothing comparable exists on Core's side."
- *It offers a way to begin without settling relations:* "a first
  journey can avoid the question by adopting only what is explicitly
  selected, and saying so." That would keep agenda row 6 where it was
  even under the second alternative. It is A's suggestion and has not
  been examined against the service's cascade defaults that B read.
- *It differs from this section in one respect.* A puts the matter to
  the Architect as a choice between two first increments. This section
  adds a third reading, in which R-3's wording is kept and the journey
  defines its scope. A did not consider it and has not been asked.

**Commission B's addendum** ([its last section](b-adversarial-review.md#addendum-after-the-conceptual-centre-dispatch-of-14-december-2026)).

- *It agrees with the dispatch on the merits,* which this section does
  not go as far as: "finding 17 found that an offering read moves no
  decision." And it states the standing more firmly: R-2's supersession
  "was recorded in the Architect's words; this needs the same, and until
  then R-3 stands."
- *It agrees with the second criticism above,* in its own words: the
  definition "does not yet simplify the realisation; it raises the
  bar". The dispatch's diagram puts "Selection · Composition ·
  Expectations" at establishment, and the service's activation holds
  the first two.
- *It makes the cost of the journey concrete.* In the pack named
  `foundation`, 29 of 35 directives carry `required` as their author's
  default, "and a first Charter established from it would serve those
  as the project's expectations with nobody having decided them". It
  names three things that "impede an honest journey": where an
  adopter's expectations are stated and whose statement a served force
  is; no adoption by cascade at a first establishment unless asked for;
  and a failure policy held by the consumer. These are agenda rows 3, 6
  and 5. "The rest is incompleteness that can be labelled and left."
- *It differs from this section on the damaged-pack comparison.* B
  withdraws it: "Equivalent offerings" leaves the unreadable pack "as a
  question of the intended guarantee alone". This section keeps the
  comparison as information. The difference is small and is left: both
  agree that Core's present behaviour is no longer the measure.
- *It adds two things this section did not see.* The definition amends
  a Decided statement of 8 December, in which a Charter is ways of
  working "deliberately selected and identified from an offering": under
  the new centre that is a proposal, and the amendment should be
  recorded as one. And normative qualification "is not a fourth
  relationship": it is a statement in a Charter about an item, and
  placed in the relationship vocabulary "it would put force back on a
  graph edge". Both are for the session revising the canonical pages.

**Read together.** A, B and this session each found, before reading the
others, that the recommended journey meets the questions of force and
of what a first establishment adopts, and that it needs the Architect's
word to stand beside R-3. They differ on how to put the choice: A as two
alternatives, B as agreement on the merits pending that word, this
section as three alternatives with the third recommended. B's three
impediments are the sharpest statement of what the second alternative
costs, and they are why this section still prefers the third: it lets
the journey be built and learned from while the first commitment stays
where nothing is unsettled.

### Limits of this reassessment

- The dispatch was read from the dispatching session's verbatim record,
  not from the delegate. Its account of what the Architect agreed is
  relayed.
- The three alternatives are this session's framing. No cost of any of
  them was measured, and the Core and Charter sources behind them were
  read by A and B, not here.
- Commissions A and B were asked for addenda of their own. Everything
  in this section above "After the addenda" was written before reading
  either.

## 11. After the architectural source export

Added on 14 December 2026 at about 16:30 UTC. Sections 1 to 10 are
unchanged.

### What arrived, and its standing

The "Operation Parallax architectural source export, 14 Dec 2026": four
page exports and their diagrams, prepared on the side of the Architect's
assistant and relayed by the dispatching session on a temporary branch
(`bb7780f20d05`). It is not in this repository and is not committed
here. It is cited below as **[X: file, section]**. Read for this
section: in `wayfinder.md`, the sections from "Drawbridge — integration
sequencing" to "Decision B — single evolving product line"; in
`common-ground.md`, the sections of 14 December; in
`actual-projects-engineering.md`, from 13 December evening to the end;
in `terminology.md`, "14 December — Pack and establishment
clarification". The rest, about 480 kilobytes, was not read.

The export keeps its own marks of standing, and they are kept here.
Where it records a ruling of the Architect that has no counterpart in a
repository record, it is cited **as recorded in the export, not
verified**. Where it reports operational findings, they are the
operational owner's as the delegate recorded them, "not independently
reproduced" there and not reproduced here. Designations in quoted text
are replaced by role phrases in square brackets, as elsewhere in this
repository.

### The comparison that was missing

The export holds the operational findings that
[section 1](#the-laboratorys-findings) says were not received. [X:
`wayfinder.md`, "First Contact A–F"; `common-ground.md`, "First Contact
evidence and candidate insights"]

| The operational record, as recorded in the export | Parallax | Reading |
|---|---|---|
| A runner traced an actual consumer at Core `b0b36ff5` and built Charter `b038655`: the "offering API" is "only three minor reads"; "98 files import activation, direct pack scanning bypasses seam" | A-1, by reading source at Core `55a30704`: twelve names, no command-line importer; 349 import lines from activation | **The same finding, reached first on the operational side and by running something.** The counts differ in unit and revision and are not reconciled. Direct pack scanning is new to Parallax |
| "Fresh default activation returned zero artefacts/empty skipped report vs Core 38 directives" | A-6 left unverified whether an adopter who decides nothing is bound by the default preset. B's addendum expects a first Charter "established from" the foundation pack to serve 29 `required` directives | The operational record answers A's question by a run: in the service, nothing selected is nothing in force, and "absent means all" is Core's behaviour. B's point is about what happens once something *is* established from that pack, and stands |
| "pack revisions mutually incompatible" | Not found by A or B | New. It bears on R-4's "matching contract, client, service and intellectual material" |
| Charter pull request 772, a draft: "Ambiguous write outcome neither success nor failure, no transport write retry, establish outcome before repeat"; a probe reported at 26 of 26 against 22 of 26 | A-2 (the client's body reads are hours old); B-15 (the failure policy is the consumer's) | Operational evidence for both, from a probe |
| A candidate insight: "an implementation interface is not necessarily a boundary of responsibility; smallest meaningful increment follows responsibility transferred, not smallest replaceable interface" | [Section 10](#the-referral-which-increment-is-first) recommended its third alternative so that "the first compatibility commitment stays on reads" | **Against this session's recommendation.** See below |
| Core issue 7908 came from the operational handover as a P0, with "bounded fix now and integration acceptance guarantee" | The roadmap's candidate guarantee; A's reading of the test | The guarantee and its fix both originate on the operational side |

**Disagreement that remains.** None of substance between the
operational record and A or B. The one disagreement is with this
session's own section 10.

### A decision that changes what "next" means

As recorded in the export, not verified. [X: `wayfinder.md`, "Decision
B — single evolving product line"]

> "[The Architect]'s explicit decision B (14 December): reject separate
> long-lived successor integration branch. Release RC9 and progress to a
> sufficiently stable release first; then explicitly decide whether to
> incorporate Charter service. If adopted, commit to the direction
> rather than maintain parallel long-lived branches. This supersedes
> [the operational owner]'s earlier branch recommendation and any
> implication that commissioning preparation constitutes adoption."

With it the export records the operational owner's recommendation to
continue "independently useful Charter/Open Packs improvements and
bounded consumer experiments, not accumulating a parallel Core
implementation". And of the first increment: the fresh-project journey
is that owner's recommendation, "pending explicit operator
ratification"; the export's narrative says the "earlier
offering-read-first assumption" is "superseded as proposed increment".
[X: `wayfinder.md`, "First Contact A–F" and the section after it]

**Is this a contradiction with the rulings on `main`, or evolution?**
[C] Evolution, if it is the Architect's, and the two can be read
together: R-2 commissions the undertaking and lets preparation proceed;
decision B says that preparation is not adoption, and that adoption is a
separate, explicit decision after a sufficiently stable release. Nothing
in it makes the Legacy release wait on Charter, and it is not the
instruction of 12 December returning: the undertaking stays
commissioned. But a reader of `main` cannot know any of it. The roadmap
there says that step 3 "is the first increment that moves a
responsibility" and that step 2 "may proceed now", with no decision
between them. On `main` there is today no record of decision B, of
"equivalent offerings", of the product composition, or of the
positioning the rulings call "Drawbridge", which pull request 51 removes
because it has no record here. The export holds all four.

### What changes in this page

| Earlier | In | After the export |
|---|---|---|
| "What needs a decision before the next increment: one" | Debrief | The next increment in Core follows an adoption decision that has not been taken. What is near is the semantic discussion and bounded experiments, not an increment |
| The referral's three alternatives, with the third recommended | Section 10 | **The recommendation of the third is withdrawn.** Its merit was a first commitment on reads. The operational trace says the reads are three minor ones and that agents get their governance through activation and direct scans, so a commitment there commits to little. The first alternative fails for the same reason. The alternatives are kept as written; the choice is still the Architect's, and the evidence now favours the journey |
| The first criticism: a fresh-project increment leaves two mechanisms in Core, and nothing says what ends that | Section 10 | Answered in two parts, as recorded in the export. What ends it: "existing project transition completes transfer". What prevents it from becoming a second implementation: decision B. The criticism stands as the reason both are needed |
| The second criticism: the definition is ahead of what the service records at establishment | Section 10 | Stands. The export lists the same open matters: composition "not historical field merging", with RS-1 to RS-4 "still open"; revision adoption policy open; "template first journey [the delegate's] recommendation, not ratified default" |
| Agenda rows 1 and 2 "before the first increment" | Section 4 | Before the adoption decision and the commitment that follows it. Not near |
| Agenda rows 3 to 6 | Sections 4 and 10 | Their content is what the journey will meet. The export's own order of discussion puts composition next ("F1 next"), which is row 6 |
| "The laboratory's findings were not compared" | Sections 1, 7 and 9 | Compared above, from the export, as relayed |

### Additions to the delta and the agenda

**Agenda, a row before row 1.** *That the Architect's decisions of the
afternoon of 14 December be put on `main` as a source record in the
Architect's words:* decision B; "equivalent offerings, not identical
implementations" with the product composition; the definition of a
Charter; and the standing of the fresh-project journey against R-3. [C]
This is not a new gate. It is the one item that reduces work everywhere
else: the roadmap, three commissions and a canonical revision were all
written to the rulings of the morning. R-2's supersession was recorded
in the Architect's words within hours; this needs the same, and until
then this page can only cite an export.

**Δ8, conditional on that record.** In the roadmap's opening note and
section 7: say that commissioning the undertaking is not adopting the
service; that adoption in Core is an explicit decision after a
sufficiently stable Legacy release; that there is one product line and
no long-lived parallel implementation; and that until then the work is
improvements useful in their own right and bounded consumer
experiments. In "Roles in the whole": that the aggregating product
bundles and starts the Charter service and initiates registration, that
Core does not ship or resolve packs, and that only the foundational
pack is registered by default. In section 6, as obsolete: Core's
present output as the measure of an increment ("absent means all", the
exact thirty-eight directives), and historical pack layouts and
activation mechanisms as requirements.

- *Evidence:* the export, as recorded; the dispatch of
  [section 10](#what-arrived-and-its-standing), parts 1 to 3.
- *Alternatives:* leave the roadmap until a record exists (necessary);
  then make the edit, or let the roadmap keep describing a sequence the
  Architect has since qualified.
- *Authority:* the Architect's, wholly. Nothing here is proposed on the
  strength of the export alone.
- *Decision before the next increment:* it *is* the decision about when
  there is one.

**Δ1 to Δ7.** Δ1 becomes a correction of fact whichever increment is
first: the seam statement is now contradicted by a source reading and by
an operational trace. Δ2, Δ6 and Δ7 stand. Δ3 stands as a question of
the intended guarantee. Δ4 and Δ5 stand as notes, and are what the
bounded experiments can inform.

### On the issues

Two dispositions on the [issues page](issue-dispositions.md) are
adjusted there:

- **Issue 15.** The export's terminology gives a new sense of Pack ("a
  collection of intellectual material made available for use, including
  public, private, organisational, project-local or personal material")
  and says "Establishment gives an arrangement operational standing
  through authorised decision. Registration makes material available,
  not automatically binding." [X: `terminology.md`, "14 December — Pack
  and establishment clarification"] The glossary's Pack and activation
  entries predate it. The issue's third criterion is therefore no longer
  a confirmation of existing wording, and the closure proposed earlier
  is withdrawn.
- **Issue 40.** The delegate's own order of discussion has it last of
  six: "D-A/W40 collaboration contracts and mapping separately", in a
  sequence that is a "discussion agenda, not all integration
  prerequisites". [X: `wayfinder.md`, "Next discussion — Charter domain
  and responsibilities"] That agrees with keeping it open and later.

### The contribution, answered again

[Section 7](#7-what-the-architectural-stack-contributed) could not be
complete without the operational findings. With them, as recorded: [C]

- **On the question that mattered most today, which increment is first
  and why, the architectural stack contributed little.** The operational
  side found the seam inadequate by tracing a consumer and probing a
  service, found that an empty activation and thirty-eight directives are
  different products, and found the packs incompatible. The Architect's
  correction followed from that evidence. A's source reading arrived at
  the first of those separately and later. This session then recommended
  an alternative that the operational evidence, had it been to hand,
  would have argued against.
- **What the stack added that the operational record, as far as the
  export shows, does not have:** B's reading of where force comes from
  and what a first establishment would serve; the two-sense use of
  "establish", which matters more now that the word carries the
  definition; the observation that the definition is ahead of what the
  service records; the list of things not to build; and the allocation
  of the semantic points to the consultation and establishment that the
  journey combines. These are advice on semantics, which is the side of
  the line R-2 gives to architecture.
- **And one thing only this commission could see,** because it read the
  repository and the export side by side: the direction of record on
  `main` and the direction as the Architect's side records it had
  diverged by mid-afternoon. That is the agenda row above.

### Limits of this section

- The export is relayed, comes from one side, and was read in part.
  Statements cited [X] are as recorded there. The operational findings
  in it were not reproduced by the delegate, by A, by B or here.
- Whether decision B and the other afternoon rulings are worded there
  as the Architect gave them cannot be checked from this repository.
- Commissions A and B were asked for addenda on the export. Everything
  in this section above "After the addenda on the export" was written
  before reading either.

### After the addenda on the export

Read after the text above was written.
([A, section 11](a-direction-validation.md#11-after-the-source-export);
[B, its second addendum](b-adversarial-review.md#addendum-after-the-source-export).)

**All three sessions reach the same item, by themselves.** A: "whether
the roadmap should show adoption of the service as a decision still to
be taken after a stable Legacy release" is the remaining question, and
which reading of R-2 beside decision B holds "is the Architect's to
say". B: "The inconsistency is of record: this repository's roadmap says
the integration undertaking is commissioned, and holds nothing of
Decision B." This section: the agenda row above. One dispatcher, so not
corroboration; but it is the one point on which nothing in the three
readings differs.

**B states the consequence for the agenda more plainly than this page
does,** and it is adopted here: "every 'before' in this review is at the
earliest *an input to that decision*, and nothing here is urgent for
engineering." Rows 1 to 8 of
[section 4](#4-decision-agenda) are to be read that way: inputs to the
adoption decision and to the commitment after it, not gates on work in
hand.

**B makes the criticism behind the agenda row sharper.** "A decision is
the Architect's when it is here in the Architect's words; the notes are
working memory." It counts the export as "the weightier form" of its
finding on the cost of the reference: one of its pages is larger than
the roadmap, worklist and glossary together, and it holds decisions
this repository does not, under "at least seven verbs of standing".
That is a criticism of how direction reaches the reference, addressed
to the Architect and the delegate, and this session agrees with it.

**A narrows one disagreement of
[section 1](#where-they-differ-and-why).** The export's terminology
defines legality, authorisation and admissibility as "distinct semantic
responsibilities … not a prescribed service topology". A withdraws most
of its caution about "four equal boxes": the direction did not ask for
separate owners. What remains is that in the code one gate decides two
of them today. The third disagreement listed there is therefore
smaller than stated; the "four owners" alternative of pull request 53
is still not supported by A's reading.

**The second disagreement stands as it was.** A finds nothing in the
export ruling on computed selection: "an unresolved allocation, not a
breach."

**Things only A or B add, for whoever takes them up.**

- The baseline of R-4 "has to name one Open-Packs revision that all
  three agree on" (A).
- The Events decision point "checks asserted fields and verifies no
  authority", and that inspection "should reach the reference before
  the scenario is drawn" (A). For the session revising the canonical
  pages.
- A definition of establishment exists in the export's terminology, so
  most of B's one-verb amendment "is transcription" (B).
- "Scope follows threatened guarantee" is on record there as
  "experiential evidence, not universal ratified invariant", and should
  carry that standing if the reference takes it (B).
- B's findings 9, 12 and 14 stand against the reasoning in the export,
  each with its reason.

## 12. After the First Contact evidence

Added on 14 December 2026 at about 17:00 UTC. Sections 1 to 11 are
unchanged.

**What arrived.** An evidence package, "Operation Parallax — First
Contact evidence transfer", assembled read-only on the operator's side
and relayed in two messages. It holds the operational runner's messages
of the day verbatim, passages of an engineering note of 12 December on a
Charter branch, and passages of the operational laboratory's records of
13 December, with the package's own interpretation marked apart. It is
not in this repository, is not committed here and is quoted only in
short phrases. Cited as **[F]**; "original" means the runner's own
words, at Core `b0b36ff5`, Charter `b038655` and Open-Packs `fbc03a4`
unless said. None of it was reproduced here, and the runner's Core work
is local and unpushed.

**Corrections to section 11.**

- *"Thirty-eight directives" is not a measurement of the runner's.* The
  runner cites it from a Core issue's run, and it counts one kind. Its
  own first run, original: after the `default` preset on a fresh
  activation, six artefacts were in force and three action contexts
  returned none. Section 11's "nothing selected is nothing in force" was
  too strong.
- *The second run is not like-for-like with either.* With a prepared
  arrangement, labelled "not a ratified default", that selects one
  mission type "with a full cascade", the four action contexts held 56,
  58, 88 and 82 artefacts. With the foundation pack alone and the same
  mission type selected without it, none. The difference is selection,
  not the service. [F, original and the package's reading]
- *The counts in the comparison table can now be given their units.* A's
  "no command-line importer" counts direct importers of the module, by
  search, at Core `55a30704`; its 349 are import lines from the
  activation package, and its "about 160" are names the facades
  re-export. The runner's three are command-line journeys whose content
  those symbols serve; its 98 are files. Kept apart, nothing recorded
  contradicts anything else, and nothing is shown to agree. [F, the
  package's reading; A-1]

**Commission A's third addendum** ([its section 12](a-direction-validation.md#12-after-the-first-contact-evidence-file)),
read after this section was written, corrects its own section 11 in the
same two respects, and gives the precise make-up of its "about 160":
twelve names through the offering module and 149 taken by the top-level
facades from offering internals. It accepts two qualifications of A-1:
the gates see imports and not filesystem scans, and the module never
claimed to be a runtime door.

**Commission B's note** ([its last section](b-adversarial-review.md#note-after-the-first-contact-evidence)),
also read afterwards, withdraws two statements of its second addendum:
that "a run outweighs a reading" for the seam, which is a caller trace
with search counts and not a run; and its use of the thirty-eight. Its
sharpest addition: the cascade in the second run was asked for openly,
and still "nobody chose the items one by one, the service keeps no
reason for any of them", and directives arrive with their authors'
enforcement. "Consent to a cascade is not the missing thing. An
establishment that states its expectations is".

**Where it changes a recommendation.**

- *[Section 5](#5-for-the-integration-undertaking-and-later), item 2,
  is discharged.* The comparison on an unreadable pack is on record,
  original: the service refuses the whole offering, and Core "skips the
  file and carries on". The runner's judgement of Core's failure
  behaviour generally is that the transfer "must improve this, not
  preserve it". Δ3 is therefore only a question of the intended
  guarantee, as B said.
- *The roadmap's list of contract matters before the commitment can be
  shorter.* Original: Charter issues 130 and 133 "do not block Core",
  and 724 touches reads "Core does not need". A candidate removal from
  section 3 of the roadmap, on the runner's word.
- *Agenda rows 3 to 6 are not conditions of walking the journey.* The
  runner says its increment does not need the open semantic questions:
  "The arrangement makes all of them explicit choices instead of
  resolving them." That is a better statement of their timing than
  sections 10 and 11 gave. They are inputs to what a fresh project
  establishes *by default* and to the commitment, which is the runner's
  own open decision on establishment with only the foundation pack. A's
  suggestion in section 10, to adopt only what is explicitly selected,
  is what the runner did; the cascade was among the things explicitly
  chosen, and without it the context is empty. So row 6 is a choice the
  journey has already had to make once, by hand.
- *The conditional Δ8 must describe an intention, not a fact.* The
  service refuses to register a pack of built-in level, and the
  foundation pack is one of seven such; the runner placed files, which
  it calls a second provisioning path that the direction excludes. [F,
  original, "verified live"] "Only the foundational pack is registered
  by default" is not possible at the revisions read. How that offering
  enters the service is the runner's first open decision, and it has a
  semantic side for the agenda: a level that makes one pack
  unregistrable sits beside the direction that Packs share one concept
  whatever their ownership or location.

**Where it does not.** The head of the agenda in section 11; the
withdrawal of section 10's third alternative, which the runner's record
supports (reads that need no activation are "plumbing", not an
increment); the second criticism of section 10; and the issue
dispositions.

**Two guarantees neither commission listed.** [F, original] What is in
force today is a tracked file, "reviewable in a PR, and per branch"; and
Core works offline with no service. Both are for whoever scopes the
establishment step, and the first belongs with agenda row 6.

**One presentation fact.** The fullest context rendered whole is about
76 kilobytes against a budget of 40 today. The runner treats how much an
agent sees up front as Core's decision and requires that it be an
explicit disclosure, "never a silent cut". That is A-10 and the
guarantee of Core issue 7908, met in practice.

**On the contribution, once more.** The note of 12 December had already
judged that the offering seam, as named, would intercept "almost
nothing", and that the dated claims in Core's own guidance "are not
borne out by the code". [F, the note's interpretation] The
architectural stack's direction check restated the opposite two days
later, from a reading of the same guidance, and the roadmap carried it.
Section 11's answer stands, and is if anything generous.

**Not ours to weigh.** The runner's other open decisions: where the
aggregating product lives and who ships the service, and the approval
of a first Open-Packs release. They are the Architect's and the
operator's.

## 13. Closeout

Added on 14 December 2026 at about 17:30 UTC. Sections 1 to 12 are
unchanged.

**What arrived.** A [closeout dispatch](https://github.com/spec-kitty/wayfinder/blob/82e796a8b97c6379ec61fdd9583b743d57642611/dispatch/2026-12-14-k4-first-contact-parallax-closeout.md)
from the Architect's delegate, which says it relays direction the
Architect approved. It is recorded verbatim by the dispatching session
on a branch and was read here in full. It names itself "the portable
decision source for the present reconciliation". It is still the
delegate's record and not the Architect's words; a source record on
`main` is for the session that owns the canonical pages.

**What it settles of this page.**

| On this page | The dispatch |
|---|---|
| Head of the agenda (section 11): put the afternoon's decisions where the repository can cite them | Accepted in substance, its section 15: "Wayfinder must contain the actionable architectural direction used by engineering" |
| Is commissioning adoption? (section 11) | No. Four separate decisions; adoption "remains an explicit subsequent Architect decision" |
| The referral: which increment is first (section 10) | Answered. "Explicitly supersede the earlier offering-read-first increment." The first increment is establishing a project's governance in Charter, consulting it and delivering it to its consumers |
| The first criticism: what ends a fresh-project transition (section 10) | Answered: a temporary transition is legitimate; one authoritative provider for each project; it ends when supported projects can migrate and the Python machinery can be retired |
| The second criticism: the definition is ahead of the service (section 10) | Not answered, and not asked to be. "The exact contents of a starter Charter remain an intellectual design and establishment question"; force, composition and revision "continue to be refined concurrently" |
| Registration of the foundation pack is refused today (section 12) | To be made possible "without requiring their reclassification", with pack levels open to reconsideration, and no second provisioning path |
| A performer's declaration can shed an obligation (A-5, B-12) | Allocated, not solved: Charter resolves from what it is given; trustworthy circumstances are the consumer's or the organisation's to establish. "Deterministic resolution is not verification of the truth of its inputs" |
| The cost of the reference (B-20; section 7) | "The criticism concerning the growing architectural reference is accepted" |

**Comparative note, as the dispatch allows.** One table, with the units
kept apart. Nothing in it was re-run, and no row is shown to agree with
another. Why the interface was left thin is not known and is not
guessed at.

| Unit | Figure | Who, and where |
|---|---|---|
| Exports of the offering module | 12 | The runner at Core `b0b36ff5`; A at `55a30704`; the note of 12 December |
| Direct importers of that module | 5, all inside the charter package; none in the command line | A; the note of 12 December |
| Command-line journeys whose content its symbols serve (indirect consumers) | 3 | The runner |
| Files importing the activation package, outside the charter package | 98 | The runner |
| Import lines from the activation package | 349 (A); about 310 past its own interface and 60 through it (the note of 12 December, another revision) | A; the note |
| Imported names reaching activation internals / the offering tree | 539 / 38 | The laboratory, 13 December, Core `80cb46df` |
| Rows frozen in the activation boundary baseline | 227, earlier 231 | A; the note; the laboratory |
| Names the top-level facades re-export | about 160: 12 through the offering module, 149 from its internals | A |

The dispatch's own conclusion from the package is that the interface
"is not an operationally realised governance responsibility-transfer
boundary", and that some "architectural claims … exceed the observed
implementation guarantees". Two readings of the same module are both
on record and are kept apart: an interface prepared for a later step,
which its own text says ("not as a runtime door"), and an interface
described elsewhere as a separation already made.

**What was changed on the roadmap page**, in this pull request, and
nothing else canonical. The seven corrections of
[section 2](#2-roadmap-delta), as the dispatch asks, and the
supersession:

- the two decisions of the evening stated at the top, and a mark,
  *Closeout*, that says what kind of record it is;
- Δ1: where governance reaches a consumer, in place of "the cleanest
  seam";
- Δ2: Core issue 7908 recorded as fixed, and its guarantee restated
  with the dispatch's "never silently truncate";
- Δ3: the unreadable pack and the registration of released offerings
  added to the contract matters before the commitment;
- Δ4 and Δ5: one row for the four semantic points, needed by what a
  project establishes by default and by the commitment, not by walking
  the journey;
- Δ6: "principles and axioms are distinct" removed, and "None" made
  firm;
- Δ7: one Candidate sentence on what Wayfinder writes for an increment;
- the conditional Δ8, no longer conditional: adoption as its own
  decision, one product line, the roles of the four parts;
- section 7 and its diagram redrawn to six steps, with the adoption
  decision shown beside them. The rendered diagram was inspected in a
  browser: eight nodes, eight edges, no error.

R-3 is cited beside the supersession and not removed. Other pages that
mention the old step numbers, the dependencies page among them, were
not touched; they are the canonical owner's.

**The tracker.** The dispatch asks for five administrative corrections.
This session made none: its commission says not to close, edit, relabel
or create issues, and a relayed message is not enough for it to act
against that. The dispatching session made them. One, the closure of
issue 16, needed a decision that was not on record; the Architect has
since given it on the issue
([issues page](issue-dispositions.md#after-the-closeout)).

**What stays open, and is meant to.** Whether Charter's computed
selections need a ruling (A and B differ). What a starter Charter
contains. Force, composition, revision and reviewability. Who holds the
legality of a change of standing, with Events deferred. None of them is
a gate: "The architecture is intended to enable engineering, not become
another obstacle to it."
