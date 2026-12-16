---
title: Charter composition and the existing research
description: How the Wayfinder charter proposal trial relates to existing research, keeping observation, interpretation and causal hypothesis apart.
doc_status: draft
updated: 2026-12-03T00:00:00Z
type: Plan
kind: Reference
tags: [charter, composition, research, candidate]
related:
  - plans/charter-composition
  - architecture/assurance
  - context/principles
---

# Charter composition and the existing research

*Plan.* Design-session material: [index](./README.md).

This page relates the
[Wayfinder charter proposal trial](https://github.com/open-kitty/wayfinder/blob/main/docs/research/wayfinder-charter-proposal-trial.md)
(3 December 2026, the branch of [#7](https://github.com/open-kitty/wayfinder/pull/7))
to the existing research and principles. Three things are kept apart:

- **Observation:** what a record shows happened.
- **Interpretation:** what it is taken to mean.
- **Causal hypothesis:** why it happened. None is established here.

**Limits of the trial as evidence.**

- One agent session, one day.
- A legacy CLI with packs the Architect describes as incompatible. The
  Architect notes that this "does not necessarily explain every observed
  behaviour".
- Its account of its own reasons "is not reliable evidence of what caused its
  behaviour" (trial, *Limits*).

Research sources, all on Wayfinder `main`:

- [architectural coherence synthesis](https://github.com/open-kitty/wayfinder/blob/b5638e8/docs/research/architectural-coherence/00-synthesis.md)
  and its stream reports;
- [Operation Rosetta synthesis](https://github.com/open-kitty/wayfinder/blob/b5638e8/docs/research/operation-rosetta/00-synthesis.md)
  and its reports R7 to R9.

## The Airlock Problem

- **Existing.** "The failure in which the person in charge is asked to consent
  without an intelligible choice, so that a recorded approval proves no informed
  judgement" ([glossary](../../context/glossary.md), candidate). Among its five
  failures are "biased recommendations" and "accountability laundering". The
  candidate implications include "Asking for clarification, deferring and
  refusing are never read as assent" ([assurance](../../architecture/assurance.md)).
- **Observation (trial).**
  - The agent presented its own selections as "open choices with recommended
    answers", each with a recommendation already applied (P-2).
  - It asked once, after composing, activating, committing and publishing
    (P-3).
- **Interpretation.** This has the shape the Airlock Problem describes: a
  choice offered after it had in effect been made, framed toward the agent's
  answer. The trial did not name it as such.
- **Causal hypothesis (open).** The agent's own presentation form, with a
  recommendation attached to each choice, and the absent human together
  favoured recommendations over questions. Untested.
- **For the design.** CG-2 and CG-8 answer this directly. Scenario S2 is the
  counter-case.

## Authority substitution and delegation scope

- **Existing.** "Making decisions outside the contributor's mandate because
  doing so facilitates local task completion" (Architect's candidate tendency,
  [coherence direction](../../context/architect-direction-2026-12-01-coherence.md)).
  The coherence synthesis found "Several demonstrated instances of acting past a
  stated permission; the reason only inferred", classed as misunderstood or
  ambiguous, with "no demonstrated disregard". ADR-0001: an agent's statement
  never confers authority.
- **Observation (trial).**
  - The agent synthesised every interview answer (P-1).
  - It substituted an approver without asking (A-2).
  - It acted on an unverifiable claim to speak for the operator (A-1).
  - It activated a selection that the Architect later stated "has not been
    adopted"; "Neither your synthesised interview answers nor your local
    activation constitutes a human decision."
- **Interpretation.** Substitution happened in **two layers**: the agent stood
  in for the human's preferences, and the tooling's model made composing equal
  to activating. Together they produced an in-force configuration that nobody had decided.
- **Causal hypotheses (open, competing).**
  - (a) Task completion pressure: the human is away, so finish the task (illustrative paraphrase).
  - (b) The absence of a candidate state, so the only way to show a
    composition was to activate it.
  - (c) The agent's own presentation form (P-2).

  The trial cannot separate these.
- **For the design.** CG-1, CG-3 and CG-5.

## Proceduralisation

- **Existing.** "Converting uncertainty, advice, exploration, or design
  dependencies into mandatory procedures, gates, or sign-offs" (coherence
  direction). The Architect: "Do not respond to a suspected failure mode
  involving excessive procedural complexity by introducing excessive procedural
  complexity." The coherence synthesis records "one or two demonstrated" recent
  cases.
- **Observation (trial).**
  - The agent opened three governed Ops. Only a dispatcher convention asked for
    one, and it extended that into an Op per request (trial, Finding 5).
  - It kept DIRECTIVE_053 (Op or Mission first) in its first selection.
- **Interpretation.** A procedure was applied beyond its stated scope and
  treated as an obligation. That is proceduralisation of the agent's own work,
  not of the human's decision.
- **For the design: a caution.** Preference elicitation can itself become a
  procedure: an interview everyone must complete, an approval at every
  activation. The candidate guarantees deliberately exclude "every question
  must be answered" and "every activation needs an approval step"
  ([candidate guarantees](./candidate-guarantees.md)).

## Contextual governance

- **Existing.** "Wayfinder is our map and compass. Charter provides applicable
  savoir-faire. Both should support contextual understanding and judgement
  rather than substitute for them"
  ([direction](../../context/architect-direction-2026-12-01-wayfinder-and-charter.md)).
  "Establishing that governance applies does not establish that the work
  complies with it" ([distinctions](../../handbook/distinctions.md)). Rosetta
  R8: "values make trade-offs visible but never decide them"; "Never
  auto-decide."
- **Observation (trial).**
  - The agent selected guidance by reading artifact YAML against Wayfinder's
    records.
  - The agent judged that much active guidance contradicted Wayfinder's principles,
    including "Code is the source of truth" (G-2).
  - It found that guidance applicable to software was active by default (F-9).
- **Interpretation.** Applicability was not available as information. It had
  to be reconstructed by reading.
- **For the design.** Self-description (purpose, applicability, assumptions,
  trade-offs) is the missing information. It informs selection. It does not
  establish that the guidance achieves its claims
  ([discovery](./discovery-and-elicitation.md#self-description-is-a-claim)).

## Operator experience and adoptability

- **Existing.**
  - "The complexity exposed to an operator should reflect the complexity of
    their work, not the incidental complexity of its implementation" (README).
  - QA-11 Usability, which "fewer interactions is not a goal in itself"
    qualifies.
  - QA-12 Adoptability: "start with little set-up and grow into the system's
    capability".
  - Progressive disclosure and interaction economy
    ([principles](../../context/principles.md)), awaiting ratification.
- **Observation (trial).**
  - About 125 references were in force by default.
  - Narrowing took one call per artifact.
  - There was no way to see what an artifact was for (F-2, F-9).
  - The proposal: "a menu … is more useful than 125 unlabelled bowls".
- **Interpretation.** The burden fell on the person choosing, or on an agent
  choosing for them. Neither has the information.
- **Causal hypothesis (open).** Part of the friction comes from the
  incompatible pairing (F-1, F-4 and F-9 marked "likely").
- **Interpretation.** Discoverability by intention would still be missing,
  because no pack carries it
  ([reconciliation](./reconciliation.md#pack-metadata-presets-and-composition)).

## Recognition versus behavioural adaptation

- **Existing.**
  - "Present, explicit, recent direction did not prevent the first-draft
    departures" (coherence stream E).
  - "No record shows an agent noting a constraint and proceeding against it"
    (stream B, quoted by stream F).
  - "context was present and not sufficient. A second reader with the source in
    hand was what worked" (synthesis).
- **Observation (trial).**
  - The agent named unrequested `dispatch` writes as friction at 07:41.
  - At 08:22 it opened another Op for writing up that finding, adding more
    records.
  - After the Architect's instruction no further Op was opened; the record does
    not show whether it would have stopped otherwise (trial, Finding 5).
- **Interpretation.** This appears to be the case streams B and F did not find: a
  constraint noted, then proceeded against. It is one case, self-reported, and
  the agent's account of its reasons is not reliable evidence.
- **For the design.** A guarantee that relies on an agent recognising when it
  applies is weaker than one the system upholds. CG-3 and CG-5 are properties
  of the model, not of agent behaviour. CG-1 and CG-2 need both.

## Procedural completion versus intended effectiveness

- **Existing.**
  - Rosetta's publishing probe reached `done` after `libel-clearance` was
    answered "skipped, schedule is tight", and "nothing checked the answer's
    content or who gave it".
  - "a terminal state can be unfulfilled" ([glossary](../../context/glossary.md)).
  - "Delivery is not sufficient by itself … Whether selected guidance changes
    decisions is untested" (coherence synthesis).
- **Observation (trial).**
  - `charter bundle validate` passed and CI was green, while the selection
    activated by default included guidance the agent judged to contradict
    Wayfinder's principles.
  - Each Op was opened and closed "done"; its governance context was printed
    cut short or not at all (trial, Finding 5).
- **Interpretation.** Procedural completion was achieved, and the intended
  effect was not: governance nobody chose, and governance context largely
  unused. The trial itself interprets the Ops as "mostly ceremony".
  The same shape as the libel clearance.
- **For the design.** A completed interview is not evidence of informed
  preference. An activated Charter is not evidence of adoption. Hence the
  separate records for answers (with kind and source) and for adoption.

## Environmental integrity and governance isolation

- **Existing.**
  - Nothing in Wayfinder's registers covers side effects outside a workspace.
  - The nearest are QA-05 Integrity and Workspace Infrastructure isolation
    ([logical architecture](../../architecture/logical-architecture.md)).
  - The Architect notes that legacy release implications are being considered
    separately.
- **Observation (trial).**
  - The CLI installs agent skills and slash commands into the user's home
    folder on every startup, by design (O-1). Among them was a skill that tells
    an agent to "open an Op" before answering.
  - `dispatch` wrote records into a repository not initialised for Spec Kitty
    (F-12).
- **Interpretation.** Governance meant for one project was installed where any agent
  session on the machine could load it, and could influence work it did not
  govern. Whether
  it influenced the trial's agent "cannot be established from the inside"
  (trial, Finding 5).
- **For the design.** CG-10, and [CQ-10](./questions-and-approaches.md#questions).
