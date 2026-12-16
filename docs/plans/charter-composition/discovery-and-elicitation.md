---
title: Preference-driven discovery and elicitation
description: How self-describing packs and composable interview definitions could support choosing ways of working, with explicit answer kinds and interface-independent semantics.
doc_status: draft
updated: 2026-12-03T00:00:00Z
type: Plan
kind: Explanation
tags: [charter, composition, interview, candidate]
related:
  - plans/charter-composition
  - context/charter-composition-proposal
  - ref: architecture/assurance
    note: The Airlock Problem and its candidate implications.
---

# Preference-driven discovery and elicitation

*Plan.* Design-session material: [index](./README.md). Everything here is a
candidate for discussion.

## Asking about intentions, not artifacts

The proposal's central move is to "Ask people what matters and what they intend to
accomplish, not which directives they want to activate." The trial showed the
alternative. The agent read YAML to judge fit, chose ids from about 125
references, and asked nothing
([trial](https://github.com/open-kitty/wayfinder/blob/main/docs/research/wayfinder-charter-proposal-trial.md),
F-2, P-1).

A human can answer three kinds of question well:

- **What are you trying to do?** Purpose, kind of work, who it is for.
- **What matters to you here?** Values and priorities, and which trade-offs
  are acceptable.
- **What is already fixed?** Technology, organisational constraints,
  authority.

The offering can only meet these questions if guidance describes itself in the
same terms.

## Self-describing packs

### The proposal's dimensions against what exists

| Dimension | Example from the proposal | Nearest existing carrier (`charter@5999af1`, `packs@88c38e6`) | Gap |
|---|---|---|---|
| Purpose | Maintain coherent architectural knowledge | README preamble, which becomes the pack page's Purpose | Prose only, per pack |
| Supported values | Intellectual honesty, clarity, traceability | Value impacts `{value, strength, rationale}` (concept); paradigm `principles` | No representation yet |
| Applicability | Architecture, research, knowledge management | `applies_to_languages`; `suggests` `when`; glossary `applies_to` (advisory) | No kind-of-work or domain applicability |
| Assumptions | Collaborative authorship, versioned documents | Free-form README sections ("Who opts in", "Not covered") | Unstructured |
| Technical considerations | Markdown, Git, documentation tooling | Toolguides; language filter | Not linked to applicability |
| Trade-offs | Traceability at the cost of administrative effort | `tension` with `reason`; value impacts | Artifact-level only |
| Composition | Required, complementary or conflicting guidance | `requires`, `suggests`, `tension`, `rejects`, `depends_on`, `overrides` | No pack-level complement or conflict |
| Configurable preferences | Review depth, formality, decision recording | None; presets hold no settings | Absent |

### Where self-description could live

Three options, not mutually exclusive:

1. **On paradigms.** A paradigm already explains "why a set of guidance belongs
   together", and is the closest thing to a recognisable way of working.
   Adding applicability, assumptions and trade-offs there extends an existing
   concept. The cost is that paradigms become more than orientation, which
   touches Charter's own open question on paradigm misfits.
2. **On packs.** A structured description beside the closed descriptor, for
   example a schema for what the README preamble says today. This is where
   authors already write purpose. The cost is that packs are units of
   distribution, not of meaning: one pack can serve several ways of working,
   and one way of working can span packs.
3. **On presets.** A preset is already a named, chosen set. Describing presets
   ("evidence-led architectural stewardship") would give humans something to
   choose that is neither a pack nor an id. The cost is that presets are
   activation conveniences and governors today. Describing them makes them
   products, and they hold no preferences.

Which carrier fits is [CQ-1](./questions-and-approaches.md#questions).

### Self-description is a claim

A pack that says it supports "intellectual honesty" is making a claim. Wayfinder
already distinguishes governance applicability from compliance, and research
found that "governance content can be a cause as well as a remedy"
([coherence synthesis](https://github.com/open-kitty/wayfinder/blob/b5638e8/docs/research/architectural-coherence/00-synthesis.md)).
Self-description informs choice. It is not evidence that the guidance
achieves what it describes.

## Kinds of answer

The brief distinguishes six kinds. Each record carries its kind, so that none
can pass for another. Two of the six are not answers: a constraint is applied,
and an adoption decision acts on a candidate. They are listed so that no answer
passes for either.

| Kind | Source | May an agent produce it? | Example (Wayfinder) |
|---|---|---|---|
| **Human-expressed preference** | A human, in answer to a question | No. An agent may relay it, but must not author it | "Decisions are made by the Architect and recorded." |
| **Detected contextual fact** | Observation of the project | Yes, as a detection for the human to confirm | "This repository holds Markdown under `docs/`, rendered by a site build." |
| **Inferred preference** | Reasoning from facts or other answers | Yes, marked as inferred and shown to the human | "Likely values traceability" (from the presence of ADRs) |
| **Suggested default** | The interview definition, a pack or an organisation | Yes, marked as a default and never silently applied | "Review depth: standard" |
| **Applicable organisational constraint** | An org pack's requirement or integrity level | Not an answer. It is applied and shown | "Customer information must remain confidential" |
| **Explicit adoption decision** | The authorised human | No | "Adopt candidate `c-…` as shown." |

The existing seed is Charter ADR-0014 D-4's provenance of each creed weight:
`operator`, `model-suggested-operator-confirmed`, `default`. Extending that
vocabulary keeps one concept.

**Confirmation.** An inferred preference or a suggested default becomes a
human-expressed preference only when a human confirms it. The record keeps
that it began as a suggestion, as `model-suggested-operator-confirmed` does
today. Whether confirming many suggestions at once is a meaningful act is an
Airlock question ([CQ-5](./questions-and-approaches.md#questions)).

### Unanswered states

A question with no human answer is in an explicit state, never blank and never
filled in:

| State | Meaning | Effect on the candidate |
|---|---|---|
| Not asked | The question was not presented | The choice stays open in the candidate |
| Open | The question was presented, and no answer has been given yet | The choice stays open |
| Deferred | The human chose to answer later | Open, and shown as deferred |
| Declined | The human chose not to answer | Open, and shown as declined; not a "no" |
| Not decided yet | The human has not formed a preference | Open, and shown as undecided |
| Asked for clarification | The human wants an explanation first | Open; the explanation is owed |

These follow the candidate implication from the Airlock Problem: "Asking for
clarification, deferring and refusing are never read as assent"
([assurance](../../architecture/assurance.md)). A candidate Charter can be
complete as a composition and still carry open choices. It must say so.

## Composable interview fragments

The proposal suggests that packs contribute questions in their own areas. For
example, architecture might ask about decision authority, testing about
verification strategy, and publishing about audience, editorial authority and
citations. New packs should then need no change to a central script.

### What a fragment would need

- **Stable semantic ids** for each question and each permitted answer.
  Glossary term ids (`term:<context>/<term>`) are an existing stable,
  pack-scoped id scheme that could be reused, rather than a new one.
- **Conditions** that decide whether a question is relevant, written over
  detected facts and earlier answers. The `when` on `suggests` edges is the
  existing precedent of authored conditions.
- **Links to what each answer affects.** A question about verification
  strategy relates to certain paradigms and tactics. The Charter Reference
  Graph is where such links already live.
- **Defaults and their source**, marked as defaults.

### Overlap between fragments

Two packs may ask the same thing in different words, such as "review depth" and
"verification rigour". Options:

- **Shared terms.** Fragments that share a glossary term are the same
  question. This reuses existing identity and needs authors to share
  vocabulary.
- **Declared equivalence.** A fragment declares that it refines or specialises
  another, as `specializes_from` and `refines` do for artifacts.
- **Curated assembly.** An org or built-in preset owns the question set for its
  ways of working.

### Deterministic selection and reproducible interpretation

The brief asks for deterministic question selection, conditional questions,
explicit unanswered states, answer provenance and reproducible
interpretation. This material reads them as follows.

- **Deterministic:** given the same offering revision, the same project facts,
  the same constraints and the same answers, the same questions are selected
  and the same eligible guidance results. This is checkable, as closure and
  refusals are today.
- **Judgement, marked as such:** recommendations among eligible options may
  involve judgement, possibly an agent's. That part is labelled as a
  recommendation with its rationale. It is not presented as the outcome of
  the answers.

The proposal says the same: "Deterministic eligibility and compatibility
checking can coexist with judgement-based recommendations."

### A tension with Charter's existing ruling

ADR-0014 D-4 chose, for the creed: "Optional prompts per value, authored on
the value set, are the upgrade path. No authored question bank." Pack-contributed
fragments would be an authored question bank of a kind. Either the ruling's
scope is the creed only, or the two must be reconciled. This is Charter's to
decide ([CQ-2](./questions-and-approaches.md#questions)).

## One interview, three presentations

The same interview definition can be presented in three ways. The semantics
(questions, permitted answers, conditions, answer kinds, unanswered states)
are the same in each, and so are the recorded answers. **No LLM is required to
conduct the interview.**

### Textual questionnaire

A file the human fills in, which a deterministic reader interprets. The
proposal's illustration, rendered as text with explicit states:

```text
Discover your Charter — illustrative Wayfinder interview

[purpose] Project purpose
  ( ) Architecture and knowledge development
  ( ) Software development   ( ) Research   ( ) Publishing   ( ) Mixed
  state: open

[values] Values that matter            (choose any; none is ranked)
  [ ] Integrity   [ ] Clarity   [ ] Traceability
  [ ] Speed   [ ] Autonomy   [ ] Reproducibility   [ ] Creativity
  state: open

[authority] Decision authority
  ( ) Explicit human decision   ( ) Bounded delegation
  ( ) Context-dependent         ( ) Not decided yet
  state: open

[technology] Technical environment     (detected — please confirm)
  detected: Markdown, Git, documentation site
  ( ) Confirm   ( ) Correct: ________
  state: detected, unconfirmed
```

### Interactive form

The same questions as a form, with a "not decided yet" choice on each, a link to
each option's description, and detected facts shown as pre-filled but
unconfirmed. Submitting records answer records. It adopts nothing.

### Conversational presentation

An agent presents the same questions in conversation. It may explain each
question and its options, describe trade-offs, and recommend. It records only
what the human says, under the question's id. If the human is away, the
interview stays pending. The trial's counterexample was an agent that filled
every answer itself because the human was away
([trial](https://github.com/open-kitty/wayfinder/blob/main/docs/research/wayfinder-charter-proposal-trial.md),
P-1).

## Recommendations without scores

The proposal asks that recommendations explain rationale, alternatives,
conflicts and unresolved choices, "without reducing values to simplistic
numerical scores". A candidate recommendation could carry:

| Part | Content | Existing seed |
|---|---|---|
| What is recommended | A way of working, in human terms, and the guidance that realises it | Paradigm summary |
| Why | Which answers and facts it serves, and which values it supports | `suggests` `reason`; value impacts |
| What it costs | The trade-offs it makes | `tension` `reason` |
| Alternatives | Other eligible ways of working, and what each would emphasise instead | None at candidate level |
| Conflicts | Tensions inside the candidate, and the options to reconcile or drop one side | Tension findings (`reconcile`, `deactivate_one_side`) |
| Open choices | Questions not answered, and what each would change | Unanswered states |
| Constraints applied | What was fixed by the organisation, and therefore not a recommendation | Requirement, integrity level |

The proposal gives the example of rigorous verification against rapid
experimentation. Neither is superior. The recommendation shows both, says which
answers point which way, and leaves the choice open if the answers do not
decide it.
