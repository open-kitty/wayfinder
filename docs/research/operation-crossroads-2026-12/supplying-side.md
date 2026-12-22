---
okf_version: "0.2"
title: "Operation Crossroads: the supplying side of definition-driven execution, and the Events seam"
description: "What Charter's contract and Open Packs can express for definition-driven execution, the three experiment definitions, and what released Events records (X-C). Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, crossroads, charter, open-packs, events, lifecycle, definition-driven-execution]
related:
  - research/operation-crossroads-2026-12
  - research/operation-crossroads-2026-12/needs-and-definition-semantics
  - research/operation-crossroads-2026-12/experiments
  - research/operation-event-horizon/findings
  - research/operation-clockwork-2026-12/implementation-archaeology
  - architecture/domain/operational-coordination
  - adr/0008-operational-coordination-decides-transitions-and-events-records-them
audience:
  - profile: architect
    guidance_text: How far Charter, Open Packs and Events can carry a supplied definition today, which gaps are decided and which have no decision, and what X-C showed.
  - profile: kitty-maintainer
    guidance_text: Which Charter and Events entry points refuse a non-incumbent lifecycle, and the smallest Events surface an executor would need.
  - profile: software-engineer
    guidance_text: The three experiment definitions, how they were validated, and the Events calls that accept or refuse their facts.
---

# Operation Crossroads: the supplying side of definition-driven execution, and the Events seam

*Research evidence, 21 December 2026. It covers the parts of commission §5A and §5C
that do not depend on the Core baseline: what a supplied definition can express today,
three undertaking definitions written as experiment inputs, and what released Events
records. Charter and Open Packs were read at pinned commits; Charter's released
validator was run offline on a scratch pack and 25 mutations of it; released Events
`12.0.0` (and, as a secondary run, the unreleased `13.0.0` checkout) was installed in
scratch virtual environments and run against facts from a non-incumbent lifecycle
(experiment X-C). The JVM services of Charter and Events were read, not run. Core's
implementation was not assessed by that work: only its pins and imports were read. The work was
done by a delegate of the research session (profile `python-pedro`); the page was
drafted from that record by another delegate (profile `scribe-sally`), who re-checked
the cited Charter and Wayfinder decision records at source. This is not architecture
and not a decision.*

> [!NOTE]
> **Added later on 21 December, after Saving Grace merged and the experiments on Core
> ran.** One finding is corrected: Events' inner fold, `reduce_parsed`, is not closed on
> names ([section 3](#which-entry-points-enforce-names-and-edges)). The first correction
> overstated what that means for Core and was corrected in turn, the same day
> ([below](#record-level-guarantees-apart-from-legality)). Added: the Core side of
> X-C, what X-A met of the contract gaps, and what Core's new `main` does with the latest
> Open Packs release. The merged Core is `e7ad884e` (B1). The corrected statements are left
> in place and marked. Everything else describes the revisions in the table below.

| Page | Holds |
|---|---|
| This page | The supplying side (Charter, Open Packs), the experiment definitions, the Events seam and X-C |
| [Evidence: the supplying side](./evidence/supplying-side.md) | The delegate's record as returned, with every probe, the post-merge checklist and the note on Open Packs artefacts used |
| [Probes: definitions](./probes/definitions/) | The three definitions, their README, the validator report, the 25-probe log |
| [Probes: X-C](./probes/x-c/) | The hypothesis written before the first run, the scripts and the three run logs |
| [Experiments](./experiments.md) | The records of X-A to X-D |

**Labels.**

| Label | Means |
|---|---|
| **[Run]** | Printed by a run: Charter's released `pack-doctor`, or the released Events package in a scratch virtual environment. Probe ids (P01…, A1…) are in the evidence file. |
| **[Read]** | Read in source at the pinned commit. Not run. |
| **[Interpretation]** | The delegate's conclusion from what was run or read. |
| **[Hypothesis]** | Unsourced; not checked. |
| **[Direction]** | A recorded decision, with its standing: Decided, an accepted Charter ADR, a Proposed Wayfinder ADR, or open. |

**Revisions.**

| Repository | Commit | What it holds |
|---|---|---|
| `open-kitty/spec-kitty-charter` | [`e36af03`](https://github.com/open-kitty/spec-kitty-charter/tree/e36af03d06a7ab1821002e1bf691d39cd3f0ad47) | Packs contract `0.1.0-SNAPSHOT` (after `contract-packs-v0.1.0-rc.4`); charter contract `0.2.0-SNAPSHOT` (after `0.2.0-rc.7`) |
| `open-kitty/open-packs` | [`d62f6a7`](https://github.com/open-kitty/open-packs/tree/d62f6a765c7a60f15ab2d0adab1b1b80b43ce98f) | Foundation pack `3.14.0`; pinned to Charter `service-v0.1.0-rc.7` |
| `open-kitty/spec-kitty-events` | [`174aec1`](https://github.com/open-kitty/spec-kitty-events/tree/174aec1947fb68a7b236a0bdbd96b9b496f34fe8) | `pyproject.toml` says `13.0.0` (not released, [below](#released-versions-and-what-core-pins)); services `[Unreleased]` after `service-v0.1.0-rc.4` |
| Core `main` / Saving Grace branch / RC9 | `eacde182` / `47def1b9` / `5876f31f` | Pins and imports only |
| Wayfinder | `d01c443` | Keystone D8 (Decided); ADR-0008 (Proposed) |

## Short answer

All **[Interpretation]** unless marked, from what is run and read below.

- **Charter can hold a lifecycle and its guards, and validates them well, but a Mission
  Type cannot name one and no Charter read serves either.** The released packs contract
  has `lifecycle` and `guard` kinds with real structural checks **[Run]**. The
  mission-type schema is closed and has no field for a lifecycle reference, a branch, a
  back-edge, a work-unit move, a completion condition, a terminal outcome or an action
  **[Run]**.
- **Most of what is missing is decided in Charter and not built.** Charter ADR-0050 and
  ADR-0089 name the lifecycle reference, step moves, step completion, step transitions,
  action points and the aggregate read **[Direction]**. None is in the schema at
  `e36af03`; the released validator refuses each as `unknown key` **[Run]**. A smaller set
  has no decision at all: conditions on mission-level moves over work-unit states, how
  work units come into being, an undertaking's own completion and terminal outcomes,
  execution kind, and constraints between performers.
- **Clockwork's "a lifecycle file that nothing reads" needs one correction:** it is
  *validated by Charter and consumed by nothing*.
- **Three materially different definitions pass Charter's released validator** as far as
  the contract reaches; the rest of each is held in a labelled extension layer, one key per
  contract gap (G1 to G15).
- **Events refuses non-incumbent state names on every state-carrying entry point**
  **[Run]** (*corrected: every one that takes raw facts; the inner fold over parsed rows
  accepts them, [note](#which-entry-points-enforce-names-and-edges)*), and its one durable write path refuses any event type outside a closed
  registry **[Run]**. Step-level facts with free step ids record and fold **[Run]**.
  Events' record-level continuity rule is written independently of the vocabulary but is
  reachable only through the lane-typed fold **[Read]** (*corrected as above: reachable
  through `reduce_parsed` with rows the caller has parsed*).
- **X-C: partial**, by criteria fixed before the first run. Refuted for work-unit
  lifecycle facts; confirmed in part for undertaking-level step progression.
- **What Events lacks for a definition-driven executor is narrow:** one lifecycle-neutral
  transition fact type in its registry, and its existing continuity fold exposed over
  string states.
- **Both experiments on Core (X-A, X-B) must read lifecycles from pack files**, so both
  test an executor, not the Charter seam.

## 1. What a supplied definition can express today

### Two contracts, and what each consumer pins

Charter versions two contracts apart **[Read]**: the *packs contract*
(`contracts/packs/`: `file-kinds.yaml` and 29 JSON Schemas), which an author writes
against, and the *charter contract* (`contracts/charter/openapi.yaml` and its scenarios),
which a consumer reads through.

| Consumer | Charter service | Charter client |
|---|---|---|
| Open Packs `d62f6a7` | `service-v0.1.0-rc.7` (with `contract-packs-v0.1.0-rc.4`, `contract-charter-v0.2.0-rc.7`) | — |
| Core `main` `eacde182` and Saving Grace `47def1b9` | `service-v0.1.0-rc.6`, `requires_core: '>=4.0.0rc10,<5'` | `openkitty-charter-client==0.2.0rc6` |
| Core RC9 `5876f31f` | no Charter service pin | none |

Charter's changelog for rc.7 says "Core 4.0.0 stays qualified against service
`0.1.0-rc.6` with client `0.2.0rc6` only" **[Read]**. So Open Packs and Core are one
Charter release apart; the difference (requirement kinds, skill `expands_to`, profile
`excluding`) does not touch lifecycles or guards **[Interpretation]**. The Charter
checkout is a single-commit clone, so tag-to-commit mapping is taken from the consumers'
pin files, not verified against Charter's history.

**The merged Core and the latest Open Packs** (added after the merge). B1 still pins
Charter service rc.6 and client `0.2.0rc6` **[Read]**. Open Packs v0.3.0
([`6b7b0b1`](https://github.com/open-kitty/open-packs/tree/6b7b0b1bc4b39789d4b8057c716030d70adfa24a)),
released after the revision read here, declares `requirement_kinds` on five of its six
complete Mission Types. B1 refuses those five by name
(`MISSION_DEFINITION_UNSUPPORTED_FIELD: … 'requirement_kinds' is not a field this Core
executes`) and accepts the sixth, `plan` **[Run]**. The lead ran `software-dev` through the
command line ([transcript](./probes/lead-checks/lead-check-v030/transcript.txt)); a delegate
ran all of them ([evidence](./evidence/trace-surface-and-intake.md)), and all six were
checked again with B1's reader for this page. All six types at `d62f6a7` load. So the
requirement kinds do now separate the two releases, though not on lifecycles or guards. The fix
is in flight as [Core pull request 8406](https://github.com/open-kitty/spec-kitty/pull/8406),
which by its session's account accepts and records the field and moves Core to Charter rc.7. It
was open and not merged on 21 December at 22:28 UTC. Using the declared kinds is separate work
([Core issue 8389](https://github.com/open-kitty/spec-kitty/issues/8389)).

### The three file kinds

**[Read]** in
[`contracts/packs/schemas/`](https://github.com/open-kitty/spec-kitty-charter/tree/e36af03d06a7ab1821002e1bf691d39cd3f0ad47/contracts/packs/schemas),
each closed at every level (`"additionalProperties": false`):

- **Mission type** (`mission-type.schema.json`). Steps and on-demand steps, each with id,
  title, description, an open `role` token, `model_tier`, `prompt_path`,
  `guidelines_path`, expected input and output artefacts (the step's pre- and
  postconditions, each optionally `blocking`) and a flat list of substeps. Mission-level
  `expected_output_artifacts`, `requirement_kinds` (ADR-0092), five fixed
  `path_conventions`. Order: "The sequence: the list order is the run order."
- **Lifecycle** (`lifecycle.schema.json`). `{id, title, initial, states[], transitions[]}`;
  a state may be `terminal`; a transition is `{from, to, event?, guard?}` with `event` "a
  free token the client interprets". State ids are free. No action, no outcome, no
  per-state metadata.
- **Guard** (`guard.schema.json`). `interface: "guard/1"`, `implemented_by` either an
  asset with an `executable` block (runtime allowlist `["python"]`) or one of six
  `builtin:` ids (`transition-context-complete`, `dependency-ready`,
  `implementation-ready`, `review-approved`, `review-ref`, `spec-kitty-pre-review`),
  an optional `config_schema`, limits and `on_indeterminate`.

### What the validator enforces, and what Charter serves

The released validator was probed with 25 single-change mutations of the scratch pack
([probe log](./probes/definitions/)) **[Run]**:

- **Enforced:** unknown keys are refused everywhere; a lifecycle has at least one terminal
  state, every state is reachable from `initial`, one target per state and event, nothing
  leaves a terminal state; a named guard must exist in the pack, its asset must exist and
  declare `executable`, and a guard entry's `config` must fit the guard's
  `config_schema`; `builtin:` ids and runtimes are closed lists; a cross-pack guard
  reference is refused.
- **Not enforced:** liveness (a state that can reach no terminal state is accepted; ADR-0089
  decision 12 makes this deliberate); any tie to an events vocabulary (ADR-0089 decision 9);
  an `event` on a transition; that any Mission Type uses a lifecycle (the scratch pack
  passes with three unreferenced lifecycles).

What a consumer can read **[Read]** (`contracts/charter/paths/`): a Mission Type and its
steps, in a pack and under an activation (`getPackMissionType`,
`getEffectiveMissionType`, `getEffectiveMissionStep`), and per step the prompt, the
governance in scope and the agent profile (`getEffectiveStepPrompt`,
`getEffectiveActionContext`, `selectAgentProfileForStep`). **No read serves a lifecycle or a
guard.** The templated item read says "The kinds this read serves are tactic, directive,
styleguide, paradigm, toolguide and procedure"
(`contracts/charter/paths/packs_packId_artifacts_kind_artifactId.yaml`). `guard` and
`lifecycle` appear only in the kind taxonomy. The Java client mentions no lifecycle. The
Python client `openkitty-charter-client 0.2.0rc6` was not inspected; it is generated from
the same OpenAPI, so the same absence is expected **[Hypothesis]**.

### What Open Packs authors today

**[Read]** at `d62f6a7`. Six Mission Type files exist. (`packs/spdd/missions/software-dev`
holds five step enhancements, not a Mission Type.)

| Mission Type (pack) | Steps in run order | Names a lifecycle | Guards bound |
|---|---|---|---|
| `software-dev` (foundation) | discovery, specify, plan, tasks, analyze, implement, review, accept | cannot | none |
| `research` (foundation) | scoping, methodology, gathering, synthesis, output, accept | cannot | none |
| `plan` (foundation) | specify, research, plan, review | cannot | none |
| `documentation` (writing) | discover, audit, design, generate, validate, publish, accept | cannot | none |
| `qa` (qa) | discovery, specify, plan, tasks, implement, review, accept | cannot | none |
| `cave-dev` (cave-kitty) | discovery, specify, plan, tasks, analyze, implement, review, accept | cannot | none |

- **Every shipped Mission Type is a linear list of steps** with artefact pre- and
  postconditions and prompts. Ordering is list order; the only dependency expression is
  the artefact chain (a step's blocking inputs are an earlier step's blocking outputs).
  None declares `requirement_kinds`.
- **One lifecycle,** `packs/foundation/lifecycles/work-package.lifecycle.yaml`: nine
  states (`planned, claimed, in_progress, for_review, in_review, approved, blocked, done,
  canceled`), 13 transition entries. Its own description says it mirrors Core ("The lanes
  a work package moves through, as core's status model names them") and omits checks Core
  makes ("the actor, workspace and reason checks … which this lifecycle does not
  declare"). *A description of the incumbent machine, admitted by its own text to be
  incomplete, not a definition the machine runs from* **[Interpretation]**. X-A later
  measured what is missing ([below](#what-x-a-met-of-these-gaps)).
- **Five guards,** all `builtin:`, on that lifecycle. No asset-backed guard is shipped.
- **Actions** are prompt text and substeps whose `command` strings name the incumbent CLI,
  for example `spec-kitty agent tasks move-task {wp_id} …` as the status-transition
  substep of `software-dev`'s `implement` and `review`. *The definition invokes the
  transition through a named Core command inside prompt material; it does not state the
  move* **[Interpretation]**.
- **"Action" in Charter's graph documents** is a step as a scope of governance
  (`action.graph.yaml`), not D8's "what a step or transition entails".

### Where a lifecycle definition stops today

```mermaid
flowchart LR
  A["Authored in a pack<br/>foundation: work-package.lifecycle.yaml<br/>(Open Packs)"]
  B["Validated by Charter<br/>pack-doctor and the service's pack load:<br/>terminal, reachable, deterministic, guards resolve"]
  C["Referenced from a Mission Type"]
  D["Served by a Charter read"]
  E["Read by a Core executor"]
  A -->|"loaded and checked"| B
  B -.->|"stops: no field in the closed schema<br/>(G1; ADR-0089 decision 1, decided, not built)"| C
  C -.->|"stops: no read of a lifecycle or guard<br/>(G15; ADR-0089 decision 11, decided, not built)"| D
  D -.->|"stops: no reader in src/ of main, Saving Grace or RC9<br/>(grep, not traced)"| E
  classDef stop stroke-dasharray: 5 5;
  class C,D,E stop;
```

*Solid arrow: what happens to the file today. Dashed arrows and boxes: the steps it would
need to take to reach an executor, each of which does not exist at the revisions read.*

Charter's service does read the file kinds **[Read]**: `file-kinds.yaml` classifies
`**/*.lifecycle.yaml` and `**/*.guard.yaml`, and `LifecycleYaml.java`,
`LifecycleBinding.java` and `Lifecycle.java` load and check them; `pack-doctor` refuses a
malformed one **[Run]**. Nothing consumes them: a grep for `lifecycle\.yaml`, `\.guard\.yaml`
and `work-package\.lifecycle` over `src/` of the three Core checkouts returns nothing
**[Read]**.

**Correction to earlier research** **[Interpretation]**. Operation Clockwork wrote "An
authored lifecycle file exists and nothing reads it"
([implementation archaeology, 3.4](../operation-clockwork-2026-12/implementation-archaeology.md#34-the-hypothesis-of-hard-coding)).
Its finding stands in substance (no executor or consumer reads the file) and should be
worded *validated by Charter, consumed by nothing*.

### The six concerns of Keystone D8

D8 (Decided) has the supplied definition carry steps, progression, lifecycle, guards,
actions and completion
([definition-driven execution](../../architecture/domain/operational-coordination.md#definition-driven-execution)).
"Decided, not built" means an accepted Charter ADR names the field and the released schema
lacks it. The cells are **[Read]** and **[Run]**, with the delegate's readings marked.

| D8 concern | The released Charter contract can carry | Open Packs authors today | Missing for a generic loop |
|---|---|---|---|
| **Steps** | Ordered steps and on-demand steps with id, title, description, role, model tier, prompt, guidelines, substeps. Served. | Yes, in six types. | Nothing structural. *Step identity leaks method: three of six types have `implement` and `review` steps, and Clockwork found Core keys behaviour on those names* **[Interpretation]**. |
| **Progression** | "The list order is the run order." Blocking input artefacts as implicit preconditions. | List order and artefact chains only. | Branches, back-edges, an end state (ADR-0050 decisions 8–11: decided, not built). Conditions on a mission-level move over work-unit states: no decision found. No `depends_on` (see the note below). |
| **Lifecycle** | A full `lifecycle` kind: states, initial, terminal flags, transitions with free event tokens. Validated. **Not served. Not referenceable from a Mission Type.** | One lifecycle, the incumbent nine lanes, self-described as a partial mirror of Core. | The reference from the Mission Type (ADR-0089 decision 1), the read (decision 11), cross-pack reuse (decision 10): decided, not built. Terminal outcomes: direction only (decision 12). How work units come to exist and depend on each other: no decision found. |
| **Guards** | A `guard` kind bound to lifecycle transitions by `{ref, config, blocking}`; asset-backed (Python, `guard/1`) or one of six built-ins; `config_schema` enforced. Validated. **Not served.** | Five built-in guards on the incumbent lifecycle. No asset-backed guard. | Guards on mission-level transitions (there are no such transitions to put them on). The `guard/1` input: ADR-0054 decision 4 lists it in prose; no key names are published, and a guard cannot declare the facts it needs (P34). `add_guards` per Mission Type (ADR-0089 decision 6): decided, not built. Whether the built-in list is part of the contract: open in Wayfinder (Keystone research Q11). |
| **Actions** | Prompt text, role, substeps with literal `command` strings and `delegates_to` guidance. Served. | Yes; the commands name incumbent CLI verbs. | A declaration of what a step entails that an executor can act on without reading prose: kind of execution (agent, deterministic, human, external), per unit or per undertaking, needed capability (no decision found). `on_enter`/`on_exit`/`on_transition` (ADR-0050 decisions 15–16): decided, not built. Which step performs which move (ADR-0089 decision 4): decided, not built. |
| **Completion** | Blocking `expected_output_artifacts` per step and per mission. | Step-level blocking outputs; mission-level outputs, none blocking; a final `accept` step in five types. | Step completion over work-unit states (ADR-0089 decision 5): decided, not built. An undertaking completion condition and undertaking terminal outcomes: no decision found; the shared minimal outcomes are open in Wayfinder (Keystone research Q10). |

*At the released contract, a generic loop given only what Charter serves could do one thing:
walk a list of steps, checking blocking artefacts before and after each. Everything that
distinguishes the three definitions below from one another beyond step names (loops, a
second state machine, guards, different endings) is either in a pack file Charter validates
but does not serve, or cannot be written at all* **[Interpretation]**.

### Decided and not built, against not decided

Checked at source while drafting this page: Charter ADRs at `e36af03`, Wayfinder at
`d01c443` **[Read]**.

| Record | Standing at source | What it decides that the schema lacks |
|---|---|---|
| [Charter ADR-0050](https://github.com/open-kitty/spec-kitty-charter/blob/e36af03d06a7ab1821002e1bf691d39cd3f0ad47/docs/adr/0050-mission-types-and-lifecycles-as-declared-state-machines.md), Mission types and lifecycles as declared state machines | Accepted 2026-11-02, with amendments to 2026-12-17 | Step `transitions` (decision 8); absent means next in list (9); explicit entries add branches and back-edges (10); reserved `end` (11); blocking expected artefacts are "the simplest built-in guard" (13); `on_enter`/`on_exit`/`on_transition` (15), each `{emit: [...]}` (16) |
| [Charter ADR-0054](https://github.com/open-kitty/spec-kitty-charter/blob/e36af03d06a7ab1821002e1bf691d39cd3f0ad47/docs/adr/0054-guards-are-enforced-checks-implemented-by-executable-assets.md), Guards are enforced checks | Accepted 2026-11-02, amended by ADR-0077 and ADR-0089 | The `guard/1` interface: input listed in prose (decision 4), exit 0 pass, 1 fail, 2 could not evaluate |
| [Charter ADR-0089](https://github.com/open-kitty/spec-kitty-charter/blob/e36af03d06a7ab1821002e1bf691d39cd3f0ad47/docs/adr/0089-the-mission-type-references-its-work-package-lifecycle.md), The mission type references its work-package lifecycle | Accepted 2026-12-18 | `work_package_lifecycle: {lifecycle, add_guards?}` (1); "Absent means the mission has no work-package lifecycle. It does not mean a default lifecycle" (2); `work_package_moves` (4); `completes_when: {work_packages_in: [...]}` (5); "Guards attach to transitions" (6); cross-pack references (10); "The charter serves the complete definition a governed executor interprets" (11); no universal liveness rule, terminal states to declare their outcome, field and vocabulary waiting for a ruling (12) |
| [Charter ADR-0092](https://github.com/open-kitty/spec-kitty-charter/blob/e36af03d06a7ab1821002e1bf691d39cd3f0ad47/docs/adr/0092-a-mission-type-declares-its-requirement-kinds.md), A mission type declares its requirement kinds | Accepted 2026-12-20 | Built: `requirement_kinds` is in the schema |
| Wayfinder [ADR-0008](../../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md), Operational coordination decides transitions; Events records them | **Proposed** | Cited as direction under review, not as accepted |

Points a reader needs when using these records:

- **ADR-0089 records its own gap.** Its context names "L-1. A mission type cannot name a
  work-package lifecycle at all" and "L-6. The service serves no read of a lifecycle, a
  guard or a mission type with its lifecycle, so a governed executor cannot obtain the
  definition from Charter".
- **ADR-0089's open questions, as ruled with its acceptance.** Questions 1, 2 and 6 were
  ruled on 18 December at their recommended defaults; question 7 by the operator's
  direction of the same day; 3, 4 and 5 stay open. Question 2 matters for G4 below: *do a
  step's declared moves restrict when a move may be performed?* Ruled 18 December: "as
  recommended; this record does not restrict it", the recommendation being that the
  definition-driven execution undertaking rules it, "since it is executor semantics".
  Question 3 (terminal outcomes and a shared standing vocabulary) is the one decision 12
  waits on.
- **ADR-0089 leaves to the definition-driven execution undertaking** "the progression
  facts an executor records and how they reference the definition used, override
  representations …, continuity, and projection contracts" (its "Not decided here").
- **Three ADR-0050 amendments a reader of the record should know**, found while checking
  (they do not change the record's findings): decision 10's example back-edge
  `review -> implement` is withdrawn by ADR-0089 decision 8 (rework runs along the
  work-package lifecycle, not as a mission-level return); decision 11 rules that
  "Inter-step `depends_on` does not come back", so the absent `depends_on` in the table
  above is a decided absence, not an undecided gap; decision 16 ("An action only emits") is
  amended by ADR-0053 decision 17 so that an action may also name a code asset, behind a
  trust policy.

*Reading "decided, not built" as "nearly done" would favour Option A; reading it as "the
contract any executor must be built against does not exist yet" favours neither option.
The delegate intends the second reading and no more* **[Interpretation]**.

## 2. The experiment inputs: three undertaking definitions

The three definitions are inputs for experiments X-A and X-B, which must both run the same
three. They are not proposed artefacts, not for publication, and not Charter's or Open Packs'
intended shape. Files and the full per-definition account: [probes: definitions](./probes/definitions/).

| Definition | Steps | Work-unit lifecycle | Guards | Ending |
|---|---|---|---|---|
| `software-delivery` (control) | The shipped eight, copied from `software-dev` at `d62f6a7` | `work-package`, a byte-for-byte copy: nine states | The five shipped built-ins | `merged` / `cancelled` |
| `architectural-research` | `frame-question, investigate, challenge-findings, publish-findings`, with a back-edge `challenge-findings → investigate` | `research-inquiry`: `proposed → investigating → challenged → accepted \| rejected`, loop `challenged → investigating`, and `proposed → rejected`; shares no state name with the nine lanes | `evidence-cited`, `opposed-review-recorded` (asset-backed, config-checked) | `published` / `inconclusive`; completes even if every line of inquiry is rejected |
| `retirement` | `inventory, characterise-guarantees, remove, qualify-absence`, with a back-edge on `residue_found` | `liability`: `identified → characterised → removed → absent`, plus `characterised → retained` and `removed → characterised` | `kept-guarantees-covered`, `absence-demonstrated` (asset-backed) | `liability-absent` / `partly-retained` / `abandoned`; fulfilment is an absence, re-checked at completion |

### What "valid" means, and how it was checked

**Validated** with Charter's released whole-pack check, `pack-doctor 0.1.0-rc.7`, the jar
Open Packs pins (its SHA-256 equals the pin in Open Packs' `charter.lock.yaml`), run offline
with `validate --pack … --round-trip --full` **[Run]**: exit 0; checks `PACK, CLOSURE,
REFERENCES, RELATIONS, ROUND_TRIP`; 0 violations, 0 warnings. The four guard scripts were run
by hand against the `guard/1` exit codes (pass 0, fail 1, unreadable request 2) **[Run]**.

"Valid" means the files are well-formed pack artefacts: closed schemas, a well-formed state
machine per lifecycle, every guard reference and implementation resolved, every guard
entry's `config` fitting its `config_schema`, every step an action node its Mission Type
`requires`. It does **not** mean:

- that the pack was registered with a running Charter service, activated or read back over
  the API (not done);
- that anything binds the lifecycles to the Mission Types (nothing in the contract can);
- that an rc.6 validator, the one matching Core's pin, accepts them (not run; the pack-format
  differences between rc.6 and rc.7 are not used by these definitions).

### Two layers

| Layer | Where | Standing |
|---|---|---|
| Contract-valid | `packs/crossroads-xdefs/` (one scratch Charter pack) | Valid against `contract-packs-v0.1.0-rc.4`, checked by Charter's released validator |
| Extension | `extensions/<id>.d8-extension.yaml` | Outside the contract; written as D8 would need it. Every key is a contract gap and carries a `standing` line naming the Charter ADR that decides it, or "no Charter decision" |
| Joined, for executors | `resolved/<id>.definition.json` | `{contract: {...}, extension: {...}}`: the one document an executor experiment reads |

Where an accepted ADR already names a field, the extension mirrors its shape with a neutral
noun. The extension's condition vocabulary (`when`, `work_units_in`, `step_reached`,
`guards_hold_now`, and a few more) is the smallest that writes these three cases. *It is an
experiment's notation, not a proposal for a condition language* (the delegate's words, and
the Architect's instruction "Do not redesign or implement the successor FSM during this
assessment", as relayed, applies).

### Why `software-delivery`, and why "work unit"

- **The control is called `software-delivery`, not `software-dev`,** so that an executor
  which special-cases the shipped id is exposed rather than satisfied. It is trimmed of
  `guidelines_path`, `template_path` and substep `delegates_to` so the pack stands alone;
  its steps, order, roles, artefact conditions, substep commands, lifecycle and guards are
  the shipped ones.
- **The extension says "work unit" where ADR-0089 says "work package".** The research and
  retirement units (a line of inquiry, a liability) are not Work Packages in any incumbent
  sense, and the neutral noun keeps an executor from matching on the word. So
  `work_unit_moves` mirrors ADR-0089's `work_package_moves`.
- **The research and retirement definitions put rework in the lifecycle** (as ADR-0089
  decision 8 directs) **and** have a mission-level back-edge, because D8's research example
  draws one. An executor has to handle both.

### Contract gaps G1 to G15

Every extension key, and what refuses it today. "Refused" cites a probe in the
[probe log](./probes/definitions/) **[Run]**; the standing column is **[Read]** at
Charter `e36af03`.

| # | What a definition needs | Extension key | Standing in Charter | Today |
|---|---|---|---|---|
| G1 | The Mission Type names its work-unit lifecycle | `work_unit_lifecycle.lifecycle` | ADR-0089 decision 1 (`work_package_lifecycle`), accepted 2026-12-18. Decided, not built | Refused `unknown key` (P01) |
| G2 | Mission-level branches and back-edges | `progression.transitions` | ADR-0050 decisions 8–11 (step `transitions`), accepted 2026-11-02. Decided, not built | Refused (P02); no `depends_on` either (P05) |
| G3 | A condition on a mission-level transition over work-unit states | `progression.transitions[].when` | No decision found | No field |
| G4 | Which step performs which work-unit move | `steps.<id>.work_unit_moves` | ADR-0089 decision 4 (`work_package_moves`). Decided, not built. Whether declared moves restrict when a move may be made: ADR-0089 question 2, ruled 18 December, "as recommended; this record does not restrict it" (left to the executor) | Refused (P03) |
| G5 | Step completion over work-unit states | `steps.<id>.completes_when` | ADR-0089 decision 5. Decided, not built | Refused (P04) |
| G6 | What a terminal state means | `terminal_outcomes.work_unit` | ADR-0089 decision 12: a favoured direction; field and vocabulary await the ruling on its question 3 | Refused (P10) |
| G7 | The undertaking's own terminal outcomes | `terminal_outcomes.undertaking` | No decision found; open in Wayfinder (Keystone research Q10) | No field |
| G8 | The undertaking's completion condition | `completion` | Only blocking expected outputs (ADR-0050 decision 13) | Refused (P06) |
| G9 | The facts a guard receives | the `guard/1` stdin keys the scripts read | ADR-0054 decision 4 lists them in prose; no key names published; a guard cannot declare what it needs (P34) | Unspecified |
| G10 | What a step or transition entails, beyond prompt text | `steps.<id>.action` (`kind`, `per`, `needs_capability`, `runs`) | ADR-0050 decisions 15–16 (`on_enter`/`on_exit`/`on_transition`). Decided, not built. Execution kind and capability need: no decision | Refused (P11, P12) |
| G11 | How work units come to exist, and their dependencies | `decomposition` | No decision found ("decomposition is contextual" is direction, not a field) | No field |
| G12 | A constraint between performers | `performer_must_differ_from_step` | No decision found (a step names a role only) | No field |
| G13 | A non-`builtin` guard not written in Python; a new built-in | not used | Closed lists: six `builtin:` ids, runtime `python` | Refused (P30, P33) |
| G14 | Reusing another pack's lifecycle or guard | not used (avoided by copying) | ADR-0089 decision 10, accepted. Decided, not built | Refused (P20) |
| G15 | Obtaining the lifecycle and guards from Charter at run time | not used (executors read the files) | ADR-0089 decision 11, accepted. Decided, not built | No read serves a lifecycle or a guard |

Seven gaps (G1, G2, G4, G5, G10 in part, G14, G15) are decided and not built; G6 has a
direction only; G3, G7, G11, G12 and the execution-kind part of G10 have no decision; G8,
G9 and G13 rest on what the contract already has (blocking outputs; ADR-0054's prose;
closed lists). Probe P07 (a step named
`end`) is inconclusive: it was refused for a missing prompt file, not for the reserved id.

### What X-A met of these gaps

Added after [X-A](./experiments.md#x-a-adaptation) ran a supplied lifecycle through a changed
copy of B1 ([record](./evidence/x-a-record.md)). **[Run]** unless marked.

- **G1, in practice.** Nothing in the contract ties a lifecycle to a Mission Type, so X-A had to
  invent a convention: a `work-unit/` folder beside the definition, holding the lifecycle, its
  guards and their scripts. Unmodified B1 copies such a folder at supply without comment and
  never reads it. A key that names a lifecycle in the definition is refused by name
  ([X-C, Core side](./experiments.md#x-c-the-core-side)).
- **G4, G5 and G8.** With no field that relates steps to units, the step list ran to its end
  and the Mission was reported complete while its units were open.
- **G11.** The definitions' own unit files are not units to Core. The units had to be hand-made
  as work-package files.
- **G12.** Core's ownership gate refused the second performer that the research definition
  needs, and was switched off. The definition's own constraint between performers has no place
  in the contract, so nothing replaced it.

**The shipped `work-package` lifecycle file does not yet say what Core does.** X-A compared it
with the code and then ran Core's status tests with the file's table in place of the code's:

- *Edges:* the same 27. The code adds two out of its internal `genesis` state.
- *Guarded edges:* the code guards 15, the file 10. The five it omits: `for_review → in_review`,
  `in_progress → planned`, and `in_review` to `blocked`, `canceled` and `planned`. The file's
  description admits the actor, workspace, reason and review-result checks behind these.
- *Guard names:* they do not map one-to-one onto the code's checks. On every move out of
  `in_review` the code requires a structured review result. The file names `review-approved` or
  `review-ref`, which elsewhere mean other checks. So what a built-in guard means depends on
  the edge, and a table by guard name alone gets it wrong.
- *Consequence in the tests:* 46 tests of guarantees failed. In 23, the code refuses a move and
  the file declares no refusal. In the other 23, the file names a different condition, so a
  legitimate verdict is refused, or a move is refused for another reason than the code's.

## 3. The Events side of the seam

### Relation to Operation Event Horizon

[Event Horizon](../operation-event-horizon/findings.md) read Events at `a03a49ba` (package
`12.0.0`) and probed the installed `11.5.0`; much of this section was already in its
findings. The delegate checked against its findings table (rows C-1 to C-8) and its
[duplication table](../operation-event-horizon/findings.md#2-one-lifecycle-written-down-five-times-in-code-six-with-the-pack-file),
not its other pages.

| Event Horizon | Here |
|---|---|
| C-5 "Events is partly neutral already": unknown `event_type` tolerated "outside the strict profile", `diary.reduce` "applies no edge table". *Read from source* | **Now run** on released `12.0.0` and the `13.0.0` checkout. **New:** the strict profile is the one durable write path, `persistence.append_event`, and it refuses unregistered types |
| C-4 "Mission-level FSMs are configurable today, with open-string phases in Events" | **Confirmed by run** through `PhaseEntered` and `NextStepIssued`, with a loop. **New:** neither carries continuity, a work-unit identity or an outcome |
| C-2 "A pack cannot bind a lifecycle to a Mission Type, and Charter does not supply lifecycles" | Still true at Charter `e36af03` and the released rc.7 validator (P01), **after** ADR-0089 was accepted to change it |
| C-6 the mirror is declared; the Java `LaneMachine`, `Guards` | Same reading; run by neither |
| Events issue 331 and a `13.0.0` not present at the revision read | Now on Events `main` (`174aec1`), still unreleased; its fold changes nothing for a non-incumbent lifecycle |
| The write port is unbound ("Open-core binds none") | Not re-checked; it is item 13 of the post-merge checklist. *Added: still unbound on B1 **[Read]*** |

New here: the map of record-level guarantees, the reducer classification, the `13.0.0`
release status and the smallest-surface table.

### Where Events holds state names and transition rules

**[Read]** at Events `174aec1`, unless marked. Line numbers are conveniences.

| # | Where | What | Enforcing? |
|---|---|---|---|
| 1 | `src/spec_kitty_events/status.py`, `class Lane` | Ten lanes: `genesis` + nine | Type of `StatusTransitionPayload.from_lane` / `to_lane` |
| 2 | `status.py`, `_ALLOWED_TRANSITIONS` | **Edge table**, 30 pairs. Comment: core's write service "is the write authority; this table is a read-side mirror" | Used by `validate_transition` |
| 3 | `status.py`: `_REVIEW_REJECTION_FAMILY`, `_REVIEW_REF_GATED_REWINDS`, `TERMINAL_LANES`; the model rule requiring evidence for `approved` and `done` | Guard-like rules keyed on lane names | `validate_transition`; the payload model |
| 4 | `src/spec_kitty_events/diary.py`, `class Lane` | A second enum: the ten plus `uninitialized` | `StatusEvent._coerce_lane` |
| 5 | `diary.py`, `_order_transitions`, `_approved_departure_sort_at` | Ordering rules that name `Lane.APPROVED` | Inside the fold |
| 6 | `schemas/lane.schema.json`, `status_transition_payload.schema.json`, three `producer_contract` schemas | JSON Schema enums of the lanes | Conformance validation |
| 7 | `service/…/domain-model/…/Lane.java`; `service/command-cli/…/authority/LaneMachine.java` | **Second edge table**: "The 11-lane, 29-edge machine ported from core's WPState.check_transition" | The JVM write service (read, not run) |
| 8 | `service/command-cli/…/authority/Guards.java` | A Java port of Core's guards per source lane | Same (read, not run) |
| 9 | `service/event-log/…/StatusReducer.java` | Java port of `diary.reduce_parsed`, with the `Lane.APPROVED` ordering | The read service Core pins (read, not run) |
| 10 | `contracts/tools/enum_pins.json` | `StatusLane`; `WriteOperation: ["transition", "start_implementation", "start_review"]` | OpenAPI contracts |

Events claims the vocabulary: "There is exactly one canonical **wire/event** lane
vocabulary. This contract package owns that vocabulary" (`contracts/lane-vocabulary.md`).
Core agrees: "The `spec_kitty_events` package is the lane authority" (`core-sg` `47def1b9`,
`src/specify_cli/status_lanes.py`, module docstring).

*Clockwork's "a second copy of its edge table in the Events package" is right and
understated: there are two edge tables in the Events repository, Python and Java, each
described as a port of Core's, and the Java one brings Core's guards with it. This sits
against D8 ("Events validates record continuity, not transition legality") and the Proposed
[ADR-0008, section 3](../../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md#3-events-records-and-does-not-adjudicate).
Events' own `COMPATIBILITY.md` (`13.0.0` section) calls what remains "a remnant due for
retirement, which a separate undertaking addresses"* **[Interpretation]**.

### Which entry points enforce names and edges

Each row **[Run]** on released `12.0.0`; probe ids in the
[X-C run logs](./probes/x-c/).

| Entry point | State names | Edge table |
|---|---|---|
| `status.StatusTransitionPayload(...)` | closed (enum) | no |
| `status.validate_transition(payload)` | closed | **yes**; `force=True` skips the edge check (A7, A8) |
| `conformance.validate_event(p, "WPStatusChanged")` | closed | **yes** |
| `persistence.append_event(WPStatusChanged)` (strict validation) | closed | **yes** (A10: "Transition Lane.PLANNED -> Lane.IN_REVIEW is not allowed") |
| `status.reduce_status_events(envelopes)` | closed: a bad name becomes a `TransitionAnomaly` and the event is skipped (A5) | **yes** |
| `diary.reduce` / `diary.reduce_parsed` (the fold Core imports) | closed: `DiaryError` "'proposed' is not a valid Lane" (A4) — ***corrected below:** `reduce` only* | **no**: `claimed → done` and `claimed → approved`, neither an edge, both fold (A9, D6); leaving a terminal lane unforced folds too (D7) |
| `lifecycle.reduce_lifecycle_events` (`PhaseEntered`) | free string | no |
| `mission_next.reduce_mission_next_events` (`NextStepIssued`) | free string | no |
| `models.Event`, `storage.InMemoryEventStore`, `clock`, `ordering`, `topology`, `conflict`, `merge` | none | none |

> [!IMPORTANT]
> **Correction, 21 December, after the merge.** The row for `diary.reduce` and
> `diary.reduce_parsed` is right for the first and wrong for the second. `reduce` takes raw rows
> and parses them against the closed list. `reduce_parsed` takes rows already parsed and checks no
> names: given Core's own row objects with the states `investigating` and `accepted`, it folded
> them to `accepted` **[Run]**. The X-C scripts called only `reduce`, never
> `reduce_parsed`. What is closed is the parser in front and the
> summary behind, which counts zero for a name it does not know. The probe is three rows, so it
> shows that the logic is open, not that a second lifecycle works. The picture below groups the
> two together and is to be read with this note. Evidence:
> [state, Events and recovery](./evidence/trace-state-events-recovery.md), section 4.1; repeated
> for this page with [pair.py](./probes/trace-state-events-recovery/pair.py).

```mermaid
flowchart LR
  W["Work-unit transition<br/>proposed → investigating"]
  S["Step progression<br/>investigate → challenge-findings"]
  subgraph CE["Closed on names, and apply the edge table"]
    E1["status.validate_transition"]
    E2["conformance.validate_event<br/>WPStatusChanged"]
    E3["persistence.append_event<br/>WPStatusChanged"]
    E4["status.reduce_status_events"]
  end
  subgraph CN["Closed on names, edge-neutral"]
    N1["StatusTransitionPayload"]
    N2["diary.reduce / reduce_parsed<br/>(the fold Core imports)"]
  end
  subgraph NE["Neutral on names"]
    F1["PhaseEntered +<br/>reduce_lifecycle_events"]
    F2["NextStepIssued +<br/>reduce_mission_next_events"]
    F3["models.Event, InMemoryEventStore,<br/>ordering, topology, conflict, merge"]
  end
  W -->|"refused or skipped (A1–A5)"| CE
  W -->|"refused (A1, A4)"| CN
  W -->|"accepted in memory; durable append refuses<br/>an unregistered type (B1–B4)"| F3
  S -->|"appended, read back, folded (B7–B9)"| F1
  S -->|"appended and folded (addendum)"| F2
```

*Arrows: what happened when a fact from the `architectural-research` definition was given
to each group of entry points in released `12.0.0`. Boxes are grouped by what the entry
point checks, not by module.*

### Record-level guarantees, apart from legality

**[Read]**, with the probe that observed each where one exists. "Lane path" is `diary.py`;
"generic" is the envelope modules.

| Guarantee | Where | Lifecycle-neutral? | Observed |
|---|---|---|---|
| **Integrity of a written record** | `persistence.append_event`: validate fully, serialise canonically, one `O_APPEND` write; "a refused event never touches the file"; refuses a torn tail, "advisory under concurrent writers". No hash chain or signature in the package (grep). The JVM write service adds `fsync`, a Mission lock and rollback (read, not run). | The mechanics are neutral; the gate in front is not: it refuses any `event_type` outside the registry | A3 (no file created); B3, B4 |
| **Attribution** | Envelope: `node_id`, `build_id`, `project_uuid`, `correlation_id`, `causation_id`. Lane rows: `actor`. | Envelope neutral; `actor` is on the lane payload | Not separately probed |
| **Ordering** | Generic: `LamportClock`, `ordering.canonical_order_key`, `total_order.order_rows`, `topology.topological_sort`. Lane path: `(at, event_id)` with an `approved`-departure lift | Generic: yes. Lane path: names `Lane.APPROVED` | C1, C2 |
| **Continuity** | Lane path only: `diary._arbitrate_event` applies a transition "when its `from_lane` continues the lane in force", else drops it. Its docstring: "Record-level continuity, independent of the lane vocabulary". Exempt: `force=True`, and a real event against a `migration:` seed | Neutral in logic (string equality), but reachable only through rows already coerced to the closed `Lane` (*corrected: true of `reduce`; `reduce_parsed` applies the rule to parsed rows with other names, [note](#which-entry-points-enforce-names-and-edges)*) | D2; no continuity check for `PhaseEntered` (B10) or in any generic module |
| **Idempotence** | Lane path: `_dedup_transitions`. Generic: `status.dedup_events`; `EventStore.save_event` overwrites a duplicate `event_id`. `append_event` does not deduplicate. `reduce_lifecycle_events` does | Generic helpers neutral | D1, C1, B2, B11 |
| **Missing predecessor** | Lane path: dropped by continuity (and, in the `13.0.0` checkout only, logged as a `WARNING`). Generic: `topological_sort` orders what it has | Lane path only | D2; C3: sorted, the gap not reported |
| **Competing writes** | Lane path: of two exits from one lane, "the one folded first applies and the other is dropped", independent of file order. Generic: `conflict.is_concurrent`; `merge.state_machine_merge(events, priority_map)` with the ranking supplied by the caller | The generic merge is neutral and takes the lifecycle's priorities as data | D3 = D4; C4, C5, C6 |
| **Exceptional records** | `force=True` rows are never dropped by the fold. `COMPATIBILITY.md`: "Both exceptions wait on the semantics of exceptional records." | Open, by Events' own text | D5 |

*Events already contains, in `_arbitrate_event`, the record-level rule the Event Horizon
direction asks for, written to be independent of the vocabulary. What makes it unusable for
another lifecycle is not the rule but the typed row in front of it and the `Lane.APPROVED`
special case beside it* **[Interpretation]**.

*Added: the correction above bears this out. The rule runs over other names once the row is
past the parser.*

**Reducers** **[Read]**. `diary.reduce` (the one Core imports, ported twice to Java) and
`status.reduce_status_events` compile against the closed lane list. (*Corrected: Core imports
`reduce_parsed` for its decisions, and `status.reduce`, which checks names, only to write
`status.json`.* **Wrong in part; see the second correction below.**) `lifecycle.reduce_lifecycle_events`
is free at mission level but delegates work-package state to `reduce_status_events`.
`mission_next.reduce_mission_next_events` is free (`step_id` a string) and has no outcome:
`MissionRunCompleted` refuses an `outcome` key **[Run]**. The `project_lifecycle` event
types are step names as event types (`SpecifyStarted/Completed`, `PlanStarted/Completed`,
`TasksStarted/Completed`, `WPCreated`, `ReviewerSelfApproval`). Other reducers (decision
points, dossier, glossary and others) were not read in depth.

> [!IMPORTANT]
> **Second correction, 21 December.** The first correction in the paragraph above says that
> Core uses the name-checking reducer "only to write `status.json`". That is wrong. Core's
> [`specify_cli/status/reducer.py::materialize_snapshot`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/status/reducer.py)
> goes through the name-checking `status.reduce`, and decisions read its result: what was
> approved at landing
> ([`specify_cli/consolidation/reconciliation_claim.py::build_approved_wp_set`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/consolidation/reconciliation_claim.py)),
> review evidence, attestations, the Orchestrator's consolidation and the upgrade guard. The
> open inner fold, `reduce_parsed`, stands under
> [`specify_cli/status/reducer.py::reduce`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/status/reducer.py)
> and what calls that: moves and claims, the board, `next`, and parts of the lanes and
> consolidation code. It does not stand under Core's decisions as a whole **[Read]**. The
> statement came from the [state trace](./evidence/trace-state-events-recovery.md), section
> 4.1, which overstated it; the evidence page keeps it as returned. A verifier found the
> error and the lead confirmed it at source.

### Released versions and what Core pins

| Core checkout | `pyproject.toml` | `uv.lock` | `pins/read-service.source.yaml` |
|---|---|---|---|
| `main` `eacde182` | `spec-kitty-events>=12.0.0,<13` | `12.0.0` | `service-v0.1.0-rc.5` at `c4ae9879…` |
| Saving Grace `47def1b9` | `>=12.0.0,<13` | `12.0.0` | `service-v0.1.0-rc.5` at `c4ae9879…` |
| RC9 `5876f31f` | `>=11.5.0,<12` | `11.5.0` | `service-v0.1.0-rc.4` at `ed9355fc…` (repository `spec-kitty/spec-kitty-events`) |

- **Events `13.0.0` is not released.** Events' `CHANGELOG.md` has `[12.0.0] - 2026-12-16`
  as its top released section under an empty `[Unreleased]`, while `pyproject.toml`,
  `COMPATIBILITY.md` and `README.md` say `13.0.0`. The `v12.0.0` release asset answered HTTP
  200 and the `v13.0.0` URL the README prints answered 404 (21 December 2026) **[Run]**.
  `13.0.0`, the interim correction of Events issue 331, is on Events `main` and unreleased;
  Core's `<13` range would not take it in any case **[Interpretation]**.
- **Unresolved discrepancy: the Events service pin.** Events' `service/CHANGELOG.md` at
  `174aec1` lists `service-v0.1.0-rc.4` as its newest release under an empty
  `[Unreleased]`, yet Core `main` and the Saving Grace branch pin `service-v0.1.0-rc.5`
  (with assets named `mission-status-api-0.1.0-rc.5…`) **[Read]**. The Events checkout is a
  single-commit clone, so where rc.5 was cut from could not be seen. Not resolved here.
- **Imports** (counts of import statements in Core's `src/`, not a trace) **[Read]**: `main`
  and RC9 are identical (13 from the package root, 5 `decisionpoint`, 4 each `status`,
  `project_lifecycle`, `mission_next`, 3 `persistence`, 3 `lifecycle`, 2 `diary`, and a few
  others); the Saving Grace branch has 7 from the root, 3 `mission_next` and no
  `persistence` import.

## 4. Experiment X-C: can released Events record a non-incumbent lifecycle?

Recorded in the manner of Open Packs' `spike-timebox-policy` procedure
(`planning-analysis`). Files: [probes: X-C](./probes/x-c/).

**Hypothesis**, written to `HYPOTHESIS.md` before the first run: "Released Events can record
progression facts for a lifecycle whose states and moves are not the incumbent's, with its
record-level guarantees intact."

**Uncertainty it retires:** whether an executor running a non-incumbent lifecycle (the
`architectural-research` one) can use released Events as its ledger, or whether the closed
lane list and edge table refuse or distort its facts.

**Exit criteria, fixed in `HYPOTHESIS.md` before the first run:**

- *Confirmed* if every fact of a research work unit can, through a public API of the
  released package, be (a) appended, (b) read back unchanged, (c) folded to current state,
  and (d) duplicates, a missing predecessor and competing writes are handled by Events' own
  code as for incumbent lanes.
- *Refuted* if every state-carrying entry point refuses or rewrites the names and no neutral
  entry point carries a transition.
- *Partial* if facts go through a neutral path but some record-level guarantee exists only in
  the lane-typed path.
- *Inconclusive* if the budget ends first.

The research session's [experiment designs](./experiments.md), written earlier the same
day, give a shorter set for X-C in which the middle case ("a path exists but loses a
record-level guarantee") is called *inconclusive*. The outcome below is reported against the
delegate's criteria in `HYPOTHESIS.md`, which name that case *partial*.

**Budget and set-up.** 60 minutes, set by the research lead; under 15 minutes spent by the
sandbox clock; not extended. Two virtual environments in scratch, nothing installed over the
instrument CLI: `venv12` with the released wheel `spec_kitty_events-12.0.0` (what Core
`main` and the Saving Grace branch lock), and, secondary and labelled, `venv13` with a copy
of the unreleased checkout `174aec1`. The JVM write service, read service and Java binding
were read only.

**What happened** **[Run]**, released `12.0.0`:

- **Lane-typed path, research states (A1–A5).** Every entry point refused `proposed →
  investigating`: the payload model (pydantic enum), the conformance validator, the durable
  append (`LedgerValidationError`; no ledger file created), the diary fold (`DiaryError`);
  the older reducer skipped it as an anomaly. Controls with incumbent names behaved as
  documented (A6–A10).
- **Neutral paths (B1–B12).** Five research facts as `models.Event` with an unregistered type
  `WorkUnitStateChanged` were saved to `InMemoryEventStore`, read back unchanged and folded
  by three lines of caller code to `accepted`. The same facts through
  `persistence.append_event` were **refused**: "unknown or unregistered event type". Step
  facts through registered types (`MissionStarted`, `PhaseEntered`, and in an addendum
  `MissionRunStarted`, `NextStepIssued`, `MissionRunCompleted`) were appended, read back
  byte-stable and folded, including the loop. But a `PhaseEntered` whose previous phase was
  never entered was applied without an anomaly (no continuity on phases); `PhaseEntered`
  refuses a work-unit id; `MissionRunCompleted` refuses an `outcome`.
- **Generic primitives (C1–C7)** sorted, deduplicated, ordered by causation, detected
  concurrency and merged by a caller-supplied priority map; with a predecessor removed,
  `topological_sort` reported nothing.
- **The lane fold's guarantees, incumbent names (D1–D9):** duplicate dropped; missing
  predecessor dropped; competing exits resolved the same in both file orders; a forced
  discontinuous row applied; a continuous non-edge applied.
- **Secondary run, unreleased `13.0.0` checkout:** every result identical; dropped events
  are now logged as a `WARNING`.

**Outcome: partial, by the criteria fixed in advance.**

- For **work-unit lifecycle facts** with non-incumbent state names, the hypothesis is
  **refuted** on the released package: every durable, state-carrying path refuses the names,
  and the only path that accepts them (`models.Event` in an in-memory store) has no durable
  writer and no continuity.
- For **undertaking-level step progression** it is **confirmed in part**: free-string step
  facts append, read back and fold through two released registered types, with
  deduplication, but without continuity, a work-unit identity or a terminal outcome.

What is refused by name: `StatusTransitionPayload`, `validate_event` for `WPStatusChanged`,
`append_event`, `diary.reduce`. What is refused by closed registry: `append_event` and
`validate_event` for any event type not among the registered names (94 in `12.0.0`). What is
accepted: the generic `Event` envelope and every primitive over it, and the five registered
step and mission types with arbitrary step and mission-type strings.

### The smallest surface an executor needs from Events

**[Interpretation]**, from the runs above; "exists" means in released `12.0.0`.

| Need | Types and calls | Exists? |
|---|---|---|
| An envelope with identity, time, causation, attribution | `models.Event` (`event_id`, `event_type`, `aggregate_id`, `payload`, `timestamp`, `node_id`, `lamport_clock`, `causation_id`, `correlation_id`, `project_uuid`), `normalize_event_id` | Yes, neutral |
| A fact "unit U moved from state A to state B by event E under definition D", states as strings | A registered payload with `unit_id`, `from_state`, `to_state`, `event?`, `definition_ref`, `actor`, `force?`, `reason?` | **No.** `WPStatusChanged` is the only such type and is closed on names. `definition_ref` is what ADR-0089 defers ("how they reference the definition used") |
| A durable, atomic, fail-closed append | `persistence.append_event(event, path)` | Yes, for registered types only |
| Read back and order | JSON lines + `Event.from_dict`; `ordering.canonical_order_key` or `total_order.order_rows` | Yes, neutral |
| Deduplicate | `status.dedup_events` (in the lane module, but generic) | Yes, neutral |
| Continuity fold: apply iff `from_state` equals the state in force; drop and report otherwise; deterministic under reordering | The logic of `diary._arbitrate_event` + `_dedup_transitions` + an `(at, event_id)` sort | The logic exists; it is private, typed to `Lane`, and entangled with the `approved` lift, seeds, claim and verdict slots. *Corrected: `reduce_parsed` is public and accepts other names in rows already parsed; the entanglement stands* |
| Competing writes surfaced, not adjudicated | `conflict.is_concurrent`; the fold's "first folded holds, other dropped and logged" | Yes. `merge.state_machine_merge` goes further and *selects* by a caller's map, which under the Proposed ADR-0008 is the coordinator's act, not the ledger's |
| Step progression of the undertaking | `MissionRunStarted`, `NextStepIssued`, `MissionRunCompleted`, `reduce_mission_next_events` (or `MissionStarted` / `PhaseEntered`) | Yes; no outcome on completion, no continuity |
| Not needed from Events | `Lane`, `_ALLOWED_TRANSITIONS`, `validate_transition`, `SpecifyStarted` … `TasksCompleted`, the JVM `LaneMachine` and `Guards` | — |

*The gap is narrow and specific: one lifecycle-neutral transition fact type in the registry,
and the existing continuity fold exposed over string states. That is a statement about
Events' package surface, which the [commission](./commission.md) says to preserve as
independently useful; it is not a finding about Core* **[Interpretation]**.

**Residual uncertainty.**

- **The JVM write service was not run.** Its README calls it "the canonical event writer".
  If Core's surviving write path goes through it, the refusal point for a non-incumbent
  lifecycle is `LaneMachine.check` and `Guards`, not the Python package. This is the largest
  untested item. *Answered for B1: Core's own Python writes the log, and no write service is
  on any path (next section).*
- The CloudEvents producer contract (`producer_contract/`, `lane.transitioned.v1`) was not
  exercised; it mirrors the lane enum by schema.
- Whether a consumer could register an event type at run time was not investigated; only
  static tables were seen.
- `13.0.0` was tested from a copy of the checkout, not a released artefact.
- Mapping research states onto incumbent lane names was deliberately not tested: it would
  "work" by bending the definition to the incumbent.

### The Core side of X-C, in brief

Run on B1 after the merge. The full result is on the
[experiments page](./experiments.md#x-c-the-core-side).

- **Core refuses a new state before Events sees it** **[Run]**. Three commands were tried, and
  the log was unchanged. Core checks its own closed list, part of which it derives from
  Events'. Removing the list in Events would therefore not by itself admit another lifecycle.
- **One row with an unknown state, added by hand, makes the whole Mission unreadable** to
  nearly every command **[Run]**.
- **What Core takes from Events.** The fold decides every work-package state Core reads. The
  legality check decides only whether `move-task` marks a backward move as forced
  **[Read]**.
- **The outcome above does not change.** Every supported path that writes a state refuses
  other names. What is narrower than this page first said is the reason on the reading side:
  the parser and the summary, not the fold between them.

X-A then met the same wall from inside Core. To run a supplied lifecycle it had to patch the
two closed lists of the released Events package in memory.

## 5. What follows for the experiments on Core

**[Interpretation]**, the delegate's, adopted in the
[experiment designs](./experiments.md) as a note added on 21 December.

- **Both X-A and X-B read the lifecycle and guards from pack files**, because no Charter read
  serves them (G15). Both therefore test an executor, not the Charter seam. D8 says "supplied
  configuration from Charter", and ADR-0089 decision 11 agrees ("the executor needs no
  source other than the charter"); until that read exists, no experiment can test that part.
  The limit applies to both experiments equally.
- **The delegate's recommendation for both** (labelled as the delegate's): record work-unit
  facts in a JSON-lines ledger of their own, using Events' `Event` envelope and a continuity
  fold modelled on `_arbitrate_event`; record step facts through `NextStepIssued`; report the
  difference from Events' surface as a seam finding, not a Core finding. Do not alias states
  onto lanes to get through `append_event`.
- **The control's id** (`software-delivery`) is there so that X-A's run of the unmodified
  executor shows whether it special-cases `software-dev`.

The evidence file holds a 20-item checklist for the post-merge Core tracers, split between
the Charter seam (definition in) and the Events seam (facts out, state back): where the step
sequence comes from at run time, every literal step and Mission Type id, any reader of
lifecycle or guard files, who writes `status.events.jsonl`, and where legality is decided
twice for one move. None of it is a finding about Core
([evidence: the supplying side](./evidence/supplying-side.md)).

## 6. Not covered, and limits

- **Core's implementation**, by design: pins, imports and three quoted docstrings only. *The
  additions marked on this page come from the later runs on B1 and carry their limits.*
- **The JVM services**, Charter's and Events', and the Java binding: read, not built or run.
  For Events this is the largest untested item (above).
- **No running Charter service.** The definitions were validated offline; registration,
  activation and an API read were not done. The Python Charter client was not inspected.
  The definitions were not run through an rc.6 validator.
- **Events `13.0.0` is unreleased** and was tested only from a copy of the checkout.
- **The Events service pin** (`service-v0.1.0-rc.5` in Core against `rc.4` as the newest in
  Events' changelog) is an unresolved discrepancy.
- Charter: `step-enhancement` composition; ADR-0053, ADR-0066 and ADR-0077 beyond what
  ADR-0089 says of them; Charter issues and pull requests (not reachable).
- Open Packs: the `built-in` and `internal` packs' mission material; step prompt bodies.
- Events: the CloudEvents producer contract; reducers outside status, lifecycle and
  mission-next; Events issues and pull requests (not reachable).
- Wayfinder: of Event Horizon, only the findings table and the duplication table were
  checked; its experiments, consequences and established-patterns pages were not read in
  full against this page.

## 7. Bias check

The delegate's, kept as given.

- **Confirmation.** The brief stated Clockwork's findings and the D8 model, and a closed lane
  list was found. Counter-measures: hypothesis and exit criteria were written first, and what
  cuts the other way is recorded (Charter does validate lifecycles; the diary fold is
  edge-neutral; `_arbitrate_event` is already a vocabulary-free rule; step facts already
  record freely; the gap in Events is small).
- **Novelty.** Authoring new definitions invites inventing a condition language. The
  extension was kept to what three cases needed and mirrors accepted ADR shapes. The risk
  remains that it reads as a design; it is an input.
- **Status quo and sunk cost.** The control is a faithful copy, which could make the
  incumbent look like the natural shape. Its extension shows how much of even the shipped
  software-development flow lives outside the contract.
- **Recency.** ADR-0089 and D8 are days old and were leaned on as the decided direction.
  ADR-0008 is Proposed and is cited as such.
- **Direction of error.** "Decided, not built" could be read as favouring Option A; the
  intended reading is only that the contract any executor must be built against does not
  exist yet.

The note on the Open Packs artefacts used (`spike-timebox-policy`, `safe-to-fail-experiment`,
`split-brain-authority-detection`) and on Charter's `pack-doctor` as an instrument is in the
[evidence file](./evidence/supplying-side.md) and is taken up on
[remediation practices](./remediation-practices.md).
