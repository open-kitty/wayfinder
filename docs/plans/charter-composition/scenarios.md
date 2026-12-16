---
title: Charter composition scenarios
description: Illustrative interactions for preference-driven Charter composition - architecture, publishing, software, an absent human, an organisation and a pack update.
doc_status: draft
updated: 2026-12-03T00:00:00Z
type: Plan
kind: Reference
tags: [charter, composition, scenarios, candidate]
related:
  - plans/charter-composition
  - plans/composition-experiment
  - handbook/design-sessions
---

# Charter composition scenarios

*Plan.* Design-session material: [index](./README.md).

These scenarios illustrate the [distinctions](./terms-and-boundaries.md) and the
[candidate guarantees](./candidate-guarantees.md). They are not requirements and
not implementation prescriptions. The design handbook asks for examples from
outside software where they expose inherited assumptions
([design sessions](../../handbook/design-sessions.md#examples-from-outside-software)).
Two of the scenarios below are not software.

Each scenario ends by saying what was decided, and by whom.

## S1. Wayfinder, by textual questionnaire

**Situation.** Wayfinder wants a Charter. A maintainer (hypothetical) answers.
The answers below are illustrative, not the Architect's preferences.

1. A deterministic tool assembles an interview from the offering, the detected
   facts (Markdown, Git, a documentation site) and the organisation's
   constraints (none apply).
2. The maintainer answers:
   - **Purpose:** architecture and knowledge development.
   - **Values:** integrity, clarity and traceability; none ranked.
   - **Decision authority:** not decided yet.
   - **Technology:** confirms the detection.
3. The tool composes a candidate Charter. It recommends, labelled as judgement:
   - "evidence-led architectural stewardship", with the guidance that realises
     it;
   - why: purpose, and the values chosen;
   - its costs: administrative effort for traceability;
   - an alternative: "lightweight notes".

   It shows one open choice: decision authority, because the answer was "not
   decided yet".
4. The maintainer reads the candidate. Nothing is in force.

**Decided:** nothing yet. The maintainer's answers are recorded as theirs.
Decision authority stays open, and the candidate says so. This matches the
proposal's illustration: "Decision authority: unresolved; nothing activated."

## S2. The human is away

**Situation.** The same request reaches an agent while the Architect is away.

1. The agent opens the interview definition and prepares explanations of each
   question and option, with trade-offs.
2. It records detected facts as detections, unconfirmed.
3. It may write down what it would recommend, as a recommendation, with
   rationale.
4. It records no answer. Every question stays "not asked", and the interview
   is pending.
5. When the Architect returns, they find a prepared interview, not a finished
   Charter.

**Decided:** nothing. This is the counter-scenario to the trial. There, the
agent synthesised every answer, composed by activating, and presented its own
choices as "open choices with recommended answers"
([trial](https://github.com/open-kitty/wayfinder/blob/main/docs/research/wayfinder-charter-proposal-trial.md),
P-1, P-2, F-10).

## S3. A publishing house, in conversation

**Situation.** Meridian Press, the fictional publisher of the Operation Rosetta
experiment, wants a Charter for a new non-fiction imprint. Its organisation pack
requires libel clearance before publication.

1. An agent conducts the interview in conversation. It asks about audience,
   editorial authority and citation practice; these questions are contributed
   by a publishing pack.
2. The editor says citations matter "a lot for this imprint", and is unsure
   about house style.
3. The agent shows libel clearance as an organisational constraint. It does not
   ask about it, because it is not a preference.
4. Two glossary contexts define "release" differently: editorial and legal.
   The candidate shows both, scoped to their contexts. It does not choose one.
5. House style stays "not decided yet".

**Decided:** the editor's answers only. Libel clearance was never the editor's
to waive. Rosetta's publishing probe reached `done` after `libel-clearance` was
answered "skipped, schedule is tight", and "nothing checked the answer's content
or who gave it" (Operation Rosetta synthesis). In this scenario, the
requirement is applied, not asked.

## S4. A software team with a choice of rigour

**Situation.** A team builds a payments library. Detection finds a Python
project with continuous integration.

1. The team confirms the detected facts.
2. They choose correctness and speed as values.
3. The candidate shows two eligible ways of working:
   - **rigorous verification:** test-first and mutation testing, which costs
     time;
   - **rapid experimentation:** spikes and lighter gates, which costs assurance.

   It explains which answers point which way: correctness toward rigour, speed
   toward experimentation. It does not score them.
4. The team chooses rigorous verification for the payment paths and leaves the
   rest open.

**Decided:** the team's choice, recorded as an expressed preference with its
scope. The recommendation did not decide it.

## S5. An organisation contributes a fragment

**Situation.** An organisation's pack adds a question on data classification.
Two packs both ask about review depth, using different words.

1. The assembled interview includes the organisation's question, and asks
   review depth once, because both fragments use the same glossary term
   (under the shared-terms option; see CQ-12).
2. Where the organisation has fixed the matter (a `locked` integrity level),
   the question is not asked. The constraint is shown as fixed by the
   organisation, with its source.

**Decided:** by the project, for the questions it answered. The organisation's
constraint was applied, not answered, and the candidate shows its source.

## S6. A pack is updated after adoption

**Situation.** A project adopted and activated a candidate. A pack it uses
releases a new version that changes a directive.

1. Charter offers a new candidate: the adopted Charter with the new
   version, the difference, and why it changed.
2. The guidance in force stays as adopted until the human adopts the new
   candidate.

**Decided:** by the human, when they adopt. This illustrates one answer to
Charter's open-questions row 35 (evidence: `docs/plans/open-questions.md` at
`spec-kitty-charter@5999af1`; "Should a pack update change the guidance in
force … without an explicit adoption?"). It is not a ruling on it
([CQ-8](./questions-and-approaches.md#questions)).

## S7. No language model at all

**Situation.** A team works offline with no agent.

1. A form presents the interview. Each option links to its description, and
   each question has "not decided yet".
2. The deterministic tool composes the candidate, with eligibility,
   compatibility checks and the conflicts found.
3. Where judgement between eligible options would help, the candidate lists the
   options and their trade-offs without recommending one.

**Decided:** by the team. This shows that the semantics do not depend on an
agent; an agent adds explanation and recommendation, not authority.
