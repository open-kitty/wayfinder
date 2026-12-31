---
title: Composition experiment
description: Plan for an exploratory manual experiment on a non-software undertaking, to learn what must cross component boundaries before any integration is automated.
doc_status: draft
updated: 2026-12-31T00:00:00Z
type: Plan
kind: Planning
tags: [experiment, charter, integration, composition]
sidebar:
  order: 3
related:
  - plans/strategic-direction
  - plans/roadmap
  - plans/charter-integration-dependencies
  - ref: handbook/reasoning-and-evidence
    note: The kinds of statement the record keeps apart.
  - context/architect-direction-2026-12-01-ecosystem-composition
  - ref: context/architect-direction-2026-12-01-coherence
    note: Section 3 sets the shape of the experiment described here.
  - ref: context/architect-interview-2026-12-01
    note: Answers 3 and 6 add two things the experiment records.
---

# Composition experiment

*Plan.*

This page plans a manual experiment: do a real piece of work by hand, taking
the guidance for each step from Charter, and write down everything that has
to pass between the guidance and the coordination of the work. The experiment
was planned to come before any automated integration; since 14 December 2026
it no longer gates it ([roadmap](./roadmap.md)). Any part of the plan may be changed.

## Purpose

"The manual experiment should reveal what information needs to cross component
boundaries, when, why, under whose authority, and with what evidence."

It is exploratory. It is not a test of any product, not a demonstration and
not qualification evidence. "Manual composition is an investigative
technique, not a mandatory waiting period."

The plan follows two of the Architect's directions of 2026-12-01. The
[first](../context/architect-direction-2026-12-01-ecosystem-composition.md)
(section 3) spoke of coordinating the undertaking through Spec Kitty, with
independently qualified Charter and Core rc9 distributions; the
[later one](../context/architect-direction-2026-12-01-coherence.md)
(section 3) removed that requirement, and the table below quotes it. "Core"
is the existing spec-kitty implementation, which today carries several
responsibilities at once; "rc9" is the current release candidate of its 4.0
line.

## What the direction fixes

| The direction says | So the experiment |
|---|---|
| "Establish Charter's practical independent utility." | Uses Charter on its own, as a person or an agent would. |
| "Prefer a meaningful non-software undertaking for the exploratory manual composition experiment." | Takes a real undertaking outside software. |
| "Do not require Core to coordinate that experiment." | May coordinate the work by any suitable means: by hand, with a simple list, or with Spec Kitty where that helps. |
| "Permit provisional distributions for exploratory work, clearly distinguishing the results from qualification evidence." | May start on the provisional baseline below. Its record is marked exploratory. |
| "Retain the independently qualified rc9 catfooding experiment as a separate opportunity." | Is not that experiment ("catfooding" means using our own products on real work). See [below](#the-separate-catfooding-opportunity). |
| "Observe actual boundary interactions before committing to automated integration." | Records every crossing. |
| "Leave the choice of first automated consumer open until informed by evidence." | Proposes no consumer. *Since 14 December 2026* the choice is made: Core CLI (ruling R-3). |
| "Existing Core limitations may be useful observations. They must not constrain the experiment's conceptual scope." | Notes a tooling limit when it meets one, and does not shape the undertaking around it. |

## The undertaking

A meaningful undertaking, unrelated to developing any Spec Kitty product, and
preferably not software.

What makes one suitable:

- It is real: someone wants the result.
- It needs guidance that differs by step or by role, so that there is
  something to retrieve.
- It has more than one step, more than one role, and at least one decision a
  person must take.
- It has something that must remain true throughout (an obligation, a
  standard, a boundary of authority), so that keeping it can be observed.
- It is small enough to finish.

The Architect prefers "a small, genuine non-software undertaking over a
synthetic demonstration", and has named a candidate
([direction](../context/architect-direction-2026-12-01-wayfinder-and-charter.md),
section 5): an article intended for publication on Penguin Pragmatic
Patterns, **When Local Success Produces Systemic Failure**. The Architect
first named it as a candidate and then commissioned it the same day
("Commision article";
[record](../context/architect-acceptance-2026-12-01-adr-0004.md)). It is the undertaking of this experiment.

The experiment "should exercise meaningful objectives, contextual guidance,
relevant terminology, editorial judgement, and assessment of the actual
outcome".

The Meridian Press material in the
[research evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-rosetta/README.md#the-meridian-press-experiment)
offers publishing cases if a publication is chosen. Its packs were written for
a probe and are not qualified content.

## Guidance content

Reuse what exists. The Open Packs `foundation` and `architecture` packs carry
general conduct and design technique; other published packs cover writing and
planning. Guidance specific to the undertaking is added as one small pack of
its own. See
[reusing existing packs](./charter-integration-dependencies.md#4-reusing-existing-packs).

## The distributions

Provisional distributions are permitted for this exploratory work.

| | Provisional baseline, as reported on 2026-12-01 |
|---|---|
| **Charter** | Charter main at `acb4b140b`, built from source on JDK 25. No release exists for it. The Charter work reported on 2026-12-01 that a clean rebuild gave identical jars, so a rebuild can be checked by checksum (reported, not verified here). |
| **Open Packs** | Open Packs main at `1c8959f246`: the directive-code rewrite, merged on 2026-12-01 as pull request 361. It replaces the draft head `e64ab36bf` named earlier. |

These come from the First Light planning work in the Charter repository. The
full baseline, with the build command, checksums, packs and start flags, is
kept there, in the First Light plan of
[spec-kitty-charter pull request 689](https://github.com/open-kitty/spec-kitty-charter/pull/689);
it is not restated here.

Results obtained on a provisional distribution are exploratory observations.
They are not qualification evidence for any release, and the record says so.

## How it runs

1. **Set up.** Start the Charter service. Register the content. Create one
   Active Charter (the governance in force) for the undertaking.
2. **At each step of the work**, before acting: ask Charter for the guidance
   that applies to this step and this role. Read it. Give it to whoever does
   the step, person or agent.
3. **Do the step**, coordinating the work by whatever means was chosen.
4. **Record the crossing** (next section).
5. **When something forces a choice** (two sources of guidance disagree, a
   pack changes mid-work, a read fails, something that must remain true has no
   check), stop, record what happened and what was done about it, then
   continue.
6. **Finish the undertaking**, then read the record.

## What to record

One row per crossing: each time information moves between the guidance and the
coordination of the work, in either direction.

| Field | Question it answers |
|---|---|
| Step | Where in the undertaking? |
| What crossed | Which information: a request for guidance, the guidance itself, a role, a state of the work, an outcome, a change of governance? |
| Direction | From coordination to guidance, or the reverse? |
| When | Before the step, during, after, or because something changed? |
| Why | What would have gone wrong without it? |
| Under whose authority | Who was entitled to ask, to decide, to change? Was that visible? |
| With what evidence | Could the receiver tell where it came from: pack, level, reason, revision, fingerprint? |
| Who carried it, and at what effort | Person or agent, how (copied, retyped, summarised), roughly how long and how error-prone? |
| Intervention | Did a person have to step in, and why? |
| Tool-specific knowledge | To read or use the guidance, did the reader need to know something about one particular tool (an agent tool's file format, command or convention)? What? |

And for the undertaking as a whole: **functional success** (did the pieces do
what they are for), **operational success** (could they be run and relied on),
**practical utility** (where retrieved guidance changed what was done),
**limitations and failures** (what could not be expressed, retrieved or relied
on), **interventions**, **coordination overhead** (time spent on the boundary
itself), and where **architectural judgement** was needed.

The Architect lists what to observe about how standalone Charter supports
the undertaking: retrieval and application of relevant guidance; governance
changes during work; historical provenance; authority and discrepancy
handling; contextual judgement; friction, omissions and unnecessary
complexity. These are things to watch for, not lifecycle steps or acceptance
gates.

Two more things are recorded for the undertaking as a whole. Both come from
the Architect's
[answers of 2026-12-01](../context/architect-interview-2026-12-01.md).

- **The scenario test** (answer 3). Charter's usability "is determined by
  the scenario or "can this be used to achieve my goal/describe how to do
  it?"". Record whether the person or agent doing the work could use Charter
  to reach the goal of the undertaking, or to learn how to reach it, and
  where they could not.
- **Where a read tool needed tool-specific knowledge** (answer 6). The line
  between Charter serving guidance and Harness Adaptation (expressing it in
  the form a given agent tool needs) is not drawn yet; the Architect's answer
  is "Let the experiment show". The "Tool-specific knowledge" field above
  collects the evidence. The record draws no line itself.

Keep observation apart from interpretation, as the
[handbook](../handbook/reasoning-and-evidence.md) describes. A limitation of
an existing tool is recorded as an observation about that tool. The record is
kept as [research evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/README.md), marked exploratory.

## Reading the result

The record is read against the direction's
[conditions for the first automated integration](./strategic-direction.md#conditions-for-the-first-automated-integration).
Crossings that recur, that someone had to carry by hand each time, and whose
authority and evidence were clear, point to where a small automation would
help. Crossings where authority or evidence was unclear point to a question
for a design session.

The first automated consumer is no longer open: "Core CLI is the initial
consumer"
([ruling R-3 of 14 December 2026](../context/architect-rulings-2026-12-14-roadmap-and-integration.md)),
and the experiment is not a gate. No threshold and no sign-off is set for moving on to automation:
"Proceed towards automation when the relevant interaction and guarantees are
sufficiently understood."

## The separate catfooding opportunity

Using an independently qualified Spec Kitty release candidate together with an
independently qualified Charter distribution, on real work, remains a separate
opportunity. It answers a different question (how the qualified products
behave together) and uses independently qualified distributions. It is not
planned on this page.
