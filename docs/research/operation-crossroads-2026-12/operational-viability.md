---
okf_version: "0.2"
title: "Operation Crossroads: operational viability of the ecosystem after Saving Grace"
description: "The commission extension's qualification of eleven consumer journeys on the latest landed Core, Charter and Open Packs: plan, preconditions and results. Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, crossroads, qualification, journeys, dogfooding, core, charter, open-packs]
related:
  - research/operation-crossroads-2026-12
  - research/operation-crossroads-2026-12/commission
  - research/operation-crossroads-2026-12/needs-and-definition-semantics
  - research/operation-crossroads-2026-12/comparison
audience:
  - profile: architect
    guidance_text: Which consumer journeys work on the latest landed components, at what cost in operator involvement, and what that means for the two evolutionary options and for using the ecosystem internally.
  - profile: kitty-maintainer
    guidance_text: The exact composition qualified, each journey's outcome with its evidence, and each deficiency classed by kind. Proposed release blockers are kept apart from later improvements.
  - profile: software-engineer
    guidance_text: What you can rely on today if you start a new piece of work on the latest implementation, and where you would have to compensate by hand.
---

# Operation Crossroads: operational viability of the ecosystem after Saving Grace

*Research evidence, 21 December 2026. This page answers the
[commission extension](./commission.md#the-commission-extension-of-21-december-as-relayed):
an investigation of whether the ecosystem works for its consumers after Operation
Saving Grace. **At this revision it holds the plan and the check of its
preconditions only. No journey has been run**, because the extension "must not
commence until" Saving Grace and its follow-ups have merged. It is not architecture
and not a decision, and it declares no release gate.*

"We are qualifying a product, not defending an implementation" (the extension,
section 9).

## 1. Preconditions, checked at source

The extension names three: "Saving Grace (Core #8393) has merged; the relevant
follow-up PRs have merged; the latest landed versions of Core, Charter and Open Packs
are available for qualification."

State read from the repositories at 20:45 UTC on 21 December 2026. The dispatcher's
list of dependencies is its own, "not authoritative"; the right-hand column is what
the research session could read itself.

| Dependency | As the dispatcher relays it | Read at source, 20:45 UTC |
|---|---|---|
| Saving Grace, [Core pull request 8393](https://github.com/open-kitty/spec-kitty/pull/8393) | With the lander; lands qualified on Charter rc.6 | **Open, not merged.** Ready for review since about 17:24 UTC; head `d64f6f4b`. Core `main` is `eacde182` |
| Nightly warm-up fix, [Core pull request 8401](https://github.com/open-kitty/spec-kitty/pull/8401) | Lands after 8393 | **Open, draft** |
| Core adopts the Charter rc.7 client and re-qualifies | A follow-up session; "the minimum for rc10" together with the next row | **No pull request found** on Core |
| Core consumes Charter's declared requirement kinds, [Core issue 8389](https://github.com/open-kitty/spec-kitty/issues/8389) | In its own pull request, after the rc.7 adoption | **Issue open; no pull request found** |
| Charter | S1 (the built-in pack registers ordinarily) in implementation; S2 waits for S1; no rc.8 requested | Latest release tags `service-v0.1.0-rc.7` and `contract-charter-v0.2.0-rc.7`; `main` at `9fbba904`. S1 and S2 not read |
| Open Packs | v0.3.0 released, pinned to Charter rc.7, requirement kinds declared | Tag `v0.3.0` exists; `main` at `c29d6da3` |
| Events | Not named | `main` at `2cc55e8e`; Core locks package `12.0.0` |

**Not yet done:** the extension asks that outstanding dependencies be identified
"with the responsible sessions". The research session has read pull-request state and
tags only. It will put one question to each responsible session when Saving Grace has
merged, so as not to interrupt a closeout with a question whose answer will change. The
dispatcher agreed to that order.

**One judgement to settle before execution.** Whether Charter's S1 and S2 must land
first. The extension says "latest landed" and "Do not unnecessarily wait for unrelated
development activities". S1 bears directly on the provisioning journey (Q2). The
research session's proposal: qualify on what has landed when Core's rc.7 adoption and
requirement kinds are in; record S1 and S2 as outside the composition; and re-run Q2
alone if S1 lands before the report. The dispatcher accepted this at 20:50 UTC, under
the extension's "do not unnecessarily wait", and said it would tell the Operator, who may
rule otherwise. S1, S2 and the Open Packs change that follows them are therefore recorded
as outside the composition unless they have landed when the run starts.

**The Operator ruled otherwise (decision of 21 December, relayed on 22 December at 06:01
UTC and read at source in
[Core issue 8410](https://github.com/open-kitty/spec-kitty/issues/8410)).** The paragraph
above is superseded.

- "The qualifying Charter release is the release candidate that carries the registration
  of foundational offerings (spec-kitty-charter#773), paired with Open Packs v0.3.0. rc.7
  is not the baseline."
- "Placing packs under the configuration root does not count as the registration
  journey."

So the composition this plan qualifies is: the Charter release candidate that carries
that change, once it is published (not released on 22 December); the Charter client Core
pins against it; Open Packs v0.3.0, registered through the documented journey; and a Core
build that accepts v0.3.0's definitions
([Core pull request 8406](https://github.com/open-kitty/spec-kitty/pull/8406), open and
unmerged at 02:15 UTC on 22 December). Journey Q2, provisioning, is run by real
registration. The run starts when those exist. Core issue 8410 tracks the governed
journey as a release prerequisite for Core 4.0.0; this plan's results go there, each with
the composition it ran on, and it is not a second qualification beside that issue.

**Changed again on 22 December, as relayed by the dispatcher at 06:04 UTC and not yet
read at source.** The Operator chose to wait for Charter's second change as well: the
qualifying Charter release candidate carries both (the registration of foundational
offerings, and composition without levels), and the Open Packs release that follows it
will be newer than v0.3.0. So the composition this plan qualifies is that later release
candidate with that later Open Packs release, not the one named in the paragraph above.
Core issue 8410 still named v0.3.0 when this was written. *Added later on 22 December:* the
decision is now recorded on that issue
([comment of 07:29 UTC](https://github.com/open-kitty/spec-kitty/issues/8410#issuecomment-7941402028)),
and reads as relayed.

State of the dependencies at 06:10 UTC on 22 December, read at source: Core pull request
8406 merged at 06:01 UTC (Core `main` at `b77c2d8e`); no pull request for Core issue 8389;
Charter's first change merged on its `main`, by the dispatcher's account, with no release
candidate published.

What the assessment already holds for that issue is little: no Charter service was run on
any composition ([the hub's limits](./README.md#6-limits)). The pieces that bear on it,
each with its composition, were listed for the issue on 22 December.


## 2. The baseline, and how it is kept honest

The extension's rules, applied:

- **The composition is recorded exactly:** for Core, Charter and Open Packs, the
  version, the commit, the pack versions and the contract versions; for Events, the
  locked package version. A table of them opens the results.
- **Latest landed, not latest released.** Where a release lags `main`, a
  distributable artefact is built from a named revision (a wheel for Core; the
  service distribution for Charter) and installed, not run from a source tree.
- **Isolated.** A fresh virtual environment, its own home directory and
  `SPEC_KITTY_HOME`, an explicit `PATH`; no editable installation. Each run prints
  which `spec-kitty` it resolved and that package's version, so a silent substitution
  of an older component shows in the transcript. The assessment already showed why
  both rules matter. Released RC9 and a build of the merged Core write the same
  user-level files (`~/.claude/skills`, `~/.kittify`): run side by side without their
  own home directories, each refused the other's state ("Global asset inventory
  changed") and rewrote the shared skill directory. And `init` from an editable
  build copied Core's own `.kittify/memory` notes into a new project, where `init`
  from a wheel of the same revision did not (the lead's run, 21 December).
- **The instrument is not the subject.** The released RC9 CLI coordinates the
  investigation (this record's governed Op). It is not what is qualified.
- **If the latest components cannot operate together, that is a finding**, recorded
  with the versions and the refusal.

There are two baselines in this record, and they are not the same revision. The
[assessment of Core's implementation](./surviving-implementation.md) takes the revision
at which Saving Grace lands. This qualification takes the later composition. The
results say what changed between the two.

## 3. Intended capabilities first

The extension's section 3: "Recover the intended consumer needs before assessing the
incumbent implementation. Do not derive the requirements exclusively from what Core
currently happens to support."

The needs are on the
[needs page](./needs-and-definition-semantics.md): requirements held by direction
(R1 to R14), what a definition must be able to say (S0 to S25), what must come from
whatever carries the work (E1 to E9), and the guarantees relied on today. Each
journey below names the rows it tests. Two sources the needs page did not use are read
before execution: the First Contact records and the existing A2 qualification
evidence, both for the acquisition, provisioning and consultation journeys.

## 4. The journeys

Eleven, as the extension lists them. "Real, bounded undertakings where practical":
each journey that carries work uses a small real task in a scratch repository, not a
placeholder. Scripts written against released RC9 during preparation
([probes/journeys](./probes/journeys/)) are re-run unchanged where they apply, so that
RC9 and the latest composition can be compared command for command.

| | Journey | What is done | Needs tested | Existing script |
|---|---|---|---|---|
| Q1 | Acquisition and installation | A consumer with nothing installed follows the published instructions to a working Core, Charter and Open Packs | R12 | New |
| Q2 | Charter provisioning | Governance material is registered and an activation established, by the supported route | R12; the guarantees on governed operation | New |
| Q3 | Governance consultation | An agent discovers and retrieves the guidance that applies to its work context | R12; S2 | New |
| Q4 | Governed Op | An agent commissions, performs and concludes one governed operation on a real small task | S0; E3, E5, E6 | `j3-governed-op` |
| Q5 | Software-development Mission | A Mission runs through its supplied definition to acceptance, with rework, a dependency and parallel work | R1 to R4, R8; S3 to S13; E1 | `j1-software-delivery`, `j1l-lanes-delivery`, `j2-refusals-overrides` |
| Q6 | Unfamiliar Mission Type | Core executes a definition that does not reproduce its software-development method | R13; S3, S8, S16, S23 | `j5-custom-mission-type`, with the [experiment definitions](./probes/definitions/) |
| Q7 | Interruption and recovery | Work is interrupted and resumed, by the same performer and by another | R1, R6; E2, E4 | `j6-continuity-recovery`, `j6l-lanes-interruption` |
| Q8 | State and awareness | Recorded progress is read back by every surface that reports it, and the answers are compared | R5, R14; E4, E7 | `j7-machine-interface`, parts of `j6` |
| Q9 | Ungoverned execution | The same work with no provider established | The guarantees on ungoverned operation | `j1` run ungoverned |
| Q10 | Charter unavailability | The provider is stopped mid-journey, with the pointer key absent, `refuse` and `report` | R10; the transitional decision for 4.0.0 | New |
| Q11 | Fresh dispatcher | A newly commissioned agent, given only the undertaking and where the ecosystem is, tries to discover and use it | R12; S0 | New |

**Q6 must differ in substance.** "Changing its identifier alone is insufficient." The
architectural-research and retirement definitions differ from software delivery in
their steps, in what their units of work are, in their lifecycles, in their guards and
in what completes them
([supplying side](./supplying-side.md#2-the-experiment-inputs-three-undertaking-definitions)).
Charter's released contract can carry only part of that, so Q6 records two things
separately: what Core does with the part that is contract-valid today, and what it
refuses or ignores of the rest.

**Q11 is run on an agent that has seen none of this.** It gets a short commission by
reference and nothing else. What it had to be told, and what it got wrong before being
told, is the result. One run is an observation, not a measurement.

**Additional journeys**, to be added only if the first eleven show the need: upgrade
of a project created by RC9 and migration of work in flight (`j8-upgrade-migration`
exists); landing work made outside the tool.

## 5. How each journey is judged

One outcome per journey, the extension's five:

| Outcome | Meaning |
|---|---|
| Works independently | The consumer reaches the journey's end from the published guidance alone |
| Works with legitimate operator involvement | It needs a decision or an action that is properly the operator's |
| Works only through manual compensation or workarounds | It needs an edit by hand, an undocumented step, a forced move or knowledge the consumer could not have |
| Blocked | The journey's end cannot be reached |
| Not qualified | Not run, with the reason |

Each deficiency is put in one class: a missing capability, an implementation defect,
a distribution problem, inaccessible guidance, a contract mismatch, or an
architectural deficiency. "Successful commands, generated artefacts and passing CI
checks are not by themselves evidence of a successful consumer journey": a journey is
judged at its end, by whether the work was done and can be seen to have been done.

Evidence kept: the transcript of each run and the state it left, as probe files. No
consultation receipt or other record is added for the sake of the investigation.

## 6. What the results feed

- The comparison of the two evolutionary options
  ([comparison](./comparison.md)): which implementation assets "demonstrably provide
  value", per journey, and which are only present.
- A recommendation on internal use: which capabilities are ready now, which sessions
  could adopt the latest implementation, what prevents adoption, which small
  remediation undertakings would unlock the most, and whether continued reliance on
  RC9 is justified. Adoption is considered for new commissions first.
- Proposed release blockers, kept apart from later improvements. The existing release
  allocation stands unless an observed deficiency warrants reconsidering it; any such
  recommendation goes to the Operator.

## 7. Boundaries

The extension authorises an investigation. It does not authorise "a successor FSM
implementation; a new orchestration service; an Events integration rewrite;
compatibility machinery; additional governance mechanisms; bulk remediation or
migration of existing sessions". Where a journey is blocked, the block is recorded and
classed. It is not repaired here.

<!-- RESULTS -->
## 8. Results

*None yet. The preconditions of section 1 do not hold.*
