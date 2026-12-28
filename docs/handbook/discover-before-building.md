---
title: Discover the capability before building it
description: "The operational variation of the Agentic Reasoning Scaffold: realise a capability with an agent and existing tools, learn from real work, then decide what to build, if anything."
doc_status: active
updated: 2026-12-18T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:58:03Z
type: Guide
kind: Explanation
tags: [handbook, pattern, agentic-learning-scaffold, agentic-reasoning-scaffold, evolution, capabilities, realisation, coordination]
audience:
  - profile: architect
    guidance_text: "The principle, the seven steps and the scope are the direction you gave with your delegate. The formulation, the heuristics and the examples are this page's. Check that the five distinctions hold."
  - profile: kitty-maintainer
    guidance_text: "Nothing here commissions software or retires any. Use it to ask whether a coordination need is understood well enough to build for."
  - profile: software-engineer
    guidance_text: "A responsibility does not need its own application. Read the approach and the counterexamples before proposing a service."
  - profile: innocent-bystander
    guidance_text: "Do a job by hand, with a good assistant and good notes, before you buy or build a machine to do it. Read the first two sections."
related:
  - handbook
  - handbook/evolutionary-assessment
  - handbook/delegating-to-specialists
  - handbook/failure-patterns
  - architecture/domain/capabilities-and-realisations
  - architecture/domain/undertakings-and-coordination
  - plans/composition-experiment
  - adr/0005-problem-space-direction-and-authority-over-meanings
  - adr/0009-discover-the-operational-capability-before-its-software-realisation
  - ref: context/architect-commission-2026-12-18-living-blueprint
    note: The commission that asks for this page, and the Architect's answers on it.
sidebar:
  order: 9
---

# Discover the capability before building it

> **Discover the operational capability before committing to its software
> realisation.**
>
> — principle agreed by [the Architect] and [the Architect's delegate],
> 18 December 2026

*Guidance on how capabilities evolve. It is recommended practice, not
governance: it adds no directive, no check and no mandatory phase.*

> [!NOTE]
> **Standing.** The principle, the seven steps, the scope and the
> architectural direction are quoted from the commission of 18 December
> 2026 ([source record](../context/architect-commission-2026-12-18-living-blueprint.md)).
> The decision to recommend the approach is
> [ADR-0009](../adr/0009-discover-the-operational-capability-before-its-software-realisation.md),
> and its status is stated there. That decision recommends the seven
> steps. It does not approve this page. Everything else here was written
> by the session that prepared the page: the forces, the consequences,
> the heuristics, the distinctions and the examples. It stays
> **Candidate**. The examples are evidence from one environment over about
> two days
> ([Operation Living Blueprint](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-living-blueprint-2026-12/README.md)).

## The pattern

A capability is first realised by an agent, using guidance and tools that
already exist, on real work. What that work teaches is kept. Once the
operation is understood and repeatable, and where it is justified, a more
durable realisation may be chosen. Software is one option among several.

"Learning" here means that operational knowledge accumulates and is kept:
in guidance, procedures, collaboration contracts, toolguides and decision
boundaries. It does not assume the model learns or remembers anything.
What the next session knows is what was written down.

**What this adds to what Wayfinder already has.** Much of the pattern is
already established:

- Responsibilities precede decisions about their technical realisation
  ([ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md),
  decision 1).
- [A capability need not mean new software](./evolutionary-assessment.md#a-capability-need-not-mean-new-software).
- Experience may be reflected on and codified "where useful", with "no
  mandatory loop". This is UCap-18 on the
  [capability view](../architecture/domain/capabilities-and-realisations.md#capabilities),
  and the
  [recipe loop](../architecture/domain/undertakings-and-coordination.md#mission-types)
  for Mission Types.

Relative to that material, the pattern brings two things. Both come
largely from the original Agentic Reasoning Scaffold
([below](#two-forms-and-where-the-pattern-comes-from)), as relayed:

- an **agent as the provisional realisation**, while what it does is
  being understood;
- a view on **when** to commit to a durable realisation: after the
  operation is understood, not as a substitute for understanding it.

The operational variation's own contribution is narrower. It applies that
reasoning to operational capabilities such as coordination, and it allows
a durable realisation that need not be deterministic software.

Steps 4 to 6 below are UCap-18's reflecting and codifying, applied to how
a capability is realised. They are not a separate loop.

## Two forms, and where the pattern comes from

The pattern is not new to Open Kitty. According to a relayed account, it
extends one that [the Architect] formulated earlier.

**The original: the Agentic Reasoning Scaffold.** As relayed, [the
Architect's delegate] reports recovering [the Architect]'s discussion of
24 February 2026. That discussion named the pattern the *Agentic
Reasoning Scaffold* and its artefact `agentic-reasoning-scaffold.md`. As
relayed, it describes:

> a temporary, instrumented reasoning layer that executes ambiguous logic
> under Human-in-Charge oversight, captures structured traces, extracts
> sufficiently understood behaviour into deterministic implementations,
> progressively routes stable cases away from the scaffold, and eventually
> retires it.

This account is relayed twice, from the delegate through the Root
Dispatcher. Where the artefact is kept is unverified. [The Architect]
judged that not important enough to pursue
([confirmation](../context/architect-commission-2026-12-18-living-blueprint.md#confirmation)).

**The operational variation** is the subject of this page. It carries the
same reasoning from ambiguous logic to operational capabilities. In it,
"the agent itself provisionally realises the operational capability".
The scaffold is not around software being built. It is around the agent
doing the work: its skill, its brief and its toolguides. What is learned
concerns the operation itself: what it needs, who decides what, and where
it fails. The original extracts into deterministic implementations. The
variation's durable realisation "need not be deterministic software":
guidance, a specialist agent, deterministic tools, another arrangement,
software, or a combination are all legitimate. The example used on this
page is the Root Dispatcher and the Landers in Cloud Kitty
([below](#examples)).

**The names, and one discrepancy.** The commission and the relayed
account describe the same original differently:

- **The commission** names it the "Agentic Learning Scaffold", "in which
  an agent helps create an exploratory implementation". It calls this
  page's subject "its operational variation".
- **The relayed account** names it the "Agentic Reasoning Scaffold" and
  says the scaffold itself executes the logic, then is retired once
  stable cases are routed away. That is closer to the operational
  variation than the commission's sentence suggests.

This page follows the relayed account. [The Architect] has since named
the pattern: "the name to use would be agentic proxy or agentic reasoning
scaffold. The name itself is less important than the pattern itself"
([confirmation](../context/architect-commission-2026-12-18-living-blueprint.md#confirmation)). This page uses *Agentic Reasoning
Scaffold*, and *agentic proxy* is an accepted alternative.
"Agentic Learning Scaffold" stays only where the commission is quoted.

## Context

The architecture states responsibilities and capabilities, not
components. A capability "may be realised by a human practice, by
configuration, by an existing tool or by software". Also: "an operator
coordinating by hand carries all of them without any software"
([capability view](../architecture/domain/capabilities-and-realisations.md#how-to-read-the-view)).
Agent harnesses can now do much of what a coordinating service would do.
They can start and brief sessions, carry messages, read the state of a
repository and ask a person for a decision.

**Cloud Kitty** is one such environment: the operator's cloud environment
for agent sessions. In it, one **Root Dispatcher** session commissions a
session for each undertaking, and a persistent **Lander** session for
each repository lands pull requests.

The pattern matters most for the higher-level coordination capabilities.
The commission names six:

- decomposing and delegating an Undertaking;
- coordinating concurrent work;
- monitoring progress and handing work over;
- managing dependencies and sequence;
- asking the operator for decisions;
- coordinating review, integration and landing.

These are mostly UCap-01, 02, 04, 05, 07, 12 to 14, 16, 21 and 24 to 28
on the
[capability view](../architecture/domain/capabilities-and-realisations.md#capabilities).
They are the capabilities most tempting to build an orchestrator for,
and the ones least understood in practice.

## Problem

A team can see that a responsibility exists before it knows what carrying
it out involves. Building software at that point fixes a guess. The guess
becomes an interface, a state model and a component with a lifetime of
its own, and later learning has to work against it.

The ecosystem has recorded costs of that kind. Event Horizon rejected
generated copies of existing machinery because they "would automate its
maintenance without addressing the underlying responsibility problem".
It also asked not to "prescribe a new service, shared library or
universal execution framework without establishing its necessity"
([disposition](../context/architect-disposition-2026-12-17-event-horizon.md),
D-6). Native Kitty found "diminished independent utility despite
increasing integration breadth"
([disposition](../context/architect-disposition-2026-12-16-native-kitty.md)).

Not building can fail as well. Improvised work teaches nothing if nothing
is kept, and an agent can bypass instruments that already exist
([counterexamples](#counterexamples)).

## Forces

- **Understanding comes from doing.** The direction of 1 December 2026
  asked to "observe actual boundary interactions before committing to
  automated integration"
  ([source record](../context/architect-direction-2026-12-01-coherence.md#3-practical-composition-and-integration)).
- **Software commits early.** What a service fixes is costly to change.
  The cost of building it is easy to mistake for its value
  ([sunk cost](./evolutionary-assessment.md#biases)).
- **Agents are capable but not consistent.** The same guidance yields
  different conduct in different sessions. Where no judgement is needed,
  a deterministic rule is cheaper.
- **Authority does not move with capability.** An agent that can start
  sessions, merge or post does not thereby hold the right to do so
  ([delegating to specialists](./delegating-to-specialists.md);
  [ways of working](../operations/ways-of-working.md#authority-and-participation)).
- **Guidance has a cost too.** Each new rule competes with the others for
  attention. It drifts when it is retyped, and it can become ceremony.
- **Independent utility.** A capability should be useful without
  compulsory mediation: "The objection is to unnecessary compulsory
  mediation, not indirection itself"
  ([Native Kitty disposition](../context/architect-disposition-2026-12-16-native-kitty.md),
  D2).

## The approach

The seven steps are the commission's, quoted in bold. They describe how
understanding usually grows. They are not phases. A capability can stop
at any step or go back to an earlier one, and a step that adds nothing
can be skipped. The notes under each step are this page's.

1. **"Identify the capability, its purpose, expected outcomes, authority
   and constraints."** Find the capability row and the guarantees it must
   keep. Before writing any guidance, recover the guidance, profiles and
   instruments that already exist (the candidate pattern *Capability
   Archaeology*).
2. **"Provide an agent with a lightweight skill or other appropriate
   guidance, allowing it to perform the capability using available
   tools."** Point to existing guidance; don't retype it
   ([commission the undertaking, not the operating manual](./delegating-to-specialists.md)).
3. **"Exercise the capability through actual work."** Use real
   undertakings, not a demonstration. Outward actions stay with whoever
   holds the authority for them.
4. **"Capture consequential observations, difficulties, interventions,
   failure modes and incorrect assumptions."** Keep successes and
   failures together. Leave out what changes no later decision.
5. **"Refine the working arrangement, guidance and tools in response to
   that experience."** Decide for each failure whether it calls for
   anything. Often it does not. A slip is a slip, and guidance that
   already existed may only have needed to be applied.
6. **"Distil useful operational knowledge into procedures, collaboration
   contracts, toolguides and decision boundaries."** Use the artefact
   kinds that already exist.
7. **"Where justified, extract sufficiently understood and repeatable
   operations into deterministic software or establish another durable
   realisation."** This is a contextual architectural decision. It is not
   a mandatory transition to software, and it has no numerical maturity
   threshold. Choose among the
   [seven alternatives](./evolutionary-assessment.md#seven-alternatives).
   The choice belongs to whoever holds that authority.

"Building software is not a mandatory conclusion." The final realisation
"may remain an authored skill, use a dedicated specialist agent, consist
of deterministic tools, or combine several independently useful
capabilities". Different operations within one capability can end in
different places.

**What to consider at step 7.** [The Architect's delegate] gave these
considerations with the approval
([direction 2](../context/architect-commission-2026-12-18-living-blueprint.md#confirmation)):

- how well the responsibility is understood;
- recurring behaviour, as against contextual judgement;
- the variations and failures observed;
- the guarantees required;
- the expected benefits;
- the lifecycle costs.

"Retaining the agentic realisation is legitimate. Understanding permits
automation; it does not oblige it."

Two illustrations are this page's own (**Candidate**):

- An operation that needs no judgement and keeps failing in agent hands
  is a good candidate for a check or a repository setting.
- An operation that needs judgement may still be worth a durable
  realisation, such as a dedicated specialist agent. Or it may stay as it
  is.

```mermaid
flowchart LR
  I["1 Identify"] --> G["2 Lightweight guidance"]
  G --> X["3 Exercise on actual work"]
  X --> C["4 Capture"]
  C --> R["5 Refine"]
  R --> X
  R --> D["6 Distil"]
  D --> E{"7 A contextual decision"}
  E -- "extract" --> V["A durable realisation:<br/>skill, specialist agent, tools,<br/>a setting, software, or several"]
  E -- "retain or keep learning" --> X
```

*A reading aid, not a lifecycle. Nothing here is a gate.*

## Consequences

**What it gives.**

- The capability is in use while it is being understood. Undertakings are
  coordinated today, with no service.
- If software is built, it is built for an operation that has been
  observed, against guarantees tested in practice.
- Knowledge outlives sessions and models, because it is kept in guidance
  and records, not in anyone's memory.
- Each capability can be decided on its own. Decomposition may stay with
  an actor while a merge rule becomes a check.

**What it costs.**

- People carry load that software might carry. In Cloud Kitty, the
  operator is the single point of relay and of consent.
- Conduct varies between sessions, and some slips recur until a rule
  takes them over.
- Continuity depends on records. Where only pull requests, issues and
  transcripts are kept, a session whose context is compacted continues
  from summaries.
- Agents may act through a person's credentials. In Cloud Kitty, Landers
  merge through the operator's account, under the operator's ruleset
  exception. GitHub's identity alone does not tell the agent's act from
  the operator's. That arrangement is retained provisionally. The
  operational record should keep three things apart: the operator's
  authorisation, the Lander's execution and the authenticated GitHub
  identity. It should not present agent execution as the operator's own
  ([direction 3](../context/architect-commission-2026-12-18-living-blueprint.md#confirmation);
  [evidence, section 6](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-living-blueprint-2026-12/README.md#6-limits-that-remain)).
- Distilling takes effort and judgement, and is easy to skip.

## Limitations

- **It does not demonstrate event-mediated coordination.**
  Event-mediated execution is "a candidate interaction mechanism, not a
  mandatory characteristic of collaboration"
  ([ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md)),
  and the intended architecture permits it. The arrangement observed
  relies on direct messages and the operator. It shows neither that
  events are needed nor that they are not.
- **It is not qualification.** A provisional realisation gives
  exploration evidence. It does not prove that a capability's guarantees
  hold ([composition experiment](../plans/composition-experiment.md#purpose)).
- **It cannot exceed the harness.** An agent cannot coordinate what it
  cannot reach. In Cloud Kitty, sessions cannot reach the Architect's
  advisers or their lab.
- **It does not say when to stop.** "Where justified" is a judgement.
- **The evidence is thin.** It comes from one environment over about two
  days, and the coordinating session reported most of it about itself.

## Examples

| Example | What it shows | Standing |
|---|---|---|
| The Root Dispatcher and the Landers in Cloud Kitty ([evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-living-blueprint-2026-12/README.md)) | Steps 2 to 5. The six coordination responsibilities named in the commission are carried out in part by agent sessions, harness tools, `gh api` and the operator, with no orchestration service. Landing queues were merged, a stale status claim was caught by checking its source, and handovers were relayed. | Observed in one environment. Mostly relayed by the session that did the work. Sequencing is relayed, not observed. |
| *Commission the undertaking, not the operating manual* ([delegating to specialists](./delegating-to-specialists.md)) | Steps 4 to 6. A Lander missed the landing guidance because its commission retyped the rules. The lesson became a delegation habit, with no tool and no check. | The habit is **Candidate**. The incident is relayed. |
| The Receptionist candidate ([Front Door](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-front-door-2026-12/README.md)) | Steps 1 and 2. Recover what exists first, and find that the gap is reach, not content. Then propose a thin skill, judged by behaviour against an arm without it. | Candidate design. Not trialled. |
| The composition experiment ([plan](../plans/composition-experiment.md)) | The same reasoning applied between components: coordinate "by any suitable means", and observe the crossings before automating. | Draft plan. Its parent is the candidate pattern *Manual Composition Before Automation* (CG-PAT-004). |
| `docs-build` and `main` ([evidence, section 7](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-living-blueprint-2026-12/README.md#7-candidates-for-a-durable-realisation)) | Step 7. A rule with no judgement in it failed once in agent hands, and a repository setting would realise it. | A candidate, not acted on |

## Counterexamples

These are cases where the pattern is misapplied, or is the wrong choice.

- **Improvising past existing instruments.** "Using available tools" is
  not leave to ignore the ones meant for the job. False Dawn found that,
  left to choose, no session ran a Mission or a governed Op
  ([standing orientation](https://github.com/open-kitty/wayfinder/blob/main/docs/research/standing-orientation-2026-12/README.md)).
  A Lander hand-rolled a landing script although landing guidance
  existed
  ([Front Door](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-front-door-2026-12/README.md)).
  Step 1 is to recover what exists.
- **Guidance for every slip.** Adding a rule after each failure produces
  the accretion this pattern is meant to avoid. A typo, an ordering slip,
  or a rule that was available and not applied usually needs nothing new.
- **Staying provisional where a rule would do.** An operation that needs
  no judgement and keeps failing in agent hands should not stay there for
  the sake of the pattern. Merging before the checks a landing relies on
  have finished is one such operation.
- **Execution presented as authorisation.** A provisional realisation
  that acts through a person's credentials must not let the record read
  as if the person acted. Keep the authorisation, the execution and the
  authenticated identity apart in the operational record. Some Cloud
  Kitty landings record where the instruction was given, and some do
  not.
- **A provisional realisation that becomes an authority.** An agent's
  working notes, or a skill's copied rules, must not become a second
  source of meaning beside the one that owns it
  ([Event Horizon disposition](../context/architect-disposition-2026-12-17-event-horizon.md),
  D-6 and D-7).
- **A skill that only routes.** "A native artefact whose only content is
  an instruction to enter a coordination arrangement delivers nothing a
  performer can use alone"
  ([Native Kitty](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-native-kitty-2026-12/README.md)).
- **A readiness claim without the reading.** Guidance that makes an agent
  announce it is ready, without the work behind the claim, captures
  nothing
  ([Front Door source recovery](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-front-door-2026-12/source-recovery.md)).
- **Where a mistake cannot be undone.** Where a slip would be
  irreversible or harmful, learning by doing is too expensive. Decide the
  rule first, and use the pattern on what surrounds it.

## Five distinctions to keep

| Keep apart | From | In this pattern |
|---|---|---|
| **Observed behaviour** | Intended architecture | The Cloud Kitty arrangement is evidence. It is not the design of operational coordination, and it does not become one by working. |
| **Useful operational practice** | Performative adherence | Capture what changes a later decision. A record that exists only to show the steps were followed is the [proxy](../context/glossary.md#behaviour-and-governance), not the purpose. |
| **Stable reasoning** | Decisions that need contextual judgement | The principle and the recommendation are stable. Step 7 is a contextual architectural decision with no threshold. Whether a given operation is understood and worth extracting is judged case by case, by whoever holds that authority, and retaining the agentic realisation is a legitimate outcome. |
| **Established responsibilities** | Their current implementation | The capability rows are the architecture's intended statements (Candidate). A Root Dispatcher session, a Lander and the operator's relay are how they are carried out here, today. |
| **Recommended practice** | Mandatory governance | This page recommends. It adds no directive, enforcement or lifecycle phase, and no Undertaking is out of order for not following it. |

## Not the same as its neighbours

| Pattern | Its distinct point | Defined in |
|---|---|---|
| Reflect and codify (UCap-18); the recipe loop | Turn experience into reusable recipes, where useful. This pattern applies the same reflection to *how a capability is realised*, and adds when to commit to a durable realisation. | [Capability view](../architecture/domain/capabilities-and-realisations.md#capabilities); [Mission Types](../architecture/domain/undertakings-and-coordination.md#mission-types) |
| Capability Archaeology (CG-PAT-006) | Recover what existing realisations already do. This pattern's step 1 relies on it. | [Common Ground research catalogue](https://github.com/open-kitty/wayfinder/blob/main/docs/research/common-ground/patterns-and-anti-patterns.md), candidate |
| Manual Composition Before Automation (CG-PAT-004) | Compose *components* by hand before automating their integration. This pattern has an agent realise a *capability* before its realisation is decided. | [Common Ground research catalogue](https://github.com/open-kitty/wayfinder/blob/main/docs/research/common-ground/patterns-and-anti-patterns.md), candidate |
| Independent utility (CG-PAT-008) | A capability is useful without compulsory integration. This pattern keeps that open while the realisation is undecided. | [Glossary](../context/glossary.md#evolutionary-assessment), candidate |
| Evolutionary assessment | Choosing among seven alternatives for an existing realisation. This pattern bears on when there is enough understanding to choose. | [Evolutionary assessment](./evolutionary-assessment.md) |
| Rewrite Death Spiral | Replacement that keeps the generating mechanism. A premature service is one way to start it. | [Glossary](../context/glossary.md#patterns-and-anti-patterns), candidate |
| Extraction theatre | A part moved to its own home that still cannot stand alone. Step 7 extracts only an operation that is already understood, and only when that is judged worthwhile. | [Failure patterns](./failure-patterns.md#erosion-while-structure-changes) |
| Compensatory complexity | Machinery that offsets weaknesses elsewhere. Guidance added for every slip is its documentary form. | [Glossary](../context/glossary.md#complexity-and-assurance) |

## Open questions

- Is the relayed account of the original faithful to
  `agentic-reasoning-scaffold.md`? Its location is unverified, and [the
  Architect] does not ask for it to be pursued.
- What do the coordination needs behind the relay burden actually
  require? The burden is evidence for telling a named addressee (UCap-10)
  and durable coordination history (UCap-11). [The Architect's delegate]
  asks that the needs be investigated through the existing provisional
  realisation before any notification or persistence mechanism is chosen,
  keeping delivery apart from decisions that need the operator's
  judgement ([direction 4](../context/architect-commission-2026-12-18-living-blueprint.md#confirmation)). Whether events would serve
  is part of that question.
- Should a repository setting that already realises a repeatable rule,
  such as a required check, be the first realisation considered at
  step 7?
- Where is step 6's knowledge kept when it concerns the ecosystem as a
  whole and not one repository? Today it is split between Wayfinder's
  handbook, open-packs procedures and toolguides, and session
  orientation.

## Sources

- [Commission of 18 December 2026](../context/architect-commission-2026-12-18-living-blueprint.md),
  for the principle, the direction, the seven steps and the scope.
- [ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md),
  decision 1.
- [Operation Living Blueprint](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-living-blueprint-2026-12/README.md),
  for the Cloud Kitty evidence and its labels.
- [Capability view](../architecture/domain/capabilities-and-realisations.md),
  [Mission Types](../architecture/domain/undertakings-and-coordination.md#mission-types)
  and [evolutionary assessment](./evolutionary-assessment.md), for
  capabilities, realisations, reflecting and codifying, and the seven
  alternatives.
- [Direction of 1 December 2026](../context/architect-direction-2026-12-01-coherence.md),
  section 3, and the [composition experiment](../plans/composition-experiment.md).
- Dispositions of [Native Kitty](../context/architect-disposition-2026-12-16-native-kitty.md)
  (D2) and [Event Horizon](../context/architect-disposition-2026-12-17-event-horizon.md)
  (D-6, D-7).
- [Delegating to specialists](./delegating-to-specialists.md), and
  Operation Front Door's
  [findings](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-front-door-2026-12/README.md).
