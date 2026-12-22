---
okf_version: "0.2"
title: "Operation Crossroads, evidence: interim findings of 21 December"
description: "The interim status the Operator asked for mid-way, before the advocates reported and before any comparison was written. Kept as sent. Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, crossroads, status, interim]
related:
  - research/operation-crossroads-2026-12
---

> [!NOTE]
> **An interim status, kept as sent.** The Operator asked the research session for its
> findings so far on 21 December 2026 at about 22:25 UTC. A delegate compiled this from the
> session's records; the lead read it and corrected two details. It addresses the Operator
> as "you". It was written before either advocate reported and before any comparison
> existed, so its "provisional leaning" is the lead's leaning at that moment, not a
> recommendation. Where the finished record differs, the finished record prevails.

# Operation Crossroads: interim findings, 21 December 2026, 22:30 UTC

## Where the work stands

The evidence is gathered; the comparison is not written. The needs yardstick, four code traces of the merged Core, four experiments and a re-run of the consumer journeys are done. Two advocates, one for adapting Core and one for selective reconstruction, are running now on that evidence. Then come the comparison, an opposed review, scrutiny, an editorial pass, a draft Wayfinder pull request and a debrief. The commission extension (qualifying the latest Core, Charter and Open Packs together) is planned and on hold until Core pull request 8406 and the requirement-kinds work (issue 8389) land. **Nothing currently needs you.**

"The merged Core" means Core `main` at `e7ad884e`, after Saving Grace (pull request 8393). The record so far is on the pushed branch `research/operation-crossroads`, at `c697a1e`; the records of the adaptation and verification experiments are not on it yet.

## Findings so far

Each finding ends with its basis. "Lead's run" means the session lead ran it. "Delegate's run" and "delegate's reading" mean a delegate ran it, or only read the code.

**1. Core now takes definitions only from outside, but executes little of them.** It refuses by name what it does not execute, and records a copy with the Mission. What it executes is a list of steps with their prompts and files. It executes no supplied lifecycle, guard or completion condition. (Delegates' runs; lead's runs for supply and refusal.)

**2. Behaviour that depended on the Mission Type's id now depends on step names.**
- Nineteen step names carry built-in checks; eleven of them simply require one fixed file. (Delegate's reading, confirmed in the code.)
- A Mission without work packages is refused at acceptance unless a step is named `review`. Nobody has yet shown one accepted. (Delegates' runs.)
- A type with a step named `publish` or `design` cannot finish unless its definition declares the built-in file. Writing the file anyway does not help. (`publish`: lead's run; `design`: delegate's run.)

This follows your answer of 20 December to Saving Grace's coordinating session, "Key guards on step ids", whose notes state the consequence that any definition with a step named `validate`, `publish`, `audit` or `design` gets that step's check. The notes do not mention that the check can be impossible to satisfy. Keystone D8 says Core "must not infer undertaking semantics from hard-coded Mission Type, step or state identifiers".

**3. The merged Core refuses five of the six Mission Types in Open Packs v0.3.0.** The only cause is the field `requirement_kinds`. Pull request 8406 fixes it, by its own session's account. (Lead's run for `software-dev`; delegate's run for all six.)

**4. The recorded definition is not protected against change.** Core records a digest and never compares it again. A hand edit to a recorded prompt, and a cleared `blocking` flag, took effect with no refusal or warning. Git still shows the edit. (Lead's run.)

**5. A Mission without work packages loses its position outside its own clone.** Step position lives in a git-ignored directory. A fresh clone, and so a new cloud session, answers `not_started` and issues the first step again without warning. No committed work was lost. The session told the dispatcher that this does not make dogfooding unsafe. Missions with work packages keep their state in the committed log. (Lead's run.)

**6. The work-package machinery is RC9's, almost unchanged, with its strengths and its faults.**
- *Strengths:* one write lock per Mission; consolidation that refuses before changing and verifies before deleting; recovery after interruption. (Delegates' runs.)
- *Faults:* the way round the dependency check through `blocked` still works (Core issue 8382). On a Mission using one shared checkout, `done` can be reached unforced with nothing landed. A landing made outside the tool cannot be recorded truthfully. (Delegates' runs.)

**7. Core and Events are entangled through the reading of state, not through permission.** Core decides each move and writes the record itself; no Events service is bound. Core then reads its state back through Events' fold, and both hold the same eleven state names. (Delegate's reading and runs.)
- Core refuses a new state before Events sees it, so changing Events alone would not enable one.
- Events' own legality check does not accept 7,458 of 32,107 recorded moves, mostly because the evidence names no repository. All 863 logs still fold. Core uses that check only to mark moves as `force`, so `force` is not reliable evidence of an override.
- One hand-added row with an unknown state makes a whole Mission unreadable to nearly every command.

**8. Core's tests are worth more as knowledge than as code.** In the verification experiment (X-D), 90 of 24,003 test functions were sampled and classified by one reader. (Delegate's run and reading.)

| Of 90 sampled tests | Count |
|---|---|
| Transfer to a successor with fixture changes only | 11 |
| Assert something worth keeping, but must be rewritten | 37 |
| Do not transfer | 42 |

The best asset found is a set of 72 plain-language scenarios outside the sample. The ledger of removed tests has 1,973 records, but only 51 use the words guarantee, consumer and consequence together, so it is an index, not a specification.

## The two paired experiments

Both had a two-hour budget and the same three definitions: software delivery as the control, architectural research, and retirement. Both were run by delegates. The lead repeated the adaptation journey, and the reconstruction's phase 1 checks and import measurements, with the same results.

| | Adaptation (X-A) | Selective reconstruction (X-B) |
|---|---|---|
| **Question** | Can Core's work-package lifecycle come from a definition? | How small is a generic executor, and can it reuse Core's parts? |
| **What ran** | Research and retirement lifecycles, through Core's own move command | All three definitions, to their own outcomes |
| **Size of change** | 20 edits in 11 files, plus one new module of 265 lines | About 1,100 lines of new executor |
| **Time used** | 79 minutes; first full lifecycle after 17 | About 52 minutes |
| **Main limit** | None of 835 places keyed on fixed names was removed. Board, progress, acceptance, review and consolidation still decide by state name | A scratch executor with scripted performers. No concurrency, real workspaces, upgrade or Charter consultation |
| **Special condition** | Events' closed state lists had to be patched in memory, and one gate disabled | An operator had to accept two prose keys before the control would run |
| **Result against its criteria** | Inconclusive, with one "refutes" clause met: the loop itself encodes the software-delivery sequence | Not confirmed as written; confirmed if the import condition is read by its purpose |

X-A's author does not count the result as an adaptation, but as "a parallel path". The 835 is a count of references, not of work; how many a supplied lifecycle would actually reach was not measured.

On reuse, X-B found Core's locked append usable as it is (8 modules), though Core has marked it for deletion. Other parts work behind small adapters, but importing anything from Core's status or core packages brings about 160 modules and 58,000 lines. Dependency readiness, the state fold and the guard decisions carry only Core's own lifecycle, so they transfer as tests and knowledge.

**Both experiments point to three obstacles that belong to neither option:**
1. Released Events refuses open state names wherever it durably records a state. (Shown directly by the Events experiment, X-C.)
2. Charter's contract has no field that binds a lifecycle to a Mission Type.
3. Software delivery, written as a definition, is incomplete. When X-A made Core read its own lifecycle from that definition, 50 tests failed, and 46 of them protect guarantees that the definition omits or states differently.

**A caution on the criteria.** In three of the four experiments (X-A, X-B and X-C) the lead's success criteria were badly posed or badly handed over. Each result is reported against the criteria as written, with the other reading alongside.

## The lead's provisional leaning

*Written before either advocate reported. It is not a conclusion or a recommendation, and it is held with moderate firmness.*

The lead leans towards a third arrangement. The incumbent stays as the software-delivery executor and is changed as little as possible. A small definition-driven executor is introduced beside it, over recovered low-level parts, and proves itself on work the incumbent cannot run, such as research and retirement. Only then would moving software delivery onto it be considered.

Where the lead expects to be wrong:
- **Novelty.** A scratch executor that handles simple paths says little about its second year.
- **The cost of two executors.** That means two status stores, two boards and two machine interfaces.
- **The 835 places.** Many may be easy to change.
- **Continuity.** 97.3% of recorded Missions are software delivery. If it never moves, D8 stays unmet for nearly all real use.
- **Authority.** Whether a second component still counts as "Core" under D8 is for the Architect.

## Corrections to the session's own earlier reports

| Earlier statement | Correction |
|---|---|
| The Orchestrator is refused at acceptance for two causes, one being that it never moves work to `approved` | There is one cause: a single identity is recorded for implementer and reviewer. The wrong cause also appears in four of Core's merged guides |
| The Orchestrator recovers its interrupted reviews on restart | It does not. Core returns `last_actor: null`, the field that recovery relies on |
| `upgrade --dry-run` says nothing about Missions under way | It does announce that a real upgrade will stop for them |
| 126 files differ between RC9 and Core before Saving Grace | The number is 132 |
| The text of the "Key guards on step ids" ruling could not be found | It is recorded in Saving Grace's own Mission folder, in work package WP07. The drafted pages still need this correction |

The first and third errors were relayed before anyone had checked them against the primary evidence. A delegate returning to that evidence found each mistake.

## What needs a decision, and what does not

**From you: nothing now.** You may rule otherwise on one working assumption: the qualification will not wait for Charter's next two changes (S1, ordinary registration of the built-in pack, and S2, composition without levels) unless they have landed when it starts.

**For the Architect, with the final report:**
- How "Key guards on step ids" stands against D8. The ruling is dated 20 December, in Saving Grace's coordinating session. Its notes accept that any step named `validate`, `publish`, `audit` or `design` inherits a check. They do not mention that such a Mission can become impossible to finish.
- Who owns step position: the undertaking, each unit of work, or both (unresolved requirement U-1).
- Whether confidentiality belongs on the yardstick. Core tests that personal data stays out of the log; the yardstick names no such guarantee.
- The Orchestrator's future role. Core's guide now calls it experimental and not a supported route for 4.0.0.

**Already in hand:** the Core triage session has the evidence for the issues it is filing. By your instruction, no fixes are commissioned and nothing becomes an RC10 prerequisite automatically.
