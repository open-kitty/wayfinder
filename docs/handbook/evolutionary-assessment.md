---
title: Architectural approach and evolutionary assessment
description: Seven distinctions from problem to deployment, capabilities that need no new software, seven evolutionary alternatives, bias-aware assessment, and how the position changed.
doc_status: draft
updated: 2026-12-19T00:00:00Z
type: Guide
kind: Explanation
tags: [design-method, evolutionary-assessment, capabilities, realisation, biases, candidate]
audience:
  - profile: architect
    guidance_text: The direction quoted is yours, dated. The bias definitions marked proposed here and the reconciliations are for you to confirm or correct.
  - profile: kitty-maintainer
    guidance_text: Nothing here presumes that existing components are kept or replaced. Each capability is assessed on its prospects, not on its history.
  - profile: software-engineer
    guidance_text: A capability is not a component. Read the first two sections before proposing anything to build.
  - profile: innocent-bystander
    guidance_text: How to decide whether to keep, change or replace something that already works, without being swayed by what it cost or by what happened last week.
related:
  - handbook
  - handbook/design-from-the-problem
  - handbook/reasoning-and-evidence
  - architecture/domain/capabilities-and-realisations
  - plans/research-programme
  - context/glossary
  - ref: context/architect-direction-2026-12-08-charter-cartography
    note: Section 3 of the commission is the source of this page.
sidebar:
  order: 5
---

# Architectural approach and evolutionary assessment

How Wayfinder separates a problem from what is eventually built and run, and
how it weighs keeping, changing or replacing what already exists.

*View: none (handbook).*

> [!NOTE]
> **Standing.** The Architect's **direction** of 8 December 2026
> ([commission](../context/architect-direction-2026-12-08-charter-cartography.md#3-work-package-a--architectural-approach),
> section 3) asks for this page. Statements quoted from it, or from earlier
> dated direction, are direction, not ratification. Everything else is a
> **proposed interpretation** of this page, marked where it could be mistaken
> for settled. Material from the knowledge-transfer archive the Architect
> supplied with the commission is cited as "transfer archive" with its file
> and heading; the archive itself is not published. Nothing on this page
> authorises implementation, rewrite or cleanup.

## From problem to deployment

Seven things are kept apart. None follows mechanically from another, and
there is no one-to-one correspondence between them. The examples come from a
town library and show only the kind of thing each one is.

| Distinction | What it is | Library example |
|---|---|---|
| Problem domain | A concern the problem is made of. It is not a software component. | Lending books to residents is a different concern from building the collection. |
| Bounded context | Where one model and its language hold. | At the lending desk a "copy" is a physical book; in cataloguing it is a record of an edition. |
| Logical responsibility | Which solution element answers for what. | The lending desk keeps track of who has which copy. |
| Capability | An ability, not its realisation. | Being able to remind a borrower that a book is due. |
| Semantic collaboration contract | The contribution others may rely on, with its guarantees, independent of how it is delivered. | Borrowers may rely on a reminder before the due date. |
| Technical realisation | How a contract is actually met. | A postcard, a phone call or an automated email. |
| Deployed service | What actually runs or is staffed, where. | The reminder office at the central branch, open Tuesday to Saturday. |

The archive never states all seven together. They accumulate over ten days
(transfer archive, `sources/wayfinder.md`, `sources/actual-projects.md` and
`sources/supporting/historical-evidence-correlation.md`):

- **28 November.** "Separate logical, source, distribution and deployment
  modularity." An Architect clarification within an Architect-endorsed
  assessment (`sources/actual-projects.md` § Execution infrastructure,
  assessment of 28 November 2026).
- **30 November.** An adviser separates "logical responsibility, component
  source ownership, contract, packaged artefact and deployment". Proposed
  interpretation, explicitly not authoritative
  (`sources/supporting/historical-evidence-correlation.md` § 2E).
- **3 December.** Agreed direction to "group domain descriptions,
  bounded-context canvases and logical responsibilities separately"
  (`sources/wayfinder.md` § Strategic domain elaboration — 3 December 2026).
- **7 December.** "Do not assume a one-to-one correspondence between problem
  domains, bounded contexts, logical responsibilities, and deployed
  components" ([Operation Cartography commission](../context/architect-direction-2026-12-07-operation-cartography.md#5-initial-domain-structural-view),
  section 5). The same day: "a domain identifies a concern, not a software
  component; a capability describes an ability, not its realisation; a
  collaboration contract describes the contribution upon which others may
  rely". These three one-line definitions are an adviser's **candidate
  formulations**; the principle around them is the Architect's
  ("Distinguish semantic interfaces from transport protocols, schemas, APIs
  and persistence") (`sources/wayfinder.md` § Capability and interface
  design).
- **8 December.** The commission lists all seven together for the first time.

[Design from the problem](./design-from-the-problem.md#the-three-views) keeps
three views apart: domain decomposition, bounded contexts and logical
architecture. Those are the first three rows above. The handbook page
predates the other four and is not wrong; it is a subset.

```mermaid
flowchart TD
  PD[Problem domain] --> BC[Bounded context]
  PD --> CA[Capability]
  BC --> LR[Logical responsibility]
  LR --> CO[Semantic collaboration contract]
  CA --> CO
  CO --> TR["Technical or human realisation"]
  TR -. "if software" .-> DS[Deployed service]
```

*Arrows read "gives a reason to consider", not derivation, ownership or
runtime dependency. Proposed here.*

A second, separate set of four distinctions concerns what "owning" something
means: **semantic ownership**, **decision authority**, **information
stewardship** and **physical persistence**. The Architect called them
"candidate conceptual distinctions, not newly ratified architectural
invariants"
([closeout](../context/architect-response-2026-11-29-closeout.md#2-remaining-semantic-uncertainties),
29 November, section 2). The archive records the same four in the agreed
direction of 3 December (`sources/wayfinder.md` § Strategic domain
elaboration — 3 December 2026). Neither source defines them. When someone
says a domain "owns" or "holds" something, say which of the four is meant:
the meaning of a record, the right to decide about it, care of its content,
or where it is stored.

## A capability need not mean new software

A required capability does not by itself call for new software. Existing
realisations may already be adequate
([commission](../context/architect-direction-2026-12-08-charter-cartography.md#3-work-package-a--architectural-approach),
section 3; Architect direction). They come in five kinds:

| Kind | Examples named in the sources |
|---|---|
| Existing ecosystem components | The Charter service, Core, Events. |
| External systems | Ticket trackers, team-topology tools, CI, log analysis engines. |
| Infrastructure | Branch protection, hooks, "restrictions … at infrastructure level". |
| Organisational arrangements | Team topology, responsibility allocation, decision records. |
| Human practices | Review, written ways of working, conversation. |

The examples are illustrative, "not selected technologies"
(transfer archive, `sources/wayfinder.md` § Ecosystem coherence and
behavioural influence — 7 December 2026). The repository's own statements of
the principle are on the [domain hub](../architecture/domain/README.md#domains-are-not-components)
and the [capability view](../architecture/domain/capabilities-and-realisations.md#how-to-read-the-view).

Three dated statements extend it:

- "Architectural change need not imply proportional implementation change."
  (Architect direction, 7 December; `sources/wayfinder.md` § Evolutionary
  realisation assessment.)
- "Existing tools may be sufficient indefinitely." (7 December;
  `sources/wayfinder.md` § Capability and interface design.)
- A practice need not change the deliverable: checks "may be provided by
  external actors/systems, and restrictions may reside at infrastructure
  level". Distinguish "the subject of guidance, evidence provider,
  enforcement location and authority", and "assess existing external
  guarantees before adding product code or tests" (Architect clarification,
  8 December; `sources/wayfinder.md` § Proportionate enforcement and purpose
  fidelity — 8 December).

**A qualification.** At 7 December, twenty of the Cartography seed
capabilities cited realisations that need no new software; 22 cite a
realisation now, two of them the existing Charter service. In an adviser's words they are
"predominantly narrow Wayfinder examples; this is not ecosystem-wide adequacy
evidence" (`sources/wayfinder.md` § Evolutionary realisation assessment).
The principle says new software is not *presumed*. It does not say existing
realisations are adequate.

## Seven alternatives

For each capability, and at each relevant architectural boundary, seven
alternatives are legitimate. **Neither preservation nor replacement is
presumed** (Architect direction, 8 December).

| Alternative | Meaning (proposed here) |
|---|---|
| Retain | Keep the existing realisation as it is. |
| Adapt | Change the existing realisation in place so it meets the contract. |
| Compose | Meet the need by combining existing realisations, possibly from different places. |
| Extract | Separate a capability from where it is entangled, so it can stand and evolve on its own. |
| Replace | Provide the same contract through a different realisation. |
| Introduce | Provide a capability that has no realisation today. |
| Retire | Stop providing a capability or realisation, because it is no longer worth its cost. |

The comparison is prospective. Its criteria, as the commission lists them:

- prospective utility;
- implementation and transition cost;
- operational risk;
- maintenance obligations;
- preserved guarantees;
- ongoing production of liabilities.

The archive's own list of the same day is shorter: "future cost, utility,
transition risk, preserved guarantees and ongoing liability production"
(`sources/wayfinder.md` § Evolutionary decision checkpoint — 8 December). The
commission's list contains it and is the later direction.

**Spent cost is not future value.** "Historical expenditure is sunk; reusable
knowledge and capabilities have prospective value" (same source). What a
mechanism cost to build is no argument for keeping it. What it still knows
how to do, what the people who built it learned, and which of its parts can
be reused are arguments, and they count on either side: for retaining, or as
something to carry into a replacement.

**Prevention and repayment are separate decisions.** Stopping the ongoing
production of a liability is one investment. Paying down liabilities already
accumulated is another. "Historical cleanup and prevention are independent
investment decisions" (transfer archive, `sources/terminology.md` § Research
discipline; candidate wording). Either can be worth doing without the other. In the
library: changing the loan form so it stops producing illegible records is
prevention; retyping last year's illegible records is repayment. The
[research programme](../plans/research-programme.md#intervention-horizons)
holds the urgency horizons that distinguish them operationally. The Architect
has preferred actor discretion over retrospective remediation costs "unless
binding policy requires otherwise" (`sources/wayfinder.md` § Proportionate
enforcement and purpose fidelity — 8 December).

## Biases

The Architect asks that five biases be considered "symmetrically, without
arbitrary numerical penalties" (`sources/wayfinder.md` § Evolutionary
decision checkpoint — 8 December). Symmetrically means each is checked
whether it pushes toward keeping or toward replacing.

| Bias | Meaning | Can push toward | Standing of the meaning |
|---|---|---|---|
| Sunk-cost fallacy | "Continuing investment because of irrecoverable past expenditure rather than prospective merit." | Retain, adapt. | General term, with the archive's working meaning quoted (`sources/terminology.md`). |
| Recency bias | "Giving recent evidence disproportionate weight; counter with longitudinal evidence and context, without dismissing genuine recent deterioration." | Replace, after a run of recent incidents; retain, after a recent successful fix. | General term, with the archive's working meaning quoted (`sources/terminology.md`). |
| Confirmation bias | Seeking, noticing or weighting evidence that supports a view already held. | Either, toward whatever was believed first. | Ordinary meaning, **proposed here**. Named by the Architect, not defined in the sources. |
| Novelty bias | Preferring a new realisation because it is new, or because its problems are not yet known. | Replace, introduce. | Ordinary meaning, **proposed here**. Named, not defined. |
| Status-quo bias | Preferring the current state because it is current, treating change as the thing that needs justifying. | Retain. | Ordinary meaning, **proposed here**. Named, not defined. |

Counters, all from the sources:

- **Corroborate recent observations against longitudinal evidence and
  stable subsystems.** "Corroborate recent incidents with longitudinal and
  stable-subsystem evidence" (`sources/emerging-patterns-and-experiments.md`
  § Candidate anti-pattern — Rewrite Death Spiral (8 December 2026)).
  "Sample stable areas as well as hotspots" (same file, § Operation
  Excavation and Crime Scene — working hypotheses (8 December 2026)).
- **Look for disconfirming evidence and counterexamples**, and record them
  beside the evidence that supports a view
  ([reasoning and evidence](./reasoning-and-evidence.md)).
- **No arbitrary quantitative penalties.** A bias is countered by better
  evidence, not by a weighting that discounts one side by a fixed amount.

**A recency caution about current evidence.** Much of the evidence behind
the present direction comes from short windows:

- Operation Independent Lives read Core's history over sixteen days, 20
  November to 5 December 2026, during a release push
  ([synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/independent-lives/00-synthesis.md#12-limits-of-this-synthesis),
  section 12).
- The coordinating agent's witness account rests on "roughly the last three
  weeks" of dispatching work (`sources/supporting/orchestrator-friction-analysis.md`,
  header).

Neither is wrong for that. Both are recent, and neither is longitudinal.

## How the position changed

Later direction does not erase earlier direction. Each row keeps its date and
standing.

| Date | Position | Standing and source |
|---|---|---|
| 28 Nov | "Target is CLI plus modulith packager/distribution, not mandatory distributed services. Complete Charter service extraction first, Events bus/ledger next, then isolate state-machine and remaining capability boundaries." Extraction acceptance: "independent build/test and consumer, public interfaces only, no reverse dependency on core, replaceable implementation, enforceable dependency rules." | Architect clarification within an Architect-endorsed assessment. `sources/actual-projects.md` § Execution infrastructure, assessment of 28 November 2026. |
| 29 Nov | Qualify 4.0 as a "release-and-abandon" legacy baseline and move to a redesigned successor. Successor sequence: Wayfinder inception, invariants and acceptance, assurance and CLI remediation, integrate Charter, successor pre-release, integrate Events, reassess Core. "Logical prerequisites, not a scheduled roadmap." | Architect-steered proposed sequence. `sources/wayfinder.md` § Planning reset and reconciliation — 29 November 2026; in the repository as [inception dossier](../context/inception-dossier.md#10-two-independent-development-tracks), section 10, and [rulings](../context/architect-rulings-2026-11-29.md#3-legacy-release-qualification), section 3. |
| 1 Dec | Core adapts to the intended Charter and Events contracts. | [ADR-0004](../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md), Accepted 2026-12-01. The archive notes acceptance "not independently verified"; the repository record is the authority. |
| 5 Dec | Evolve towards the destination, "preserving valuable capabilities rather than assuming a wholesale redesign is necessary". A fresh design is available "if evidence demonstrates that the CLI is fundamentally flawed". "The destination is deliberate. The route is negotiable." | Architect-endorsed direction. [Charter undertaking](../context/architect-direction-2026-12-05-charter-undertaking.md#5-evolve-towards-the-architectural-destination), section 5. |
| 7 Dec | "Existing repositories may align with envisioned needs more closely than initially apparent. Treat this as a hypothesis to test, not an adequacy conclusion." "No predetermined rewrite or release change." | Architect direction; the alignment is a **research hypothesis**. `sources/wayfinder.md` § Evolutionary realisation assessment. Independent Lives found it supported within Core, for Git-hosted Missions, "by reading and not by running" ([synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/independent-lives/00-synthesis.md#1-executive-synthesis), section 1). |
| 8 Dec | "Architect explicitly retains starting over as a legitimate option after causal investigation and coherent domain design. Neither preservation nor replacement is presumed." Bias-aware assessment endorsed, "including replacement or retirement where justified". "No rewrite, implementation or cleanup authorised." | Architect direction. `sources/wayfinder.md` § Evolutionary decision checkpoint — 8 December; `sources/actual-projects.md` § Wayfinder — formalisation checkpoint (8 December); [commission](../context/architect-direction-2026-12-08-charter-cartography.md#evolutionary-assessment). |

**What changed.** The 5 December direction leans toward preservation, with
redesign as a fallback if evidence shows a fundamental flaw. The 8 December
direction is symmetric: neither is presumed. This is a change of emphasis,
not a contradiction.

**Two earlier sequences, not one.** The commission asks that "the earlier
extraction sequence" be preserved. The sources hold two different sequences:

| | 28 November extraction sequence | 29 November successor sequence |
|---|---|---|
| What it orders | Which capability boundaries to extract from Core | Which logical prerequisites precede which in successor delivery |
| Order | Charter service, then Events bus and ledger, then the state machine and remaining boundaries | Wayfinder and invariants, assurance and CLI remediation, Charter, pre-release, Events, reassess Core |
| Target implied | "CLI plus modulith packager/distribution" | A redesigned successor; Core reassessed last |
| Where it is in the repository | Nowhere until this page | [Inception dossier](../context/inception-dossier.md#10-two-independent-development-tracks), section 10; the [roadmap](../plans/roadmap.md#the-earlier-order-of-work) says what it later moved |

**Proposed reconciliation, for the Architect's review.** Both are kept as
historical reasoning and as possible evolutionary strategies, not as a target
topology. In the terms of this page, the 28 November sequence is one
particular choice of *extract* for three capabilities (Charter, Events,
coordination state), in a fixed order. The seven alternatives now ask that
each of those be assessed on its own, and that extraction compete with
retaining, adapting, composing and replacing. The archive's own index says
the same: the earlier sequence and the CLI-plus-modulith framing "are more
prescriptive than the 7–8 December capability assessment. Preserve
chronology … verify accepted records before representing any target topology
as settled" (`index/unresolved-questions.md`).

**The Rewrite Death Spiral.** An Architect-endorsed **candidate
anti-pattern**: replacing a deteriorating system reduces its accumulated
liabilities for a while, but if the governance, incentives, practices or
constraints that produced them are unchanged, they come back. "Repeated
replacement without changing the generating mechanism is the anti-pattern,
not rewriting itself." It is a candidate causal model, "not an observed
repeated cycle in Spec Kitty"; replacement that removes the generating
constraint is its counterexample. It is why the 8 December direction pairs
starting over with causal investigation first, and why it asked for the
sunk-cost and recency checks above (`sources/emerging-patterns-and-experiments.md`
§ Candidate anti-pattern — Rewrite Death Spiral (8 December 2026)). Its loop
and counterexamples are on the
[research programme](../plans/research-programme.md#mechanisms).

## Open questions

- Whether existing capability realisation assessment is a peer perspective or
  a use made of the others' synthesis; see
  [complementary perspectives](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/perspectives.md),
  a page of 7 December 2026 kept in the research record.
- The meanings of confirmation, novelty and status-quo bias given here are
  proposed. Are they the ones intended?
- What counts as a "relevant architectural boundary" for assessing the seven
  alternatives, beside the capability itself.
- What history, and which subsystems, would count as longitudinal and stable
  evidence for a given assessment; Core's own readable history was sixteen
  days long when Independent Lives read it.
- Whether the four ownership distinctions (semantic ownership, decision
  authority, information stewardship, physical persistence) should be defined,
  and where.
- Whether the handbook's three views should grow to the seven distinctions,
  and how that relates to the views of
  [ADR-0003](../adr/0003-wayfinder-scope-authority-and-views.md).
- Whether "CLI plus modulith packager/distribution" remains a candidate target
  at all, or only a historical framing. *Since answered:* the product
  composition of 14 December 2026 is Core CLI, Charter, Open Packs and an
  aggregator, with no new repository or package inherently required
  ([closeout decisions](../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#6-q6--product-composition),
  Q6). The aggregator is the spec-kitty repository's product-level role,
  not the Core CLI's, and each component stays independently installable
  ([disposition of 19 December 2026](../context/architect-disposition-2026-12-19-provisioning-and-product-composition.md)).

## Traceability

- [Commission](../context/architect-direction-2026-12-08-charter-cartography.md) of 8 December 2026, section 3.
- Transfer archive, `sources/wayfinder.md` §§ Planning reset and reconciliation — 29 November 2026; Strategic domain elaboration — 3 December 2026; Ecosystem coherence and behavioural influence — 7 December 2026 (Capability and interface design; Evolutionary realisation assessment); Proportionate enforcement and purpose fidelity — 8 December; Evolutionary decision checkpoint — 8 December.
- Transfer archive, `sources/actual-projects.md` §§ Execution infrastructure (28 November 2026); Wayfinder — formalisation checkpoint (8 December).
- Transfer archive, `sources/emerging-patterns-and-experiments.md` § Candidate anti-pattern — Rewrite Death Spiral (8 December 2026); `sources/terminology.md`; `index/unresolved-questions.md`.
- [Operation Cartography commission](../context/architect-direction-2026-12-07-operation-cartography.md), section 5; [closeout](../context/architect-response-2026-11-29-closeout.md), section 2; [Charter undertaking](../context/architect-direction-2026-12-05-charter-undertaking.md), section 5; [ADR-0004](../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md).
- [Independent Lives synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/independent-lives/00-synthesis.md), sections 1 and 12.
