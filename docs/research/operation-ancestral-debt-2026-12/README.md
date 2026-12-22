---
okf_version: "0.2"
title: Operation Ancestral Debt, December 2026
description: "How the governance implementation removed from Core by Saving Grace came to exist, grow and persist: census, chronology, seven chains, candidate explanations. Evidence and advice."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Hub
tags: [research, ancestral-debt, core, genealogy, governance, assurance, saving-grace]
related:
  - research
  - research/operation-ancestral-debt-2026-12/census
  - research/operation-ancestral-debt-2026-12/chronology
  - research/operation-ancestral-debt-2026-12/chains
  - research/operation-ancestral-debt-2026-12/explanations
  - research/operation-ancestral-debt-2026-12/commission
  - research/common-ground
  - research/governance-responsibility-transfer-2026-12
  - plans/research-programme
  - adr/0007-core-executes-work-and-consumes-established-governance
audience:
  - profile: architect
    guidance_text: Which parts of the commission's question the evidence supports, how the removed code came to exist and persist, an opposed reading kept beside the account, and the questions left to you.
  - profile: kitty-maintainer
    guidance_text: A history to reason from when retiring, gating or generalising. It asks for no new practice and blocks nothing.
  - profile: software-engineer
    guidance_text: Worked cases of reasonable choices becoming costly to change. Evidence, not rules.
---

# Operation Ancestral Debt, December 2026

*Research evidence and advice, 22 December 2026. Not architecture, not
guidance and not a decision. One research session, working as a governed Op
on the released Spec Kitty 4.0.0rc9, commissioned by the Operator as relayed
through the dispatcher of the lab of [the Architect's delegate], with
delegates and reviewers it started. They were separate from it but not independent of it (same
dispatcher's commission, same harness, same model family). Core was read
from its history and through the GitHub API. Nothing in Core was run or
changed.*

**Question.** On 21 December 2026 Operation Saving Grace removed Core's
incumbent governance implementation, its supporting machinery and most of
its verification footprint (Core pull request 8393). How did that
implementation become so extensive, persistent and difficult to retire, and
what can be learned from its genealogy?
([Commission, as relayed](./commission.md).)

The commission's own caution governs the reading: this is an inquiry into
collective engineering arrangements and decisions. "It is not an exercise in
assigning blame."

An earlier undertaking, Operation Excavation, had the purpose of
reconstructing "intent, responsibility migration and complexity genealogy";
no report of it has been located
([research programme](../../plans/research-programme.md#operation-excavation)).
This body bears on that question for what Saving Grace removed, and no
further.

## Findings in brief

Findings 1 to 4 are observations. Findings 5 to 8 are candidate
explanations of parts of the history, each with a competitor on the
[explanations](./explanations.md) page. Finding 9 is an opposed reading that
the evidence does not exclude.

1. **The removal, measured.** 448,325 fewer lines between base `eacde182`
   and result `e7ad884e`, landed as a rebase of 81 commits and not as a
   merge commit. About two thirds of what went was tests; production Python
   was under a third. Of the 73,961 lines added, 5,381 are production code
   and most of the rest are records, baselines and fixtures. 101 files moved
   and were not removed ([census](./census.md)).
2. **The question's premises hold unequally.** *Extensive:* the governance
   packages were a fifth of Core's source a week after they were introduced
   and a fifth at the end; after May 2026 they grew at the rate of
   everything around them, and why Core grew at that rate was not studied.
   *Persistent:* true of three parts, not of the largest. *Difficult to
   retire:* not established; the removal took about three and a half days,
   at test and gate proportions slightly below the tree's average
   ([explanations](./explanations.md#the-questions-three-premises)).
3. **It began as a file and a prompt.** Until 22 February 2026 governance in
   Core was a Markdown document an agent filled in, and a Mission record
   said it "should never be a requirement". In one day it became compiled
   state inside the command line, under a stated preference for the
   "local-first and repository-native". For eight months that code was the
   only way to meet recorded needs ([chronology](./chronology.md)).
4. **Three long tails.** A glossary pipeline that never had a production
   caller was called "provably dead" by accepted decision in July, repaired
   in November and deleted in December. A one-off graph generator of April
   was four times its size in December. The bundled Mission Type tree
   "should eventually be deleted" from July. The largest part, the Python
   charter package, was different: it stopped growing after a ruling of
   3 November and was deleted within days of its replacement being usable
   ([chains 1, 2, 5, 6](./chains.md)).
5. **Candidate: those three retirements were decided without an ending
   condition.** In a comparison case, a stated upgrade floor preceded the
   same-day retirement of 102 migrations
   ([chain 7](./chains.md#7-a-retirement-with-a-stated-ending-condition)).
6. **Candidate: some gates were tied to counts and lists that any deletion
   moves.** Of the 81 landed commits, 37 are upkeep of gates, tests, records
   and continuous integration. This is a cost; it was not an exceptional one
   ([chain 3](./chains.md#3-the-assurance-footprint)).
7. **Candidate: the code moved each time the ruling on its home changed.**
   Eleven physical moves in seven months, against nine dated records on
   where the code should live; about 39% of the raw churn on those paths was
   lines moved untouched
   ([chain 2](./chains.md#2-relocation-compatibility-and-the-reference-graph)).
8. **The example the commission names.** The floor of 156 that failed at 152
   had been set to the measured count by the removal itself a day and a half
   earlier, was false within the hour, and was replaced 22 minutes after its
   first failure. It retained nothing. A first reading of it as a lesson
   that failed to spread was withdrawn after review
   ([chain 4](./chains.md#4-the-count-floor)).
9. **An opposed reading.** The opposed reviewer holds that this is "a
   history of strategy and rate, not of accreted liability": a product
   direction pursued at very high throughput, with the ruling on where the
   code should live changing often and the code following each time. The
   evidence does not exclude it, and it is kept beside the account
   ([explanations](./explanations.md#an-opposed-reading)).
10. **The hypotheses did not all hold, and much was right.** "Compensation
    instead of a fix" is contradicted in its simple form. 82% of the gate
    files were kept, and the first full run of the gates on the pull request
    was followed by fixes to real violations in the removal's own code. Corrections were made by recorded ruling at least five times
    before the removal
    ([explanations](./explanations.md#the-six-hypotheses)).

## The pages

| Page | What it holds |
|---|---|
| [Census](./census.md) | The verified baseline; gross, net and relocated; thirteen categories; what the categories hide |
| [Chronology](./chronology.md) | One timeline of packages, rules, decisions and repositories; size and share over time; what the code did after each decision; what survived; the records cited |
| [Seven chains](./chains.md) | The lineage; relocation and the reference graph; the assurance footprint; the count floor; Mission Types; the glossary; a comparison retirement |
| [Explanations](./explanations.md) | The three premises and six hypotheses tested; six candidate explanations with competitors; an opposed reading; counterexamples; proposals; relation to existing research |
| [Commission](./commission.md) | The Operator's instructions and the commission, as relayed |
| [Evidence](./evidence/README.md) | Delegates' reports and reviews as returned, their brief, the data and the commands |

## Words used here

- **The base** and **the result**: Core at `eacde182`, the commit before the
  removal, and at `e7ad884e`, the last commit of it.
- **Gate**: a test that fails the build when a structural rule is broken.
  **Ratchet**: a gate that compares against a stored number or list meant to
  move one way only. **Floor**: a minimum count a gate asserts. **Re-pin**:
  to edit that stored number by hand.
- **Lane**: the branch a Mission's work is done on.
- **Shim**: a module kept so that an old import path still works. **Seam**:
  the one module through which other code is meant to reach a package.
- **The lineage**: the constitution, doctrine and charter packages, taken
  together across their renames.
- **Mission Type**, **Mission**, **Op**, **Charter Pack**: as in the
  [glossary](../../context/glossary.md).

**Labels.** The pages keep five kinds of statement apart, as the commission
asks: observed facts (**[Observed]**: read in an artefact, not run),
historical evidence (**[Record]**: what a record of the time says),
candidate explanations (**[Candidate]**), decisions (**[Decision]**, with
the role the record names) and what could have been done instead (**In
hindsight**; **Proposals** on the explanations page). The delegates' reports
use longer forms of the same labels.

## Questions for the Architect

None blocks anything.

1. **The real subject.** *Answered, as relayed: "Not now".* The opposed
   review holds that the package was not unusual and that the subject worth
   study is Core's norm and rate: 2.7 lines of test for each line of source,
   278 gate files, commits rising sixfold in six months. This research did
   not study it. The dispatcher relays the Operator's answer of 22 December:
   it stays an open question for later, after Operation Crossroads and the
   undertaking that follows it. It is recorded here so that it is not lost,
   and nothing is commissioned.
2. **A term.** *Answered.* The commission lists "Assurance-Induced
   Retention" among Common Ground phenomena, and it was not in Wayfinder.
   The Operator asked for a catalogue entry, as relayed by the dispatcher on
   22 December. It is added as
   [CG-MEC-019](../common-ground/mechanisms-and-models.md#cg-mec-019-assurance-induced-retention),
   a hypothesis: the ask preceded the opposed review, after which nothing
   here shows retention caused by assurance, and the entry carries that
   counter-evidence. Shown that counter-evidence, the Operator's relayed
   answer was "Add it anyway", as a candidate, which is how it stands.
3. **The catalogue.** *Answered, as relayed: "Yes, small follow-up PR".*
   Should this history be entered as evidence on the existing Common Ground
   entries it bears on ([list](./explanations.md#proposals))? Done after this
   body landed, as a separate small change
   ([changelog](../../changelog/2026-12-22-ancestral-debt-follow-up.md)):
   each of the five entries carries a paragraph of later evidence with what
   counts against it.
4. **Two guarantees.** *Answered, as relayed.* Two deleted behavioural
   gates held guarantees that were not looked for in Charter. The dispatcher
   relays that the Operator asked for a question to be filed with Charter,
   and that it is `open-kitty/spec-kitty-charter` issue 847.

## How the work was done and checked

- **Recovery first.** Before new research, three delegates recovered what
  Wayfinder's research and Core's own records already establish: the removal
  was feasible, what pinned the package was measured, sizes by release were
  known, and the rules that generate gates were dated. No earlier body
  traced the history of the removed packages; one says of it "How it came to
  be so was not read".
- **Baseline and census** were measured by the research session.
- **Five chains** were traced by delegates against one written
  [brief](./evidence/brief.md), each with a task of its own; two (the count
  floor and the comparison retirement) by the session. The session read each
  report in full and condensed it; the reports are kept
  [as returned](./evidence/README.md).
- **One throwaway script** was written to classify changed paths into the
  census categories ([classify.py](./evidence/classify.py)). The commission
  says not to "build research-specific software" unless authorised; whether
  a counting script of 51 lines is that is for the Operator. As kept, it
  documents the categories; it does not run without the session's working
  files.
- **Coordination.** Operation Clockwork's follow-up, a parallel session,
  investigates the execution arrangements that survive
  ([its record](../operation-clockwork-follow-up-2026-12/README.md)). This body stops at the removal, handed over the
  residues it met, and answered five history questions that record asked
  ([evidence](./evidence/boundary-questions.md)). It reconciles with
  Operation Shattered Glass by supplying history and reopening nothing.

### Independence of the reviews

Four reviewers read the first draft. All were started by the research
session, on the same harness and model family, each with a written task of
its own and without the session's context or conclusions. They could read
the draft, the delegates' reports and the repositories. That is a
structured self-check, not independent review, and none of it is
independent corroboration of the chains.

| Reviewer | Task | Result |
|---|---|---|
| Opposed | Argue against the account as hard as the evidence allows | 22 findings, 6 of them blocking. The account's headline was rewritten as a result: "extensive" and "difficult to retire" are no longer explained as particular to this package, one explanation was withdrawn, the count floor's reading was corrected, and the reviewer's own account and dissent are kept |
| Verifier, census and chronology | Re-derive every checkable claim from the repositories | 146 claims: 117 confirmed, 3 wrong, 19 imprecise, 7 not verifiable. All corrected |
| Verifier, chains and explanations | Check every quotation and figure against its source | About 271 items checked across the first draft and the rewrite: 18 problems in the draft and 5 in the rewrite, all corrected. About 35 claims were not checked and rest on the delegates' reports |
| Standing and attribution | Check against Wayfinder's ways of working and the commission's boundaries | No personal name found. 3 blocking findings (one role label covering two holders; descriptions over length; this section missing) and 12 material, among them unlabelled causes and lessons phrased as rules. All addressed |

Each review is kept [as returned](./evidence/reviews.md), with the
disposition of every finding and the opposed reviewer's dissent in full. The
rewrite that followed was re-checked for quotations and figures by the
second verifier on the chains and explanations pages only; its reasoning
and the other pages have had no second reader.

## Limits

- **A genealogy shows sequence and stated reasons, not cause.**
- **A sample, not a random one.** Seven chains chosen for consequence and
  traceability. A random draw of ten removed files by the opposed reviewer
  read as ordinary feature code. Core's records are unusually candid about
  their own liabilities, which favours what is well recorded.
- **Read, not run.** No test was executed and no behaviour observed.
- **Commit identity is not authorship.** No finding rests on who committed,
  and none is about a person. Roles are those the cited record names, and
  Core's records name very few holders of them.
- **Counts are of different populations** and are not to be added or
  compared across tables. Deleted lines measure removal, not benefit.
- **Not studied**: Core's overall rate of growth; product direction and the
  hosted service several needs were written for; who used the removed
  commands; the benefit of the gates; the content of the Charter service;
  most pull request reviews; the planning records of the deciding authority
  outside the repositories.
- **Dated.** As of 22 December 2026, at the revisions in
  [reproduction](./evidence/reproduction.md).

## Boundaries

This research blocks nothing: not the next Charter candidate, Core's release
qualification, lifecycle provision or the recovery of the ecosystem. It adds
no release prerequisite, practice, detector or enforcement, and commissions
no implementation. Its proposals are proposals. The authored governance
material itself is left to the separate inquiry the commission names.
