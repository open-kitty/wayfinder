---
title: Discover the capability before building it
description: "The Agentic Learning Scaffold and its operational variation: realise a capability with an agent and existing tools, learn from real work, then decide what to build, if anything."
doc_status: draft
updated: 2026-12-18T00:00:00Z
type: Guide
kind: Explanation
tags: [handbook, pattern, agentic-learning-scaffold, evolution, capabilities, realisation, coordination]
audience:
  - profile: architect
    guidance_text: "The principle and the scope are your direction with your delegate. The formulation, the two forms and the examples are this page's. Check that the five distinctions hold."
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
  - architecture/logical-architecture
  - plans/composition-experiment
  - adr/0009-discover-the-operational-capability-before-its-software-realisation
  - ref: context/architect-approval-2026-12-18-living-blueprint
    note: The commission that asks for this page, and the record of its approval.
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
> **Standing.** The principle quoted above, the scope and the architectural
> direction are from the commission of 18 December 2026
> ([source record](../context/architect-approval-2026-12-18-living-blueprint.md)).
> The decision to recommend the pattern is
> [ADR-0009](../adr/0009-discover-the-operational-capability-before-its-software-realisation.md),
> and its status is stated there. Everything else on this page is
> formulation by the session that wrote it: the names of the two forms, the
> forces, the consequences, the distinctions and the examples. It stays
> **Candidate** until the page itself is approved under
> [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md).
> The examples are evidence from one environment over about two days
> ([Operation Living Blueprint](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-living-blueprint-2026-12/README.md)).

## The pattern

A capability is first realised by an agent, using guidance and tools that
already exist, on real work. What that work teaches is kept. Only when the
operation is understood and repeatable is a more durable realisation chosen,
and software is one option among several.

"Learning" here means that operational knowledge accumulates and is kept:
in guidance, procedures, collaboration contracts, toolguides and decision
boundaries. It does not assume the model learns or remembers anything.
What the next session knows is what was written down.

The pattern applies the existing principle that
[a capability need not mean new software](./evolutionary-assessment.md#a-capability-need-not-mean-new-software)
to the question of *when* to decide. It says a decision to build should
follow operational understanding, not stand in for it.

## Two forms

The commission names an original form and asks that the variation be
told apart from it.

| | The Agentic Learning Scaffold (original) | The operational variation |
|---|---|---|
| What the agent does | Helps people create an **exploratory implementation**: a prototype, a spike, a first version of software. | **Is itself the provisional realisation** of the capability. It carries out the responsibility using a harness, its tools and guidance. |
| What is learned about | The problem and the shape of a solution | The operation: what it needs, who decides what, where it fails |
| Where the scaffold is | Around the software being built | Around the agent doing the work: its skill, its brief, its toolguides |
| What it may end as | Software, kept or discarded | Guidance, a specialist agent, deterministic tools, another arrangement, software, or a combination |
| Example | — (no written example found) | The Root Dispatcher and the Landers, coordinating undertakings in Cloud Kitty |

The original form is known here only from the commission's sentence. No
earlier written statement of it was found in Wayfinder, in the `open-kitty`
repositories or in the SDD framework Front Door recovered
([evidence, section 2](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-living-blueprint-2026-12/README.md#2-where-the-original-pattern-is-written)).
This page does not reconstruct it further.

## Context

The architecture states **responsibilities and capabilities, not
components**. "Domains are not components"; a capability "may be realised
by a human practice, by configuration, by an existing tool or by software";
"an operator coordinating by hand carries all of them without any
software"
([capability view](../architecture/domain/capabilities-and-realisations.md#how-to-read-the-view)).
Agent harnesses can now do much of what a coordinating service would do.
They can start and brief sessions, carry messages, read the state of a
repository and ask a person for a decision.

The pattern matters most for the higher-level coordination capabilities.
These include decomposing and delegating an Undertaking, coordinating
concurrent work, monitoring progress and handing it over, managing
dependencies and sequence, asking the operator for decisions, and
coordinating review, integration and landing. They are mostly UCap-01,
02, 05, 12 to 14, 16, 21 and 24 to 28. These are the capabilities most
tempting to build an orchestrator for, and the ones least understood in
practice.

## Problem

A team can see that a responsibility exists before it knows what carrying
it out involves. Building software at that point fixes a guess. The guess
becomes an interface, a state model and a component with a lifetime of its
own. Later learning then has to work against it. The ecosystem has already
recorded what follows: competing semantic authorities, compensating
machinery and diminished independent utility
([Event Horizon disposition](../context/architect-disposition-2026-12-17-event-horizon.md),
D-6 and D-7;
[Native Kitty disposition](../context/architect-disposition-2026-12-16-native-kitty.md)).

Not building has its own failure. Work done by improvisation teaches
nothing if nothing is kept, and an agent can bypass instruments that
already exist ([counterexamples](#counterexamples)).

## Forces

- **Understanding comes from doing.** The direction of 1 December 2026
  asked to "observe actual boundary interactions before committing to
  automated integration"
  ([source record](../context/architect-direction-2026-12-01-coherence.md#3-practical-composition-and-integration)).
- **Software commits early.** What a service fixes is costly to change,
  and its cost is easy to mistake for its value
  ([sunk cost](./evolutionary-assessment.md#biases)).
- **Agents are capable but not consistent.** The same guidance yields
  different conduct in different sessions. A deterministic rule is cheaper
  where no judgement is needed.
- **Authority does not move with capability.** An agent that can start
  sessions, merge or post does not thereby hold the right to
  ([delegating to specialists](./delegating-to-specialists.md);
  [ways of working](../operations/ways-of-working.md#authority-and-participation)).
- **Guidance has a cost too.** Each new rule competes for attention with
  the others, drifts when it is retyped, and can turn into ceremony.
- **Independent utility.** A capability should be useful without
  compulsory mediation. "The objection is to unnecessary compulsory
  mediation, not indirection itself"
  ([Native Kitty disposition](../context/architect-disposition-2026-12-16-native-kitty.md),
  D2).

## The approach

Seven moves. They describe how understanding usually grows, and they are
not phases. A capability can stop at any of them, move back, or skip one
where the move adds nothing.

1. **Identify the capability.** State its purpose, the outcomes expected,
   who holds authority over it and the constraints on it. Find the
   capability row and the guarantees it must keep. Recover the guidance,
   profiles and instruments that already exist before writing any.
2. **Provide lightweight guidance.** Give an agent a skill, a brief or a
   pointer to existing procedures. That should be enough for it to carry
   out the capability with the tools available. Point to the guidance;
   don't retype it
   ([commission the undertaking, not the operating manual](./delegating-to-specialists.md)).
3. **Exercise it on actual work.** Use real undertakings, not a
   demonstration. Outward actions stay with whoever holds the authority.
4. **Capture what was consequential.** Record observations, difficulties,
   interventions, failure modes and assumptions that turned out wrong.
   Keep successes and failures together. Leave out what changes no later
   decision.
5. **Refine the arrangement.** Adjust the guidance, the tools and the
   working arrangement in response. Decide for each failure whether it
   calls for anything. Often it does not: a slip is a slip, and
   guidance that already existed only needed to be applied.
6. **Distil.** Write what proved useful into its proper home: procedures,
   collaboration contracts, toolguides, decision boundaries, delegation
   habits. Use the artefact kinds that already exist.
7. **Extract where justified.** Move an operation into a more durable
   realisation when the operation is understood, is repeatable and does not
   need judgement. The new realisation must also preserve the capability's
   guarantees better than the current one. Choose among the
   [seven alternatives](./evolutionary-assessment.md#seven-alternatives).
   Choosing is a decision for whoever holds that authority.

Building software is not the expected end. The final realisation may stay
an authored skill. It may become a specialist agent, deterministic tools,
an infrastructure setting or an organisational arrangement. It may also
combine several independently useful capabilities. Different operations
within one capability can end in different places. Judgement can stay with
an actor while a rule beside it becomes a check.

```mermaid
flowchart LR
  I["Identify the capability"] --> G["Lightweight guidance"]
  G --> X["Exercise on actual work"]
  X --> C["Capture what was consequential"]
  C --> R["Refine"]
  R --> X
  R --> D["Distil into its proper home"]
  D --> E{"Understood, repeatable,<br/>no judgement needed?"}
  E -- "yes, and justified" --> V["A durable realisation:<br/>skill, agent, tool, setting or software"]
  E -- "not yet" --> X
```

*A reading aid, not a lifecycle. Nothing here is a gate.*

## Consequences

**What it gives.**

- The capability is in use while it is being understood. Undertakings are
  coordinated today, with no service.
- Software, if any is built, is built for an operation that has been
  observed, against guarantees that have been tested in practice.
- Knowledge outlives sessions and models, because it is kept in guidance
  and records, not in anyone's memory.
- Each capability can be decided on its own. Decomposition may stay with
  an actor while a merge rule becomes a check.

**What it costs.**

- People carry load that software might carry. In Cloud Kitty the operator
  is the single point of relay and consent.
- Conduct varies between sessions, and some slips recur until a rule
  takes them over.
- Continuity depends on records. Where the records are thin, as they are
  where only pull requests, issues and transcripts are kept, a session
  whose context is compacted continues from summaries.
- Distilling takes effort and judgement, and is easy to skip.

## Limitations

- **It does not demonstrate event-mediated coordination.** The intended
  architecture allows performers and others to collaborate through events
  ([ADR-0008](../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md),
  Proposed). The arrangement observed relies on direct messages and the
  operator. It neither shows that events are needed nor that they are not.
- **It is not qualification.** A provisional realisation is exploration
  evidence. It is not proof that a capability's guarantees hold
  ([composition experiment](../plans/composition-experiment.md#purpose)).
- **It cannot exceed the harness.** What the agent cannot reach, it cannot
  coordinate. Here, sessions cannot reach the advisers or the lab.
- **It does not say when to stop.** Step 7 names conditions, not a
  threshold. Whether an operation is understood well enough is a judgement.
- **The evidence is thin.** One environment, about two days, one
  coordinating session reporting on itself.

## Examples

| Example | What it shows | Standing |
|---|---|---|
| The Root Dispatcher and the Landers in Cloud Kitty ([evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-living-blueprint-2026-12/README.md)) | Six coordination responsibilities carried out by agent sessions, harness tools, `gh api` and the operator, with no orchestration service. Landing queues were merged, a stale status claim was caught by checking its source, and handovers were relayed. | Observed in one environment; mostly relayed by the session that did it |
| *Commission the undertaking, not the operating manual* ([delegating to specialists](./delegating-to-specialists.md)) | Steps 4 to 6. A Lander missed the landing guidance because its commission retyped the rules. The lesson was distilled into a delegation habit, with no tool and no check. | The habit is **Candidate**; the incident is relayed |
| The Receptionist candidate ([Front Door](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-front-door-2026-12/README.md)) | Steps 1 and 2. Recover what exists first, find that the gap is reach rather than content, then propose a thin skill and judge it by behaviour against an arm without it. | Candidate design; not trialled |
| The composition experiment ([plan](../plans/composition-experiment.md)) | The same reasoning applied between components: coordinate "by any suitable means" and observe the crossings before automating. | Draft plan; the parent idea is the candidate pattern *Manual Composition Before Automation* (CG-PAT-004) |
| `docs-build` and `main` ([evidence, section 7](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-living-blueprint-2026-12/README.md#7-candidates-for-a-durable-realisation)) | Step 7. A rule with no judgement in it failed once in agent hands, and a repository setting would realise it. | A candidate, not acted on |

## Counterexamples

Cases where the pattern is misapplied, or where it is the wrong choice.

- **Improvising past existing instruments.** "Using available tools" is
  not leave to ignore the ones meant for the job. False Dawn found that,
  left to choose, no session ran a Mission or a governed Op
  ([standing orientation](https://github.com/open-kitty/wayfinder/blob/main/docs/research/standing-orientation-2026-12/README.md)).
  A Lander hand-rolled a landing script while landing guidance existed
  ([Front Door](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-front-door-2026-12/README.md)).
  Step 1 is to recover what exists.
- **Guidance for every slip.** Adding a rule after each failure produces
  the accretion this pattern is meant to avoid. A typo, an ordering slip
  or a rule that was available and not applied usually needs nothing new.
- **Staying provisional where a rule would do.** An operation that needs
  no judgement and keeps failing in agent hands should not be kept there
  for the sake of the pattern. Merging before required checks finish is
  one.
- **A provisional realisation that becomes an authority.** An agent's
  working notes or a skill's copied rules must not become a second source
  of meaning beside the one that owns it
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
- **Where a mistake cannot be undone.** Where a slip would be irreversible
  or harmful, learning by doing is too expensive. Decide the rule first,
  and use the pattern on what surrounds it.

## Five distinctions to keep

| Keep apart | From | In this pattern |
|---|---|---|
| **Observed behaviour** | Intended architecture | The Cloud Kitty arrangement is evidence. It is not the design of operational coordination, and it does not become one by working. |
| **Useful operational practice** | Performative adherence | Capture what changes a later decision. A record that exists to show the steps were followed is the [proxy](../context/glossary.md#behaviour-and-governance), not the purpose. |
| **Stable reasoning** | Decisions that need contextual judgement | The principle and the conditions of step 7 are stable. Whether a given operation is understood, repeatable and worth extracting is judged case by case, by whoever holds that authority. |
| **Established responsibilities** | Their current implementation | The capability rows and responsibilities are the architecture's. A Root Dispatcher session, a Lander and the operator's relay are how they are carried out here, today. |
| **Recommended practice** | Mandatory governance | This page recommends. It adds no directive, enforcement or lifecycle phase, and no undertaking is out of order for not following it. |

## Not the same as its neighbours

| Pattern | Its distinct point | Defined in |
|---|---|---|
| Manual Composition Before Automation (CG-PAT-004) | Compose *components* by hand before automating their integration. This pattern realises a *capability* by an agent before deciding its realisation. | [Research programme](../plans/research-programme.md), candidate |
| Independent utility (CG-PAT-008) | A capability is useful without compulsory integration. This pattern keeps that open while the realisation is undecided. | [Glossary](../context/glossary.md#evolutionary-assessment), candidate |
| Evolutionary assessment | Choosing among seven alternatives for an existing realisation. This pattern says when there is enough understanding to choose. | [Evolutionary assessment](./evolutionary-assessment.md) |
| Rewrite Death Spiral | Replacement that keeps the generating mechanism. A premature service is one way to start it. | [Glossary](../context/glossary.md#patterns-and-anti-patterns), candidate |
| Extraction theatre | A part moved to its own home that still cannot stand alone. Step 7 extracts only an operation that is already understood. | [Failure patterns](./failure-patterns.md#erosion-while-structure-changes) |
| Compensatory complexity | Machinery that offsets weaknesses elsewhere. Guidance added for every slip is its documentary form. | [Glossary](../context/glossary.md#complexity-and-assurance) |

## Open questions

- Where is the original Agentic Learning Scaffold written down, and does
  its own account match the one-sentence form used here? The question is
  with [the Architect].
- What would count as understood and repeatable enough for step 7? This
  page names conditions, not a threshold.
- Does the evidence of operator load and thin records justify telling a
  named addressee (UCap-10) or durable coordination history (UCap-11)
  beyond pull requests and transcripts? And would events serve, given that
  event-mediated coordination is intended but not demonstrated?
- Should repository settings that already realise a repeatable rule, such
  as required checks, be the first realisation considered at step 7?
- Where is operational knowledge from step 6 kept when it concerns the
  ecosystem as a whole, not one repository? Today it is split between
  Wayfinder's handbook, open-packs procedures and toolguides, and session
  orientation.

## Sources

- [Commission of 18 December 2026](../context/architect-approval-2026-12-18-living-blueprint.md),
  for the principle, the direction, the seven moves and the scope.
- [Operation Living Blueprint](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-living-blueprint-2026-12/README.md),
  for the Cloud Kitty evidence and its labels.
- [Capability view](../architecture/domain/capabilities-and-realisations.md)
  and [evolutionary assessment](./evolutionary-assessment.md), for
  capabilities, realisations and the seven alternatives.
- [Direction of 1 December 2026](../context/architect-direction-2026-12-01-coherence.md),
  section 3, and the [composition experiment](../plans/composition-experiment.md).
- Dispositions of [Native Kitty](../context/architect-disposition-2026-12-16-native-kitty.md)
  (D2, D3) and [Event Horizon](../context/architect-disposition-2026-12-17-event-horizon.md)
  (D-6, D-7).
- [Delegating to specialists](./delegating-to-specialists.md), and
  Operation Front Door's
  [findings](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-front-door-2026-12/README.md).
