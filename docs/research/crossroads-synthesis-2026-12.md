---
okf_version: "0.2"
title: "Operation Crossroads: a synthesis for implementors"
description: "What Operation Crossroads found on supplying and consuming lifecycle definitions after Saving Grace: findings, limits, capital and dispositions. Evidence, not guidance."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, crossroads, synthesis, definition-driven, charter, core, events, capital]
related:
  - research
  - context/architect-disposition-2026-12-22-crossroads
  - architecture/domain/operational-coordination
  - architecture/observed-implementation
  - plans/roadmap
  - plans/open-decisions
  - research/common-ground
audience:
  - profile: kitty-maintainer
    guidance_text: Read the table in section 1 and section 3 before changing how Core reads or runs a definition; follow the links into the evidence for anything you rely on.
  - profile: architect
    guidance_text: Section 5 maps the research's eleven questions to your dispositions of 22 December; section 6 lists what the curation could not settle.
---

# Operation Crossroads: a synthesis for implementors

*Research evidence, curated on 22 December 2026. Not architecture, not
guidance and not a decision.*

This page is for people evolving Charter, Open Packs or Core. It says what
[Operation Crossroads](https://github.com/open-kitty/wayfinder/blob/2e57a94bfadf88bc3895ed2d4e838156be8bbeca/docs/research/operation-crossroads-2026-12/README.md)
found, how far each finding reaches, and where its evidence is. The record
itself is about 20,000 lines of pages and evidence, with some 400 probe
files. This page does not replace it. Links to it are pinned to `2e57a94`, the head of
[Wayfinder pull request 136](https://github.com/open-kitty/wayfinder/pull/136)
when this page was written. That pull request was still a draft and had
not been merged.

The **intended** design is not here. It is on
[definition-driven execution](../architecture/domain/operational-coordination.md#definition-driven-execution)
and [transition authority](../architecture/domain/operational-coordination.md#transition-authority).
What existing software does is summarised as evidence on
[historical implementation evidence](../architecture/observed-implementation.md#definition-supply-and-consumption-after-saving-grace).
What happens next is on the
[roadmap](../plans/roadmap.md#operation-crossroads-the-yardstick-first).

**How to read the labels.** **[Run]**: observed by running something.
**[Read]**: observed by reading code or records. **[Relayed]**: reported
by another session and not checked by the research. **[Interpretation]**:
the research's reading. The record uses the same labels.

## 1. The finding in one table

At the revisions read, each link in the chain from an authored lifecycle to
a recorded progression fact stood as follows. The chain follows the
allocation of
[transition authority](../architecture/domain/operational-coordination.md#transition-authority):
Charter supplies, coordination interprets, Events records.

| Link | Decided by | State found | Rechecked on 22 December |
|---|---|---|---|
| A lifecycle and its guards authored in a pack | Charter ADR-0050 decision 17; ADR-0054 | Open Packs ships one lifecycle, the incumbent nine lanes **[Read]** | — |
| Charter validates them | The same | Validated well: terminal, reachable, deterministic, guards resolve **[Run]** | Still so at Charter `203b78a`, within one pack. A guard from another pack is refused **[Read]** |
| A Mission Type references its lifecycle | Charter [ADR-0089](https://github.com/open-kitty/spec-kitty-charter/blob/203b78a7c3bc6a48e1d64fbe82d6a1ac26b6b20f/docs/adr/0089-the-mission-type-references-its-work-package-lifecycle.md) decision 1 | No field in the closed schema **[Run]** | Still none **[Read]** |
| Step transitions, action points, completion | ADR-0050 decisions 8 to 16; ADR-0089 decisions 4 to 6 | Not in the schema **[Run]** | Still not. Step transitions are being built under Charter issue 434 (below) |
| Terminal outcomes | ADR-0089 decision 12, a favoured direction; its question 3 open | No field, and no decision on the vocabulary **[Read]** | Answered in direction by the Architect on 22 December: optional, author-defined outcome identifiers; no universal vocabulary ([ruling](../context/architect-ruling-2026-12-22-lifecycle-outcomes-and-executable-capabilities.md)). Not yet in Charter's schema |
| Charter serves the complete definition | ADR-0089 decision 11 | No read serves a lifecycle or a guard **[Read]** | Still none: the served kinds exclude both **[Read]** |
| Core's executor interprets it | Keystone D8, **Decided** in Wayfinder | Core runs a list of steps, prompts and file checks. It executes no supplied lifecycle, guard or completion condition **[Run]** | Unchanged at Core `9d9cb7f1` **[Read]** |
| Events records a progression fact | Wayfinder's agreed design of 17 December, **Decided** | Released Events refuses a state name it does not hold on every entry point that takes raw facts **[Run]** | Not rechecked |

*Charter at `203b78a` and Core at `9d9cb7f1` were read by this curation's
delegates on 22 December. The other cells are the research's, at Charter
`e36af03` and Core `e7ad884e`.*

So, in the record's words: a lifecycle is "validated by Charter and
consumed by nothing". **Supplying a definition from outside is not the same
as executing it.** Most of what is missing on the supplying side is already
decided in Charter and not built. A smaller part has no decision anywhere.
The research lists that part as how work units come into being, an
undertaking's own completion and terminal outcomes, execution kind, and
constraints between performers
([supplying side](https://github.com/open-kitty/wayfinder/blob/2e57a94bfadf88bc3895ed2d4e838156be8bbeca/docs/research/operation-crossroads-2026-12/supplying-side.md#decided-and-not-built-against-not-decided)). Terminal outcomes have since been answered in direction (the table
above).

## 2. Findings about Core after Saving Grace

Core was studied at `e7ad884e`, the merge of Saving Grace
([surviving implementation](https://github.com/open-kitty/wayfinder/blob/2e57a94bfadf88bc3895ed2d4e838156be8bbeca/docs/research/operation-crossroads-2026-12/surviving-implementation.md)).
Findings 1 to 3 were rechecked at `9d9cb7f1` on 22 December. The
behaviour concerned had not changed. The definition reader has since
gained one field, `requirement_kinds` (Charter ADR-0092), which Core
records and does not yet act on.

1. **Methodology is keyed by step name.** It used to be keyed by Mission
   Type id. 19 step names have built-in checks. Twelve of them ask for a
   fixed file that Core does not look for unless the definition declares it.
   So a legitimate definition with a step called `publish` or `design` can
   be held indefinitely. For `publish` this was run **[Run]**; for `design`
   it rests on one runner's account, with no transcript kept. A step named `implement`
   turns on the whole work-package mode. Without work packages, acceptance
   is refused unless a step is named `review`, a blocking output is
   declared and every step is complete. No such Mission has been shown
   accepted **[Run, Read]**. This is the incumbent's behaviour. It is not
   intended general-purpose semantics.
2. **The recorded definition's digest is written and never compared.** An
   edit to the recorded prompt or to a blocking output takes effect with no
   notice **[Run]**; nothing compares the digest **[Read]**. That is
   different from an authorised change of definition, which the
   [rulings of 21 December](../architecture/domain/operational-coordination.md#work-in-flight-keeps-its-recorded-definition)
   allow.
3. **The work-package lifecycle is fixed in code.** A definition that names
   one is refused by name **[Run]**.
4. **Step position without work packages lives in one clone.** On a fresh
   clone it returns to the first step, and the record shows steps issued
   twice. No committed work was lost in the run **[Run]**. Execution and
   its external effects could still be duplicated. Local administrative
   state is not continuity.
5. **The work-package machinery has real strengths.** One write lock per
   Mission; a landing that refuses before changing and verifies before
   deleting; recovery after interruption **[Run]**. It also has faults: the
   dependency guard can be walked round through `blocked`, and `done` can be
   reached with nothing landed on a shared checkout **[Run]**.
6. **Events and Core disagree about legality, and Events never decides
   it.** Of 32,107 moves in Core's own 863 logs, Events' published
   transition contract would not accept 7,458. Of those, 7,181 are moves
   Events cannot represent, 6,743 of them lacking only one key, and 277
   are refused by Events' rules. All 863 logs fold all the same **[Run]**.
   Core asks Events' legality check one thing: whether to mark a backward move
   as `force`. It never refuses a move on that answer **[Read]**. So the
   7,458 are not shown to be illegal. And `force` mixes "an override was
   authorised" with "a checker said no", so it is not evidence of an
   authorised override.

## 3. Recoverable capital

The research rated 41 assets (code, algorithms, contracts, knowledge,
journeys, tests, data) for retention, adaptation, extraction or retirement
([capital inventory](https://github.com/open-kitty/wayfinder/blob/2e57a94bfadf88bc3895ed2d4e838156be8bbeca/docs/research/operation-crossroads-2026-12/capital-inventory.md)).
What it shows for an implementor:

- **The carrier is worth keeping in some form, whichever route is taken.**
  Two advocates, briefed for opposite routes and blind to each other, gave
  25 of the 41 assets the same disposition or one that differs only in
  form. That classing is one reader's, made for the record, and neither
  advocate checked it. It is not a mandate to keep 25 implementations.
  Among the 25 are the write discipline, the governance seam, the Op
  record, git safety, upgrade and landing. The record of the definition is
  kept either way. Whether its digest is compared is one of the 16 points
  on which they differ in substance.
- **Guarantees first, mechanisms second.** What is recoverable is a
  guarantee: locked append, a landing that cannot destroy work, recovery
  after interruption. Each can be recovered separately from where it sits
  today.
- **Tests are worth more as knowledge than as code.** One reader classified
  90 sampled tests: 11 would transfer to another implementation with
  fixture changes, 37 keep an assertion worth having but must be written
  again, and 42 would not transfer. That is a sample, not an estimate for
  the whole suite. Its best find is Core's 72 plain-language scenarios in
  `tests/scenarios`, with their ledger: behaviour stated at the command
  level ([X-D](https://github.com/open-kitty/wayfinder/blob/2e57a94bfadf88bc3895ed2d4e838156be8bbeca/docs/research/operation-crossroads-2026-12/experiments.md#x-d-verification-assets)).
  The incumbent transition table, and every historical test, are not
  normative methodology.
- **Knowledge that exists only in the code is listed**, so that it can be
  read before anything is retired
  ([inventory, section 3](https://github.com/open-kitty/wayfinder/blob/2e57a94bfadf88bc3895ed2d4e838156be8bbeca/docs/research/operation-crossroads-2026-12/capital-inventory.md#3-knowledge-that-exists-only-in-the-code)).
- **Events needs little to record a supplied lifecycle**, by the research's
  reading: one lifecycle-neutral transition fact type, and its existing
  continuity fold exposed over string states
  ([supplying side, X-C](https://github.com/open-kitty/wayfinder/blob/2e57a94bfadf88bc3895ed2d4e838156be8bbeca/docs/research/operation-crossroads-2026-12/supplying-side.md#the-smallest-surface-an-executor-needs-from-events)).
  It is a candidate, not a decided boundary.
- **What a definition must be able to say** was recovered from journeys
  and recorded use before Core was assessed, as the Architect asked
  ([the yardstick](https://github.com/open-kitty/wayfinder/blob/2e57a94bfadf88bc3895ed2d4e838156be8bbeca/docs/research/operation-crossroads-2026-12/needs-and-definition-semantics.md)).
  Eleven requirements in it are unresolved, U-1 to U-11.

## 4. What the experiments show, and what they do not

Five bounded experiments ran in scratch copies
([experiments](https://github.com/open-kitty/wayfinder/blob/2e57a94bfadf88bc3895ed2d4e838156be8bbeca/docs/research/operation-crossroads-2026-12/experiments.md)).
Each shows something about the problem. None settles the route.

- **Adaptation (X-A)** ran a supplied lifecycle through Core's move
  command, beside the built-in machine, with Events patched in memory. None
  of the 835 places that decide or refer by name was removed.
- **Reconstruction (X-B)** ran a generic executor over three definitions:
  1,130 lines with its ledger and registry, 1,469 with the
  definition-specific hosts. It used scripted performers and few
  real-world capabilities. Its author's estimate that this is a few per
  cent of a successor is marked in the record as an unsourced hypothesis.
- **Neither proves production suitability or comparative effort.** The
  counts and timings are evidence, not decision thresholds.
- **Served from the pack's file, the incumbent lifecycle fails 50 of its
  own status tests.** The causes are mixed. Of the 46 failures that bear on
  guarantees, 23 are gaps in the definition, and for 23 the experiment's
  own binding is partly responsible. The other four concern structure and
  totals. Not all of them are missing requirements.
- **X-E**, which counted how many name-keyed places a journey reaches,
  describes. It does not discriminate between the routes.
- **Four of the five experiments had a criterion that was posed or handed
  over badly.** Each is reported against the criterion as written, with the
  other reading beside it.

## 5. The research's questions and the dispositions of 22 December

The research left eleven questions for the Architect
([comparison, section 15](https://github.com/open-kitty/wayfinder/blob/2e57a94bfadf88bc3895ed2d4e838156be8bbeca/docs/research/operation-crossroads-2026-12/comparison.md#15-decisions-for-the-architect)).
On 22 December [the Architect's delegate] gave a disposition for each,
relayed and endorsed by the Operator
([source record](../context/architect-disposition-2026-12-22-crossroads.md)).
Q1 and Q2 are explicit dispositions. Q3 to Q11 are directions for handling
the questions. They do not decide the detailed semantics. Where each now
stands in the reference is on the
[worklist](../plans/open-decisions.md#questions-left-by-operation-crossroads).

| | The research asked | Disposition, in brief |
|---|---|---|
| Q1 | The route: adapt in place, or build beside and switch | The destination stays definition-driven execution with the hard-coded machinery retired. The route is not chosen in advance: trace the actual supply and consumption, and decide by concrete findings |
| Q2 | A bounded pilot beside the incumbent | Permissible in principle, **not warranted here**: no second executor, no further comparative experiments, no parallel programme |
| Q3 | "Key guards on step ids" beside D8 | Transitional, not successor semantics. No further method-name specialisations |
| Q4 | Who owns step position | Deferred until consumption work needs it. A fresh clone must not silently imply a new history |
| Q5 | What the recorded-definition guarantee is | Address it when recording and adopting supplied definitions: truthful provenance, and authorised change kept apart from silent mutation |
| Q6 | Where the operational record lives | Deferred. Git is not established as universal storage |
| Q7 | Whether undertakings other than software delivery need executable definitions | The general-purpose model stands. Not every undertaking needs one |
| Q8 | Confidentiality | A legitimate concern, taken up when implementing. Not a new programme |
| Q9 | The Orchestrator's future | Deferred. Reuse Clockwork's coordination research |
| Q10 | Two constraints on Events and the append module | Reuse Event Horizon's split; no competing legality authority; keep the append and continuity knowledge |
| Q11 | Moving running work; guards that cannot run | Reuse Keystone's decisions; escalate actual cases |

The Architect had already disposed of the main question earlier the same
day, as relayed to the research session: no further comparative executor
experiments; Charter's provision of a lifecycle first; Core's receiving
side once an actual lifecycle contract exists
([as the research recorded it](https://github.com/open-kitty/wayfinder/blob/2e57a94bfadf88bc3895ed2d4e838156be8bbeca/docs/research/operation-crossroads-2026-12/commission.md#the-architects-disposition-after-crossroads-as-relayed)).

**What it means for the 4.0.0 qualification.** Crossroads has no evidence
that counts for the governed consumer journey, because it ran no Charter
service on any composition. Its comment on
[Core issue 8410](https://github.com/open-kitty/spec-kitty/issues/8410#issuecomment-7939225640)
says so and lists five related pieces, each with its composition. Its own
earlier proposal not to wait for Charter's next change is superseded. The
qualification is set out on the
[roadmap](../plans/roadmap.md#operation-crossroads-the-yardstick-first).

## 6. Corrections, dissent and the limits of the method

**Corrections are part of the finding.** The hub lists nine corrections
of statements made during the day, several of them already passed on.
Some were found by the session, others by the opposed reviewer or by
delegates. Two verifiers found eight errors that would have changed a
reader's conclusion, one of them also among the nine
([hub, section 5](https://github.com/open-kitty/wayfinder/blob/2e57a94bfadf88bc3895ed2d4e838156be8bbeca/docs/research/operation-crossroads-2026-12/README.md#5-corrections-made-during-the-work)).
Three corrections matter for anyone reading the earlier record:

- The Orchestrator's Missions are refused at acceptance for **one** cause:
  a single identity recorded for implementer and reviewer. The Orchestrator
  does **not** recover interrupted reviews on restart
  ([orchestration, correction](https://github.com/open-kitty/wayfinder/blob/2e57a94bfadf88bc3895ed2d4e838156be8bbeca/docs/research/operation-crossroads-2026-12/orchestration.md#correction-of-21-december-2026)).
- Operation Clockwork's "a lifecycle file that nothing reads" is better
  worded as *validated by Charter, consumed by nothing*.
- What is **Decided** is that the hard-coded machinery is retired and the
  executor takes its lifecycle from outside. That one mechanism then
  carries every lifecycle is a reading. The evolutionary sequence is a
  candidate, and a decided passage admits a separate capability "on its own
  merits".

**The lead changed its mind twice.** Its first leaning survived both
advocates and fell to an opposed reviewer, who showed that it rested on
three wrong claims. A verifier then showed that the revised position had
over-corrected in its reading of the decision records. The reviewer's
dissent is printed in full
([comparison, section 12](https://github.com/open-kitty/wayfinder/blob/2e57a94bfadf88bc3895ed2d4e838156be8bbeca/docs/research/operation-crossroads-2026-12/comparison.md#the-dissent-i-would-keep-even-if-nothing-changes)).

**Limits.** One undertaking, one day, agents of one harness and one model
family, and single runs. The delegates are separate from the lead and not
independent of it. Their agreement is not corroboration. What independence
the arrangement had came from separate context and opposed briefs, not from
a different model family. The builds were editable installs, not released
artefacts. No Charter service was run. Nobody transferred a test or ran the
72 scenarios against a second implementation.

## 7. Bearing on Common Ground

Crossroads adds specimens to entries already in the
[Common Ground catalogue](./common-ground/README.md). They are observations
in one undertaking. They do not establish a cause, and they do not show
that new guidance had an effect.

| Entry | What Crossroads adds |
|---|---|
| [CG-PAT-012 The Configurable Monolith](./common-ground/patterns-and-anti-patterns.md#cg-pat-012-the-configurable-monolith) and [CG-PRA-013 Recognition test for configurability](./common-ground/remediations.md#cg-pra-013-recognition-test-for-configurability) | Definitions supplied from outside, with behaviour still selected by step name: apparent configurability **[Run]** |
| [CG-MEC-002 Methodological entanglement](./common-ground/mechanisms-and-models.md#cg-mec-002-methodological-entanglement) | Saving Grace moved the key from Mission Type id to step name and kept the arrangement **[Read]** |
| [CG-MEC-001 Competing semantic authorities](./common-ground/mechanisms-and-models.md#cg-mec-001-competing-semantic-authorities) | Events' legality check and Core's disagree on 7,458 recorded moves, and neither refuses on the other **[Run]** |
| [CG-PAT-013 Inverted assurance](./common-ground/patterns-and-anti-patterns.md#cg-pat-013-inverted-assurance) | A digest recorded for integrity and never compared **[Run, Read]** |
| [CG-MEC-013 Persuasive reversal under challenge](./common-ground/mechanisms-and-models.md#cg-mec-013-persuasive-reversal-under-challenge) | The lead's position reversed under an opposed review, then was corrected by a verifier. The record keeps all three texts **[Read]** |
| [CG-PRA-012 Epistemic context separation](./common-ground/remediations.md#cg-pra-012-epistemic-context-separation) | The useful separation was of context and brief. A shared model family limited it without making the review worthless **[Interpretation]** |

What the research says about the practices it used, and the candidate
remediations, is on its
[remediation-practices page](https://github.com/open-kitty/wayfinder/blob/2e57a94bfadf88bc3895ed2d4e838156be8bbeca/docs/research/operation-crossroads-2026-12/remediation-practices.md).
They are proposals, not obligations.

## 8. Where the evidence is

| For | Read |
|---|---|
| The question, method, corrections and limits | [The hub](https://github.com/open-kitty/wayfinder/blob/2e57a94bfadf88bc3895ed2d4e838156be8bbeca/docs/research/operation-crossroads-2026-12/README.md) |
| The argument, the dissent and the decisions asked for | [Comparison](https://github.com/open-kitty/wayfinder/blob/2e57a94bfadf88bc3895ed2d4e838156be8bbeca/docs/research/operation-crossroads-2026-12/comparison.md) |
| The contract gaps G1 to G15, and the Events seam | [Supplying side](https://github.com/open-kitty/wayfinder/blob/2e57a94bfadf88bc3895ed2d4e838156be8bbeca/docs/research/operation-crossroads-2026-12/supplying-side.md) |
| What a definition must say | [Needs and definition semantics](https://github.com/open-kitty/wayfinder/blob/2e57a94bfadf88bc3895ed2d4e838156be8bbeca/docs/research/operation-crossroads-2026-12/needs-and-definition-semantics.md) |
| What Core does, area by area | [Surviving implementation](https://github.com/open-kitty/wayfinder/blob/2e57a94bfadf88bc3895ed2d4e838156be8bbeca/docs/research/operation-crossroads-2026-12/surviving-implementation.md) |
| The 41 assets | [Capital inventory](https://github.com/open-kitty/wayfinder/blob/2e57a94bfadf88bc3895ed2d4e838156be8bbeca/docs/research/operation-crossroads-2026-12/capital-inventory.md) |
| Coordination and the Orchestrator | [Orchestration](https://github.com/open-kitty/wayfinder/blob/2e57a94bfadf88bc3895ed2d4e838156be8bbeca/docs/research/operation-crossroads-2026-12/orchestration.md) |
| The plan for qualifying the latest components together | [Operational viability](https://github.com/open-kitty/wayfinder/blob/2e57a94bfadf88bc3895ed2d4e838156be8bbeca/docs/research/operation-crossroads-2026-12/operational-viability.md) |
| Each delegate's record, and the scripts and transcripts | [Evidence](https://github.com/open-kitty/wayfinder/tree/2e57a94bfadf88bc3895ed2d4e838156be8bbeca/docs/research/operation-crossroads-2026-12/evidence) and [probes](https://github.com/open-kitty/wayfinder/tree/2e57a94bfadf88bc3895ed2d4e838156be8bbeca/docs/research/operation-crossroads-2026-12/probes) |

The probe tree, some 400 files and about 4 MB, stays in the repository as
evidence. It is outside the site, as all research is. This curation proposes
no other placement for it.

## Sources

- The Crossroads record at `2e57a94`, linked above throughout.
- [Dispositions of 22 December 2026](../context/architect-disposition-2026-12-22-crossroads.md),
  as relayed.
- Rechecks made for this page on 22 December 2026, by delegates of the
  curation session, read only: Core
  [`9d9cb7f1`](https://github.com/open-kitty/spec-kitty/tree/9d9cb7f163a74c06fcd0f08cdacf12a500ce2b22)
  (`src/runtime/next/mission_definition.py`,
  `src/runtime/next/runtime_bridge_cores.py`,
  `src/specify_cli/acceptance/non_wp_runtime.py`,
  `src/specify_cli/status/wp_state.py`); Charter
  [`203b78a`](https://github.com/open-kitty/spec-kitty-charter/tree/203b78a7c3bc6a48e1d64fbe82d6a1ac26b6b20f)
  (`contracts/packs/schemas/mission-type.schema.json`,
  `contracts/charter/schemas/ArtifactKindToken.yaml`, ADR-0050, ADR-0054,
  ADR-0089); and [Core issue 8410](https://github.com/open-kitty/spec-kitty/issues/8410)
  with its comments, read on its public page.
