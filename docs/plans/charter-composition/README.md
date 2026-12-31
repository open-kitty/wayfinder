---
okf_version: "0.2"
title: Preference-driven Charter composition
description: Design-session material on preference-driven Charter composition - reconciliation, terminology, scenarios, candidate guarantees, questions and alternatives.
doc_status: draft
updated: 2026-12-31T00:00:00Z
type: Plan
kind: Hub
tags: [charter, composition, design-sessions, candidate]
related:
  - ref: context/charter-composition-proposal
    note: The design proposal this material studies.
  - ref: context/charter-composition-brief
    note: The assignment that asked for it.
  - handbook/design-sessions
  - plans/discussion-agenda
  - plans/composition-experiment
---

# Preference-driven Charter composition

*Plan.*

This is material for the next design session of the Architect and an adviser, on the
[preference-driven Charter composition proposal](../../context/charter-composition-proposal.md).
It was prepared by an agent session under the Architect's
[assignment](../../context/charter-composition-brief.md) of 3 December 2026. It
**decides nothing and elaborates nothing on its own authority**. The design
sessions page says that squads assist with formalisation and challenge, and
"do not elaborate the architecture independently"
([design sessions](../../handbook/design-sessions.md#who-does-what)). Everything
here is a candidate, an option or a question for the session.

> The human expresses intent and preferences. The system proposes coherent
> governance. The human retains authority over its adoption.
>
> — the Architect's design principle, from the [brief](../../context/charter-composition-brief.md#design-principle)

## What is here

| Page | Answers | Brief |
|---|---|---|
| [Reconciliation](./reconciliation.md) | What the intended Charter model already supports, partly supports, lacks or leaves open | A, E |
| [Terms and boundaries](./terms-and-boundaries.md) | Candidate terms and the seven semantic distinctions, with the adapted illustrations | C, E |
| [Discovery and elicitation](./discovery-and-elicitation.md) | Self-describing packs, interview semantics, kinds of answer and interfaces | B |
| [Scenarios](./scenarios.md) | Illustrative interactions, software and non-software | E |
| [Candidate guarantees](./candidate-guarantees.md) | Guarantees and acceptance scenarios to discuss, traced to the existing register | E |
| [Research correlation](./research-correlation.md) | How the Wayfinder trial relates to existing research, with observation, interpretation and hypothesis kept apart | D |
| [What the charter interview showed](./interview-insights.md) | Composition patterns, independent utility and traceability, from the Architect's interview answers | Follow-up brief |
| [Participation and delegated authority](./participation-and-authority.md) | Involvement, delegated authority, autonomy and representation, kept as design material for later | The Architect's clarification of 2026-12-05 |
| [Questions and approaches](./questions-and-approaches.md) | Unresolved design questions, and three alternative approaches with trade-offs | E |

## What was studied

| Source | Revision | Role here |
|---|---|---|
| The design proposal and its illustrations | [source record](../../context/charter-composition-proposal.md) | The subject |
| The Wayfinder charter proposal trial | [`docs/research/wayfinder-charter-proposal-trial.md`](https://github.com/open-kitty/wayfinder/blob/main/docs/research/wayfinder-charter-proposal-trial.md), added in the same pull request, [#7](https://github.com/open-kitty/wayfinder/pull/7) | Research evidence |
| Charter service design documentation | `open-kitty/spec-kitty-charter@5999af1` | The intended direction (evidence of Charter's design, not Wayfinder architecture) |
| Open Packs model and content | `open-kitty/open-packs@88c38e6` | The aligned packs (evidence) |
| Wayfinder principles, domain language and research | `main` at `b5638e8` | Architectural context |

The Legacy CLI is not treated as a compatibility requirement. Where it
appears, it is evidence of what the trial exercised.

## Answered since

*Note, 31 December 2026.* These pages were written between 3 and 7 December
and are kept as written. Later rulings answer four of their points:

| Here | Answered by |
|---|---|
| CQ-8 and scenario S6: whether a pack update needs a new adoption | The consumer's update preference decides; "For most end users automatic adoption is appropriate" (Keystone ruling Q4, [handover](../../context/architect-handover-2026-12-21-keystone-consolidated.md)) |
| CQ-19: who offers the interview | "No exclusive ownership of elicitation is assigned to Core or another component" ([disposition of 20 December 2026](../../context/architect-disposition-2026-12-20-g11.md)) |
| CQ-2: an authored question bank | Allowed: "a useful addition to the intellectual offering" ([clarification of 12 December 2026](../../context/architect-clarification-2026-12-12-ai-assisted-establishment.md)) |
| Adoption as a human act only | "An agent may prepare and, where authorised, establish material on behalf of another actor" (the same clarification) |

## Boundaries kept

- No Charter was activated, no interview answers were synthesised, and no Op
  was opened for this work.
- Nothing was written to any repository other than Wayfinder.
- The charter proposed in [#7](https://github.com/open-kitty/wayfinder/pull/7)
  is not adopted. It is referred to only as research evidence and a candidate
  configuration.
- Where a choice needs the Architect's preference, it is left as a question.
- **Ownership.** Wayfinder keeps the architectural knowledge and rationale.
  Charter would own the ways of working and its component design. The
  [questions](./questions-and-approaches.md#questions) name, for each, which
  side would own the answer.

## How to read the status words

| Word | Meaning here |
|---|---|
| Supported | The intended Charter model has it, as a concept and in its contracts or design |
| Partly supported | A coherent existing concept covers some of it, or it exists as a concept without representation |
| Absent | Nothing in the intended model covers it |
| Unresolved | The Charter documentation records it as open, or the sources disagree |
| Candidate | Offered for discussion here. Not Charter's design, not Wayfinder architecture |
