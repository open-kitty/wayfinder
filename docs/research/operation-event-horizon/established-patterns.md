---
okf_version: "0.2"
title: "Operation Event Horizon: established patterns for history, correction and reconciliation"
description: "Four of Fowler's event patterns read against the record-level questions Event Horizon left open, with the existing approaches they meet. Research, 18 December 2026."
doc_status: draft
updated: 2026-12-18T00:00:00Z
type: Context
kind: Reference
tags: [research, events, event-sourcing, reconstruction, reconciliation, retroactive-event, event-horizon]
related:
  - research/operation-event-horizon
  - research/operation-event-horizon/consequences
  - context/architect-direction-2026-12-18-event-horizon-established-patterns
  - context/architect-direction-2026-12-18-event-horizon-reconciliation
  - architecture/domain/decisions-and-operational-history
  - architecture/domain/guarantees
  - plans/open-decisions
---

# Established patterns for history, correction and reconciliation

*Research, 18 December 2026, added to the Event Horizon record on the
operator's
[direction of the same day](../../context/architect-direction-2026-12-18-event-horizon-established-patterns.md).
**Every proposal on this page is Candidate.** Nothing here is a decision,
and nothing was built. The direction's own statements are quoted and
marked as direction; they guide this research and decide nothing in the
reference.*

**Question.** What do four established patterns offer to the record-level
questions left open by the
[reconciliation direction](../../context/architect-direction-2026-12-18-event-horizon-reconciliation.md):
historical reconstruction, snapshots, replay, retrospective correction and
the reconciliation of divergent state? And where do they stop?

**Short answer.**

- **The patterns give vocabulary and known costs, not a design.**
  *Retroactive Event* names three kinds of late correction and two ways
  of reaching the point where history went wrong. *Event Sourcing*
  separates the log from the state derived from it. *Audit Log* shows
  how much a plain record gives without deriving anything. *Domain Event*
  separates what happened from what a system did with it.
- **Most of what they ask for already exists here**, in Wayfinder's
  account of history and in the Events package, under other names. It is
  listed below before anything new is suggested.
- **They do not cover one case the direction names.** A retroactive event
  corrects a processed history that was incomplete or wrong. Two conflicting decisions may both
  have been *legitimate when made*. Neither is then rejected; a later,
  attributed decision resolves them, and both stay in the record.
- **They do not settle who decides.** Retroactive Event presents
  correction as automatic and generic once an event is known to be late,
  false or incorrect, and is silent on who establishes that. Read with the
  direction, the record keeps what the responsible domain decided and
  supports reconstructing it consistently. It does not hold the policy.

## The four references

Read on 18 December 2026 at martinfowler.com. All four are from Fowler's
"Further Enterprise Application Architecture development writing", and
each says of itself: "this material is very much in draft form and I
won't be doing any corrections or updates". They are cited as
established patterns, with that standing.

| Pattern | Dated | What it is, in its words | What it offers here | Its limits, in its words or read from it |
|---|---|---|---|---|
| [Event Sourcing](https://martinfowler.com/eaaDev/EventSourcing.html) | 12 Dec 2005 | "Capture all changes to an application state as a sequence of events." "The key to Event Sourcing is that we guarantee that all changes to the domain objects are initiated by the event objects." | Complete rebuild, temporal query and event replay. Snapshots as a cache: "Since an application state is purely derivable from the event log, you can cache it anywhere you like." Which is the system of record is a choice: "The official system of record can either be the event logs or the current application state." | It is "an interface style that not everyone is comfortable with". Replay must not repeat effects on external systems, and external queries must answer as they did then. It is the prerequisite for Parallel Model and Retroactive Event, which are "very hard to retrofit" onto a system not built with it. |
| [Domain Event](https://martinfowler.com/eaaDev/DomainEvent.html) | 12 Dec 2005 | "Captures the memory of something interesting which affects the domain" Each event has "immutable source data that captures what the event is about and mutable processing data that records what the system does in response to it". It distinguishes an occurred date from a noticed date. | What happened kept apart from what was done about it. The occurred and noticed dates correspond to the direction's established order and delivery order, at the level of one fact. | It assumes one system processes its own inputs. It says nothing about who may decide what an event means across components. |
| [Audit Log](https://martinfowler.com/eaaDev/AuditLog.html) | 7 Mar 2004 | "A simple log of changes, intended to be easily written and non-intrusive." "[A]lways consider writing out both the actual and record dates." | A baseline: a record that is kept and read, not replayed. Much of what a reader or a community-built interface needs is this. | "Audit Log is easy to write but harder to read". "The tighter the integration, the less useful is Audit Log." |
| [Retroactive Event](https://martinfowler.com/eaaDev/RetroactiveEvent.html) | 12 Dec 2005 | "Automatically correct the consequences of a [sic] incorrect event that's already been processed." Three kinds: "Out of order events, rejected events, and incorrect events." The branch point is reached by "rebuild" from a snapshot, or by "rewind" through reversals. The result is built live or in a Parallel Model and merged. Rejected events "stay in the event log to maintain history, but are otherwise ignored". "The retroactive event is always an event in itself." | A precise account of late arrival and of correcting a false record without deleting it. It also warns that what was already sent outside cannot simply be replayed. | Its prerequisites "are not small": Event Sourcing plus reversibility or a Parallel Model. Correcting what was sent outside "has to be programmed individually for each external system", and may need "a human ... to intervene". It can be limited to "a subset of the system" or to a time window such as the current cycle. |

## Existing approaches, recovered first

The direction says "Recover existing approaches before inventing new
ones." These approaches meet the patterns. The Events package was read at
`open-kitty/spec-kitty-events` `main` `7193f17b` on 18 December 2026.
That is evidence, not intended architecture.

| The pattern's idea | Already in Wayfinder | Already in the Events package (evidence) |
|---|---|---|
| The log and the state derived from it are different things | [Five things about history](../../architecture/domain/decisions-and-operational-history.md#five-things-about-history): told, kept, current state, reconstruction and present applicability, none inferred from another. **Decided** there. | The status diary's reducer: "`State` is the reduced snapshot"; `status.json` is its file. Earlier research recorded "The snapshot is derived and never trusted" ([First Assembly, EG-05](../first-assembly/4-guarantees-and-arrangements.md)) |
| Snapshots for speed, never for authority | INV-03, a derived view does not compete with its source | As above; a "deleted or falsified snapshot changes no read" (EG-05) |
| Replay gives the same answer | "Reconstruction has conditions": facts "sufficient, complete, ordered and correlated, and a defined way of reading them" | For the work stream, not the status diary, `work_replay.py`: an exact duplicate is "Accepted once, the copy recorded, never applied twice"; the same id with a different payload is "a conflict ... never a silent overwrite"; a late event is "Accepted ... but flagged"; a gap is "recorded as data". `total_order.py` gives one total order over rows |
| Occurred date apart from noticed date (established order apart from delivery order) | [Legality and the consistency of the record](../../architecture/domain/decisions-and-operational-history.md#legality-and-the-consistency-of-the-record): "Distinguish established event order from delivery order" | `work_replay.py`: "arrival order is transport noise"; "No client timestamp ever establishes authoritative total order". The status diary instead orders by `(at, event_id)`, a wall clock, which EG-05 found "silently picks a winner between conflicting facts". The package has three orderings: `conflict.total_order_key`, `work_replay`'s `replay_order_key` and `total_order.py`, which sorts rows without a clock by `time`, as diary rows are |
| A correction is an event; nothing is deleted | "The history is kept as it is" ([what an actor does differently](../../architecture/domain/decisions-and-operational-history.md#what-an-actor-does-differently)); "Do not silently rewrite history" (agreed design, 17 December) | Rows sharing an `event_id` keep the first occurrence. Nothing in the diary deletes a row |
| A restatement of the past is not a decision | Historical forced repairs and migration seeds "remain provisionally supported" (direction of 18 December; new, not recovered) | A `migration:` seed is "a best-effort restatement of historical state, never a decision", and "never takes a WP's lane against its real lifecycle" |
| Effects already sent outside cannot be replayed | "Told" is not "kept"; [protection against silent overwrite](../../architecture/domain/guarantees.md#protection-against-silent-overwrite); the replacement report X-68 tells whoever holds a superseded contribution's disposition | None found for status |
| Conflicting recorded facts | [History integrity](../../architecture/domain/guarantees.md#history-integrity): "Two recorded facts that conflict are a conflict to surface, not an order to compute" | The diary fold resolves some conflicts by rule: rollback precedence, on `main`; pull request 331 proposed a further terminal-lane rule (D3), since withdrawn |

What this shows (*Candidate*): the work stream in `work_replay.py` has
record-level semantics at the level of transport: exact duplicates,
conflicts between two payloads under one identity, and late or missing
entries in one producer's sequence. The direction's questions are
partly of another kind. Competing writes are two different moves from
the same established state, and a missing predecessor is a break in
continuity (A → B, then C → D). The work stream's semantics see neither.
Historical recovery is carried by the `migration:` convention. Status
diary rows carry no clock, producer or sequence, so they could not
simply adopt the work stream's rules. What can be reused is the stance:
duplicates recognised, conflicts kept and surfaced, gaps recorded as
data, and arrival order not taken as established order.

## Three kinds of statement about state

Direction: "Distinguish derived state snapshots from authoritative state
assertions and attributed reconciliation decisions."

| Kind | What it is | Who stands behind it | Can it be wrong, and what follows | Here |
|---|---|---|---|---|
| **Derived state snapshot** | Where things stood, computed from the record at a point, kept for speed | No one. It is a cache | Yes, and then it is rebuilt. It is never corrected by an entry of its own | `status.json`; a reader's projection; an interface's view |
| **Authoritative state assertion** | A statement that something is so, by whoever may establish it, entered as a fact | Its author, within their authority | It may be false or incorrect. It is then corrected by a further attributed entry, as in Retroactive Event, and the original stays | A progression fact (X-04) from coordination; a `migration:` seed, which asserts history at lower standing and is "never a decision" |
| **Attributed reconciliation decision** | A decision that settles a divergence between recorded states, or between record and result, going forward | The responsible domain's authority holder | It is a decision, not a correction. It can be revisited only by a further decision | Restoring, superseding or reopening after a replacement report (X-68); a coordination decision between two competing moves; an override, "an authorised decision" (D-5 of the [research disposition](../../context/architect-disposition-2026-12-17-event-horizon.md)) |

*Candidate:* the first is never entered into the record as a fact. The
second and third are, and they differ in what they claim. An assertion
claims that something was so. A reconciliation decision claims what is
to hold from now on, and says what it reconciles.

## An incorrect event is not a conflicting decision

Direction: "Unlike an incorrect historical event, two conflicting
operational decisions may both have been legitimate when made. Preserve
that distinction and the original records."

| | An incorrect or false event | Two conflicting legitimate decisions |
|---|---|---|
| What is wrong | The record: it says something that did not happen, or not as stated | Nothing in the record. Each decision was made with authority, on what was known, and recorded truly |
| Fowler's treatment | Reject it, or replace it, with a rejection or replacement event; rebuild from the branch point | None. Retroactive Event assumes the processed history was incomplete or wrong |
| What is kept | The original, marked rejected or replaced; the correction, as an event | Both decisions, unmarked: neither becomes "rejected" |
| What resolves it | Whoever can establish that the original was false, by an attributed correction | The responsible domain, by a new attributed decision that says which holds from now on, and why |
| What a replay shows | With current knowledge, the corrected history. With a bi-temporal reading, what was believed then | Both decisions, then the resolution, in established order |

*Candidate.* Using Retroactive Event's "rejected" marking for a
legitimate decision would rewrite history: it would say the decision
should never have been processed. That is the silent rewriting the agreed
design of 17 December rules out. The example on the
[history page](../../architecture/domain/decisions-and-operational-history.md#recorded-as-done-no-longer-present)
is a related case of a different shape: the record and the result
diverge, not two decisions. Two Work Packages were each accepted with
authority, and the result no longer holds the first one's change. Nothing
in the record is false, and "No one was told". Its remedy would be a
replacement report (X-68) and a decision on disposition, not a
correction of the record.

## Retroactive Event against the reconciliation in hand

The direction calls Retroactive Event "particularly relevant to the
proposed reconciliation mechanism". Read against
[pull request 331](https://github.com/open-kitty/spec-kitty-events/pull/331)
and the record-level questions (*Candidate* throughout):

- **Out-of-order events** are the established-order and delivery-order
  question. Inserting a late fact at its established place, and
  re-deriving the snapshot, is a record-level operation. It needs an
  established order that is not the wall clock. Diary rows carry nothing
  else to order by, so this is a question about what a progression fact
  records, not only about how rows are sorted.
- **Rejected and incorrect events** need someone to say that a fact was
  false. For a progression fact, that is operational coordination, as the
  domain that established it, not the record's keeper. The keeper records
  the rejection or replacement as an event and leaves the original in
  place.
- **The branch point and the Parallel Model** are what a consumer does
  when it rebuilds its projection. A community-built interface that
  re-derives from the record is already working this way, and has nothing
  to merge back.
  A consumer that has acted outside the record, by notifying people or
  writing elsewhere, faces Fowler's external-update problem, and that
  correction "has to be programmed individually".
- **The rollback exemption** that the reshaped pull request 331 is to
  remove (direction of 18 December 2026) was, on this page's reading, a
  fold rule deciding which of two competing moves wins by what the moves
  mean. In Fowler's terms it automated a domain resolution inside
  replay. The intended arrangement leaves the record to detect the
  inconsistency and coordination to resolve it. That is not yet how
  things stand: Option A remains "an interim reduction of legality
  checking" in the record's keeper.
- **"Fully strict continuity changed 50 work packages"** (reported, not
  verified). Under Retroactive Event, each of those is either a late fact,
  a false fact or a legitimate conflict. Which it is cannot be read from
  the record alone, and the answer decides whether a correction or a
  decision is owed. That is a reason for the design decisions the Lab
  says are required.

## Eventual consistency without resolution policy in the record

Direction: "Eventual consistency does not require the event ledger to own
domain-level conflict-resolution policy. The responsible domain
determines the legitimate resolution; Events records it and supports
consistent reconstruction."

*Candidate*, what that leaves to each side:

| The record's keeper | The responsible domain |
|---|---|
| One established order, and its rule written down | Which of two competing moves holds |
| Duplicates recognised; conflicts with the same identity kept and surfaced | Whether a fact was false, and the correction |
| Late arrivals placed and flagged; gaps recorded as data | What follows a divergence: restore, supersede, reopen |
| Corrections and decisions kept as entries, originals untouched | Who may decide, and on what authority |
| The same history reconstructs to the same state for every reader | What a state means |

A record that sorts by wall clock and lets the later write win has
resolved a conflict without anyone deciding. That is the case EG-05
recorded, and the case the direction excludes.

## Beyond Work Package transitions

The same distinctions recur elsewhere. Listed so that no one has to
rediscover them. **No shared schema or mechanism is proposed** (direction:
"without prematurely generalising the event schema or implementation").

| Where | Derived snapshot | Assertion | Reconciliation decision |
|---|---|---|---|
| Governance in force | What applied, read back now | An activation (X-30) | A held revision that can no longer be kept (X-79, a Candidate exchange), decided by whoever made the uptake decision |
| Definition and history | A projection's reading of old records | The definition a fact names | Whether old work is reassessed under governance that applies now |
| Contributions | What a destination is believed to hold | Accepted, incorporated | Restore, supersede or reopen after a replacement report (X-68) |
| Decisions | The current answer to "what was decided?" | That a decision was given, and by whom (recorded with X-15) | A later decision overriding it, with its scope |
| Attempts | Who holds the work now | Started, interrupted | A takeover (X-66), "never inferred from silence" |

## What this page does not suggest

- No universal reconciliation engine. Each reconciliation decision
  belongs to a domain that already exists.
- No event-sourcing framework. Wayfinder's history page says "No event
  sourcing ... is implied", and Fowler gives the costs of adopting it.
  Most readers need an audit log that they can reconstruct from, not
  replay with reversals.
- No implementation commission. The direction says so.

## Questions for the open record-level semantics

*Candidate.* They feed the
[worklist entry](../../plans/open-decisions.md#who-holds-the-legality-of-a-change-of-standing)
and are not decided here.

1. What must a progression fact carry so that the status record has an
   established order other than the wall clock? Which of the work
   stream's stances on duplicates, conflicts and gaps carry over?
2. How is a rejection or replacement of a progression fact represented,
   and who may enter one?
3. How does a reconciliation decision name the entries it reconciles, so
   that a reader can tell it from a correction?
4. What standing does a `migration:` seed keep once the provisional
   support ends? Is it an assertion at lower standing, or a correction?
5. Does any reader of the status record act outside it in a way that a
   later correction would have to compensate?

## Limits

- **The patterns are drafts by their own account**, from 2004 and 2005,
  and are not maintained. They were read once, on 18 December 2026, as
  pages, not as the book material they were intended for.
- **One session read them and the code.** The Events package was read at
  `main` `7193f17b`, not at the head of pull request 331, by grepping
  module documentation. Behaviour was not run.
- **The pattern-to-existing mapping is this page's reading.** Other
  readings, and other patterns such as bi-temporal models or Parallel
  Model, were not explored.
- **Reviewed** by two agent reviewers started by the session that
  prepared it, one with an opposed lens. They checked every quotation
  against the extracted text and the code. Their findings, among them an
  overclaim about the work stream's semantics, are folded in. They are
  not independent of that session.
