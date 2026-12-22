---
okf_version: "0.2"
title: Operation Crossroads, December 2026
description: "An assessment of Spec Kitty Core after Saving Grace: what survives, what is worth keeping, and how adapting it compares with a smaller successor. Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Hub
tags: [research, crossroads, core, saving-grace, evolution, reconstruction, definition-driven, events]
related:
  - research
  - research/operation-crossroads-2026-12/commission
  - research/operation-crossroads-2026-12/needs-and-definition-semantics
  - research/operation-crossroads-2026-12/surviving-implementation
  - research/operation-crossroads-2026-12/capital-inventory
  - research/operation-crossroads-2026-12/experiments
  - research/operation-crossroads-2026-12/comparison
  - research/operation-crossroads-2026-12/supplying-side
  - research/operation-crossroads-2026-12/orchestration
  - research/operation-crossroads-2026-12/remediation-practices
  - research/operation-crossroads-2026-12/operational-viability
  - architecture/domain/operational-coordination
  - plans/roadmap
audience:
  - profile: architect
    guidance_text: Start with the short answer and the decisions listed for you; the comparison page holds the argument, the dissent and the criteria proposed for the next step.
  - profile: kitty-maintainer
    guidance_text: The surviving-implementation page says what Core does today; the comparison page's readiness section holds the recommendations on Core, Events and 4.0.0.
---

# Operation Crossroads, December 2026

*Research evidence and a recommendation, 21 December 2026. It is not architecture and
not a decision, and it authorises nothing. The work was done by one research session in
the Custodian Lab's cloud environment and the delegates it started. The delegates are
separate from the session and not independent of it
([section 4](#4-method-standing-and-independence)). Experiments ran in scratch copies;
no repository but this one was changed.*

| Page | Holds |
|---|---|
| This page | The question, the short answer, the method, the corrections made along the way, and the limits |
| [The commission and later direction](./commission.md) | The commission, its addendum, the Architect's dispositions, the Root Dispatcher's note, the extension and the Operator's instruction on the first findings, as relayed |
| [Needs and definition semantics](./needs-and-definition-semantics.md) | The yardstick: what undertakings need from a definition and from whatever carries the work, recovered from journeys and recorded use before Core was assessed |
| [The Core that survives Saving Grace](./surviving-implementation.md) | What Core does at its first revision after Saving Grace, traced and run |
| [Capabilities and recoverable capital](./capital-inventory.md) | 41 assets, each with its purpose, evidence of use, fit, coupling and candidate disposition |
| [The experiments](./experiments.md) | Five bounded experiments with criteria written beforehand, reported as written |
| [The two options compared](./comparison.md) | The two arrangements side by side, a third, the recommendation, the dissent, the proposed next step and the decisions for the Architect |
| [The supplying side](./supplying-side.md) | What Charter's contract and Open Packs can express today, and the Events seam |
| [Orchestration and coordination](./orchestration.md) | Coordination needs, and the Orchestrator as it is |
| [Remediation practices](./remediation-practices.md) | The addendum: existing Open Packs material against nine practice areas, as actually applied here |
| [Operational viability](./operational-viability.md) | The extension's plan for qualifying the latest landed components together. On hold |
| [Evidence](./evidence/) and [probe files](./probes/) | Each delegate's record as returned, and the scripts, definitions and transcripts. Transcripts and logs are in [one archive](./probes/transcripts-and-logs.tar.gz) with [an index](./probes/transcripts-and-logs.index.txt); the traces' uncited scratch files are in [a second](./probes/trace-scratch.tar.gz) with [its index](./probes/trace-scratch.index.txt) |

## 1. The question

Operation Saving Grace removed governance interpretation from Core and left Core as a
consumer of definitions supplied from outside. [The commission](./commission.md#the-commission)
asks what survives, what of it is worth keeping, and how two options compare: adapting the
surviving Core toward definition-driven execution, or building a substantially smaller
successor and recovering what is valuable. "Neither option is presumed preferable."

The Architect added three things. The needs come first: "Recover the actual needs and
minimum required definition semantics from representative undertaking journeys before
assessing the incumbent executor against them." The unit of comparison is the asset, not
the system: "the system is not the asset; it is the current arrangement of assets." And a
limit: "Do not redesign or implement the successor FSM during this assessment."

## 2. The short answer

**Neither option should be commissioned as worded, because what an executor would
execute does not exist yet.** Charter's contract cannot bind a lifecycle to a Mission
Type. The released Events package refuses a state it does not hold. Software delivery,
the lifecycle nearly all recorded Missions used, is not complete as a definition. Served from the
pack's file, the incumbent fails 50 of its own status tests: 23 are gaps in the file, and for 23
more the experiment's own binding is partly responsible. Both paired experiments had to
invent notation to run at all.

**The next work is authored statements and contracts, not an executor.** What is Decided: the
incumbent's hard-coded lifecycle machinery is retired, and Core's executor takes its lifecycle
from the supplied definition. That one mechanism then carries every lifecycle is this
session's reading, supported by a candidate sequence and not Decided in terms. The same
sequence puts reconciling the contract before that retirement. It gives no more order than
that ([the comparison](./comparison.md#5-direction-already-given-that-bears-on-the-choice) quotes
the texts and their standing). What the reconciliation has to contain is this research's
proposal, with a bounded first step: state software delivery completely as a definition, and
check it against the incumbent's own tests.

**Where the interpreter then goes is left to the Architect, on criteria fixed
beforehand.** Converting the incumbent in place, or building beside it and switching,
are both still open. Decided direction admits a separate capability "on its own merits"; it does not
admit leaving the hard-coded machinery in service for good. Neither experiment settled the route.
The comparison proposes the
measurements that would.

**Most of Core is not what the choice turns on.** Of 41 assets, the two advocates give 25 the same
disposition or one that differs only in form, by this record's classing, which neither advocate
checked. The carrier is kept either way:
the write discipline, the record of the definition (though not whether its digest is compared), the
governance seam, the Op record, git
safety, upgrade and landing. Sixteen differ in substance, most of them the executor of the lifecycle
and what was built on its vocabulary.

**For 4.0.0:** the coupling between Core's state machine and Events does not stop a
release of what 4.0.0 offers. The recommendations are on
[the comparison page](./comparison.md), kept apart from the agreed 4.0.0 conditions. They
declare no gate.

## 3. What was found, in brief

- **Core now takes definitions only from outside and executes little of them.** It runs a
  list of steps with their files. It executes no supplied lifecycle, guard or completion
  condition ([surviving implementation](./surviving-implementation.md)).
- **Step names stand where Mission Type ids stood**, by a recorded decision of the Operator of 20
  December. The coordinator stated its consequence beside it. One consequence was not stated: a
  built-in check
  cannot be satisfied when the definition does not declare its file, so such a Mission
  cannot finish.
- **The work-package machinery is RC9's almost unchanged,** with its strengths (one write
  lock, a landing that refuses before changing and verifies before deleting, recovery) and
  its faults.
- **Two guarantees are weaker than their names.** The recorded definition is never
  compared with its recorded digest. The step position of a Mission without work packages
  does not travel with a clone.
- **Adaptation experiment:** a supplied lifecycle ran through Core's move command after a change of
  19 diff hunks, beside the built-in machine and with Events patched in memory. None of the 835
  places that decide or refer by name was removed.
- **Reconstruction experiment:** a generic executor of about 1,100 lines ran three
  definitions in scratch. Its author puts it at a few per cent of a successor. The parts
  of Core that carry the lifecycle came across as tests and knowledge, not code.
- **The tests may be worth more as knowledge than as code.** The verification experiment was
  inconclusive by its own criterion: 11 of 90 sampled tests would transfer to another
  implementation with fixture changes only, a further 37 hold an assertion worth keeping but
  act through internals, and one reader classified them.

## 4. Method, standing and independence

The work followed the order the Architect set: the yardstick, then four code traces of
the merged Core (`e7ad884e`), five experiments, two advocates, an opposed review, and
this record.

Everything here is evidence or recommendation. Nothing is decided, and no page is to be
read as architecture. Where a page cites direction, it cites the Wayfinder record and its
standing.

All delegates were started by the research session with a written brief. They share its
harness, its model family and its evidence. None is independent corroboration. What the
arrangement did provide:

| Role | Relationship to the lead |
|---|---|
| Tracers, experiment authors, scribes | Separate context; the lead's brief; many findings checked by the lead at source, though some were passed on before that check ([section 5](#5-corrections-made-during-the-work)) |
| Two advocates | Briefed for one option each; blind to each other and to the lead's leaning; allowed to borrow |
| Opposed reviewer | Briefed to argue against the lead's leaning; a different model of the same family |
| Verifiers | Checked figures, quotations and standing against sources, with no side to argue ([one record](./evidence/verification-comparison.md), [the other](./evidence/verification-implementation.md)). Each sampled about a hundred claims of several hundred |

The lead wrote down a leaning before the advocates reported, kept it through both, and
gave it up after the opposed review showed that it rested on three wrong claims and had not reckoned
with direction already given. The position that replaced it was then corrected by a verifier. [The
comparison](./comparison.md) says how.

## 5. Corrections made during the work

The session passed on several things that were wrong. Each was corrected with whoever had received
it. Most corrections are marked on the page concerned; not all carry a date.

| What was said | What is true | How it was found |
|---|---|---|
| Acceptance refuses the Orchestrator's Missions for two causes, one being a missing move into `approved` | One cause: a single identity recorded for implementer and reviewer | The delegate's own controls on the merged Core |
| The Orchestrator recovers interrupted reviews on restart | It does not; Core returns an empty `last_actor` | The same delegate |
| `upgrade --dry-run` is silent about Missions under way | It announces the stop | A second delegate reading the transcript |
| The text of the "Key guards on step ids" ruling was not found | It is in Saving Grace's own Mission folder | A delegate compiling a status note |
| 126 files differ between RC9 and Core before Saving Grace | 132 | A recount |
| Every recorded research undertaking ran as an Op | Core's history holds 12 Missions typed `research` | The opposed review |
| Saving Grace left the reach of state names unchanged, so that layer is hard to change | Saving Grace was forbidden to touch the lifecycle | The opposed review |
| X-A's record calls its result "a parallel path, not an evolved one" | The record does not contain that sentence. The lead's account is that it came in a message from X-A's author, of which no copy was kept | The scribe, and the opposed review |
| "One generic mechanism" is Decided, and so is the order of the next work | Decided: the hard-coded machinery is retired, and the executor takes its lifecycle from outside. One mechanism is a reading; the sequence is a candidate and gives one ordering. A decided passage that admits a separate capability had been left out | A verifier |
| The transcripts and logs of the runs are kept under `probes/` | 121 of them were never committed, because the repository ignores `*.log` and directories named `out`; local checks passed because the files were on the session's disk. They are now in one archive with an index | The lander's question about size |

Four of the five experiments had a criterion the lead posed or handed over badly. Each is
reported against the criterion as written, with the other reading beside it
([experiments](./experiments.md)). What these lapses say about the practices used is on
[the remediation-practices page](./remediation-practices.md).

## 6. Limits

- One undertaking, one day, agents of one harness. Single runs unless a page says
  otherwise.
- No Charter service was run. The governed path rests on reading and on Core's own tests.
- The experiments are scratch spikes. No copy of any asset was run outside Core, and no
  test was transferred to another implementation.
- Builds of Core were editable installs of the merged revision, except for the reuse probes and the
  lead's check of `init`, which used a wheel. None was a released artefact. One artefact of editable
  installs is known and stated.
- [The extension](./commission.md#the-commission-extension-of-21-december-as-relayed),
  which asks for the latest landed Core, Charter and Open Packs to be qualified together,
  has not run. By the Operator's decision of 21 December it waits for the Charter release
  candidate that registers foundational offerings, as well as for two changes on Core
  ([the plan](./operational-viability.md#1-preconditions-checked-at-source)).
- Consumers outside the repositories read cannot be seen from here.

## 7. For the Architect

*Added 22 December.* The Architect has since disposed of the main question
([as relayed](./commission.md#the-architects-disposition-after-crossroads-as-relayed)): no
further comparative executor experiments; Charter's provision of a lifecycle first, Core's
receiving side once an actual lifecycle contract exists. The decisions listed below remain
open and are not prerequisites for either.

The decisions this record asks for are listed, each with what turns on it, on
[the comparison page](./comparison.md). The first is the route to the decided end state; the rest
include the standing of the step-name decision beside D8, who owns step position, what
the recorded-definition guarantee is, where the operational record lives, and whether
undertakings other than software delivery need an executable definition at all.
