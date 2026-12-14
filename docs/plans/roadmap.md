---
title: Roadmap
description: "The order of work towards integrating Charter, reconciled on 14 December 2026: direction, current reality, obligations, improvements, open decisions and the next increment."
doc_status: draft
updated: 2026-12-14T00:00:00Z
type: Plan
kind: Planning
tags: [roadmap, strategic-direction, charter, integration]
sidebar:
  order: 1
related:
  - plans/strategic-direction
  - plans/charter-integration-dependencies
  - plans/composition-experiment
  - plans/architectural-elaboration
  - plans/discussion-agenda
  - plans/open-decisions
  - ref: context/inception-dossier
    note: Section 10 holds the earlier provisional sequence.
  - context/architect-direction-2026-12-01-ecosystem-composition
  - context/architect-direction-2026-12-01-coherence
  - context/architect-interview-2026-12-01
  - context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys
  - context/design-debrief-2026-12-12-capability-before-integration
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
---

# Roadmap

*Plan.*

The roadmap shows the order in which work builds on earlier work. It
carries no dates. Each component plans and tracks its own work; this page
names that work and says what Wayfinder contributes.

It was reconciled on 14 December 2026 with what was merged in Core and
Charter in the three days before, and with six recommendations from the
Architect's delegate, which the Architect ruled on the same day. Seven
things are kept apart below, because they have different standing: what
is established, what exists, what an integration must do, what is worth
doing anyway, what is undecided, what is obsolete, and what comes next.

> [!IMPORTANT]
> **The integration undertaking is commissioned.** **Decided**
> ([rulings of 14 December 2026](../context/architect-rulings-2026-12-14-roadmap-and-integration.md), R-2): "The 12 December
> instruction not to commission Core integration yet is superseded.
> Commission the integration undertaking now under Charter epic #768."
> The earlier instruction is in the
> [revised rulings of 12 December](../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md#9-governing-purpose)
> and is kept there as history. All six recommendations were accepted,
> three of them "in direction" or "in principle"; the
> [table below](#the-six-rulings) says which. With them: "The Legacy
> release undertaking remains independent. Events integration remains
> deferred." "No publication authority is implied."

## How to read the standing of a statement

| Mark | Means |
|---|---|
| **Decided** | The Architect's direction or ruling, with its source record. For the rulings of 14 December, used only where the record rules without a qualifier, as R-2's supersession of the instruction of 12 December |
| **Accepted** | The Architect's [rulings of 14 December 2026](../context/architect-rulings-2026-12-14-roadmap-and-integration.md), with the qualifier used there: accepted, accepted in direction, or accepted in principle |
| *Dispatch* | Detail from the delegate's dispatch of 14 December, "From reconnaissance to realisation", that the rulings accept but do not restate. As summarised to the session that prepared this page; the dispatch is not in this repository |
| *Observed* | From the [direction check of 14 December](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/direction-check-2026-12-14.md) at Core `4b9b2852379b` and Charter `b03865580a35`. It read source and ran nothing; most of its reading was by two sub-readers |
| *Triage* | From two triage debriefs of 14 December (49 Core issues, 116 Charter issues), relayed to this session and not held in this repository. Their stated limits: Core issues were not readable by the Charter triager; long issue bodies were skimmed; most per-issue verdicts came from sub-readers |
| **Candidate** | A reading by the session that prepared this page |

## 1. Established direction

Each is **Decided**, by the record named.

- **Core adapts to the intended Charter contract**; for Events only once
  that contract is sufficiently described
  ([ADR-0004](../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md),
  [ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md)).
- **Charter is a deterministic service, deployed independently**; the
  deployer decides how it runs
  ([direction of 12 December](../context/architect-direction-2026-12-12-sense-making-and-charter-boundary.md)).
  "Charter itself does not require an LLM. Its consumers are not subject
  to that restriction"
  ([clarification](../context/architect-clarification-2026-12-12-ai-assisted-establishment.md#1-immediate-correction-of-interpretation)).
- **Independent utility and optional composition are success criteria**
  ([revised rulings, section 9](../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md#9-governing-purpose)).
- **Capability before integration**, while Charter is unwired; no
  compatibility between candidates is owed yet
  ([debrief of 12 December](../context/design-debrief-2026-12-12-capability-before-integration.md),
  direction as relayed).
- **The proxy and shadow approach is retired as the target.** "This does
  not prohibit justified temporary transition mechanisms"
  ([revised rulings, E7-D4](../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md#6-integration-preparation)).
- **Five conditions on a first automated integration:** Charter keeps
  authority over resolution; the coordinating capability does not
  reproduce it; fewer competing authorities, not more; provenance and
  failure behaviour understood; no speculative infrastructure
  ([strategic direction](./strategic-direction.md#conditions-for-the-first-automated-integration)).
- **The Legacy release line is a separate undertaking.** No additional
  service integration is introduced into it
  ([strategic direction](./strategic-direction.md#the-legacy-release)).
- **The Charter integration undertaking is commissioned**, under Charter
  epic 768, superseding the instruction of 12 December
  ([rulings of 14 December](../context/architect-rulings-2026-12-14-roadmap-and-integration.md), R-2). "This does not waive the
  compatibility obligation. The authoritative responsibility transfer
  must rely on a suitable established contract and qualified baseline."
  "No publication authority is implied."
- **Events integration remains deferred** (same rulings, the follow-up
  on R-2).
- **The Legacy release and the successor integration are distinct
  undertakings.** Core's re-scoped release gate is ratified; "Qualified
  discretionary contributions may continue without becoming mandatory
  release prerequisites" (same rulings, R-1).
- **The initial consumer is the Core command line**, "beginning with a
  coherent authoritative offering-read capability" (same rulings, R-3).
  This answers [D-14](./open-decisions.md#left-to-solution-design) for
  the initial integration; the first dedicated non-software consumer
  stays open.

## 2. Where things stand

*Observed*, by the direction check, unless marked.

| | Core | Charter |
|---|---|---|
| Calls to the Charter service | None | — |
| Governance resolution | Its own Python charter, 77,521 lines; 574 import lines from it in 132 files | The service, with a contract that changed 22 times in the window, 11 of them breaking |
| The cleanest seam | The offering is read-only behind one module, `charter.offering.api`, and the charter package imports nothing above it | A generated Python client, checked against the built service |
| Release | A re-scoped gate (Core pull request 8039): nothing that needs Charter or Events integration gates 4.0.0. Ratified on 14 December | No service release since rc.3 |
| Rule on staging | "No new compatibility shims; callers migrate in one change" (Core pull request 8086) | No compatibility between candidates while unwired |

**Responsibilities transferred from Core to Charter in the window: none.**
The two advanced in parallel. Charter gained capability, among it
applicable environments, scoped tokens, closure-scoped collisions and a
quickstart. Core removed liabilities and repaired its own landing and
upgrade paths.

**What stood in the way was small and mostly not code** (*Observed*, the
check's own summary): no named baseline; no integration undertaking with
an owner; and three descriptions of the plan that disagreed (section 6).
The second is now answered by the rulings, and the Charter tracker has
been restructured to match (section 6). The baseline is still to be
selected.

**One defect that bears on what is delivered today** (*Triage*, with the
location *Observed*): Core's `charter context` keeps the first eight
policy bullets and silently drops the rest (Core issue 7908, now P0).

## 3. Obligations of an integration

What an integration increment must do to count. **Accepted** (R-3), and
**accepted in direction** (R-4), unless marked.

**An increment is done when:**

- the capability takes its authoritative information from Charter;
- its callers have migrated;
- the mechanisms it supersedes are retired;
- its guarantees are preserved;
- unavailability and failure are communicated intelligibly.

In the ruling's words: "Transfer the responsibility and its callers.
Retire superseded mechanisms. Preserve relevant guarantees and
intelligible failure behaviour." "Do not introduce a permanent shadow,
competing authority or speculative integration framework." *Dispatch:* "A successful service
call alone doesn't count", and no permanent fallback in Python or routing
proxy. This agrees with the retired proxy and shadow target and with
Core's own rule against new shims (*Observed*).
*Candidate:* whether any "justified temporary transition mechanism", which
the ruling permits, is wanted for an increment is said per increment and
not assumed.

**The baseline** (**accepted in direction**, R-4): "Select an
identifiable, reproducible baseline and matching contract, client,
service and intellectual material." "No particular release number is
inherently required. Exact baseline selection and publication remain
separately decidable." *Dispatch:* it also names the Core revision, and
is qualified for the capabilities consumed.

**Before the compatibility commitment, the consequential contract changes
are settled** ("Resolve consequential changes before making the
relevant compatibility commitment", R-4). "Preparation, contract refinement,
baseline selection and implementation planning may proceed before the
compatibility commitment" (R-2). *Dispatch*, for which changes: the
deployment assumptions of Charter issue 127 (the
per-worktree headers and the pack-only fingerprint, *Triage*), the start
interface and token naming, and rulings on Charter issues 130, 133 and
724. The commitment covers "the intended guarantees of the consumed
contract, not incidental behaviour".

**A guarantee to preserve** (**Candidate**, from Core issue 7908): the
consumer delivers the complete context, or marks it explicitly incomplete.
It becomes an acceptance check of the consultation increment.

**Freeze obligations, not opportunities** (*Dispatch*; **accepted** with
R-1). Qualification attaches to the selected baseline. Being eligible to
integrate does not make a contribution a prerequisite, and an open issue,
a design question or a better model may land before, during or after an
increment without becoming a condition of it.

## 4. Worth doing on their own

None of these is a condition of integration. Each stands on its merits.

| Improvement | Where | Standing |
|---|---|---|
| Fix the truncated context (Core issue 7908) for today's users | Core | *Triage:* P0 |
| The loopback guard and the per-activation "not found" of Charter issue 127 | Charter | *Triage:* improvement |
| A next release candidate of the service | Charter | *Triage:* an improvement to start; needed for the commitment |
| Tag protection (Charter issue 196) and the schema canon (issues 178, 761, 763, 417, 433) | Charter | *Triage:* improvement |
| The remaining work of Core's release line | Core | Independent: neither side waits on the other |
| The domain refinement of section 5 | Wayfinder, Charter | "Only decisions materially affecting the capability being integrated need precede that increment" (**accepted in direction**, R-6) |
| The [manual composition experiment](./composition-experiment.md) | Wayfinder | Not displaced. Charter's own demonstrations on real content are evidence towards it (*Observed*) |

## 5. Undecided

Semantic questions that an integration will meet. None blocks the first
increment; two are needed by a later one.

| Question | Needed by | Where it is held |
|---|---|---|
| **Who owns project-specific intellectual material, and who provisions it?** **Accepted in principle** (R-5): "Distinguish intellectual ownership, provisioning, registration, consumer selection and authoritative governance resolution. Specific ownership decisions remain open for the domain-model discussion." *Dispatch:* Core may scaffold project assets without owning their meaning or adoption; Charter must be able to consume properly authored project material; do not assume Charter owns project-pack generation because of Charter issue 452 | The establishment and activation increment, where Charter issue 452 is now placed | The domain-model discussion |
| **Whose is the order in which an asset is selected?** Open under the same ruling (R-5). *Dispatch:* not inherently Charter's alone. Shared traversal mechanics, consumer-specific asset selection and authoritative governance resolution are three things. Ratified precedence is preserved; the implementation is not the specification | The activation increment | [Evolutionary Bridge reconciliation](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/evolutionary-bridge-2026-12/reconciliation.md), section C |
| Principle and Paradigm; relationship semantics; normative force; Values; Creeds; establishment and collaboration contracts. **Accepted in direction** (R-6): "No blanket ratification of the outstanding Principle, Values, Creed or relationship-semantics proposals is implied." *Dispatch:* do not ratify D.1 option 1; principles and axioms are distinct; V-A, V-C and I-A are separate decisions; guidance about a lifecycle is distinct from owning its execution | None, unless a decision is one "materially affecting the capability being integrated" | The Open Book package (Charter pull request 762); Charter issue 16, re-scoped to the Values and Creeds undertaking with issue 725 as its umbrella and its decisions taken separately; [worklist](./open-decisions.md#charter-matters-left-open-on-12-december-2026) |
| The semantic collaboration contracts (D-A), where force comes from (D-C), who owns workflow artefacts (D-M) | Consultation, for D-C | [Worklist](./open-decisions.md#charter-matters-left-open-on-12-december-2026) |
| Who holds the legality of a change of standing | None here; it is Events' and Core's | [Worklist](./open-decisions.md#who-holds-the-legality-of-a-change-of-standing) |
| Who owns the root checkout (*Triage:* Core issues 7909, 7919, 7974) | None here | Core |

## 6. Obsolete

Plans and responsibilities that no longer describe the intended course.
They are kept where they are as history; they should not be worked to.

| What | Why it is obsolete | Standing |
|---|---|---|
| The "4.x cutover" of Core as a whole to the Charter service, in Charter's milestones | The proxy and shadow target is retired; an integration proceeds by capability | **Decided** for the target; *Observed* that the page still says it |
| Core's plan that the Python offering "stays in core and is replaced in place" | One of three accounts that disagree; the third, Charter's delivery plan, says no plan exists | *Observed* |
| The Charter tracker's "4.x cutover" milestone and its issues 6, 14, 69, 70 and 74 | They described the retired plan. Since closed: the milestone is closed and the five issues closed as not planned; epic 768 and a milestone "Integration (responsibility transfer)" replace them; "Post-cutover" is renamed "Charter capability" | *Triage* for the earlier state. The [rulings](../context/architect-rulings-2026-12-14-roadmap-and-integration.md#the-disposition) name "the creation of #768 and the completed tracker restructuring"; its detail is as the dispatching session relayed it |
| The three-wheel packaging plan | Recorded in Core as cancelled | *Observed* |
| A service started per worktree as the only arrangement | The deployer decides (Charter's ADR-0086); it is one option among several | **Decided** for independence; *Observed* for the leftover launch policy in Core |
| A release number as the condition for integrating | "No particular release number is inherently required" | **Accepted in direction** (R-4) |
| The instruction of 12 December not to commission Core integration yet | Superseded on 14 December | **Decided** (R-2). Kept in its record as history |
| This roadmap's earlier sentence that the first integration is "chosen from what the experiment shows" | The initial consumer and first capability are now ruled (R-3); the experiment stays worthwhile and is not a gate | **Accepted** for the consumer; **Candidate** for the reading of the experiment |
| The First Light table of 1 December on this page | Overtaken: its five parts were a state on that day | Kept in the [dependencies](./charter-integration-dependencies.md#1-a-stable-independently-usable-charter) page |

*Dispatch*, and *Triage* agrees: do not let the structure of a tracker
decide what the architecture means.

## 7. The next increment, and the progression after it

Steps 1 to 3 are **accepted** (R-2, R-3, and R-4 in direction). Steps 4
to 7 are the *Dispatch*'s intended progression; the rulings do not
restate them. The sequence "expresses intended progression, not
compulsory stages". A later step builds on an earlier one and does not
wait for a sign-off.

```mermaid
flowchart TD
    S1["1. An undertaking, with ownership<br/>and completion conditions"]
    S2["2. Consequential contract changes,<br/>then a named baseline"]
    S3["3. Authoritative offering reads"]
    S4["4. Effective governance consultation"]
    S5["5. Establishment and activation authority,<br/>including project material"]
    S6["6. A usable integrated baseline<br/>for our own use"]
    S7["7. Direct consumption and<br/>alternative coordination"]
    S1 --> S2 --> S3 --> S4 --> S5 --> S6 --> S7
    S4 -. "combined into one increment where<br/>consultation depends on establishment" .- S5
    DR["Domain refinement, alongside"]
    DR -.-> S4
    DR -.-> S5
```

*Step 1 is commissioned. Step 2 may proceed now. Step 3 is the first
increment that moves a responsibility.*

| Step | What it is | Notes |
|---|---|---|
| 1 | **The Charter integration undertaking**, commissioned under Charter epic 768 (**Decided**, R-2). "[The Custodian] owns operational realisation and qualification. [The Architect's delegate] owns architectural reconciliation, intended responsibilities, collaboration semantics and domain-model refinement." *Dispatch:* ratification, consequential allocation and publication are the Architect's | The debrief of 12 December gave the order as commitment first, "Then commission". The ruling commissions first and keeps the obligation: the transfer "must rely on a suitable established contract and qualified baseline" |
| 2 | Settle the contract changes of section 3, then select the baseline (**accepted in direction**, R-4) | Cheap while unwired. "Exact baseline selection and publication remain separately decidable" |
| 3 | **The first increment: offering reads** (**Accepted**, R-3). "Core CLI is the initial consumer, beginning with a coherent authoritative offering-read capability." *Dispatch:* through `charter.offering.api` and the generated client | *Observed* as the cleanest place to cut; the cost of migrating its callers was not measured |
| 4 | Consultation: what applies, preserving applicability, enforcement, considerations, selection and provenance | The check from Core issue 7908 applies |
| 5 | Establishment and activation authority as Charter's ADR-0084 intends, including project material | Needs the ownership questions of section 5. Charter issue 452 is placed here |
| 6 | An integrated baseline usable for our own work | |
| 7 | Consumers that use Charter directly, and coordination by other means | Independent utility, exercised |

"Where consultation depends on establishment, combine the two into one
increment rather than allow a competing interpretation."

**Roles in the whole** (*Dispatch*): Spec Kitty stays the product
that aggregates and distributes. Core provides coordination and tooling.
Charter provides establishment and consultation that are useful on their
own. An integrated distribution does not mean that every interaction is
mediated through Core. Events stays separate.

**What each increment records** (*Dispatch*): the responsibilities
transferred, the mechanisms retired, the guarantees preserved, the
operational and compatibility implications, and what remains. Progress is
not measured by counts of pull requests or lines.

## The six rulings

Ruled on 14 December 2026
([source record](../context/architect-rulings-2026-12-14-roadmap-and-integration.md)). The qualifier is the Architect's.

| | Ruling | In the ruling's words | On this page |
|---|---|---|---|
| R-1 | **Accepted** | "Ratify Core #8039's re-scoped release gate. Legacy release qualification and successor integration remain distinct undertakings." | Sections 1 to 3 |
| R-2 | **Accepted; earlier restriction superseded** | "Commission the integration undertaking now under Charter epic #768." "This does not waive the compatibility obligation." "The Legacy release undertaking remains independent. Events integration remains deferred." "No publication authority is implied." | Sections 1 and 7 |
| R-3 | **Accepted** | "Core CLI is the initial consumer, beginning with a coherent authoritative offering-read capability." | Sections 1, 3 and 7 |
| R-4 | **Accepted in direction** | "Select an identifiable, reproducible baseline and matching contract, client, service and intellectual material." "Exact baseline selection and publication remain separately decidable." | Section 3 |
| R-5 | **Accepted in principle** | "Distinguish intellectual ownership, provisioning, registration, consumer selection and authoritative governance resolution. Specific ownership decisions remain open" | Section 5 |
| R-6 | **Accepted in direction** | "Continue domain refinement alongside integration." "No blanket ratification of the outstanding Principle, Values, Creed or relationship-semantics proposals is implied." | Sections 4 and 5 |

The dispatch numbered its recommendations D1 to D6. They are R-1 to R-6
here and in the source record, because D1 to D10 already name rulings of
12 December.

## What Wayfinder contributes

- The [account of dependencies](./charter-integration-dependencies.md),
  reconciled with this page.
- For each increment, a description of the responsibility that moved and
  the guarantees relied on. An increment does not wait for it.
- The domain refinement of section 5, in
  [design sessions](../handbook/design-sessions.md), with what the
  increments teach brought in as evidence.
- Answers to the architectural questions that genuinely obstruct the work.
  Wayfinder does not plan or track the engineering.

## The earlier order of work

Until 14 December this page gave the order as: Charter usable on its own,
then a manual composition experiment, then the smallest meaningful
automated integration chosen from what the experiment showed, with
architectural elaboration throughout. That order followed the
[strategic direction](./strategic-direction.md) of 1 December. What
changes with the rulings of 14 December:

- "Charter usable on its own" is no longer a stage to finish. Charter is
  in use on its own terms and keeps gaining capability.
- The manual experiment remains an investigative technique, "not a
  mandatory waiting period", as the direction always said. It no longer
  sits between Charter and the first integration.
- The initial consumer and the first capability are ruled, not left to
  the experiment.

The [inception dossier](../context/inception-dossier.md#10-two-independent-development-tracks)
of 29 November holds a still earlier provisional sequence, kept as a
historical record.

## Not on this roadmap

Left out on purpose; leaving them out decides nothing about them.

- A Charter contract 1.0, and a hosted Charter.
- Events integration.
- Creeds and values as data: the concepts are in refinement (section 5);
  a representation waits for a consumer that needs one.
- Any organisational intelligence capability.

## Limits

- Prepared by one agent session from the direction check, two relayed
  triage debriefs, a summary of the delegate's dispatch and the relayed
  rulings. The dispatch and the debriefs were not read in full and are
  not in this repository. The rulings are quoted from their source
  record, whose text the dispatching session relayed and reports having
  checked against its transcript; this session did not read the
  conversation.
- The rulings ask that an already ratified product positioning, named
  "Drawbridge", be treated as established direction and cited. No record
  of it was found in this repository, so it is not stated in section 1.
- The rulings say "Reflect the creation of #768 and the completed
  tracker restructuring." The detail of that restructuring given in
  section 6 is the dispatching session's account; the tracker was not
  read.
- Nothing was run. Statements about Core and Charter are the check's, at
  its pins, and carry its limits: counts from git, not the tracker; two
  sub-readers; nothing built.
- Issue numbers and priorities are as the triage reported them on
  14 December.
- The reading of which earlier statements are obsolete is this session's,
  except where a decision is cited.
