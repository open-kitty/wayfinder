---
title: "Executing a lifecycle's transition actions in Core: the Operator's rulings of 28 December 2026"
description: "Four first-hand rulings recorded in Core for pull request 8680: land at consolidation, actions before the record, emit refused by name, the pre-target record interim."
doc_status: active
updated: 2026-12-29T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Context
kind: Reference
tags: [source-record, rulings, operator, core, lifecycle, transition-actions, landing]
authors:
  - The Operator, first-hand (the rulings); Core's implementing session (their recorded wording)
  - The Architect, first-hand (whether that wording stands)
  - A Custodian Lab session (this record, from text prepared by the Lab's Fulfilment successor)
audience:
  - profile: architect
    guidance_text: What was ruled for Core's implementation, what stays open under SA-1 and SA-3, and how far the recorded wording is yours.
  - profile: kitty-maintainer
    guidance_text: The words to cite when you change how Core executes a transition's actions or records a landing.
related:
  - context/founding-sources
  - context/core-s1b-alpha-questions-2026-12-28
  - context/architect-answers-2026-12-28-landing-and-approval
  - context/architect-answers-2026-12-24-events-13
  - context/architect-ruling-2026-12-22-lifecycle-outcomes-and-executable-capabilities
  - plans/open-decisions
---

# Executing a lifecycle's transition actions in Core: the Operator's rulings of 28 December 2026

> [!NOTE]
> **Source record.** The Operator answered four questions first-hand, in a
> question dialog, in Core's implementing session (since archived), while it
> built Core pull request 8680 for issue 8538. That session recorded each answer
> as a Decision Moment in the umbrella Mission
> `definition-driven-work-package-execution-01MAMCBB`. The blocks below are
> those recorded answers, word for word.
>
> **Wording.** The blocks are the session's record of the answers, not a
> transcript. On 29 December the Architect ruled, first-hand, in the question
> dialog of the session that wrote this record, that rulings 1 to 3 stand as
> worded, and that for ruling 4 the record says he chose the offered option
> "Accept as interim" and that the longer text is the session's elaboration
> ([his answer](#the-architects-answer-on-the-wording)). Core's files agree:
> they mark answers 1 to 3 as the Operator's own text, and answer 4 as an
> offered option.
>
> **Where they are** (evidence). On Core's branch
> `claude/s4-transition-action-executor` (pull request 8680), at head
> `9d3b30e9`: commit `2a8b016e` holds rulings 1 to 3 and commit `dbb22f09`
> holds ruling 4. A rebase on 29 December replaced the commits first cited for
> them, `c9bf5e81` and `c2cf82d9`; the four files are byte-identical in both.
> A later commit on the branch (`02b5b81c`) removes them again, because the
> Mission folder is a frozen archive on Core's `main`. This record is their
> durable home: the commits are cited only while the branch history is kept.
>
> **Standing.** Direction for Core's implementation. It accepts no decision
> record, approves no page and settles neither SA-1 nor SA-3
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
> Not edited to track later decisions.

## The rulings, as recorded

### 1. `land`: where it is executed

Decision Moment `01MAZ5A7E2ANAPY0Z7PHYRTFT0`, resolved 2026-12-28 20:26 UTC,
the Operator's own answer
([file](https://github.com/open-kitty/spec-kitty/blob/2a8b016ecbc61af50deaf42ba2fc305dee16ab09/kitty-specs/definition-driven-work-package-execution-01MAMCBB/decisions/DM-01MAZ5A7E2ANAPY0Z7PHYRTFT0.md), evidence). Asked: "How
does Core execute a Work Package edge's executor_action land while one
consolidation lands the whole Mission and SA-1 is open?"

> Accept as an interim implementation: consolidation remains the incorporation boundary; Core executes the authored land actions of the edges it traverses during consolidation. Action ownership is the transition's, the execution boundary is consolidation, incorporation granularity stays unresolved under SA-1. Executing several authored land actions through one incorporation does not imply several independent landings. Core derives the landing obligation from the supplied lifecycle and never hard-codes approved -> done (Operator, first-hand via AskUserQuestion, 28 Dec 2026).

### 2. Order, and partial failure

Decision Moment `01MAZ5AGBPX95YBGG2N7FGB14A`, resolved 2026-12-28 20:26 UTC,
the Operator's own answer
([file](https://github.com/open-kitty/spec-kitty/blob/2a8b016ecbc61af50deaf42ba2fc305dee16ab09/kitty-specs/definition-driven-work-package-execution-01MAMCBB/decisions/DM-01MAZ5AGBPX95YBGG2N7FGB14A.md), evidence). Asked: "When
do a transition's actions run relative to recording the move, and what happens
when one fails (ADR-0096 is silent)?"

> Accept, with explicit partial-failure semantics: 1 evaluate guards; 2 establish that the authored actions are executable; 3 execute them in authored order; 4 record their actual outcomes; 5 record the progression only once all required actions succeeded. An earlier success beside a later failure keeps its evidence beside the refused progression. An unchanged lifecycle state does not imply an unchanged world; recovery recognises what already occurred (land) rather than executing it again. No general transaction, compensation or orchestration framework (Operator, first-hand via AskUserQuestion, 28 Dec 2026).

### 3. `emit` without a carrier

Decision Moment `01MAZ5ARVHWCMC7YHQX0W25T1R`, resolved 2026-12-28 20:26 UTC,
the Operator's own answer
([file](https://github.com/open-kitty/spec-kitty/blob/2a8b016ecbc61af50deaf42ba2fc305dee16ab09/kitty-specs/definition-driven-work-package-execution-01MAMCBB/decisions/DM-01MAZ5ARVHWCMC7YHQX0W25T1R.md), evidence). Asked: "What
does Core do with an emit action while Events 13.0.0-rc.1 has no row that
carries an authored event?"

> Accept: refuse execution, not definition supply. Core refuses the affected transition explicitly, naming the unsupported action and event, detected before any other action on that edge runs. An existing refusal outcome may be recorded; no successful progression or fictitious emission. The capability gap is referred to Events without blocking the rest of the executor. emit is never treated as optional (Operator, first-hand via AskUserQuestion, 28 Dec 2026).

### 4. Recording done before the target merge

Decision Moment `01MAZ97PBWPTSYPBZC634NM7D5`, resolved 2026-12-28 21:34 UTC
([file](https://github.com/open-kitty/spec-kitty/blob/dbb22f09c448fa7fd4cd6a0b10b43f044517ddaa/kitty-specs/definition-driven-work-package-execution-01MAMCBB/decisions/DM-01MAZ97PBWPTSYPBZC634NM7D5.md), evidence). Asked:
"Coordination-backed Missions record each WP's land-carrying move on the
Mission branch before it merges onto the target; accept that crash window as
interim, or record the move only after the target holds the content?" The
options offered were "Accept as interim", "Restructure now" and "Record as
pending".

**The ruling:** the Operator chose the offered option **Accept as interim**.

The session recorded this longer text as the answer. As the Architect ruled,
it is the session's elaboration, not the Operator's words:

> Accept as interim: keep the phase order; the record travels inside the one incorporation and is rolled back with it; the window until consolidate --resume or --abort is stated in the PR and docs; restructure with the Events 13 facts (Operator, first-hand via AskUserQuestion, 28 Dec 2026).

## What each settles and leaves open

The preparing session's reading, not a ruling.

| Ruling | Settles | Leaves open |
|---|---|---|
| 1 `land` | The action belongs to the transition; consolidation is where Core performs it. The obligation to land comes from the supplied lifecycle, not from state names. Several land actions in one incorporation are one landing. | **[SA-1](../plans/open-decisions.md#questions-from-core-s1b-α)** (whole or in parts) is untouched, and "interim" says the implementation is no precedent for it. **[SA-3](../plans/open-decisions.md#questions-from-core-s1b-α)** (whether a pull-request landing is a "consolidation") is untouched: outside `consolidate`, 8680 gives a pull-request landing no way to take a land edge. |
| 2 Order | The five steps for every action kind. Partial evidence is kept. No transaction, compensation or orchestration framework. It supersedes Core's "Record, don't execute" (Decision Moment `01MARNKGS9YAJR4JMPRTN23ZGD`, 26 December). | Where a *refused* progression's outcomes are durably recorded: 8680 reports them in the refusal only, until Core writes Events 13's `progression_outcome` fact. Charter ADR-0096 is silent on order; whether Charter should state it is Charter's question. |
| 3 `emit` | A definition may legally declare what a runtime cannot perform: supply accepts it and the move refuses it by name. | When Core executes `emit`: after Events ships the `emission` fact (spec-kitty-events pull request 460, issue 459, open on 28 December). |
| 4 Pre-target record | The present phase order stands for now. | The restructuring, with the Events 13 facts. Until then, a process that dies between the record and the landing leaves a status that shows a landing that has not happened, until `consolidate --resume` or `--abort`. |

**Not checked by the session that wrote this record:** the 26 December
Decision Moment `01MARNKGS9YAJR4JMPRTN23ZGD` was not found in Core's
`main` (`cba386e6`) or on the branch, so its supersession is as the
preparing session reported it. The table's statements about 8680's behaviour
were not checked against the code.

## Related, same day

Events pull request 460 (commit `9a6e248e`) states a further Operator ruling
of 28 December: `run_id` is on the row and required on every operational fact.
It is reported there by the implementing session, not checked here, and
belongs to Events' own record.

## The Architect's answer on the wording

Given first-hand on 29 December 2026 in the question dialog of the session that
wrote this record. Question, options offered and answer, as shown. The text
inside the block hashes to SHA-256
`3638379c6a14d4a9ec9d31101394a5ed14bad3fe4bd2564907159c80261d09b5` (UTF-8, one
trailing newline).

```text
Question: Wayfinder is about to record your four rulings of 28 Dec on executing transition actions in Core (Core PR 8680, issue 8538). Each is quoted from Core's Decision Moment files (commits c9bf5e81 and c2cf82d9), and I checked them word for word. Those are the recording session's text, not a transcript. The files mark rulings 1–3 (land at consolidation; guards, then actions in order, then record, keeping partial evidence; emit refused by name at execution) as answers you typed yourself. Ruling 4 (accept the pre-target land-record window as interim) is marked as the offered option 'Accept as interim', with the rest of its text added. May the four blocks stand as your rulings, worded as recorded?
Options offered:
- Stand as worded: All four blocks are recorded as my rulings, word for word as Core has them.
- 1–3 stand; 4 as chosen: Rulings 1–3 stand as worded. For ruling 4, record that I chose 'Accept as interim' and that the longer text is the session's elaboration.
- Not yet: Hold the PR. I'll give corrected wording (type it under Other).
Answer: 1–3 stand; 4 as chosen
```
