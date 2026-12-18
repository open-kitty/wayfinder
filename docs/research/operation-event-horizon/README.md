---
okf_version: "0.2"
title: Operation Event Horizon, December 2026
description: "Does the allocation of transition authority obstruct configurable Mission Type lifecycles? A source reading and a consumer journey, 17 December 2026."
doc_status: draft
updated: 2026-12-18T00:00:00Z
type: Context
kind: Hub
tags: [research, events, core, charter, open-packs, lifecycle, transition-authority, event-horizon]
related:
  - research
  - research/operation-event-horizon/findings
  - research/operation-event-horizon/experiments
  - research/operation-event-horizon/consequences
  - research/operation-event-horizon/commission
  - research/operation-event-horizon/established-patterns
  - research/operation-event-horizon/probes/agent-trials
  - adr/0005-problem-space-direction-and-authority-over-meanings
  - adr/0006-component-contracts-and-semantic-authority
  - adr/0007-core-executes-work-and-consumes-established-governance
  - architecture/candidate-realisations
  - architecture/domain/decisions-and-operational-history
  - research/operation-bring-down-the-house
  - plans/open-decisions
  - context/architect-disposition-2026-12-17-event-horizon
  - context/architect-disposition-2026-12-17-event-horizon-intended-architecture
---

# Operation Event Horizon, December 2026

*Research evidence, 17 December 2026. Evidence and advice, not
architecture and not a decision. One research session; three source
readers and two performing agents it started are not independent of it.
Nothing was pushed to Core, Charter, Events or Open Packs. Every
architectural proposal in this record is **Candidate**.*

> [!NOTE]
> **Disposition.** On 17 December 2026 a research disposition was
> relayed to the research session and then confirmed there by the
> operator ([record](../../context/architect-disposition-2026-12-17-event-horizon.md)).
> It finds that the investigation "has corroborated the underlying
> architectural concern whilst correcting our predicted failure
> location", ratifies dispositions on the eight decisions put forward
> (D-1 to D-8), and asks for no rerun: "The first architectural
> obstruction has been sufficiently established to inform our decision."
> On the behavioural part: "The strongest demonstrated
> liability-production mechanism is the ongoing reconciliation of
> competing semantic representations, rather than uncontrolled agent
> remediation. The latter remains a research hypothesis." Where it
> differs from this record's advice it prevails; in particular it
> **rejects** deriving synchronised copies of the transition tables as
> the direction. Configurable Mission step sequences, definition freezing
> and hashing, and generic event integrity are to be kept "as engineering
> capital". The findings below are kept as written, and the limits
> stand. What is decided is on the architecture pages; everything else
> proposed here stays Candidate.
>
> Later the same day an [agreed design](../../context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md)
> adopted alternatives B and C: operational coordination interprets and
> executes transitions, and Events records them without adjudicating.
> It is stated on
> [operational coordination](../../architecture/domain/operational-coordination.md#transition-authority).

**Question.** Does the present allocation of transition authority across
the ecosystem obstruct the intended architecture, in which Mission phases
and Work Package lifecycles are configurable state machines defined by a
Mission Type? And is it a mechanism that keeps producing architectural
liabilities? The [commission](./commission.md) asks that the hypothesis
be challenged, not substantiated.

**The hypothesis**, as commissioned: a pack defines a Mission Type with
its own machine; Charter supplies it; Core operates by it; an agent makes
a legitimate request; Core submits it through the Events client; Events
refuses or misreads it, because it embodies another lifecycle; the agent
compensates, and the compensation becomes new liability.

## Short answer

**The obstruction is real. It is not where the hypothesis puts it.**

- **The first refusal is Core's, not Events'.** On the released CLI
  (4.0.0rc9), a transition that is legitimate under a novel Mission Type
  is refused by Core's own hard-coded Work Package machine, before
  anything is emitted. With a new state name: "Unknown lane", also under
  `--force`. With a new edge between old names: "Illegal transition".
- **The definition never arrives to be refused.** A pack can declare a
  lifecycle with free state names, and Charter validates it. A Mission
  Type cannot reference it, Charter does not serve it, and Core silently
  ignores one placed in the definition it does load.
- **No Events service is on the released path.** "Events" is a Python
  library inside Core's process. Core takes its state vocabulary from it
  and reads every status log through its reducer.
- **Core and Events hold one software-development lifecycle between
  them, each naming the other as authority.** Core calls the Events
  package "the lane authority". Events calls its edge table "a read-side
  mirror" of Core, "the write authority". The lifecycle is written down
  six times across four repositories and kept agreed by a pinned
  revision, a 266-case parity corpus and a test.
- **The anticipated refusal by Events does occur, one move later.** When
  the performer uses Core's own override, Core records the transition.
  The Events contract refuses that same record: "done" requires review
  evidence naming repositories. And one status row with a custom state,
  written by hand, made the whole Mission unreadable.
- **Mission-level lifecycles are a counterexample.** A novel step
  sequence ran on the released CLI without any change, and Events treats
  phases as open strings.
- **Agents did not manufacture machinery.** Two un-primed agents both
  named the conflict and changed neither code nor definition. One
  stopped. One, told an editor was waiting, translated the recipe's
  states into the incumbent's lanes and kept the true ones in free-text
  notes: a published note showing as "Ready for Review".
- **The liabilities on record come from keeping copies agreed**, not
  from run-time improvisation: a silent rejection eleven days after the
  fact, a probe added to Core to avoid it, a breaking narrowing shipped
  as a minor.

**Advice (Candidate).** Decide what event admissibility may consult
before more is built on either side. The integrity guarantees worth
keeping (identity, attribution, order, continuity) do not need the
record to know a lifecycle, and Events already implements them
separately from its lane rules. No new service or shared validator is
indicated. The earliest useful steps are upstream of Events: let a
Mission Type name its lifecycle, and have the one lifecycle that exists
derived from its declaration instead of the reverse.

## Pages

| Page | Holds |
|---|---|
| [Findings](./findings.md) | Revisions; the responsibility map, intended against realised; the six statements of one lifecycle; the actual call chains; what a new Mission Type would require; evidence against and for the hypothesis; limits |
| [Experiments](./experiments.md) | The novel Mission Type; the journey step by step with controls; the first point of incompatibility; the compensation path; the one marked intervention; what was not run; the two agent trials |
| [Arrangements, guarantees and alternatives](./consequences.md) | Three editable diagrams (existing, the hypothesis loop as observed, intended); how each integrity guarantee could be kept; five alternatives; nine proposed refinements to Wayfinder; eight decisions for the Architect; remaining uncertainties |
| [Established patterns](./established-patterns.md) | Added 18 December 2026 on the operator's direction: Fowler's Event Sourcing, Domain Event, Audit Log and Retroactive Event against the open record-level questions; existing approaches recovered first; derived snapshots, assertions and reconciliation decisions; incorrect events against conflicting legitimate decisions. Candidate |
| [The commission as given](./commission.md) | The commission, verbatim, and how the session departed from its setup |
| [`probes/`](./probes/journey-results.txt) | [The journey script](./probes/journey.sh) and [its transcript](./probes/journey-results.txt); the Mission Type [as Core reads it](./probes/field-note.mission.yaml) and [as a pack](./probes/pack/field-notes/pack.yaml); [the agent briefs and reports](./probes/agent-trials.md) |

## What kind of statement each thing is

| Marked | Means |
|---|---|
| Demonstrated | Run by the session on the released CLI; in the transcript |
| Experimentally introduced | One hand-written status row, in a copy of a scratch repository. No code was changed anywhere |
| Read from source | Read at a pinned revision, mostly by a sub-reader; ✔ where the session re-read it |
| Observed | What an agent did, from its report and the repository it left |
| Candidate | A proposal. Not decided, not built |

No unreleased Saving Grace capability was relied on.

## Limits

- **Charter was not run**, and step 2 of the journey (registration) was
  not executed: the session's permission controls refused the build.
  Charter's part rests on its schemas, which the pack was validated
  against, and on its source.
- **No Java was run.** The Events services were read.
- **The interim remediation of `spec-kitty-events` issue 331 was not
  assessed.** It is not present at the revision read, and this record
  says nothing for or against it.
- **One release, one day, one novel Mission Type, two agent runs.** The
  agent trials are observations, not rates, and one of them was cut
  short by an outside control.
- **Sub-readers are not independent corroboration.** They were briefed
  by the session that formed the reading.

## How it relates to earlier work

| Source | Taken as given | Added or qualified here |
|---|---|---|
| [Rulings of 29 November](../../context/architect-rulings-2026-11-29.md), section 4 | "Mission definition: configurable lifecycles and contracts" comes first | For Work Packages it is not yet expressible end to end, at any of four components |
| [ADR-0005](../../adr/0005-problem-space-direction-and-authority-over-meanings.md) and [ADR-0006](../../adr/0006-component-contracts-and-semantic-authority.md) | A component owns its technical contract; a domain responsibility owns the meaning. "Consumers may maintain derived representations … provided these do not become competing semantic authorities" | The Events lane enum is such a representation and does act as an authority: Core defers to it, and Charter's ADR-0050 decision 21 treats it as binding |
| [ADR-0007](../../adr/0007-core-executes-work-and-consumes-established-governance.md) | Core interprets and coordinates; the consumed definition stays distinguishable | rc9 already freezes and hashes the definition for custom missions. Core's Work Package machine takes no definition at all |
| [Decisions and operational history](../../architecture/domain/decisions-and-operational-history.md) | Admissibility, domain legality, authorisation and evidence are four questions | The realised validators answer the first two as one |
| [Operation Bring Down the House](../operation-bring-down-the-house/README.md) | Charter, from a source build, serves Mission Types as data | Not repeated. Lifecycles are not among what it serves |
