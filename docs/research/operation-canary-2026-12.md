---
okf_version: "0.2"
title: "Operation Canary: producing an assurance signal is not using it"
description: "Operation Canary's transferable findings on Charter's mutation testing: a signal produced weekly and unread; findings only where it was read in context. Evidence, not a decision."
doc_status: draft
updated: 2026-12-20T00:00:00Z
type: Context
kind: Reference
tags: [research, charter, assurance, mutation-testing, purpose-before-proxy, learning]
related:
  - research
  - context/architect-direction-2026-12-20-canary-mutation-signal
  - context/architect-direction-2026-12-08-purpose-before-proxy
  - research/crime-scene/README
---

# Operation Canary: producing an assurance signal is not using it

*Research evidence and learning, 20 December 2026. It records what
Operation Canary found about Charter's mutation testing that holds beyond
Charter. It is not a decision and proposes none. Charter's practice is
Charter's to govern. The Operator's disposition of the same day is kept
as a [source record](../context/architect-direction-2026-12-20-canary-mutation-signal.md)
and summarised [below](#the-operators-disposition-for-charter). This page
was written by a curator session from Canary's report. It did not rerun
Canary's analysis, so it is not an independent reading.*

## Sources

All are evidence, from `open-kitty/spec-kitty-charter`, on branches that
were not merged into `main` when this page was written. Links pinned to
commits on unmerged branches may stop resolving if those branches are
deleted.

| Record | Where |
|---|---|
| **Operation Canary's report.** Op `01MA9CY3VG7TSPK54DVSB9GDSQ` (`researcher-robbie`), 20 December 2026. Read-only research: two local PIT runs, history of the weekly runs, survivors classified by a three-lens squad. | [`.kittify/evidence/01MA9CY3VG7TSPK54DVSB9GDSQ/operation-canary-mutation-signal.md`](https://github.com/open-kitty/spec-kitty-charter/blob/0e5c453cc1c0588f972cf611e4f02b0b8fe0c50c/.kittify/evidence/01MA9CY3VG7TSPK54DVSB9GDSQ/operation-canary-mutation-signal.md) at `0e5c453` (branch `op/canary-mutation-signal`); its survivor lists are in `survivors/` beside it |
| **Operation Forward Bearings, addendum, R5.** Op `01MA97GP5Y1HSD4AGMN9RSE91Z` (`architect-alphonso`), 20 December 2026. Recommended taking `infra.storage` out of the weekly run. It opened no PIT report and had no opposed lens. | [`.kittify/evidence/01MA97GP5Y1HSD4AGMN9RSE91Z/forward-bearings-charter-addendum.md`](https://github.com/open-kitty/spec-kitty-charter/blob/2a46fb94d69ff95406b42097a2a5e344597b14e9/.kittify/evidence/01MA97GP5Y1HSD4AGMN9RSE91Z/forward-bearings-charter-addendum.md), section R5, at `2a46fb9` (branch `ops/forward-bearings-charter`). The main Forward Bearings report, [`01MA96SN…/forward-bearings-charter.md`](https://github.com/open-kitty/spec-kitty-charter/blob/2a46fb94d69ff95406b42097a2a5e344597b14e9/.kittify/evidence/01MA96SN1XXXD6PHQYGKEXKQN0/forward-bearings-charter.md), does not discuss mutation testing |
| **Operation Keystone's assessment.** Op `01MA9D5C6J4GJKEXF6NQ03F984`, 20 December 2026. Charter's architectural-coherence assessment, to which the disposition refers the possibly redundant implementation and typed factories. | [`docs/plans/engineering-notes/keystone-architectural-coherence-2026-12-20.md`](https://github.com/open-kitty/spec-kitty-charter/blob/64f2002da1a1241fd57e33034a7aacec197c4e90/docs/plans/engineering-notes/keystone-architectural-coherence-2026-12-20.md) at `64f2002` (branch `op/keystone-charter-coherence`). A later addendum, [section 13](https://github.com/open-kitty/spec-kitty-charter/blob/22e2d24911821d5d6f4b238e48090c8b88de21c1/docs/plans/engineering-notes/keystone-architectural-coherence-2026-12-20.md#13-addendum-dead-typed-factories-and-unused-accessors-canary-referral) at `22e2d24` on the same branch, answers Canary's referral |

Canary's own limits apply here: its local runs are comparable to the CI
reports, not identical; it examined three storage classes (386 of about
4,136 storage mutants); its survivor classifications are reasoning, not
killing tests; the summaries and artefacts of the green CI runs were unreachable
([Canary, section 8](https://github.com/open-kitty/spec-kitty-charter/blob/0e5c453cc1c0588f972cf611e4f02b0b8fe0c50c/.kittify/evidence/01MA9CY3VG7TSPK54DVSB9GDSQ/operation-canary-mutation-signal.md#8-limitations)).

## The central finding: a signal produced, but not interpreted or acted on

An assurance practice has at least three parts:

1. **Producing a signal.** A run measures something and reports it.
2. **Interpreting it.** Someone reads the report in the context of the
   code and decides what each item means: a gap in a guarantee, an
   equivalent mutant, dead code, an artefact of how the run is scoped.
3. **Acting on it.** Someone with standing changes a test, the code or a
   record, or accepts the item and says who owns it.

Charter's weekly mutation run does the first. Since 20 November 2026,
nothing has reliably done the second or the third. Canary found that the
reports contained consequential survivors, and no record that any green
weekly report had been read for survivors since that date. The runs were
consulted for their duration, to split shards. "A green report therefore
asks nothing of anyone"
([Canary, section 5](https://github.com/open-kitty/spec-kitty-charter/blob/0e5c453cc1c0588f972cf611e4f02b0b8fe0c50c/.kittify/evidence/01MA9CY3VG7TSPK54DVSB9GDSQ/operation-canary-mutation-signal.md#5-how-the-findings-have-been-acted-on-or-neglected)).

The effort went to the first part. ADR-0062 gathered 14 amendments,
mostly shards and timeouts, to make the run finish. A run that finishes
reliably and is never read is an observable proxy for assurance, not
assurance. This is the pattern the
[purpose before proxy direction](../context/architect-direction-2026-12-08-purpose-before-proxy.md)
names, and that [Operation Crime Scene](./crime-scene/README.md) looked
for in the same repositories.

What transfers is not "mutation testing works" or "it does not". It is
that the value of an assurance signal is decided where it is interpreted
and acted on, and that a practice which invests only in producing it can
look healthy while yielding nothing. This is consistent with
[guarantees outlive mechanisms](../architecture/assurance.md#guarantees-outlive-mechanisms)
in Wayfinder's assurance architecture; it is not a new finding.

## Findings carried over

### Targeted runs found the defects because they came with ownership and review

Every useful outcome Canary traced came from survivors read in context:

- The one production defect, `Pep440Range.overlaps` disagreeing with
  `admits` (Charter #386), was found by a reviewer of a survivor triage.
- About 12 of 13 test or code commits that acted on survivors came from
  in-mission, first-floor or narrowed runs between 5 and 18 November 2026.

Canary's explanation is the setting, not the technique: the survivors fell
on code the same session had just written, and a reviewer was already
looking. The charter banned narrowed runs in mission work on 20 November
2026 and put nothing in their place
([Canary, sections 4 and 5](https://github.com/open-kitty/spec-kitty-charter/blob/0e5c453cc1c0588f972cf611e4f02b0b8fe0c50c/.kittify/evidence/01MA9CY3VG7TSPK54DVSB9GDSQ/operation-canary-mutation-signal.md#4-useful-and-unproductive-findings-examples)).
Canary's re-check confirmed the addendum's direction ("No defect has come
from a weekly run").

### The recurring green runs went unread

The green runs of 30 November and 7 and 14 December produced no test or
code change. The same survivors recur in `MarkdownScanner`,
`ProfileField`, `PackCommitStore` and `StorageRootLocations`. The profiles
margin of 3 mutants, flagged in Charter #644 on 23 November, was never
triaged. The alert fires only on a red run, and the one documented review
procedure is per work package, the setting the charter had banned. No
route took a green report to a triage, an owner and a cadence.

### Thresholds with large margins cannot surface single gaps

Floors with margins of tens to hundreds of mutants absorb any single
weakened test; ADR-0062 says so itself. The run has gone red once, on a
floor set before the module was first measured. Meanwhile the margins
drifted unseen: activations from 103 mutants on 23 November to 9 at
Canary's reading, pack-doctor and routing at 2. A threshold of this kind
can detect a module that stops testing. It cannot tell anyone where a
guarantee lacks a test.

### Forward Bearings R5's premise is contradicted for storage's write and repair paths

R5 recommended taking `infra.storage` out of the weekly run, because "the
pack read path is gated on every PR by the round trip and the contract
scenarios". Canary ran the three storage classes the recommendation
concerned. Five consequential survivors sit on crash repair, lock release
and failure cleanup in `PackCommitStore` and `StorageRootLocations`: the
behaviours behind Charter's "a refused or failed registration changes
zero stored files" (ADR-0026 D3, NFR-002) and the #281 crash-window
repair. Neither the per-PR round trip nor any contract scenario exercises
them. The premise holds for the read path; it does not hold for these
paths. R5 itself said it opened no PIT report and had no opposed lens.

The cost argument in R5 (106 of about 258 runner-minutes on 14 December)
is not contradicted. Canary's point is that storage should not leave the
run on the "already gated" argument
([Canary, section 7](https://github.com/open-kitty/spec-kitty-charter/blob/0e5c453cc1c0588f972cf611e4f02b0b8fe0c50c/.kittify/evidence/01MA9CY3VG7TSPK54DVSB9GDSQ/operation-canary-mutation-signal.md#7-alternatives-for-frequency-and-scope-evidence-informed)).

### Scope artefacts produce false red runs

PIT measures per module with unit tests. Behaviour that another module's
tests or a contract scenario guards counts as uncovered. Canary sampled
this as most of kernel's uncovered mutants and all of missions'. The
activations margin collapsed because of new REST mapper code that a
contract scenario already guards per PR. The next red runs are therefore
likely to come from how the measurement is scoped and from new untested
adapters, not from lost tests, and a red run that is not a regression
teaches people to ignore red runs.

## What a reader can take from it

These are readings of one case, offered as learning. They are not
guidance and bind nothing.

- **Ask who reads the signal, and when.** A schedule, a threshold and an
  alert are the producing half. Without an owner who interprets the
  output in context and a cadence they can keep, any frequency is
  performative (Canary, recommendation 5).
- **Read the signal where the context is.** Survivors were cheap to judge
  on code just written, with a reviewer present, and expensive or ignored
  as a weekly list.
- **Check what a threshold can and cannot see.** A floor with a large
  margin guards against wholesale loss, not single gaps.
- **Test "already covered elsewhere" before cutting a measurement.** R5's
  premise was plausible and stated without opening the PIT reports for the
  code it would have taken out of the weekly run.
- **Keep the measured scope honest.** Counting guarded behaviour as
  uncovered produces false alarms, and false alarms erode the reading of
  true ones.

## The Operator's disposition for Charter

On 20 December 2026 the Operator gave a disposition for Charter's
practice. It is kept verbatim, as relayed, in its
[source record](../context/architect-direction-2026-12-20-canary-mutation-signal.md).
It opens: "Its findings substantiate the utility of mutation testing when
accompanied by contextual examination and engineering judgement." In
brief:

- a monthly owned review Op, preceded by a full sweep, with the cadence
  reviewed after several cycles;
- targeted mutation testing permitted where it gives meaningful evidence,
  not mandatory and not definition-of-done; Canary's local runs accepted
  as proportionate;
- the full sweep report-only: the missing-report failure and informative
  statistics kept, numeric floors retired as blocking gates, storage kept
  in the sweep because R5's justification is contradicted;
- a measurement scope that credits cross-module and contract tests to be
  investigated, with no blanket exclusions of code not shown to be
  qualified;
- existing reports and light human-readable triage first; deltas,
  equivalence suppression and other machinery only on a demonstrated need;
- the storage-integrity and profile-inheritance remediation commissioned,
  scoped by behavioural guarantees, not mutant kills;
- minor findings to contextual triage; the possibly redundant
  implementation and typed factories to Operation Keystone (its
  [assessment](https://github.com/open-kitty/spec-kitty-charter/blob/64f2002da1a1241fd57e33034a7aacec197c4e90/docs/plans/engineering-notes/keystone-architectural-coherence-2026-12-20.md)
  at `64f2002`, as evidence); no coverage manufactured for machinery not
  justified;
- Charter PR #817 and ADR-0062 to be reconciled with it, and the 4.0.0
  critical path not to be expanded by these changes.

Its closing words: "The objective is to improve Charter's engineering
integrity, not its mutation score." It is also the disposition that
commissioned this page.

It is the Operator's direction on how Charter's work is done
([glossary](../context/glossary.md#responsibility-and-authority)). This
page does not restate it as Wayfinder's architecture, and nothing in
Charter or its workflows was changed by the session that wrote this page.

## Open questions

- **Does the producing, interpreting and acting distinction belong in
  guidance?** It recurs beyond Charter: Crime Scene's proxies, the
  unread green runs here. Whether it should become a Candidate entry in
  the design handbook (for example beside the
  [failure patterns](../handbook/failure-patterns.md)) is for the
  Architect. This page does not add one.
- **Where Charter records the outcome.** The disposition will change
  ADR-0062 and Charter's charter. This page does not track that; Charter's
  own records will.
- **The 20 November ban and research Ops.** Canary ran PIT locally and
  flagged that this could be a deviation if the ban covers research. The
  disposition restores targeted runs in research, implementation and
  review, and accepts Canary's runs as proportionate. Whether it also
  settles the general case for research Ops is for the Operator.
