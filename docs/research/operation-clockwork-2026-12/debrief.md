---
okf_version: "0.2"
title: "Operation Clockwork: debrief"
description: "A short reading of Operation Clockwork for the Operator and the navigator: what was asked, what was found, what it means and what is asked of the Architect."
doc_status: draft
updated: 2026-12-20T00:00:00Z
type: Context
kind: Reference
tags: [research, clockwork, debrief]
related:
  - research/operation-clockwork-2026-12
  - research/operation-clockwork-2026-12/external-systems
---

# Operation Clockwork: debrief

*For the Operator and [the navigator], 20 December 2026. A reading of
[the record](./README.md), which holds the sources, the labels and the
limits. Evidence and candidate readings. Nothing here is decided, and
nothing was installed, run or integrated.*

> [!NOTE]
> **Added later on 20 December.** The Operator has answered the
> questions below: the reading is aligned but covers only part of the
> original commission, which has since been recovered. The answers,
> what the record does not cover, and a candidate relationship per
> system are in
> [the record](./README.md#11-answers-received-after-the-record-was-written).
> The debrief below is kept as written.

## Read this first

**The original commission for Operation Clockwork was unavailable.** It
was given in Cloud Kitty, the dispatcher does not hold it, and it was
not found where searched in Wayfinder, Open Packs or Charter. The
research answers the dispatcher's working reading of the question, and
that reading had not been confirmed when this was written. The
evidence on the four systems does not depend on it. The reading of the
domain does.

## The question as researched (a working reading)

This is the dispatcher's working reading, not the original commission,
which may have asked for more or for something else.

How the intended domain describes and executes undertakings at
different scales, composed recursively where appropriate, through
different execution instruments, under one conceptual model. With it,
your addendum on Kestra, Garrison, Muster and Studio, and three
relationships with an external system.

## What was found

1. **The reference already holds most of it.** The same work semantics
   hold from a one-line correction to a Mission, by decision. Scale is
   not a level. Nothing found calls for a new concept.
2. **On recursion the reference already asks the open questions**: how
   far nesting goes, how cycles are prevented, where limits on depth
   live. Kestra shows two separate guards, one on definitions and one
   on running instances. It adds an example and no new question.
3. **"Execution instrument" covers four jobs**: interpreting a
   definition, performing work, providing a place to work, and starting
   and bounding performers. The reference speaks to the first three and
   to part of the fourth. Five Decided rules already govern what
   happens when a performer goes silent or is replaced.
4. **An orchestrator's plumbing comes inside its own definitions.** To
   use Kestra or Garrison for timing and capacity alone, someone would
   write the smallest flow or ticket route that will do and keep our
   lifecycle out of it. That is a discipline. The tool does not provide
   it. Several conveniences, such as automatic retries and timeouts,
   touch the Decided rules and would have to be someone's decision.
5. **The three relationships fit two of the four systems.** Kestra and
   Garrison are things we might use. Muster and Studio use Spec Kitty's
   own artefacts, so the question they raise runs the other way: what a
   consumer of ours may rely on.

## The four systems

| System | In one line | What its own sources add to your description |
|---|---|---|
| Kestra | Worth reading. Conceivable for one environment as a starter and watcher of work. Hard to sustain as the thing that runs our lifecycles. | Your description matches its documentation. Its development source is finer: it refuses only cycles it can prove unconditional and bounds the rest by depth at run time. |
| Garrison | Worth reading, mostly for its written rationale. Nothing speaks for more. | Its long-lived supervisor with short-lived agents resembles our dispatcher and its delegates, and differs from our landers. Its guarantees rest on the persistence you would set aside. Its memory benefit is unvalidated by its own account. |
| Muster | Worth reading on how a checker guards against false assurance. | It checks Spec Kitty profiles statically only. The schema pinned in its code differs from the one RC9 ships. It presents itself as something to gate on. Its package is named under Garrison's scope. |
| Studio | Worth reading for the reading half of an interface. | Its tree calls itself `kitty-mission-ui`. It reads neither Charter nor Events today. It pins a status contract with closed lists of lanes and phases, taken from Core's main branch on 8 October. That path is not on Core's main today. |

None of the four is, on this evidence, a candidate implementation of a
responsibility of ours.

## What is asked of you

Five questions are in
[the record](./README.md#8-open-questions-for-the-architect). None
needs an answer before Core 4.0.0.

1. **Is this the question you meant?** This comes before the others.
2. **Delegated fulfilment.** Is what a Work Package delegates to a
   further Undertaking, or one only where someone entitled established
   it? Both readings are on record. Or does it stay with solution
   design?
3. **A status contract for outside readers.** Is one intended, where
   does it live now, and does it follow the open state vocabulary
   decided on 17 December?
4. **What may a consumer of ours rely on, and what would "supported"
   commit us to?**
5. **Two matters of language**: "Operation" beyond its glossary sense,
   and "R-1" naming different items in different registers.

## What the opposed review changed, and where it still disagrees

An opposed reviewer read the first draft and found three faults it
rated blocking. All three were right, and the record was rewritten:

- the draft said the reference was silent on starting and bounding
  performers, and had missed five Decided rules;
- it offered conditions for any instrument as restatements of Decided
  text, when some were new rules;
- it called its findings "corrections" to your addendum, when your
  addendum had mostly been accurate.

The reviewer still disagrees on three points, recorded in its own
words in [the record](./README.md#9-dissent-and-what-the-review-changed):

- It would have published the evidence with one page of synthesis and
  waited for you before asking the Architect anything.
- It doubts that "one conceptual model across scales" buys anything
  that was tested.
- It holds that the three relationships are neither alternatives nor
  exhaustive.

## What this is not

Not an adoption, an integration, an adapter, a provisioning step or a
compatibility layer, and not a 4.0.0 prerequisite. It changes no page
of the reference and no other repository.
