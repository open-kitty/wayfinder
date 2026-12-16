---
title: Architectural assurance and effective human governance
description: Candidate account of how architectural guarantees are meant to be traced and verified, and of the Airlock Problem, where consent is asked for without an intelligible choice.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Context
kind: Explanation
tags: [research, historical-record, assurance, human-in-charge, traceability]
related:
  - research
  - architecture/quality-attributes
  - architecture/invariants
  - architecture/acceptance-scenarios
  - ref: context/principles
    note: Human in Charge and deliberate friction, which the Airlock Problem tests.
  - ref: plans/architectural-elaboration
    note: Architectural assurance is the last of the seven elaboration steps and feeds back into earlier ones.
  - context/architect-direction-2026-12-01-reconciliation
---

# Architectural assurance and effective human governance

> [!NOTE]
> **Historical record.** This page is a copy, as at revision `173498b`, of a
> page of the architectural reference that was rewritten on 11 December 2026.
> It is kept as written. It is not current architecture. The current reference
> is the [architecture overview](../../architecture/README.md); what replaced
> this page: the rewritten [assurance](../../architecture/assurance.md) page.
> Only this note, the frontmatter and link targets have changed, and the pages
> it links to have been rewritten since.

Architectural assurance is how a guarantee of the architecture is traced from
a quality attribute to evidence that it holds. This page explains that chain,
and the Airlock Problem: a person is asked for consent without being given an
intelligible choice.

*View: logical architecture.*

The page describes properties the intended system is meant to have. It sets
no rules for contributors: ways of working belong to Charter. Its material
comes from the collection prepared by the Architect's advisers and handed over
on 2026-12-01
([reconciliation direction](../../context/architect-direction-2026-12-01-reconciliation.md)),
called "the advisers' collection" below, which calls the assurance material
"a design baseline for reconciliation". Every statement here is a candidate
unless its sentence says the Architect confirmed it. The registers stay on
their own pages ([quality attributes](../../architecture/quality-attributes.md),
[invariants](../../architecture/invariants.md),
[acceptance scenarios](../../architecture/acceptance-scenarios.md)).

## What assurance covers

A candidate: Wayfinder maintains a technology-agnostic architecture of the
ecosystem, the responsibilities of its components, their public contracts, the
dependency relationships that are permitted, the quality attributes and
formalised acceptance scenarios. Scenarios are compiled to executable checks
where that is feasible. The adapter that binds a scenario to one technology is
kept apart from the normative intent, so the intent survives a change of
technology. No component depends on Wayfinder operationally
([INV-10](../../architecture/invariants.md#inv-10-wayfinder-is-design-time-only)). Missions
refer to the constraints and evidence that apply to them. Wayfinder owns
neither a Mission's progression nor its acceptance.

Three things are kept apart: a
[Product Promise](../../context/glossary.md#authority-and-architectural-knowledge)
(what a user is promised, held outside Wayfinder), a Wayfinder architecture
[invariant](../../architecture/invariants.md) (what must hold whatever the implementation) and
an implementation test (how one implementation checks itself, held by the
component). The Architect has confirmed that Product Promises already exist;
the three-way distinction is a candidate, and the dossier names the same three
[assurance layers](../../context/inception-dossier.md#07-quality-attributes-and-assurance-philosophy).
Who ratifies a Product Promise is open
([D-04](../../plans/open-decisions.md#which-existing-guarantees-are-supported)).

## The traceability chain

```mermaid
flowchart LR
    QA["Quality attribute<br/>QA-nn"]
    DEC["Decision<br/>ADR or open decision"]
    INV["Invariant<br/>INV-nn"]
    AS["Acceptance scenario<br/>AS-nn"]
    VB["Verification binding<br/>specific to a technology"]
    EV["Evidence<br/>bound to a revision"]
    QA --> DEC
    DEC --> INV
    INV --> AS
    AS --> VB
    VB --> EV
```

An arrow means "is traced to". The diagram shows a conceptual chain, not a
process to follow, a runtime dependency, a deployment topology or a mandatory
sequence.

For a building: "people are safe in an earthquake" (quality), a braced frame
(decision), "every load has a path to the foundation" (invariant), "the design
earthquake leaves the frame standing" (scenario), the engineer's calculation
for this steel (binding), the signed calculation for drawing revision C
(evidence).

The first four links are Wayfinder's existing registers and
[decision records](../../adr/README.md). The last two are not held here: how an
expectation is bound to a component's verification is open
([D-05](../../plans/open-decisions.md#left-to-solution-design)),
and evidence stays with the component
([INV-11](../../architecture/invariants.md#inv-11-authority-over-a-meaning-follows-domain-responsibility)). An earlier,
shorter trace ran from vision and principles through quality attributes,
invariants and acceptance scenarios to responsibility allocation and
verification evidence, with the evidence informing the vision again. It had no
decision step, and it had "responsibility allocation" where this chain has the
verification binding. This page keeps the difference in words; the
[architecture hub](../../architecture/README.md) now links here for the picture.

## A kind of verification for each kind of claim

A candidate. No tool is named, because the collection calls the tools it mentions
"candidates, not mandated dependencies".

| Claim about | A fitting kind of verification |
|---|---|
| Behaviour | A behaviour scenario |
| Structure | An assertion over the dependency graph |
| Independence | Installing the part alone, in isolation |
| Recovery | Injecting a fault and observing recovery |
| Performance | A benchmark |
| Security | A negative permission test: the forbidden act is tried and refused |

[QA-10 testability](../../architecture/quality-attributes.md#qa-10-testability) already lists
most of these kinds; the pairing with kinds of claim is what the collection adds.

## Intent, implementation and plan

The collection says: keep "as-designed, as-built and as-planned views separate;
never regenerate intent from implementation". Accepted
[ADR-0003](../../adr/0003-wayfinder-scope-authority-and-views.md#2-historical-observations-and-implementation-evidence)
says Wayfinder describes the intended architecture and "is not a repository
for comprehensive descriptions of existing implementations". The two agree
that intent is not derived from what was built. The collection speaks of three
views and does not say who is responsible for each. The Architect has said
([direction of 2026-12-01](../../context/architect-direction-2026-12-01-principle-views-authorisation.md)):
"I don't see an inherent contradiction with ADR-0003."

| View | Responsibility |
|---|---|
| As-designed | "Wayfinder's intended ecosystem architecture." |
| As-built | "Component-local documentation and implementation evidence." |
| As-planned | "Wayfinder's strategic trajectory, complemented by component-local engineering plans." |

"Wayfinder may reference as-built evidence when explaining decisions, without
becoming responsible for maintaining descriptions of existing implementations.
The distinction is between using knowledge and owning its maintenance." ADR-0003
is not reopened on this basis.

On deviations the collection says an explicit deviation carries "scope,
rationale, owner, approval and resolution condition".
[ADR-0001 section 8](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md#8-deviations)
requires an accepted deviation to be recorded on the expectation's page and
approved, and names three dispositions. They agree that a deviation is
explicit and approved. The four other fields are the collection's addition.
They are candidates and are not part of the accepted decision.

## Guarantees outlive mechanisms

A candidate, extending the principle
"[preserve guarantees, not mechanisms](../../context/principles.md#principles-from-the-readme)":
a guarantee is protected at a stable boundary before the structure behind it
is replaced. Tests and checks that are coupled to a mechanism are retired
together with that mechanism. A replacement is not required to keep the old
internal tests passing unchanged.

Candidate guardrail ideas follow. They come largely from the situation of the
existing implementation, they are stated independently of any tool, and they
are not rules for contributors.

- **No new erosion.** No new dependency cycle, private import across modules,
  reverse dependency on the core, presentation-framework detail in domain
  logic, unauthorised change of state, or direct access to the ledger.
- **Baseline and ratchet.** Existing violations are recorded by a stable
  identity and only ever reduced. A new violation cannot be traded against an
  old one that was removed.
- **Qualified extraction.** A part counts as separated when it builds, tests
  and installs alone, nothing it left behind is depended on in reverse, its
  public interfaces are explicit, a consumer other than its origin uses it, and
  it can be replaced.

Named failure patterns to detect. The one-line glosses are this page's.

| Pattern | Plain meaning |
|---|---|
| Facade laundering | A forbidden dependency is routed through a thin pass-through so that the check no longer sees it. |
| Extraction theatre | A part is moved to its own home but still cannot be built, tested or used alone. |
| Shared-kernel dumping | Whatever is awkward to place goes into a common part that everything then depends on. |
| Compatibility sediment | Temporary compatibility layers are never removed and pile up. |
| Duplicated contracts | One agreement is defined in two places that can drift apart. |
| Test weakening | A check is loosened until it passes, and the fault stays. |
| Mission-local optimisation | A piece of work meets its own goals in a way that makes the whole worse. |

The collection's maxim for combining these: "Deterministic evidence first,
independent interpretive review second, human authority throughout."

## Who decides what, and what evidence keeps

Proposed by an adviser; not confirmed.

- **Product authority and technical authority.** The Architect decides
  promises, accepted outcomes and permissible consequences. Engineers derive
  reliable mechanisms.
- **Three things often run together.** A capability that is required, a
  mechanism that provides it, and a combination that is merely permitted.
- **Work and attestation.** Preserving work is distinct from preserving the
  validity of an attestation about it. Invalidating an attestation revokes its
  authority. It does not erase the record that the attestation was made and
  later invalidated. A withdrawn safety certificate stays in the file, marked
  withdrawn.

The collection also states: "Successor design does not inherit Legacy
remediation requirements." What was learned from the existing implementation is evidence
for design ([research evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/README.md)), not a requirement.

## The Airlock Problem

As the advisers' collection records it, the Architect stated this concern on
2026-11-30 as the largest anticipated failure mode. It is the operator's testimony, not a measured frequency.

Decisions put to the person in charge are either trivial or prohibitively
complicated. Issue numbers stand in for explanations. Options come without
trade-offs. Batches of many decisions overwhelm judgement. An accidental or
misregistered approval can have serious consequences.

The Architect's deliberately nonsensical illustration, kept verbatim:

```text
"OPERATOR! A decision is needed! Shall we reverse-distribute the chrystal matrix? The hopscothcety has become entangled with the historical records, and as such the laser grid alignment has consequently shown a deterioration in the artificial gravity enforcement! 

Realign?

a. Yes ( recommended )
b. No
c. other
"

'euhm, yes. I guess'

"THE OPERATOR HAS SPOKEN. AIRLOCK THE ORGANICS!"
```

The Architect's representative response, as the collection records it:

> I can not rule on this, you have given me a slew of issue numbers that mean
> nothing to me, you haven´t described the problem, and your suggested options
> do not contain a trade-off description. Try again, interview me on at the
> time, rather than give me 20 decisions to make, give me enough context and
> trade-off descriptions TO ACTUALLY MAKE A FUCKING CHOICE

The Architect on the example: it "serves a serious architectural purpose:
demonstrating the difference between nominal human authorisation and
meaningful human governance."

The principle, as the collection states it:

> Human in charge requires intelligible choices, not merely opportunities to
> consent. A recorded approval is not proof of informed judgement.

The collection names five ways this fails. The glosses are this page's.

| Failure | Plain meaning |
|---|---|
| Manufactured authority | An approval is obtained from someone who could not judge it, then cited as their decision. |
| Implementation jargon | The question is put in the machinery's words, not in terms of what the person cares about. |
| Biased recommendations | One option is marked "recommended" without reasons, so the answer is steered. |
| Scope inflation | A narrow yes is treated as permission for something wider. |
| Accountability laundering | Responsibility passes to the person who approved, away from whoever framed the choice. |

### Human authority and authorisation integrity

The Architect keeps two things apart
([direction of 2026-12-01](../../context/architect-direction-2026-12-01-principle-views-authorisation.md)):

| | Establishes |
|---|---|
| **Human authority** | "who has the right to decide" |
| **Authorisation integrity** | "what a particular authorisation actually permits" |

"A system can respect the first whilst violating the second. For instance, an
authorised human may approve an operation whose actual consequences extend
beyond the scope presented to them. The system has obtained permission from
the correct person but has failed to preserve the integrity of that
permission."

Human authority is [INV-12](../../architecture/invariants.md#inv-12-human-in-charge-is-authority-not-a-mandatory-step).
Authorisation integrity is a separate candidate invariant, not a clause of
INV-12: the Architect recommends "keeping it separate", and says the
distinction "deserves explicit architectural attention". It is listed under
[not yet stated](../../architecture/invariants.md#candidates-without-a-number); its wording and number are
not settled.

### Candidate design implications

Candidates, stated as properties of the intended system and its interactions.
Exact mechanisms remain to be designed.

- Routine decisions are delegated within established authority.
- A meaningful decision reaches the person with a plain-language problem, its
  context, the viable options, their trade-offs and consequences, and a
  reasoned recommendation.
- Deliberation can be a conversation, one decision at a time, instead of a
  bulk questionnaire.
- Asking for clarification, deferring and refusing are never read as assent.
- An authorisation is bound to the decision and scope that were understood.
- A consequential or irreversible action resists accidental input and
  ambiguous assent.
- Deliberate friction is proportional to consequences. It is not an approval
  stop applied to everything.
- Exploration, deliberation, commitment and execution are distinguished.
- An illustrative statement is not turned into a binding requirement.

### How this connects

- [Human in Charge](../../context/principles.md#human-in-charge-and-intelligible-choices)
  says who holds authority; this concern says when that authority is hollow.
- [Deliberate friction](../../context/principles.md#deliberate-friction) keeps
  stops where judgement matters; this concern asks that a stop be intelligible.
- [INV-12](../../architecture/invariants.md#inv-12-human-in-charge-is-authority-not-a-mandatory-step)
  separates authority from approval at every step; it does not say that an
  approval is informed.
- [QA-11 usability](../../architecture/quality-attributes.md#qa-11-usability) covers what the
  operator has to understand in order to act.
- [AS-10](../../architecture/acceptance-scenarios.md#scenario-notes) is the candidate scenario.
- Research, not guidance: the
  [semantic firewall](https://github.com/open-kitty/wayfinder/blob/main/docs/research/architectural-coherence/README.md#a-candidate-practice-the-semantic-firewall)
  is a neighbouring candidate practice about how a decision is put to the
  person deciding. The two are kept separate.

Assurance is the last of the seven steps of
[architectural elaboration](../../plans/architectural-elaboration.md) and feeds
back into earlier ones. That model shows design dependencies, not phase gates.
