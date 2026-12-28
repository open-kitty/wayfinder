---
title: "Operation Event Horizon: rulings on executable lifecycles, as relayed"
description: "Rulings of 2026-12-17, relayed and then confirmed by the operator: D-1b agreed (lifecycles are executable), declared terminal outcomes, contextual decomposition, what is deferred."
doc_status: active
updated: 2026-12-17T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, lifecycle, charter, core, events, event-horizon]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-disposition-2026-12-17-event-horizon-intended-architecture
  - context/architect-disposition-2026-12-17-event-horizon
  - context/architect-direction-2026-12-18-event-horizon-reconciliation
  - adr/0007-core-executes-work-and-consumes-established-governance
  - architecture/domain/operational-coordination
  - architecture/candidate-realisations
  - architecture/domain/work-packages-and-execution
  - plans/roadmap
  - plans/open-decisions
---

# Operation Event Horizon: rulings on executable lifecycles, as relayed

> [!NOTE]
> **Source record, second hand, then confirmed.** Two messages sent on
> 17 December 2026 by a dispatching session to the session that prepared
> Wayfinder pull requests 69 and 71. The first relays six rulings. The
> second supplies the text of "D-1b" and a list of Charter items.
> **The recording session received none of this text from the operator
> directly**, and it cannot read the Open Packs comment that the D-1b
> text is quoted from. It did not act on either message. It showed the
> operator the D-1b text and the four further rulings in its own session
> and asked: "Do you confirm D-1b as agreed, and the four further
> rulings, as the Architect's, so that I record them in Wayfinder on PR
> #71?" The operator answered, verbatim: "yes". That answer is the only
> part of this page the operator typed to the recording session, and it
> is the instruction on which these rulings are recorded as decided.
>
> The texts are copied between the markers unchanged, apart from
> designations, replaced by neutral phrases in square brackets as on
> earlier records. The dispatcher's working instructions to the
> recording session are left out and marked. This page ratifies no page
> and accepts no decision record. It is not edited to track later
> decisions.

## 1. The six rulings, as relayed

Introduced by the dispatcher as "relaying [the commissioning
authority]'s Event Horizon rulings".

> 1. D-1b is agreed. Record it as agreed in Wayfinder, in the Event Horizon reconciliation (wayfinder#71, head af4d4ba, or its successor).
> 2. Reconcile the affected Charter records together, as one coherent change, not piecemeal. These are the ADR-0044, ADR-0050 (d10/d18/d21) and ADR-0053 (d19) items the open-packs #412 recommendation named. Prepare it on a topic branch in spec-kitty-charter, and keep it consistent with D-1b and the points below.
> 3. Terminal outcomes: favour declared terminal outcomes, defined per lifecycle by its definition, over a universal liveness rule.
> 4. Work Package decomposition is contextual. Do not fix it universally.
> 5. Deferred to the definition-driven execution undertaking (Disposition 7): concrete progression facts, override representations, and continuity and projection contracts. Until then, preserve the ratified responsibility allocation:
>    - Charter supplies lifecycle definitions.
>    - Core coordination interprets and executes the transitions.
>    - Events records facts: integrity, attribution, ordering, continuity; not legality, guards or adjudication.
> 6. Do not rewrite historical source records to reflect current distribution arrangements; qualify them where necessary.

Ruling 2 concerns Charter's own decision records. The dispatcher then
withdrew it from the recording session ("This session does NOT change
spec-kitty-charter. Your scope stays Wayfinder") and said it would be
commissioned separately. Nothing in Wayfinder carries it out.

*(The dispatcher's instructions on reporting and on waiting for the
operator before any push followed and are not recorded.)*

## 2. D-1b, as relayed

The dispatcher gives the source as "the open-packs Lander's revised
recommendation on open-packs#412 (comment 7818904671), §1", which it
says "records the Operator's direction of 17 Dec, given first-hand", and
quotes:

> Is the lifecycle executable, or does it only describe Core's machine (D-1b)? → **Executable.** Mission Types specify or reference executable lifecycle definitions. Operational coordination interprets them, including transitions, guards, actions and applicable verification. Charter supplies the applicable definition in governed operation. Ungoverned operation supplies a definition explicitly, through the same executor boundary.

The dispatcher adds, in its own words, that the basis is the
[intended architecture](./architect-disposition-2026-12-17-event-horizon-intended-architecture.md)'s
"Responsibility allocation" and ADR-0007's D-1a, and that "[the
commissioning authority] has now ruled D-1b agreed".

D-1b was put by
[Operation Bring Down the House](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-bring-down-the-house/extension.md)
as "Is the work-package lifecycle Core's code, or authored material Core
executes?", with the recommendation "Core's code, for now. The authored
copy is a description". [ADR-0007](../adr/0007-core-executes-work-and-consumes-established-governance.md)
lists it under "Not decided here". This ruling decides it the other way.

## 3. The Charter items, as relayed

Listed by the dispatcher "for your Wayfinder record", from section 4 of
the same Open Packs recommendation. They are proposals for Charter's own
records, relayed and **not verified** by the recording session, which
cannot read the issue. Recorded so that a reader can find them; nothing
here decides them.

> - L-1: a Mission-Type-level reference to a WP lifecycle.
> - L-2: amend ADR-0044's field table, ADR-0050 d18 and ADR-0053 d19. The Mission Type references the WP lifecycle; steps declare their WP moves and completion conditions over WP states; `add_guards` moves with them; `submachine` is replaced outright.
> - L-3: amend ADR-0050 d10. The WP lifecycle governs rework.
> - L-4: amend ADR-0050 d21. No coupling to the Events `Lane` enum.
> - L-5: resolve cross-pack `<pack>::lifecycle:` and `guard:` references.
> - L-6: a Charter read of the resolved lifecycles.
> - L-7 is recorded only, with no amendment.

> [!NOTE]
> **Note, 18 December 2026.** L-2 above says "`add_guards` moves with
> them", that is, with the steps' declared Work Package moves. A later
> direction departs from it. On 18 December 2026 a dispatching session
> relayed the operator's direction: "Intuitively: guards attach to
> transitions, checking whether the transition is legal / desirable."
> The recording session did not receive those words from the operator
> directly; it showed them to the operator in its own session, asked
> "Do you confirm that direction of 18 December as yours, so that I add
> the dated note to the rulings record and open a PR for it?", and the
> operator answered "yes".
>
> Charter records the consequence in its ADR-0089, "The Mission Type
> references its Work Package lifecycle", decision 6: a Mission Type's
> added guards attach to the transitions of the Work Package lifecycle it
> references, not to step-declared moves. As read on 18 December 2026 in
> [Charter pull request 798](https://github.com/open-kitty/spec-kitty-charter/pull/798)
> at commit `ddd115ab9c1a`, that record is *Proposed* and awaits
> acceptance. It is Charter's record; nothing here accepts it.
>
> The relayed text above is left as written. This note qualifies it and
> decides nothing in Wayfinder.

## 4. Where it is stated in the reference

| Ruling | Stated on |
|---|---|
| D-1b | [Operational coordination](../architecture/domain/operational-coordination.md#transition-authority); [open decisions](../plans/open-decisions.md#who-holds-the-legality-of-a-change-of-standing) |
| 3, declared terminal outcomes | [Candidate realisations](../architecture/candidate-realisations.md#the-lifecycle-interpreter) |
| 4, contextual decomposition | [Work Packages and execution](../architecture/domain/work-packages-and-execution.md#decomposition-and-execution-arrangement) |
| 5, what is deferred | [Roadmap](../plans/roadmap.md#8-a-future-undertaking-definition-driven-transition-execution); [open decisions](../plans/open-decisions.md#who-holds-the-legality-of-a-change-of-standing) |
| 6, historical records | Already the rule for [research evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/README.md) and source records; applied to the two notes added with this record |
