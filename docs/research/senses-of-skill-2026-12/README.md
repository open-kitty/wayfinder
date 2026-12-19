---
okf_version: "0.2"
title: The senses of "skill", December 2026
description: "Which different concepts go by the word 'skill' across Wayfinder, Charter, Core and Open Packs, and which are one concept seen from different sides. Research, 19 December 2026. Evidence and advice."
doc_status: draft
updated: 2026-12-19T00:00:00Z
type: Context
kind: Reference
tags: [research, terminology, skill, harness, charter, core, open-packs]
audience:
  - profile: architect
    guidance_text: The distinctions proposed for your decision, the evidence for them, and the questions they leave.
  - profile: kitty-maintainer
    guidance_text: How your component's use of "skill" relates to the others, and where the components disagree today.
related:
  - research
  - context/glossary
  - context/architect-disposition-2026-12-16-native-kitty
  - research/operation-native-kitty-2026-12
  - research/operation-front-door-2026-12/design
  - architecture/logical-architecture
  - plans/open-decisions
  - context/architect-answers-2026-12-19-senses-of-skill
---

# The senses of "skill", December 2026

> [!NOTE]
> **Answered.** On 19 December 2026 the Architect answered S1 to S3
> ([answers](../../context/architect-answers-2026-12-19-senses-of-skill.md)).
> S1 is accepted with a clarification: the three are "semantic concerns
> that may coexist in the same authored artefact". S2 is answered with the
> first reading: the kind "is an invocable entry point" and may carry
> substance, refer to material, or both. S3: Charter's general contract
> "must not be restricted to Spec Kitty's command line". Where the answers
> differ from this page's advice, they prevail. The findings below are
> kept as written.

*Research evidence, 19 December 2026. Evidence and advice, not
architecture and not a decision. One coordinating session in Cloud Kitty
and a squad of three delegates it started (a Charter-kind lens, a
native-delivery lens and an opposed lens). The delegates are separate from
the session but not independent of it. The session re-read every claim
marked Observed (checked). Nothing was run or changed in another
repository.*

**Commissioned** by the Operator on 19 December 2026, relayed by the Root
Dispatcher: "Establish the broader conceptual distinctions in Wayfinder,
then reconcile Charter's glossary and artefact-kind semantics accordingly.
… Do not presume every use of 'skill' describes the same concept." The
occasion is
[spec-kitty-charter#807](https://github.com/open-kitty/spec-kitty-charter/issues/807),
which asks for a Charter glossary entry for "skill".

**Short answer.** The word covers three concepts that can belong to one
piece of material at once, plus two differences that are not concepts in
their own right:

- **content**: material a performer uses while doing a kind of task
  (Wayfinder's *operational skill*, D1);
- **a governed record**: Charter's `skill` artefact kind, whose declared
  purpose is an *invocable entry point*;
- **a native form**: a skill as a harness takes it, today a `SKILL.md`
  package under the Agent Skills specification.

Two further differences are not new concepts:

- **Who made it** (pack, product, generator, vendor) is provenance and
  ownership. D1 says not to make that a conceptual distinction.
- **Competence**, an actor's ability, is not a sense of "skill" anywhere in
  the ecosystem's artefacts.

Revisions read: Wayfinder `ed4b8af`; `open-kitty/spec-kitty-charter`
(Charter) `64aed44`; `open-kitty/spec-kitty` (Core) `a3422883`;
`open-kitty/open-packs` `89c5503`. Doc Kitty was not read: another session
is assessing its native skills.

## 1. The uses found

| # | Use | What it names | Evidence |
|---|---|---|---|
| 1 | Pack skill | A Charter artefact of kind `skill` (`skill:<id>`): a `skills/<id>.skill.yaml` record with triggers, parameters, invocation and side effects, in form `prompt` (with a body) or `wrapper` (expands to a command). | Charter `contracts/charter/schemas/Skill.yaml`, `SkillExpansion.yaml`; Core `docs/context/execution.md` §Pack skill. *Observed (checked).* |
| 1b | Pack skill, service fixture | A pack-manifest component of `kind: skill` whose path is a `SKILL.md`, with no `.skill.yaml`. | Charter `src/test/resources/fixtures/packs/acme-review-pack/pack-manifest.yaml`. *Observed (checked).* A test fixture, not a contract. |
| 2 | Charter skill (Core); "doctrine skill" (Open Packs) | A skill shipped inside Core (`spk-*`, 46 entries) that teaches an agent to operate Spec Kitty. | Core `src/charter/offering/skills/README.md`; `src/specify_cli/tool_surface/enums.py` (`CHARTER_SKILL`). *Observed (checked).* |
| 3 | Command skill | A generated `spec-kitty-<command>` skill that exposes one slash command to harnesses that take skills. | Core `enums.py` (`COMMAND_SKILL`); ADR `docs/adr/4.x/2026-10-20-1`. *Observed (checked).* |
| 4 | Skill package, Agent Skills | The packaging format: a directory with a `SKILL.md` descriptor whose name follows the Agent Skills specification, checked with `skills-ref`. | Core ADR `4.x/2026-10-20-1`; Open Packs `packs/foundation/glossaries/spec-kitty-core.glossary.yaml` (`skill-package`, `agent-skills`). *Observed (checked).* |
| 5 | Projected or managed skill | A rendered `SKILL.md` in a project's skill root, owned through a manifest and checked for drift. Core calls it "the *projection* of a pack skill". | Core `docs/context/execution.md` §Pack skill. *Observed.* |
| 6 | Native skill | Front Door's term, listed beside Charter's kinds: "delivery of reusable material and operational guidance into a harness". | Wayfinder `docs/research/operation-front-door-2026-12/design.md` §11. *Observed (checked).* |
| 7 | Authored operational skill | Material written for a performer to use directly while doing a kind of task. It may be intellectual material, a native delivery asset, or both. | Wayfinder [disposition of 16 December 2026](../../context/architect-disposition-2026-12-16-native-kitty.md), D1; [glossary](../../context/glossary.md#execution). *Observed (checked).* |
| 7b | A skill as a realisation | "A lightweight skill" as one way to realise an operational capability. | Wayfinder [ADR-0009](../../adr/0009-discover-the-operational-capability-before-its-software-realisation.md). *Observed (checked).* |
| 8 | Third-party skill | A skill no Kitty component produced: vendor built-ins, plugin and marketplace skills, skills users place themselves. A harness discovers and invokes them all the same way. | This session's own harness lists such skills. Front Door design §5. *Observed.* |
| 9 | Competence | An actor's ability to perform an approach. No artefact uses "skill" for it. Profiles carry `capabilities`. | Wayfinder [glossary](../../context/glossary.md) (Competence); Core `src/charter/offering/schemas/agent-profile.schema.yaml`. *Observed.* |
| 10 | Open Packs' glossary entry "skill" | "A markdown file encoding a domain-specific agent workflow … the primary unit of reusable agent capability", which then names three senses. | Open Packs `spec-kitty-core.glossary.yaml`, entry `skill`. *Observed (checked).* |

## 2. One concept or several

*Interpretation.* Most of the uses above are one piece of material seen
from different sides. The sides are:

| Side | Question it answers | Uses |
|---|---|---|
| **Content** | What does a performer learn or do with it? | 7, 7b; the body of 1 and 2 |
| **Governed record** | How is it offered, selected and made available as part of a Charter? | 1, 1b |
| **Native form** | In what shape does a harness load and invoke it? | 4, 5, 6; the installed copies of 1, 2, 3 and 8 |

These are the two concerns of D1, content and native delivery asset, plus
the governed record that Charter holds. D1 says the concerns "may" share an
artefact and must be told apart "semantically", not by "separate
artefacts, storage locations or ownership boundaries". The table therefore
names **meanings**, not artefacts to split.

Two differences in the inventory are not sides of the concept:

- **Provenance.** Uses 2, 3 and 8 differ from a pack skill only in who
  produced them: the product, a generator, a vendor or a user. Core's
  names for them (charter skill, command skill) are its own and useful in
  Core. They are ownership distinctions, which D1 declines to make
  conceptual. Wayfinder should point to them, not adopt them.
- **Competence** (9) is a different concept that only shares the
  everyday word. Nobody in the ecosystem uses "skill" for it today.

Use 10 runs all three sides and competence ("unit of reusable agent
capability") into one definition. That is the conflation the Operator's
direction warns against. It is Open Packs' to correct.

## 3. What the governed record is for

*Observed (checked).* Charter's own model calls a pack skill "a thin,
parameterized entry point" (Charter `docs/architecture/logical-model.md:723`).
Core's ADR chose the kind for "the entry points people actually type". It
keeps "the substance … in procedures; the entry point must reference it,
not restate it" (Core `docs/adr/3.x/2026-09-27-1-…`, citing
`DIRECTIVE_044`). The fields that only this kind has are about invocation:
triggers, parameters, who may invoke it, and its side effects.

*Interpretation.* What sets the `skill` kind apart from Charter's other
kinds is **invocability**, how a person or model starts using some
material, not a kind of content. Its content, where it has any, is
procedure-like or toolguide-like material. Charter places it among the
"resources are used" family (template, asset, skill;
Charter `docs/glossary/charter/README.md`, "Rules and resources"). That
family classifies by force, followed or used, and does not express
invocation. A template is used by a performer following a rule. A skill is
invoked to start work, and it `requires` rules and procedures.

## 4. Where the sources disagree

*Observed (checked)* unless marked.

1. **Whether a pack skill may carry substance.** Core: a pack skill
   "carries no doctrine substance of its own" (`execution.md`). Charter's
   `prompt` form carries a free-text body, and nothing keeps it thin. All
   five Open Packs pack skills use `prompt`. Each defers to its
   procedure, yet restates part of it. For example, step 1 of `land-pr`
   repeats step 1 of `landing-contributor-prs` almost word for word.
   *Interpretation:* the practice matches D1 (both concerns in one
   artefact). Core's rule forbids what D1 allows, and the duplication is
   the drift that `DIRECTIVE_044` exists to prevent.
2. **The wrapper form is tied to one product.** `SkillExpansion.target`
   must match `builtin:…` or `cli:spec-kitty …`. *Interpretation:* a
   Charter contract carries a binding to Core's command line. Whether that
   is acceptable in an intellectual library is a question about Charter's
   boundary, which the Architect decided on 14 December 2026: it is "an
   independently useful intellectual library".
3. **Product-operation scope.** Core's README says shipped skills teach
   operating Spec Kitty. Yet `adversarial-squad` and `spk-practice-*` carry
   practice. *Interpretation:* content that is product-operation guidance
   is what Charter calls a toolguide, "tool-specific operational guidance …
   used by agents and contributors during execution" (Charter glossary,
   Toolguide). It is delivered here in skill form.
4. **Names across glossaries.** Core says "charter skill"; Open Packs says
   "doctrine skill". Core writes `spec-kitty-<command>`; Open Packs still
   writes `spec-kitty.<command>`, the form Core retired in 4.0.0rc8.
5. **Front Door calls "native skill" a kind.** Its §11 table lists it
   beside toolguide and procedure. *Interpretation:* in this page's terms
   it is a native form, not a Charter kind. Front Door is a research
   record and is not revised. This page notes it.

## 5. Advice

*Advice.* The Architect decides.

1. **Record one sense row, not new terms.** Add "skill" to the glossary's
   *Words with more than one sense*, naming the three sides (content,
   governed record, native form). Link each side to its owner, and say that
   D1 governs how they combine. Add one sentence stating that provenance
   and competence are not senses. The row reuses existing entries: native
   form, operational skill and harness adaptation. It coins no term
   Charter or Core owns. The opposed lens argued for exactly this and no
   more.
2. **Ask Charter, don't answer for it.** Two questions belong in #807 as
   questions: whether the `skill` kind is an invocation kind rather than a
   content kind (and so whether "resource" fits), and the wrapper's
   binding to `cli:spec-kitty`. Wayfinder can state the architectural
   constraints: D1, the intellectual-library boundary, and one
   authoritative home.
3. **Raise the D1 conflict with Core.** Core's "no substance" rule and
   D1 disagree. Under D1 the entry point may carry content. Under
   `DIRECTIVE_044` it should not duplicate content that lives elsewhere.
   These fit together: a skill may carry its own substance, or point to it,
   but should not restate it. That reading is *Candidate*.
4. **Leave provenance names where they are.** Charter skill, command skill
   and pack skill stay Core's terms. Open Packs' entry `skill` (use 10)
   is referred to its maintainers.

## 6. Questions for the Architect

- **S1.** Are the three sides (content, governed record, native form) the
  distinctions to record, with provenance and competence explicitly
  outside them?
- **S2.** Is Charter's `skill` kind to be read as an invocation (entry
  point) kind whose content, where present, is governed by D1? Or is "no
  substance of its own" to be kept as an architectural rule?
- **S3.** May a Charter contract bind a kind's form to one product's
  command line (`cli:spec-kitty`)?

## 7. Limits

- Static reading only. No skill was rendered, activated or invoked.
- About a dozen of Core's 46 shipped skills were read. Statements about
  their scope rest on those and on names.
- Doc Kitty was excluded by design. Its native skills would likely add a
  provenance, not a concept (*hypothesis*).
- The squad is one session's delegates, not independent reviewers. The
  opposed lens argued against a research page at all. This page keeps its
  smallest proposal as advice 1 and records the inventory as evidence for
  the questions.
