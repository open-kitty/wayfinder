---
title: Principles
description: The architectural principles that guide Spec Kitty decisions, each with its consequence for design and for this knowledge base.
doc_status: active
updated: 2026-12-31T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Context
kind: Explanation
tags: [principles, intended-architecture]
related:
  - context/vision
  - architecture/invariants
  - ref: architecture/quality-attributes
    note: The operator-experience principles refine QA-11 usability, QA-12 adoptability and QA-13 enjoyability.
  - ref: context/inception-dossier
    note: Founding principles in section 02 of the dossier.
  - ref: architecture/assurance
    note: The Airlock Problem, a candidate refinement of Human in Charge and deliberate friction.
  - ref: context/founding-sources
    note: The standing of the six operator-experience principles.
  - ref: context/architect-rulings-2026-11-29
    note: Section 1 retains the operator-experience principles as intended direction.
  - ref: context/architect-direction-2026-12-25-architectural-affordances
    note: The architectural-affordances heuristic and the bidirectional Conway feedback hypothesis.
  - context/methodology
  - ref: context/architect-guidance-2026-12-26-delivery-and-preservation
    note: The three delivery and preservation principles, confirmed first-hand.
  - ref: context/architect-direction-2026-12-31-information-outlives-applications
    note: The principle that information outlives applications, given first-hand.
sources:
  - resource: https://github.com/open-kitty/spec-kitty/blob/b77416b899be7699080ea99ea8eb425dc3bd036d/docs/reports/architecture-recovery-assessment/2026-11-28/direction/steer-2026-11-29.md#9-operator-experience-and-system-feel
    title: Evidence only - the steer of 2026-11-29, section 9, where the six operator-experience principles were first recorded. Not a founding source.
---

# Principles

The principles that guide architectural decisions for Spec Kitty, and what
each one means for design. The repository
[README](https://github.com/open-kitty/wayfinder/blob/main/README.md#architectural-principles)
states the first six in full. This page adds their consequences, the six
operator-experience principles, two principles from the
[inception dossier](./inception-dossier.md), the Architect's principles for
[delivery and preservation](#delivery-and-preservation) and for the
[preservation of information](#preservation-of-information), and candidate
guidance on architectural affordances for agentic engineering.

## Principles from the README

| Principle | Consequence for design |
|---|---|
| Intent precedes implementation | Requirements come from purpose, quality attributes and deliberate trade-offs. Existing code, tests, ADRs and tracker issues are evidence and context, never requirements by default. |
| Preserve guarantees, not mechanisms | A mechanism may be replaced, consolidated or retired once the guarantee it served is assured some other way. Acceptance criteria say what must hold, not how. |
| Independent evolution | Each component stays buildable, operable and evolvable within its responsibility and contracts. Wayfinder is never required at build or run time ([INV-10](../architecture/invariants.md#inv-10-wayfinder-is-design-time-only)). |
| Explicit authority | Authority comes from explicit approval, not from a document existing, being repeated or being distributed ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)). |
| Human in Charge | Humans hold authority over objectives, governance, delegation and architectural decisions. Human participation in every operation is not mandatory ([INV-12](../architecture/invariants.md#inv-12-human-in-charge-is-authority-not-a-mandatory-step)). |
| Operator experience matters | The complexity an operator sees reflects the work, not the implementation ([QA-11](../architecture/quality-attributes.md#qa-11-usability) to [QA-13](../architecture/quality-attributes.md#qa-13-enjoyability)). |

### Human in Charge and intelligible choices

"Human in charge requires intelligible choices, not merely opportunities to
consent. A recorded approval is not proof of informed judgement." This is a
candidate refinement from the collection prepared by the Architect's advisers
and handed over on 2026-12-01 (the advisers' collection). The Architect named
the failure the Airlock Problem and called it the largest anticipated failure
mode. It is described on
[architectural assurance](../architecture/assurance.md#the-airlock-problem).
It does not change the README's wording of the principle.

## Operator experience

Six principles say how Spec Kitty should feel to use. The Architect retained
them as intended architectural direction in the
[rulings of 2026-11-29](./architect-rulings-2026-11-29.md) (section 1). They
were first written down in a steer filed with the architecture-recovery
investigation;
[source records](./founding-sources.md#the-operator-experience-principles)
says what that means for their standing.

The principles refine the candidate quality attributes [QA-11 usability](../architecture/quality-attributes.md#qa-11-usability),
[QA-12 adoptability](../architecture/quality-attributes.md#qa-12-adoptability) and
[QA-13 enjoyability](../architecture/quality-attributes.md#qa-13-enjoyability).

### Progressive disclosure

Complexity is available on demand. Refines QA-11 and QA-12.

### Interaction economy

Effort is proportionate to intent and consequences. Refines QA-11.

### Expressive coherence

Expose the conceptual model rather than implementation history. Refines QA-11 and
QA-12.

### Deliberate friction

Remove friction from expressing intent; preserve friction where exercising
judgement matters. Refines QA-11. The dossier's principle "Operator experience
matters" has nearly the same wording
([section 02](./inception-dossier.md#02-vision-and-design-principles)). The
[inception brief](./inception-brief.md#quality-attributes-for-initial-consideration)
adds: preserve deliberate friction where judgement, safety or governance
requires a stop, and do not optimise indiscriminately for fewer interactions.
A candidate from the advisers' collection states the other side: friction is
proportional to consequences, "not indiscriminate approval gates"
([the Airlock Problem](../architecture/assurance.md#candidate-design-implications)).

### Interaction continuity

Retain identity, context, intent and progress across interaction surfaces.
Refines QA-11.

### Enjoyability

Positive engagement is an independent quality attribute. Refines QA-13.

The same steer also says: "A simple mission should feel simple. A complex
organisational programme should remain expressible without requiring
fundamentally different coordination mechanics." That sentence is not one of
the six principles. The Architect's
[answer Q-12](../plans/open-decisions.md#settled-earlier) of
2026-11-29 retains it as intended direction.

## Delivery and preservation

Three principles of the Architect's, confirmed first-hand on 26 December
2026 ([source record](./architect-guidance-2026-12-26-delivery-and-preservation.md)). They are qualified by fitness for purpose,
proportionate assurance, explicit trade-offs and demonstrable consumer
utility. They add no perfectionism, release gate, compliance test or
supervisory machinery.

### Reduce scope, not engineering quality

"Prioritisation determines what we work on; it does not lower the standard
of the work." Critical-path prioritisation concentrates effort on the
capabilities an objective needs, and on their dependencies.

It does not authorise:
- compromising architectural integrity;
- deferring necessary implementation behind transitional machinery;
- accepting known defects that defeat the intended capability;
- substituting declarations of capability for working functionality;
- introducing avoidable technical debt to accelerate publication.

Optional capabilities, unrelated improvements and speculative machinery
are deferred instead. "Engineering quality means fitness for the agreed
purpose, not perfectionism, exhaustive assurance or maximal feature scope."
Genuine trade-offs and changes to agreed requirements are made explicit.

### Historical availability is not a maintenance obligation

Historical versions, archived repositories, Git history and published
artefacts preserve lineage. They let historical implementations go on being
used. They do not oblige a contemporary implementation to preserve
superseded architecture, interfaces, methodologies or incidental behaviour.

Four things are kept apart:
- historical preservation from continued maintenance;
- attribution from operational dependency;
- historical availability from backwards compatibility;
- legitimate consumer requirements from inherited implementation details.

"Compatibility must be justified by an actual requirement, not presumed."

*Since 29 December 2026* (the Architect's
[clarification](./architect-clarifications-2026-12-29-retirement-compatibility-reachability.md#2-compatibility), first-hand):
"Compatibility obligations follow actual consumers, not version numbers."
Publishing a release candidate or an intermediate pack version "creates no
support commitment". A documented replacement or export is considered first;
an automated migration, adapter or fallback "needs a demonstrated consumer
need". Commitments actually made, security, data integrity and the safe
handling of work in progress still hold.

### Breaking changes are acceptable; broken software is not

"Deliberate withdrawal of an obsolete capability is fundamentally different
from failing to provide a capability that the system claims to support."

- Document breaking changes honestly.
- Provide a coherent implementation of the newly established architecture.
- Introduce no compatibility layers, duplicate implementations or
  transitional machinery without demonstrated need.

### An illustration: Events 13

The Events reconstruction found competing Java and Python implementations
and semantic drift between them. A squad (the research squad, in the
Operator's words; a scoping squad, in ADR-0011's) prepared three options for
the Operator. In the Operator's account, its initial recommendation was to
keep the Python domain package for another release. That would have
published sooner and deferred the actual migration of clients.

The Operator rejected it and confirmed the full cut
([ruling of 26 December 2026](./architect-ruling-2026-12-26-events-full-cut.md)):
- Java services only, behind authoritative OpenAPI contracts;
- generated clients, following Charter's approach;
- factual projections and persistence owned by Events;
- Core consuming the service rather than rebuilding ledger semantics;
- the redundant Python distribution retired before 13.0.0.

Events 13 stays the immediate objective, and that priority does not
justify compromising the architecture it needs. This illustrates a rejected
engineering proposal, not an observed production failure. Public provenance
(evidence, not intended architecture): Events'
[ADR-0011](https://github.com/open-kitty/spec-kitty-events/blob/ba656773/docs/adr/0011-events-becomes-java-only.md)
at `ba656773`, which records the three options and the ruling. It landed from
[pull request 437](https://github.com/open-kitty/spec-kitty-events/pull/437),
as the Events implementer reports, for
[issue 436](https://github.com/open-kitty/spec-kitty-events/issues/436), whose
status was not checked here.

### How they read with the principles above

This is the page's reading.

| Principle | How these read with it |
|---|---|
| [Preserve guarantees, not mechanisms](#principles-from-the-readme) | The same direction from the other side. A mechanism may be retired once its guarantee is assured another way. Its history stays available, but its maintenance does not continue. First-hand, not this page's reading: where it competes for authority with its successor, or bypasses it, it is retired before the transfer or together with it; the guarantee and a working route remain until the replacement is available, and where the old mechanism is the only route the change is made in one step ([clarification of 29 December 2026](./architect-clarifications-2026-12-29-retirement-compatibility-reachability.md#1-retirement-order)). |
| [Independent evolution](#principles-from-the-readme) | A component evolves within its contracts. A superseded contract is withdrawn honestly, not kept alive by default. |
| [One authoritative home](#one-authoritative-home-per-knowledge-item) | Replaced decisions and compatibility mechanisms "do not keep authority silently". Historical availability keeps the lineage without the authority. |
| [Deliberate friction](#deliberate-friction) and [architectural affordances](#architectural-affordances-for-agentic-engineering-candidate-guidance) | Consistent with "Remove unnecessary friction from legitimate work first … do not compensate for an unusable interface with more procedural enforcement". Neither principle introduces enforcement; quality is held by fitness for purpose. |
| [OCDD](./methodology.md) | Evidence-informed and evolutionary: trade-offs are explicit, and consumer utility is demonstrated rather than presumed. |

## Preservation of information

Given by the Architect first-hand on 31 December 2026
([source record](./architect-direction-2026-12-31-information-outlives-applications.md)),
in these words:

### Information outlives applications

> Information should outlive the applications entrusted with it.
> Applications should possess sufficient authority to preserve its
> integrity, but no unnecessary authority over its continued existence.

- Distinguish information ownership, custody, domain authority,
  physical persistence, interpretation and presentation.
- Preserve meaningful information independently of the lifetime
  of any particular application or implementation.
- Prefer portability before pluggability. Establish viable access,
  preservation, export, recovery and replacement before introducing
  interchangeable persistence mechanisms.
- Assurance follows authority. Verify guarantees at the responsibility
  that establishes them, rather than duplicating assurance across
  implementations and consumers.
- Operator ownership does not imply unrestricted mutation or
  circumvention of legitimate domain invariants.

This principle establishes neither a preferred storage technology
nor a requirement for universal persistence abstractions.
Legitimate retention, confidentiality and deletion obligations remain.

**How it reads with the rest.** This is the page's reading, not part of the
principle.

- *Preserve guarantees, not mechanisms* and *Historical availability is not a
  maintenance obligation* are about implementations: they may go. This
  principle is about what they held: it stays usable after they go. Keeping
  information does not mean maintaining the application that wrote it.
- *Portability* is wider here than in the
  [rulings on Events persistence](./architect-rulings-2026-12-25-events-persistence-and-checkout-independence.md#2-confirmed-reading-and-immediate-boundary)
  of 25 December 2026. There, "the history travels with a repository
  clone and is usable without the original service or storage arrangement",
  and whether it does depends on the arrangement chosen. Here it covers
  access, preservation, export, recovery and replacement. Whether every
  arrangement now owes a way out is the Architect's to say.
- Who owns, keeps and decides each operational fact is on
  [information ownership](../architecture/domain/information-ownership.md).
  Independence from one storage arrangement is
  [INV-05](../architecture/invariants.md#inv-05-coordination-semantics-do-not-depend-on-the-storage-arrangement).

## Architectural affordances for agentic engineering (candidate guidance)

> Make it easy to do the right thing, then make it hard to do the wrong thing.

The Architect's own motto, stated in a conversation with the Navigator on
25 December 2026. This is a practical design heuristic, endorsed in direction;
its explanation of observed agent behaviour remains an intuitive hypothesis,
not an established empirical finding or a mandated repository topology.

Goal-directed performers, human and agentic alike, can find a private
implementation, direct file access or cross-component modification easier
than using an insufficiently accessible public interface. The Architect
retrospectively reports agents bypassing intended APIs in the former
monorepository, creating competing access paths against shared state.
This motivates the candidate phenomenon of *Accessible Boundary Bypass*.
Disproportionate operational complexity was the diagnostic signal, not the
underlying cause. No comparative experiment has established that repository
topology caused the behaviour.

Design the architecturally appropriate collaboration route to be the easiest
legitimate route:

- Provide discoverable, usable published contracts and clients. A component
  should be independently useful; its consumer need not reconstruct its
  internal behaviour or persistence arrangement.
- Make responsibility for authoritative information and decisions explicit.
  Expose the capability the consumer needs, not incidental implementation
  access. Refer genuine capability deficiencies to their owner rather than
  duplicate the owner's logic.
- Give performers context, capabilities and feedback appropriate to their
  responsibilities. Use independent build, release, execution or access
  boundaries where they serve the relevant guarantees.
- Remove unnecessary friction from legitimate work first. Make consequential
  circumvention harder where a genuine guarantee requires it; do not
  compensate for an unusable interface with more procedural enforcement.

Repository, package, process and deployment boundaries are different
instruments. A monorepository can preserve genuine component boundaries;
separate repositories can recreate coupling through shared storage,
implementation mimicry or assurance. No blanket prohibition of monorepositories,
mandatory service decomposition, import policing or additional gate follows.

This guidance complements Independent evolution, Operator experience matters,
Deliberate friction and [OCDD](./methodology.md). Assess its utility through
actual consumer journeys and preserve contradictory evidence; do not infer
causation from removal counts or successful delivery alone. No new research
undertaking, implementation obligation or release prerequisite is established.

**Later the same day** ([direction of 25 December 2026](./architect-direction-2026-12-25-architectural-affordances.md), confirmed
first-hand), the Architect added a second hypothesis and restated the design
implications.

- *Bidirectional Conway feedback*, a hypothesis. Organisational structure
  shapes architecture, architecture shapes how work is organised, and the
  result shapes what the architecture becomes next. This matters most when
  the organisation is constituted dynamically, through agent selection,
  commissioning and delegation. Entangled architecture may encourage
  entangled collaboration. Independently useful components may encourage
  collaboration aligned with responsibilities, through published contracts.
  In the direction's words, both hypotheses are "not established empirical
  outcomes".
- The heuristic, the retrospective observation and the candidate mechanism
  are kept apart. The hypotheses are assessed opportunistically, through
  existing consumer journeys and research evidence.

Not the same as [affordances for serendipity](#affordances-for-serendipity),
which protects the freedom to explore.

## Principles the inception dossier adds

Both are from the [inception dossier](./inception-dossier.md): the first from
section 02, the second from section 09.

### Affordances for serendipity

Protect the freedom to explore, disagree and experiment. Do not mandate or
measure spontaneous creativity.

### One authoritative home per knowledge item

Each item of architectural knowledge lives in one place and is referenced
elsewhere, not copied. Decisions, tests and compatibility mechanisms that have
been replaced do not keep authority silently; they are retired or explicitly
superseded.
