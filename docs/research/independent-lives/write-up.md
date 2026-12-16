---
title: "Operation Independent Lives: what the research found"
description: A reader's write-up of Operation Independent Lives - what was asked, how it was investigated, what the evidence supports and what it hands back.
doc_status: draft
updated: 2026-12-09T00:00:00Z
type: Context
kind: Explanation
tags: [research, independent-lives, research-evidence, write-up]
audience:
  - profile: architect
    guidance_text: A short account to decide what to discuss and commission next. The synthesis is the authority where the two differ.
  - profile: kitty-maintainer
    guidance_text: What the research found about the execution layer, told with two incidents, and what it does not support.
  - profile: innocent-bystander
    guidance_text: The first section says what was asked and what was found, in plain words.
sidebar:
  order: 0.5
related:
  - research/independent-lives
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** A write-up of
> Operation Independent Lives for readers who were not in the research. It
> adds no finding. Where it and the [synthesis](./00-synthesis.md) differ,
> the synthesis prevails. It has not been reviewed by the Architect. Read the
> [evidence limitations](./README.md#evidence-limitations) first.

# Operation Independent Lives: what the research found

A report on a research investigation into Spec Kitty's execution layer: what was asked, how it was investigated, what the evidence supports and what it hands back.

**Written for:** the Architect and the maintainers of Spec Kitty's components. The first section is written so that a newcomer can follow it.

**Status:** research evidence. It is not a decision, and the Architect has not yet reviewed or approved it.

## The question and the answer

On 7 December 2026 the Architect of Spec Kitty commissioned a research investigation. Spec Kitty Core, the part that runs coordinated work, had a run of operational incidents around finishing work and tidying up after it. The commission asked whether those difficulties reveal "missing or conflated responsibilities, inadequate collaboration contracts, implementation defects, or combinations thereof".

An adviser's hypothesis came with the commission. It says the implementation ties together the lifetimes of five things that each have a life of their own: the undertaking, the environment where work is done, the contribution that work produces, the evidence behind decisions about it, and the dependencies on contributions and resources. The commission itself says this hypothesis "is supported by historical incidents but is not established as the universal cause of execution-layer defects".

The answer, in plain words: **each of the four has candidates or cases, and there is no single cause.**

- **Missing responsibilities:** four candidates, none settled.
- **Conflated responsibilities:** five candidate places, set beside six pairs of lifetimes that Core is read as already keeping apart.
- **Inadequate contracts:** yes. Most of the guarantees that broke had never been written down before the incident.
- **Implementation defects:** yes. Two were open at the baseline (5 December) and were reproduced by probe, one fixture each.
- **Combinations:** yes.

The adviser's hypothesis explains one family of incidents, partly explains a second, and does not explain the rest.

Everything here is a reading of one implementation that stores its work in Git. None of it says what Spec Kitty's architecture should contain.

## A few terms

A **Mission** is one coordinated piece of work in Core. A **work package** is a unit of it. A **lane** is a Git branch and checkout in which work packages are done. `accept` validates a Mission. `consolidate` lands it on the target branch. The **coordination branch** holds a Mission's status records while it runs. A **reference** is a Git name that points at a commit.

The **baseline** is the version of Core the researchers read: commit `831a3271` on `main`, dated 5 December 2026. "Fixed" below means fixed on `main` at that commit. Every fix mentioned is unreleased.

## How the question was investigated

How the answer was reached is part of why you can trust it, and part of where you should not.

Agent researchers did the work, coordinated by an agent session. Each wrote its own first-phase report, six in all; some had read others:

- two on the incidents themselves;
- one on what "independent lifetimes" means in any kind of collaborative work;
- one that acted as the adversary of the adviser's hypothesis, testing its model against eleven scenarios;
- one on a second hypothesis, the "repair treadmill", and its competitors;
- one on Core's existing mechanisms.

The adversary report and the report on meaning were written without sight of each other. A second-phase report then read all the others and built an inventory of capabilities and guarantees. A synthesis drew the reports together.

A separate agent reviewer, with its own brief, then checked the draft synthesis against Core, with twenty claims checked against the code by reading it. The reviewer found the draft careful about most labels and limits, and found three statements wrong or unconfirmed at the baseline:

1. The draft said only one check asks whether something still needs a thing before it is removed, and called that established. Core has several holds of that kind. The true statement is narrower: no check asks about a dependent lane or a pending operation, with one exception.
2. The draft said implementation defects were "the larger share" of the cases. Seven of sixteen rows is not a majority, and "not explained by the hypothesis" does not mean "ordinary defect". The revision claims no share.
3. The draft said Core refused safely in every case but two. Three incidents did not refuse at all.

The synthesis was corrected. The review also widened the headline answer from one missing responsibility to four candidates, and reordered the recommendations so that verification comes before anything built on a hypothesis. The original reports were kept as written, each with a correction note.

```mermaid
flowchart LR
    C["Commission"] --> R["Six first-phase reports"]
    R --> I["Second-phase inventory"]
    I --> S["Draft synthesis"]
    S --> V["Adversarial review"]
    V --> X["Revised synthesis, corrections"]
    X --> A["Architect's review: not yet done"]
```

*Exploratory. Not a design.*

## Two incidents

### The cancelled lane that a live lane still depended on (#7931)

A Mission had a lane whose work was cancelled. Another lane, still live, depended on it.

In pull-request mode, `accept` tidies up: it removes each lane whose latest commit the pushed pull request already carries. As the researcher reads it, the guard that mattered here asks whether the pushed pull request already carries the lane's commits. For the cancelled lane the answer was yes, so the lane's branch was removed. (The shared removal step checks more than this; the review corrected an earlier, broader reading.)

Then `consolidate` ran and refused. By an accepted Core decision it refuses when it cannot read a fully cancelled lane that others depend on. The refusal told the operator to restore the branch from a recovery reference. That reference was gone. The researchers found that an earlier step normally clears it when a lane's work packages all reach a final state.

```mermaid
sequenceDiagram
    participant O as Operator
    participant A as accept
    participant K as consolidate
    O->>A: accept the Mission
    A->>A: does the pushed pull request carry the lane's commits? yes
    A-->>O: cancelled lane removed
    O->>K: consolidate
    K-->>O: refused: cancelled lane cannot be read
    Note over O,K: the named recovery reference is already gone
```

*Exploratory. Not a design.*

No work was lost and the refusal was correct. What failed was the recovery it named. The researcher's reading is that the guard proved "no commit is lost" and never asked whether a later operation still needed to read the lane. This is fixed on `main` for pull-request-mode `accept`. Unit tests were run and passed. The nightly end-to-end test was not run. The original issue page was read only through a summarising tool.

### The abort that said nothing was lost ("D2")

This one is open at the baseline. A researcher reproduced it by running a probe, in one sequence.

Core's recovery guide says of aborting a consolidation: "A commit that someone else added since then is never overwritten". In the probe, the abort moved the coordination branch back to where it was before the run. A commit added by another writer lay beneath the point the run had recorded. After the abort, no reference contained that commit. The command exited with an error and printed "Kept the consolidation record so nothing is lost".

The mechanism, as read: the restore checks that the branch's tip is the one the run recorded. It does not check what lies beneath that tip.

Three cautions. The probe used one fixture. The researcher reported that Git's reflog still reached the commit, but the saved probe outputs do not show that. Core also documents a similar known gap, so whether this breaks a stated guarantee, is that documented gap, or is a third case is unresolved.

## What the evidence supports

**Four candidate missing responsibilities.** No step, check or record in Core answers for:

- whether a dependent lane or a pending operation still needs a thing about to be removed (one exception exists, added by the #7931 fix);
- which Mission owns which path;
- who owns a file that two branches both write;
- who owns removal.

All four are interpretations. Whether the first is a missing capability or existing data that is not used is unresolved.

**Guarantees were mostly unstated.** Three were stated before their incident, and all three are statements about recovery. Two incidents broke things Core had said it did not promise. The rest were implied, or first written down by a fix or an operator's ruling afterwards.

**Two defects were open at the baseline, by probe:** "D2" above, and "D1", a refusal whose named repairs do not clear it. A third, #8009, where `accept` is read as removing approved lanes that `consolidate` then needs, is a reading of the code. Nobody ran it, and it is reachable only under a condition nobody verified.

## What the evidence does not support

**The lifetime hypothesis as a general explanation.** The second-phase report sorted the incidents into sixteen rows. By its reporters' assessments the hypothesis explains three, partly explains three, does not explain seven, and three are unresolved or cannot be checked. The report calls this "a count of rows in one table, not a rate"; cut differently, the numbers change. The "yes" rows are one family: the lane branch and its recovery reference. Two other families stand apart from lifetimes:

- **An ownership boundary.** In #7887 and its follow-ups, landing one Mission changed another Mission's records. Core's fix states a current limit: "Another Mission's other planning files are not judged". Nobody ran the tests of these fixes.
- **Races between writers.** #7940 (a "no" row) and #7300 (a "partly" row, and disputed: one report reads it as a race, the relayed findings as support for the hypothesis) need a second writer during a landing. In the causal report's words, "These failures need no entanglement."

Several reports reached a narrower idea: operations that remove a thing decide alone, from proof that content is safe, and nothing says who else still needs it. This looks like agreement, but the reports had read each other or the same code. One says of its own version, "Four records are too few to establish this". It remains a hypothesis.

**The repair treadmill as the driver.** This second hypothesis says fixes add complexity that causes the next failure. Each link has at least one example. The whole loop was seen once: #7300, its fix (pull request #7932), #7956, its fix (pull request #7959), and a new recorded residual, with severity falling at each turn. In the sixteen days of history available, the more common pattern was fix work exposing a gap that was already there. The loop is neither shown to drive the defects nor shown to be absent.

**The five-thing model outside software.** It fits the case it was drawn from. In the adversary's scenarios it fails on procurement, on research synthesis and on shared editing, and its lists are incomplete. Nine of the eleven scenarios were constructed, and no practitioner or published standard was consulted.

## The Architect's expectation

The Architect expected that existing capabilities may align with the intended architecture more closely than first appears. The evidence supports this, with limits.

One report reads Core as already keeping six pairs of lifetimes apart: contribution from environment, evidence from environment, approval from integration, terminality from acceptability, claiming from workspace creation, and retention from removal. In #8009, the review found that `accept` already computes a judgement about whether lanes remain for `consolidate` to land, and uses it only to word its instructions. That fits "an existing judgement not exposed" better than "a missing fact", though neither reading is established.

How firmly: this holds within Core at the baseline, for Git-hosted Missions, by reading the code and not by running it. One decision record behind it carries a Superseded header, with a note that its core decision remains in force. The coupling of acceptance to lane removal is still current for approved lanes. Core's own recovery assessment marks several of these mechanisms for removal or replacement. Whether any of this is adequate is the Architect's judgement, not the researchers'.

## The question the research hands back

**Is continued need a domain concern, or an artefact of how one Git-hosted realisation stores evidence?**

The evidence raises this and cannot answer it. In #7931, what was still needed was a Git branch in its role as evidence, and the things that needed it were operations of one tool. The Architect's own supporting material warns: "We must not accidentally design a distributed worktree manager and call it a domain architecture".

The ownership-boundary and writer-race incidents stand beside this question. Separating lifetimes would not have prevented either. A design tested only against the removal incidents would be tested against one family of three.

## Limits

- **Read, mostly not run.** Two reports ran a few tests and two probes. The others ran nothing.
- **Nothing is released.** Every fix is on `main` only.
- **One implementation, one provider.** Every observed guarantee comes from Core on Git.
- **Summarised pages.** Issue and pull-request pages were read through a summarising tool and could not be quoted or checked.
- **Shallow history.** The checkout held 400 commits over sixteen days.
- **Relayed material.** Findings from a separate, unpublished investigation reached the dossier only as its writer's paraphrase. No reader can check them, and their counts were not recounted.
- **Leads were given.** The coordinator told a researcher where to look for "D1", "D2" and #8009. They were verified, not found unprompted.
- **Researchers were not independent of each other.** Agreement among them is weaker than it looks.
- **Gaps against the commission.** Nothing on commissioning. No evidence on fulfilment. Recovery is thin.

The commission's own criterion applies: "An explicitly documented uncertainty is preferable to an unsupported architectural decision".

## What you can do next

The commission sets the order: "Research first. Architectural formalisation follows review of the findings". The synthesis recommends verification first, then questions for the Architect. It proposes no design.

**Verification that would settle open facts**

1. Run the #8009 sequence at the baseline, after checking the condition it depends on.
2. Recount the relayed fix chains over the full history and classify each one.
3. Give "D1" and "D2" a second fixture each, and establish whether the stranded "D2" commit is still reachable.
4. Reproduce #8010 and #8011, or show they cannot be reached.
5. Test whether landing one Mission can still change another Mission's planning files. Run the tests of the #7887, #7929 and #7930 fixes.
6. Run the tests of the #7940 fix.
7. Run what was only read, including the nightly end-to-end test for #7931.
8. Check the non-software scenarios against a real case each.

**Questions for the Architect**

1. Is continued need a concern of the domain?
2. Is an ownership boundary between undertakings a concern of the domain?
3. Are concurrent writers to a shared record during integration a concern of the domain?
4. Which implied guarantees are intended, and which stated non-guarantees are acceptable?
5. What does "dependency" mean on Wayfinder's pages: ordering, need for availability, need for validity, or all three?
6. Are the five things, or roles? What is selection?
7. Is a recovery statement a guarantee that someone answers for?
8. Is integration an interaction between domains at all?
9. Is Core's proposed, not accepted, amendment of 2026-11-06 on checkouts and lane branches to be treated as direction?
10. What did the commission mean by "subsequent operational qualification" and "the relevant Legacy workflow"?
11. Should "acceptance" be kept for one of its two directions?

The synthesis also lists what should not be formalised yet. That list includes the five-thing model as it stands, continued need as a domain concern with an owner, the treadmill as a causal model, and any guarantee that is specific to Git.

## About this write-up

This write-up is based on the research dossier at `docs/research/independent-lives/` in the Wayfinder repository, chiefly its synthesis as revised after the adversarial review, and on the commission and supporting material in `docs/context/`. The dossier reached the repository through pull request [open-kitty/wayfinder#8](https://github.com/open-kitty/wayfinder/pull/8). Merging is not approval; the status above still holds. It adds no finding of its own; where it and the synthesis differ, the synthesis prevails.

The research was commissioned by the Architect, carried out by agent researchers coordinated by an agent session, and reviewed by a separate agent reviewer. The dossier calls that review independent; how independent an agent review run in the same programme is was not assessed (compare the Crime Scene synthesis, section 7.6). This write-up was written by an agent under the Spec Kitty "comms-cleo" writing profile, at the Architect's request, for three of Wayfinder's reader personas: the Architect (reader), the Kitty Maintainer and, in its first section, the Innocent Bystander. Neither the research nor this write-up has been reviewed or approved by the Architect.
