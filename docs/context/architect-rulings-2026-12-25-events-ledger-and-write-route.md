---
title: "The Events ledger and the write route: the Architect's rulings of 25 December 2026"
description: "Events is a simple ledger; every row carries its definition; the caller names the ledger location; once a route exists, Core writes Mission-level rows only through it."
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, rulings, events, record, write-service, mission-level]
authors:
  - The Architect
related:
  - context/founding-sources
  - adr/0008-operational-coordination-decides-transitions-and-events-records-them
  - context/architect-answers-2026-12-24-events-13
  - plans/open-decisions
  - context/architect-rulings-2026-12-25-events-persistence-and-continuity
---

# The Events ledger and the write route: the Architect's rulings of 25 December 2026

> [!NOTE]
> **Source record.** Four rulings the Operator, who also holds the
> Architect role, gave on 25 December 2026 for `spec-kitty-events` issue
> 402 (Mission-level rows). The Root Dispatcher
> (`session_019C2Tk4FVcpEaNNTZmcgAVV`) relayed them to the Wayfinder session
> that wrote this record (`session_019C2Tk2cpxGRZRmyxXTGNoq`), in its
> commission of the same day. The recording session did not see the
> original words. It put the four rulings, as relayed, to the Operator in
> its own session through its question tool, and the Operator confirmed
> them there first-hand. That confirmation, quoted below, is this record's
> source. Four further answers given first-hand in the same session, one
> of them confirming a ruling of 23 December 2026, follow the rulings.
>
> **Standing.** The Architect's direction, which applies from the moment
> it is given
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
> §2). It accepts no decision record and approves no page. Not edited to
> track later decisions.
>
> **What it bears on.**
> [ADR-0008](../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md)
> §3, which it narrows; the
> [Events 13 answers](./architect-answers-2026-12-24-events-13.md), which it
> extends to Mission-level rows; and the deferred worklist entries
> [who owns step position](../plans/open-decisions.md#who-owns-step-position)
> and
> [the Events write port](../plans/open-decisions.md#the-events-write-port-and-cores-append-module).

> [!NOTE]
> **Superseded in part** (pointer added on 28 December 2026). Asked which
> earlier records the persistence and continuity rulings of 25 December 2026
> supersede, among them "(a) ruling 3 of 25 Dec, 'The caller names the
> ledger location'" and "(b) the confirmed 23 Dec ruling, 'authoritative
> Mission progression belongs in the committed mission-events.jsonl'", the
> Operator answered: "(a) caller-named location, (b) committed
> mission-events, (c) configured root". See [Events persistence and
> continuity: the Architect's rulings of 25 December
> 2026](./architect-rulings-2026-12-25-events-persistence-and-continuity.md).
> This note is a pointer; the record above is unchanged.

## The rulings, as relayed

As the commission gives them:

1. "Events is a simple ledger: ledger checks only; no state logic or
   calculated state. Core decides; Charter supplies definitions; Events
   records."
2. "Every row carries `definition`, Mission-level rows included."
3. "The caller names the ledger location. The services never resolve it
   from Core's layout."
4. "Services only": "once a route exists, Core writes Mission-level rows
   only through the write service."

**Where they were first given.** As evidence, not as this record's source:
the #402 research session put four questions, Q1 to Q4, to the Operator
on 25 December 2026 through its question tool, and records the answers'
labels as "Settle Wayfinder first" (Q1), "Yes, all Mission rows" (Q2),
"Remove before #402" (Q3, filed as `spec-kitty-events` issue 404) and
"Services only" (Q4). Its record leaves open what `definition` names for a
row with no executable definition (evidence: open-kitty/spec-kitty-events,
[`kitty-ops/research/2026-12-25-402-mission-level-rows-grounding.md`](https://github.com/open-kitty/spec-kitty-events/blob/f41ce5b/kitty-ops/research/2026-12-25-402-mission-level-rows-grounding.md),
"Operator rulings on Q1–Q4", on branch `issue-402-mission-level-rows-research`
at `f41ce5b`, read first-hand). Rulings 1 and 3 above are the Root
Dispatcher's wording of them, which the Operator confirmed here.

The commission also states the need the rulings answer, as input and not
as a ruling: Core's rebuild needs to record, for an undertaking without
work packages, first its creation and its step progression; these are its
only record, and a later stage must read them back from a fresh clone.
Landing and acceptance come later, then outcomes once Charter issue 883
can express them.

## The confirmation, first-hand

The recording session's question and the Operator's answer, as given in
that session on 25 December 2026:

```text
Question: The Root Dispatcher relayed four rulings of 25 Dec for spec-kitty-events#402: (1) Events is a simple ledger: ledger checks only, no state logic or calculated state; Core decides, Charter supplies definitions, Events records. (2) Every row carries `definition`, Mission-level rows included. (3) The caller names the ledger location; the services never resolve it from Core's layout. (4) 'Services only': once a route exists, Core writes Mission-level rows only through the write service. Are these yours as Architect, so that I may record them in Wayfinder as a source record?
Answer: Yes, all four
```

## Four further answers, first-hand

Later in the same session and on the same day, after a research squad had
read Core and Events, the recording session put four more questions to the
Operator through its question tool. The questions were the session's. The
options were the session's, with its recommendation marked where it made
one. Each answer chose one of the offered options. They are quoted as given:

```text
Question: Core main (5b203a2e, src/runtime/next/progression_record.py:3) cites an "Architect's ruling of 23 December 2026 (Crossroads Undertaking II, A)": an undertaking's progression is recorded in the Mission's committed mission-events.jsonl, and the clone-local run journal is only a reconstructible cache. Wayfinder has no record of it. Is it yours, so that I can record it and build the step-position proposal on it?
Answer: Yes, record it

Question: Under your ruling that Events does 'no state logic or calculated state', what continuity check may the ledger apply to a subject's rows (24 Dec allowed 'record-continuity checks'; Events 13 today folds each WP's held state and compares it with the row's from_lane)?
Answer: State-valued from/to
Option as offered: Keep today's check: Events holds each subject's last 'to' and compares it with the row's 'from'.

Question: What should `definition` name on a Mission-level row? Every Core definition has a Mission-level step graph, frozen and hashed at creation (id + sha256), but Events 13's DefinitionReference requires a `lifecycle_id`, and a Mission without work packages has no lifecycle.
Answer: Frozen definition (Recommended)
Option as offered: The Mission Type definition as frozen at creation, with its fingerprint; the 'lifecycle' part names the definition's Mission-level progression, or becomes optional. Events' shape changes; nothing is invented.

Question: Your 'services only' ruling: Core writes Mission-level rows only through the write service once a route exists. The write service is a resident local process, so every step move would need it running, offline and ungoverned use included. What counts as the route?
Answer: One contract, two bindings
Option as offered: The write contract, bound either to the resident service or to an in-process Events library applying the same ledger checks; Core never writes the file itself.
```

**The ruling of 23 December 2026.** Wayfinder holds no record of its
words. What is confirmed is the summary put in the first question above,
which follows Core's own citation of it (evidence: open-kitty/spec-kitty,
[`src/runtime/next/progression_record.py`](https://github.com/open-kitty/spec-kitty/blob/5b203a2e/src/runtime/next/progression_record.py),
lines 3 to 7, at `5b203a2e`). Its wording, as Core gives it: "an
undertaking's progression is recorded in the Mission's committed
`mission-events.jsonl`; the clone-local run journal under
`.kittify/runtime/runs/` may remain a reconstructible execution cache,
never the sole authority." This record has no other source for those words.

## Two answers on the disposition, first-hand

After the Operator pasted the
[disposition of issue 402](./architect-disposition-2026-12-25-events-402-undertaking-progression.md)
into the session, the recording session put two questions about how it
reads with the answers above. The first answer is the Operator's own text,
given in place of the offered options. It is phrased as a question and is
recorded as a suggestion, not as a ruling:

```text
Question: Disposition D1 says 'Do not fabricate definition references for legitimate definition-less operations'. Your ruling 2 this morning says 'Every row carries `definition`, Mission-level rows included'. How do they read together?
Answer: How about simply adding the different unmanaged undertakings as accepted standard values? e.g. 'user-defined' and/or 'ungoverned'

Question: Disposition E3 says Mission-level recording goes 'through the intended Events service and generated client'. This morning you answered 'One contract, two bindings' (the resident service, or an in-process Events library applying the same ledger checks). Which stands?
Answer: Both: E3 is the default
Option as offered: The service and generated client are the intended route; an in-process binding of the same contract remains admissible.
```

## A clarification on the route, first-hand

The Operator then added, unprompted, in the same session, on the second
answer above:

```text
on the previous question: E3 is the default and recommended way of working, but given our higher level guideline: each component / domain is useful on it's own. The entire kitty ecosystem is modular, and each element has clear responsabilities and scope. as such: if an events service consumer wishes to write their own client / entrypoint, we will not stop them. within the open kitty ecosystem, we use the client
```
