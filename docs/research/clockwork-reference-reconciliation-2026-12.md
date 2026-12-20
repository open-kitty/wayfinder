---
okf_version: "0.2"
title: Operation Clockwork, reconciled with the reference
description: "Proposed reference amendments for the Operator's answers to Operation Clockwork's Q2 to Q5, for the Architect's review. Nothing here is applied or decided."
doc_status: draft
updated: 2026-12-20T00:00:00Z
type: Context
kind: Reference
tags: [research, proposal, clockwork, delegation, presentation, interoperability, terminology]
related:
  - research
  - plans/open-decisions
  - architecture/invariants
  - architecture/logical-architecture
  - context/glossary
---

# Operation Clockwork, reconciled with the reference

*Proposed amendments, 20 December 2026, for the Architect's review. No
reference page is changed by this record. Nothing here is marked
Decided, and the relayed answers it works from are not treated as
acceptance under
[ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md).*

## Why this record exists

The Operator, 20 December 2026, as the Custodian Lab dispatcher relayed
it: "Assign their reconciliation to the existing Wayfinder reconciliation
session, rather than fragmenting ownership across research sessions."
The four items, in the Operator's words:

> - Q2 — Delegated fulfilment: reconcile the distinction between
>   delegation of activity and establishment of subordinate undertakings.
> - Q3 — Presentation contracts: reconcile with Event Horizon's existing
>   allocation of responsibilities. Do not establish a competing status
>   authority.
> - Q4 — External systems: incorporate the distinction between
>   architectural references, contractual interoperability and officially
>   supported integrations into the existing architectural approach where
>   useful. These relationships are not mutually exclusive.
> - Q5 — Terminology: recover and reconcile existing terminology. Amend
>   the glossary only where an actual ambiguity or inconsistency warrants
>   it.
>
> Prepare proposed reference amendments for the Architect's review. Do
> not treat the relayed correspondence as formal acceptance under
> ADR-0001.

The questions are those of the
[Operation Clockwork record](./operation-clockwork-2026-12/README.md#8-open-questions-for-the-architect),
section 8. Q1, whether Clockwork answered the question that was meant,
is not part of this assignment.

## Since: the Architect's rulings of 20 December 2026

The Architect ruled on this proposal, first-hand, in the
[rulings of 20 December 2026](../context/architect-rulings-2026-12-20-outstanding-decisions.md):
"Accept Q2, Q3 and Q4 in principle, subject to the proposed wording
preserving the existing architectural direction. For Q5, present the
exact proposed glossary amendment and ambiguous references before
acceptance. Sequence #109 before #108 where required by their source
references."

What this page does with it:

- **Q2 to Q4.** Accepted in principle. The wording is not yet applied:
  each proposal is applied to its page in a later change that checks
  it against the existing direction and cites the ruling.
- **Q5.** The exact glossary amendment is P5.1. Every ambiguous "R-1"
  reference in the reference, with its exact current and proposed text,
  is in P5.2's table. After the landing session presented them, the
  Architect answered "Accept Q5 corrected"
  ([answer on Clockwork Q5](../context/architect-answer-2026-12-20-clockwork-q5.md)),
  with three corrections to P5.1: no claim that Saving Grace is Core's,
  Operations that span the ecosystem covered, and "undertaking" not read
  as the Decided term. P5.1 below makes all three. P5.2 is accepted as
  presented, its two rows from pull request 106 included. Neither is
  applied here.
- **Q4 and the ruling on #109.** The same rulings "Accept architectural
  reference as the current standing of all four systems" and say "No
  officially supported integration is established". P4.1 is consistent
  with this: it names the relationships and establishes none.
- **Sequence.** Pull request 109, which carries the Clockwork source
  record, landed first, and this page links to that record.

## Sources and their standing

- **The Operator's answers to Clockwork** are recorded verbatim by the
  Clockwork session in a source record of their own,
  [Operation Clockwork: the Operator's answers, as relayed](../context/architect-answers-2026-12-20-clockwork.md#the-operators-message-on-the-research).
  This page does not repeat
  them in full. It cites them as "answer 2" to "answer 5", the numbering
  of that record. Their standing, as that record states it: relayed by
  the dispatcher, not received first-hand, "Not confirmed in a public
  record", and ratifying no page.
- **The assignment** above was relayed to this session by the dispatcher
  on 20 December 2026. It is not in a public record.
- **Every proposal below is this session's.** The amendments are
  written to follow the answers. Whether they do is the Architect's to
  judge.

Each proposal gives the current text, quoted from `main` at `efbe988`,
then the proposed text. Links are omitted from quoted current text.
Links in proposed text are written relative to this page, and are
adjusted when a proposal is applied. Where proposed text cites its
source, it says *[the Architect's ruling]*: a placeholder for the
record of the ruling that accepts it, since a proposal is applied only
after one. The status of each amended sentence stays what
it is now unless the proposal says otherwise. Where the current text is
**Candidate**, the proposed text is too.

## Q2. Delegated fulfilment

**Answer 2**, in part: "Delegation of an activity does not intrinsically
establish a new undertaking. A separately established undertaking has
its own identity, objective and applicable authority. Preserve the
possibility of recursive composition without imposing it universally."

### What the reference says now

Two domain pages say a Work Package "may be fulfilled through a further
Undertaking". The invariant INV-08 and the handbook's distinctions say
"a further pursuit". The worklist holds open which of the two it is. Clockwork's
section 4.2 sets out the tension and two readings: UKR-11's, that "what
a Work Package delegates to is a further Undertaking", and its own, that
the delegated pursuit "is an Undertaking only where someone entitled
established one".

The answer follows the second reading. It also says something neither
reading said: recursion is a possibility, not a rule.

### P2.1 Work Packages, attempts and contributions

[Page](../architecture/domain/work-packages-and-execution.md), the list
before *Delegation to specialists*.

Current:

> **A Work Package may be fulfilled through a further Undertaking.** The
> outcome of that Undertaking is evidence for the Work Package, not its
> fulfilment. How far such nesting is part of the architecture is on the
> worklist.

Proposed:

> **A Work Package may be fulfilled through a further pursuit.**
> Delegating its fulfilment does not by itself establish an Undertaking.
> A further Undertaking exists where one is separately established, with
> its own identity, Objective and applicable authority. Either way, the
> outcome of the delegated pursuit is evidence for the Work Package, not
> its fulfilment. Composition of this kind may recur and is not required
> to. Who may establish a further Undertaking, and how far such nesting
> is part of the architecture, are on the worklist.

### P2.2 Operational coordination

[Page](../architecture/domain/operational-coordination.md#responsibilities),
*State the intended work as Work Packages*.

Current:

> A Work Package may be fulfilled through a further Undertaking; how far
> the same semantics recur at each level is open, on the worklist.

Proposed:

> A Work Package may be fulfilled through a further pursuit, which is an
> Undertaking only where one is separately established; how far the
> same semantics recur at each level is open, on the worklist.

The same page, *Keep ending and fulfilment apart*, current:

> the outcome of a further Undertaking does not by itself fulfil the
> Work Package it served.

Proposed:

> the outcome of a delegated pursuit does not by itself fulfil the Work
> Package it served.

### P2.3 INV-08

[Invariant](../architecture/invariants.md#inv-08-delegated-fulfilment-uses-the-same-work-semantics-at-every-level).
It stays **Candidate**.

Current, the last two sentences of the preface:

> The general wording below is not in a source record. Whether the
> delegated pursuit is itself an Undertaking, and how far nesting is part
> of the architecture, is left to solution design.

Proposed, in their place:

> The general wording below is not in a source record, except its
> sentences on delegation and establishment, which rest on
> *[the Architect's ruling]*. Who may establish an Undertaking for a
> delegated pursuit, and how far nesting is part of the architecture, is
> left to solution design.

Proposed, added after the invariant's second sentence:

> Delegating a Work Package's fulfilment does not by itself establish a
> further Undertaking; one that is separately established has its own
> identity, Objective and applicable authority. Nothing requires a
> delegated pursuit to be an Undertaking, or nesting to occur.

### P2.4 The worklist

[Open decisions](../plans/open-decisions.md#left-to-solution-design),
*Left to solution design*.

Current:

> Recursion and delegated fulfilment: whether a Work Package fulfilled
> through a further pursuit makes that pursuit an Undertaking, a nested
> arrangement or an attempt, and how far such nesting is part of the
> architecture.

Proposed:

> Recursion and delegated fulfilment: delegation does not by itself make
> the pursuit an Undertaking (*[the Architect's ruling]*). Left open: who may establish
> an Undertaking for a delegated pursuit (with
> [who answers for an Undertaking](../plans/open-decisions.md#who-answers-for-an-undertaking-and-who-accepts-a-result)),
> whether a pursuit that is not one is a nested arrangement or an
> attempt, and how far such nesting is part of the architecture.

### What this leaves alone

- The Decided definition of an Undertaking is not touched. Answer 2
  agrees with it: an Undertaking is established, and it has its own
  Objective.
- UKR-11 and its critical review are research records and stay as
  written. Answer 2 does not follow UKR-11's reading.
- The Candidate sentence that "A dispatcher that hands the whole of an
  allocated Work Package to a specialist stays responsible for it; the
  specialist performs an attempt" fits answer 2 and needs no change.

## Q3. Presentation contracts

**Answer 3**: "Independent status consumers are intended. Preserve the
open lifecycle vocabulary and the responsibilities established by Event
Horizon. A presentation contract must not reintroduce incumbent
lifecycle semantics as universal constraints."

### What the reference says now

Event Horizon's allocation, with each status as the reference gives it:

- Whoever keeps the record "does not independently determine the
  legality of what it records" (**Decided**, direction of 18 December
  2026).
- "State vocabulary belongs to the authored lifecycle definition."
  "Neither Charter, Core nor Events owns a mandatory universal lane
  vocabulary." (**Decided**,
  [disposition of 17 December 2026 on Event Horizon's intended architecture](../context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md),
  section 3, item 4.)
- "A community-built UI may independently consume Charter and the event
  ledger." (**Decided**, direction of 18 December 2026, part 2.)
- Awareness "decides nothing" (page text), and "Everything going out is
  derived from what happened and is never a competing authority for it"
  (page text, followed by a sentence marked **Decided**).
  ([Collaboration catalogue](../architecture/domain/collaboration-catalogue.md#7-making-work-intelligible-and-asking-for-attention),
  section 7.)

Clockwork found a third thing that an outside interface read: a Mission
Status contract of October 2026, with closed lists of lanes and phases.
The reference does not mention it.

### P3.1 Logical architecture

[Page](../architecture/logical-architecture.md#an-interface-built-on-the-record-and-charter),
*An interface built on the record and Charter*. Add a paragraph after the
first, marked *Candidate*:

> *Candidate.* Independent status consumers are intended
> (*[the Architect's ruling]*). Offering status to them in a published
> shape, a presentation contract, is a realisation of *Awareness and
> presentation*. The technical contract is owned by the component that
> publishes it
> ([ADR-0006](../adr/0006-component-contracts-and-semantic-authority.md#1-a-component-owns-its-technical-contract-a-domain-responsibility-owns-the-meaning)).
> What a consumer may rely on is that the contract is derived from the
> *Operational record* and from the authored lifecycle definition, and
> is not a second authority on status. Its state names, transitions and
> lifecycle rules are those of the authored definition: it carries none
> of its own as constraints on every lifecycle, closed lists of lanes or
> phases included. Which component publishes such a contract, and when,
> is left to solution design.

### P3.2 Collaboration catalogue

[Section 7](../architecture/domain/collaboration-catalogue.md#7-making-work-intelligible-and-asking-for-attention),
*Meaning*. Add one sentence after "(**Decided**).", which closes the
second sentence, so that it does not fall under that mark:

> A presentation contract offered to independent status consumers is
> such a derived view (*Candidate*,
> [logical architecture](../architecture/logical-architecture.md#an-interface-built-on-the-record-and-charter)).

### What this leaves alone

- No status authority is added, and no responsibility is added.
- Whether the October Mission Status contract is retired, kept for
  existing consumers or replaced is a question for Core's contract
  owner. This record does not answer it. Under P3.1, a replacement
  would not keep its closed lists as universal constraints.

## Q4. External systems

**Answer 4**: "Distinguish architectural reference, independent
contractual interoperability and officially supported integrations. No
external integration commitment is made by this research."

### What the reference says now

- "Existing tools, external services, human practices, configuration and
  custom software are equally legitimate realisations."
  ([Domain hub](../architecture/domain/README.md#domains-are-not-components).)
- QA-04: "A semantic collaboration contract says what may be relied on;
  a technical interface contract says how it is carried; the two are not
  confused."

Neither says how an external system relates to the ecosystem *other than*
by realising a responsibility. The three relationships of the addendum Clockwork answered
(architectural reference, supported external instrument, future
implementation) were read as "alternatives, not stages". The answer
names a different three, and the assignment says they are not mutually
exclusive.

### P4.1 Domain hub

[Page](../architecture/domain/README.md#domains-are-not-components),
*Domains are not components*. Add a bullet after *Absence of software is
not absence of capability*, marked *Candidate*:

> **An external system can stand in more than one relationship to the
> ecosystem.** Three are distinguished: *architectural reference*, read
> for what it shows about a problem; *independent contractual
> interoperability*, working with the ecosystem through a contract,
> whichever side publishes it; and *officially supported integration*.
> They are not exclusive of one another. Being used as a realisation is
> a separate matter again. *Candidate*
> (*[the Architect's ruling]*).

What an officially supported integration commits the ecosystem to is
not defined here: the answer names it, and nothing on record defines it.
The [rulings of 20 December 2026](../context/architect-rulings-2026-12-20-outstanding-decisions.md) on pull request 109 say "No
officially supported integration is established", and accept
architectural reference as the current standing of all four systems.

### P4.2 QA-04

[Quality attribute](../architecture/quality-attributes.md#qa-04-interoperability).
Add, after its second sentence:

> Interoperating with an outside system by contract is not an
> officially supported integration
> ([domain hub](../architecture/domain/README.md#domains-are-not-components)).

### What this leaves alone

- No integration commitment is made or implied for Kestra, Garrison,
  Muster or Studio.
- The research pages of Clockwork and Open Channel stay as written.
- What a consumer of ours may rely on, which schema and who says when it
  changes, stays with each contract's owner. Keystone's D1 is where that
  is asked for Charter.

## Q5. Terminology

**Answer 5**: "Reconcile terminology and ambiguous decision references
through existing material."

### "Operation"

The [glossary](../context/glossary.md) entry, current:

> **Operation** (as in Operation Rosetta) | The name of a research or
> documentation undertaking of this repository. Its record is under
> research. Unrelated to Governed Operation.

The word is now used for named undertakings elsewhere in the ecosystem.
The reference's own pages name Operation Saving Grace (in the roadmap,
the open decisions, ADR-0004 and ADR-0007) without saying whose it is,
and other undertakings, such as Operation Forward Bearings, span several
repositories. The entry reads as if
Wayfinder were the only user. That is an actual inconsistency with how
the reference uses the word, so a glossary change is warranted. The entry's research link also names the
repository's former owner, `spec-kitty/wayfinder`, where the repository
is now `open-kitty/wayfinder`.

**P5.1**, proposed entry:

> **Operation** (as in Operation Rosetta) | A name given to a body of
> work, such as a piece of research. This repository's research and
> documentation work is named this way, and its records are under
> [research](https://github.com/open-kitty/wayfinder/blob/main/docs/research/README.md).
> Work elsewhere in the ecosystem, in one repository or across several,
> is named the same way, as with Operation Saving Grace. The name is not
> the term *Undertaking*, and is unrelated to Governed Operation.

The research link stays absolute, as in the current entry, because the
site does not publish research pages.

### "R-1"

The existing material shows the label has three meanings in Wayfinder's
own records:

| Register | R-1 means | Where |
|---|---|---|
| Rulings of 12 December 2026, release runway | Release scope | [Source record](../context/architect-rulings-2026-12-12-release-runway.md) |
| Rulings of 14 December 2026, roadmap and integration | Core's re-scoped release gate | [Roadmap](../plans/roadmap.md), the table of rulings; [source record](../context/architect-rulings-2026-12-14-roadmap-and-integration.md) |
| Governance-transfer research, decisions reserved for the Architect (R-1 to R-8) | Whether the lifecycle transfer is part of 4.0 | [Open decisions](../plans/open-decisions.md#adr-0007s-undecided-list-and-the-governance-transfer-questions) |

Keystone's D8 ("R-1", citing "Wayfinder roadmap §8") and the Forward
Bearings consolidated record ("the lifecycle transfer (R-1)") use the
third meaning. They are consistent with the governance-transfer research.
This answers the question Clockwork left open: the label comes from that
register. The collision is in Wayfinder's own labels, not an error in
Keystone.

A glossary entry for a label would not help. The ambiguity is in bare
references.

**P5.2.** Where a Wayfinder page cites a label that more than one
register uses, it names the register, as the open decisions already do
("the governance-transfer research put R-1 to R-8"). The table lists
every bare "R-1" in the reference's plans, architecture, decision
records, handbook and operations pages at `0bad081`, with its line there and
the exact change proposed for each.

| Where | Current text | Means | Proposed |
|---|---|---|---|
| Roadmap, section 1, the bullet on distinct undertakings (line 137) | "(same rulings, R-1)" | 14 December | Unchanged: "same rulings" names the register |
| Roadmap, *Freeze obligations, not opportunities* (line 251) | "(*Dispatch*; **accepted** with R-1)" | 14 December | "(*Dispatch*; **accepted** with R-1 of 14 December)" |
| Roadmap, the table of rulings (line 432) | "\| R-1 \| **Accepted** …" | 14 December | Unchanged: the table is introduced as the rulings of 14 December |
| Roadmap, after the table of rulings (line 439) | "The dispatch numbered its recommendations D1 to D6. They are R-1 to R-6 here and in the source record, because D1 to D10 already name rulings of 12 December." | 14 December | Add after it: "The governance-transfer research uses R-1 to R-8 for other questions; see [open decisions](../plans/open-decisions.md#adr-0007s-undecided-list-and-the-governance-transfer-questions)." |
| Integration dependencies, the legend (line 63) | "rulings of 14 December 2026 on six recommendations, R-1 to R-6" | 14 December | Unchanged: names the register |
| Integration dependencies, the row "Core's release line" (line 384) | "Ruled (R-1); overtaken, Decided (A1, A2)" | 14 December | Unchanged: the legend above names the register |
| Open decisions, *ADR-0007's undecided list* (line 493) | "the governance-transfer research put R-1 to R-8" | Governance transfer | Unchanged: names the register |
| Open decisions, the same section, *The release decision* (line 512) | "R-1, whether the lifecycle transfer (the future undertaking on the roadmap) is part of 4.0" | Governance transfer | "R-1 of the governance-transfer research, whether the lifecycle transfer (the future undertaking on the roadmap) is part of 4.0" |
| Open decisions, the same paragraph (line 522) | "R-1 is not answered by these." | Governance transfer | "That R-1 is not answered by these." |
| Open decisions, *Whether, and how, pack-supplied executable code is trusted* (line 572) | "the later definition-driven lifecycle undertaking (R-1, under ADR-0007's undecided list)" | Governance transfer | "(R-1 of the governance-transfer research, under ADR-0007's undecided list)" |
| Open decisions, the same entry, *Related* (line 580) | "a deferred Core issue that waits on R-1 and on this entry" | Governance transfer | "a deferred Core issue that waits on the governance-transfer research's R-1 and on this entry" |

The last two rows are the references added by pull request 106. The
rulings of 12 December 2026 use R-1 for release scope. No page of
the reference cites that R-1 bare, so nothing changes for it. Source
records, changelog entries and research pages stay as written.

## What the Architect is asked

1. **Q2.** Do P2.1 to P2.4 follow answer 2? In particular, is "a further
   pursuit, which is an Undertaking only where one is separately
   established" the wording wanted?
2. **Q3.** Do P3.1 and P3.2 keep Event Horizon's allocation, and is a
   presentation contract rightly placed with *Awareness and
   presentation*?
3. **Q4.** Do P4.1 and P4.2 put the three relationships where they are
   useful, and is the domain hub the right home?
4. **Q5.** Should P5.1 replace the glossary entry, and should P5.2's
   naming rule, with the changes in its table, apply? *Answered:*
   "Accept Q5 corrected"; P5.1 has since made the three corrections.

Each can be accepted, changed or refused on its own. Once one is
accepted, it is applied to the named page in a separate change, with the
Architect's ruling as its source.

## Review

A reviewer subagent (reviewer-renata lens) was started by this session
after the draft was written. It saw the draft page, the Operator's
assignment and answers 2 to 5 as relayed, and the Clockwork record; it
was given no summary of this session's conclusions. It checked first-hand
every quoted current text and anchor against the pages on disk, the three
meanings of R-1, and the governance limits, and read the proposed wording
against each answer. It found two must-fixes (P4.1's definitions
contradicted "not mutually exclusive"; an ADR was misattributed) and
several should-fixes, all folded in. It shares this session's model and
its brief was written by this session, which chose what it was shown.

A second review came from the Wayfinder landing session, which checked
the page against the accepted direction and the
[rulings of 20 December 2026](../context/architect-rulings-2026-12-20-outstanding-decisions.md),
and was relayed by the Operator. Its points were folded in:

- P3.1 now leaves the technical contract to the publishing component, as
  ADR-0006 requires.
- P2.3 rewrites the whole INV-08 preface.
- P3.2 places its sentence after the **Decided** mark.
- P4.1 no longer defines interoperability one way only, or defines
  support without a source.
- P5.1 no longer says whose Saving Grace is, and covers undertakings
  that span several repositories.

Its point that P5.2 missed two references added by pull request 106 was
checked against `main`. They are the last two rows of the table, which
already listed them, and each row now gives its line.

## Limits

- The Operator's answers reached this session through the dispatcher.
  This session did not see them first-hand. The page was first written
  before their source record was on `main`, and was then linked to it.
- Only the passages named in Clockwork's section 8 and in the assignment
  were reconciled. A wider search for "further Undertaking", "status
  contract" and "integration" in research records was not made; those
  records stay as written in any case.
- The October Mission Status contract was not read here. What it says
  rests on Clockwork's
  [external systems](./operation-clockwork-2026-12/external-systems.md)
  page.
