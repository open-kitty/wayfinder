---
title: "Hidden Treasure: existing governance, events and pack capabilities"
description: What Charter, Kitty Events, the open packs and Core's in-tree charter can do at the pins, classified by fitness. Evidence from one investigation line, not guidance.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Context
kind: Reference
tags: [research, hidden-treasure, governance, events, charter-packs]
related:
  - research
  - context/architect-direction-2026-12-11-hidden-treasure
---

# Hidden Treasure: existing governance, events and pack capabilities

> [!WARNING]
> **Research evidence. Not guidance, not architecture, not a decision.**
> This is the governance, events and reusable-asset capability line of
> Operation Hidden Treasure, commissioned by
> [the Architect](../../context/architect-direction-2026-12-11-hidden-treasure.md).
> It read Charter, Kitty Events, the open packs and the charter, glossary,
> pack and pin parts of Core at the pins below, and ran probes against them.
> It deliberately did **not** read Wayfinder, so it makes no comparison with
> Wayfinder's intended capabilities; that comparison is on the
> [capability assessment](./capability-assessment.md). It shares its
> commissioning context with the other lines of the investigation and is not
> independent corroboration of them. Nothing on this page is ratified or
> decided: the recommendations are this line's and stay recommendations.
> Code and records in other repositories are cited as **evidence**, never as
> intended architecture. "Draft" above means unapproved.

The executive debrief and the index of the investigation are on the
[Hidden Treasure overview](./README.md). The companion capability line, on
the rest of Core, is
[existing capabilities in Core](./existing-capabilities-core.md).

## Reading this page

**Evidence labels.**

| Label | Meaning |
|---|---|
| **[O]** | Observed at the pin, cited as `path:line`. |
| **[X]** | Reproduced by execution; see [how the figures were obtained](#how-the-figures-were-obtained). |
| **[H]** | Historical evidence. |
| **[I]** | Interpretation. |
| **[?]** | Hypothesis. |
| **[Rec]** | Recommendation. |

**Pins.** Every citation is to one of these revisions. A prefix names the
repository.

| Prefix | Repository | Commit |
|---|---|---|
| `core:` | `open-kitty/spec-kitty` | `b7b31eceeb1a84342a4707726191bd95f5b69356` |
| `events:` | `open-kitty/spec-kitty-events` | `86df42496c945afbc9cf9c55063edcb431db72ed` |
| `charter:` | `open-kitty/spec-kitty-charter` | `3c2d7f6a6e7f6c8757601fc64f15a26921a82d8c` |
| `packs:` | `open-kitty/open-packs` | `f3349a75a4c345549d981d55514cd5baa2a82f6c` |

The investigation as a whole pins Wayfinder at `a9d6475`. This line did not
read it.

**Classification.** Each capability is placed in one of six classes.

| Class | Definition |
|---|---|
| 1 | Does not exist. |
| 2 | Exists but is not exposed usefully. |
| 3 | Semantics fragmented across several mechanisms. |
| 4 | Exists but entangled with unrelated responsibilities. |
| 5 | The mechanism looks able to provide a guarantee but is not qualified to. |
| 6 | Already adequate for purpose. |

**Scope.** What the governance (Charter), event (Kitty Events) and
reusable-asset (packs) parts of the ecosystem can actually do, mapped as
operations and guarantees, independent of repository structure.

## Headline findings

1. **The live governance engine is Core's in-tree Python `src/charter`
   (77.7k lines, 427 tracked files). The Charter Java service is not on any
   runtime path of Core at the pin.** [O]
   `core:src/specify_cli/services/policies.py:58` declares
   `CHARTER_SERVICE = ServicePolicy(..., launchable=False, ...)` with the
   comment "Recorded for shape only". `core:pins/README.md` says "The write
   service and the charter service are not pinned yet"; only
   `core:pins/read-service.source.yaml` exists. The Charter repository's own
   README states "The charter still runs as Python inside the core CLI ...
   and stays there as the reference until the Java service replaces it"
   (`charter:README.md`, "Status"). The Java side is nonetheless large: 1,183
   main and 958 test Java files under `charter:service/`, an OpenAPI
   contract with about 70 paths
   (`charter:contracts/charter/openapi.yaml:148-288`, version
   `0.2.0-SNAPSHOT`), and 74 scenario files or directories under
   `charter:contracts/charter/scenarios/`. [O]

2. **The "strangler" has become a model fork, not a behaviour-preserving
   rewrite.** [O] `charter:docs/conformance/divergences.yaml` holds 118
   recorded deliberate differences between the service and Core's Python
   charter: 111 `open`, 4 `retired`, 3 `withdrawn` [X]. The Charter
   repository instructs agents that "The charter's model is canonical ...
   `spec-kitty-open-packs` follows the model; core aligns later through the
   generated client" (`charter:AGENTS.md`, "Model rules for agents"). The
   Charter model has retired or renamed things Core still runs on:
   `mission_step_contract` "is retired outright"
   (`charter:docs/adr/0077-*.md`, decision 3), while Core's
   `ArtifactKind.MISSION_STEP_CONTRACT` is live
   (`core:src/charter/offering/artifact_kinds.py:157`) and 21 built-in step
   contracts ship in the pack Core consumes
   (`core:packs/built-in/missions/built_in_step_contracts/`).

3. **Open-packs content at head can no longer be loaded by Core.** [X]
   Core's `PackDescriptor` (frozen, `extra="forbid"`) refuses the head
   `pack.yaml` of `built-in`, `foundation` and `qa` (`schema_version`,
   `fallback_profile`, `mutability_policy`, `depends_on` are "Extra inputs
   are not permitted"). The tree Core has pinned loads. Core pins open-packs
   commit `a79c3631` (`core:packs/built-in.source.yaml`), a monolithic
   built-in pack `1.0.0` with 272 constituents. Open-packs head has a
   distribution pack `5.10.0` that "holds no artifacts" and depends on six
   member packs (`packs:packs/built-in/pack.yaml`,
   `packs:packs/built-in.source.yaml` comments), and is validated "against
   the spec-kitty-charter pack schemas, not against the core CLI"
   (`packs:README.md`, Status table). [I] All pack content authored since
   the model change reaches no Core user until Core cuts over. The three
   repositories are release-coupled in a chain, not independent (see the
   diagram below).

4. **Kitty Events is technically independent and well disciplined, but
   semantically it is a published copy of Core's status model rather than an
   upstream contract Core conforms to.** [O] The package depends only on
   `pydantic` and `python-ulid` (`events:pyproject.toml:16-19`), ships 132
   JSON schemas and a 585-entry conformance manifest, and its packaged
   conformance suite passes from Core's own environment (1,360 passed) [X].
   But the diary reducer "was moved verbatim from the CLI"
   (`events:src/spec_kitty_events/diary.py:10-14`), and release `11.5.0`
   changed the accepted transition set to "admit exactly the unforced edges
   of core's lane machine (`src/specify_cli/status/wp_state.py` at
   spec-kitty `512567ee…`)" with the statement "The write service is the
   write authority; the package mirrors it"
   (`events:COMPATIBILITY.md:50-75`).

5. **Core's local event log does conform to the shared diary contract, and
   to nothing else in the Events envelope family.** [X] All 860
   `core:kitty-specs/*/status.events.jsonl` files reduce without error
   through `spec_kitty_events.diary.reduce` (installed 11.5.0). The same
   files hold four different row shapes: flat lane rows 15,627;
   `kind=annotation` rows 8,526; nine-key lifecycle rows about 2,800;
   four-key Decision Point rows about 990 (counts from a 400-file sample)
   [X]. All 1,113 sampled lifecycle rows fail `validate_strict_envelope`
   with missing `build_id`, `causation_id`, `correlation_id`, `data_tier`,
   `lamport_clock`, `node_id` [X]. No `specversion` string exists in
   `core:src` [X], so Core emits no CloudEvents, although Events ADR-0001
   (Accepted 2026-10-27) makes CloudEvents "the envelope for Spec Kitty
   event-log rows" and the two older shapes "legacy input[s]"
   (`events:docs/adr/0001-cloudevents-envelope.md`, Decision).

6. **Contextual governance resolution works end to end, but its default
   does not narrow.** [X] In a fresh project with a default-generated
   charter, `charter context --action implement` delivered 35 of 38 built-in
   directives, 115 tactics and 14 paradigms (including `git-flow`,
   `trunk-based` and `shared-branch-ci` together) in an 80,809-character
   bootstrap. The action graph scopes only 12 directives and 16 tactics to
   that action (`core:packs/built-in/action.graph.yaml`, [X] count). After
   `charter activate --preset minimal` the same call delivered 5 directives
   and 1 tactic. The diagnostics name the cause: `CATALOG_DEFAULT_APPLIED`
   "No activated directive set configured; using built-in catalog default
   (38 directives)".

7. **Nothing in the governance layer records or checks decision
   authority.** Activation in Core is a file write to
   `.kittify/charter/activation.yaml`. It takes no actor, emits no event
   (the project log stayed at one row) and is permitted to whoever can write
   the file [X]. The Charter service authenticates every call with one
   per-worktree bearer token
   (`charter:contracts/charter/openapi.yaml:291-303`), and its activation
   schemas carry no actor or approver field ([X] search over
   `contracts/charter/schemas`). In Core's own history, all 983
   `DecisionPointResolved` rows are of origin `planning_interview` with
   free-text `resolved_by` (`cli` 683 times), and none carries the
   `authority_role` / `mission_owner_authority_flag` fields the Events
   contract defines
   (`events:src/spec_kitty_events/decisionpoint.py:239-241, 642-685`) [X].

8. **Several meanings exist in three or more independent copies.** The
   work-package lane state machine: Core `wp_state.py` (authoritative),
   Events `validate_transition` (mirror, pinned to a Core commit),
   open-packs `work-package.lifecycle.yaml` ("as core's status model names
   them", `packs:packs/foundation/lifecycles/work-package.lifecycle.yaml`).
   Event ordering: five keys in one package
   ([below](#e-04-e-05-e-07-envelope-ordering-causation)). Profile selection
   for a step: four mechanisms
   ([below](#g-12-g-13-g-14-agent-profiles-and-actor-selection)). A mission
   type's definition: eight files plus a hard-coded table
   ([below](#g-10-g-11-mission-types-as-recipes)). Consequences are concrete
   in two cases: `events:COMPATIBILITY.md:118-124` records that "the two
   package reducers can now disagree" on real history, and the three
   lane-machine copies must be re-synchronised by hand at each Core change.

9. **Adequate, stable things exist and are small.** Pack pinning and tree
   verification (two digests, refusal on mismatch; both of Core's fetched
   trees verify [X]); the split between authored descriptor and generated
   manifest; the Events compatibility record, conformance fixtures and
   consumer contract test; the service pin lockfile with attestation check;
   the durability split (journal / volatile / durable live-work) in Events.
   Their value is mostly in the guarantee and the recorded knowledge, and
   each is implemented in a few hundred lines.

10. **Records in these repositories change faster than their consumers.**
    The Charter repository holds 85 ADRs dated 2026-10-18 to 2026-12-05.
    About 56 of them carry amendments, notes or partial supersessions in
    their status line [X]. ADR-0020 D5 (service authoritative) was reversed
    by ADR-0033 two days later and reversed again by ADR-0084
    (`charter:docs/adr/0084-*.md`, Context). [I] The knowledge is being
    recorded with care, but no consumer other than open-packs CI has yet
    tested it under use.

The release coupling of finding 3, as pins at the cited revisions:

```mermaid
flowchart LR
    P["open packs, head (distribution pack 5.10.0)"]
    O["open packs, commit a79c3631 (monolithic built-in 1.0.0)"]
    C["Charter, a commit on main"]
    K["Core"]
    P -->|"pins, via charter.lock.yaml"| C
    K -->|"pins, via built-in.source.yaml"| O
    K -.->|"no pin; service not launchable"| C
    K -.->|"descriptor refuses head pack.yaml"| P
```

## Method and sources

- **Read, at the pins.** The three sibling repositories' READMEs, AGENTS
  files, ADR indexes and a deliberate sample of ADRs (Charter 0012, 0050,
  0051, 0054, 0077, 0078, 0084, 0085; Events 0001); the Charter OpenAPI path
  list and selected schemas; the Events package modules by docstring; the
  Events compatibility guide; the open-packs lock and pack layout. In Core
  only `src/charter`, `src/glossary`, `packs/`, `pins/`, `contracts/` and
  the import sites of Charter and Events.
- **Executed.** A throwaway project to exercise interview → generate →
  context → activate; the shared reducer and strict profile over Core's real
  mission logs; the packaged Events conformance suite; pack pin
  verification; a descriptor-compatibility check of open-packs head against
  Core.
- **Wayfinder was not read, as instructed.** Charter ADR-0084 and ADR-0085
  quote Wayfinder and "the Architect's direction of 2026-12-01". This line
  read those ADRs as Charter records, so it is not free of the intended
  architecture's influence at second hand.
- **No history.** All four clones were shallow (one commit each). Dates come
  from document frontmatter and text.

## Governance capabilities

### Capability table

| Id | Capability | Where it is realised | Class | One-line reason |
|---|---|---|---|---|
| G-01 | Pack provenance and integrity | Core `charter.offering.packs.pack_pin`, `pack_fetch`; open-packs `*.source.yaml` | 6 | Pin = repository + 40-hex commit + two digests; mismatch refuses; verified [X] |
| G-02 | Authored descriptor versus generated manifest | `pack.yaml` / `pack-manifest.yaml` | 6 (within its coverage) | Per-constituent hashes for 9 kinds; mission, template and skill files are covered only by the tree digest |
| G-03 | Layered composition and override | Core `offering/drg/merge.py`, `override_policy.py`; Charter ADR-0012/0063 | 3 | Two different override-permission models; open-packs follows the one Core cannot read |
| G-04 | Activation (the "active charter") mechanics | Core `activation_engine`, `activation_ledger`, presets, cascade | 3 | Selection lives in `activation.yaml`, `charter.yaml` and legacy keys; works [X] |
| G-05 | Authority over activation and approval | None in Core; bearer token in Charter | 1 | No actor, no record, no authority check |
| G-06 | Per-action governance resolution | Core `action_governance_bundle`, DRG `scope` edges, `resolver.py` | 5 | Narrows when activated; default falls back to nearly the whole catalog [X] |
| G-07 | Delivery to an actor (bootstrap / compact) | Core `context.py`, `context_state.py`, `runtime/next/prompt_builder.py` | 5 | "Already loaded" is tracked per checkout and action, not per actor, session or governance version [X] |
| G-08 | Governance change during work | Core re-resolves on each call; Charter contract has `revision`, `governanceFingerprint`, `ETag` | 2 | The change signal exists only in the unconsumed contract |
| G-09 | Reconstructing the governance that applied to past work | — | 1 | Named as an open gap by Charter ADR-0085 decision 5 |
| G-10 | Mission Type / recipe definition | Eight pack files + `_ACTION_PROFILE_DEFAULTS` in code | 3 | See [mission types](#g-10-g-11-mission-types-as-recipes) |
| G-11 | Step contracts and transition gates | `built_in_step_contracts/*.yaml`, `mission_step_contracts/executor.py` | 5 | The shipped review gate is `fail_open: true` |
| G-12 | Agent profile model | `agent_profiles/*.agent.yaml`, `offering/agent_profiles` | 6 as a model | Roles, capabilities, specialisation, collaboration, hashes |
| G-13 | Profile projection into tool-native agents | `.kittify/agent_profiles_manifest.json` | 6 | Source and file hashes per projection [X] |
| G-14 | Actor (profile) selection for a step | Four mechanisms | 3 | See [actor selection](#g-12-g-13-g-14-agent-profiles-and-actor-selection) |
| G-15 | Skills | Core source tree, copied at init; `skill` as a pack kind | 3 (harmless today) | Two homes; the built-in pack's `skills/` is empty |
| G-16 | Glossary: vocabulary data | `glossary_packs`, seed files, Charter glossary contexts | 3 | Three shapes of the same knowledge |
| G-17 | Glossary: semantic-integrity gate with checkpoint and resume | Core `src/glossary` (6.4k lines) | 2 | "zero production call sites" for the gated path |
| G-18 | Charter service contract discipline | Charter `contracts/` | 6 as knowledge, 2 as a capability | Unreleased, no runtime consumer |
| G-19 | Python↔Java conformance | Charter `docs/conformance` | 5 | 111 open deliberate divergences |
| G-20 | Org-level required / locked governance | Core org charter fold, required floor; Charter mutability levels | 3 | Same intent, two vocabularies |

The sections below give purpose, consumers, inputs, outputs, authority
assumptions, dependencies and guarantees for the material ones.

### G-01, G-02: pack provenance, integrity and versioning

Class 6.

- **Purpose.** Know exactly which pack bytes a CLI build runs, and refuse
  anything else.
- **Consumers.** Core build and `make sync-packs` (`core:Makefile:15-16`);
  `spec-kitty charter pack vendor`
  (`core:src/specify_cli/cli/commands/charter/pack_vendor.py`); org pack
  fetch.
- **Inputs.** `packs/<name>.source.yaml`: repository, commit, subtree,
  `tree_digest` (`clean-tree-sha256` with a level), `snapshot_sha256`,
  `requires_core` (`core:packs/built-in.source.yaml`).
- **Outputs.** A fetched tree or a `PACK_DIGEST_MISMATCH` refusal
  (`core:src/charter/offering/packs/pack_fetch.py:41, 109, 153, 226`;
  symlinks refused).
- **Guarantee and enforcement.** [O] `verify_pack_pin` returns true only if
  both the clean-tree digest and the full-tree digest equal the pin; "A pin
  without `snapshot_sha256` or with an unknown digest algorithm never
  verifies" (`core:src/charter/offering/packs/pack_pin.py:168-176`). [X]
  Both of Core's fetched trees (`built-in`, `internal`) verify. The manifest
  is generated and "must never be hand-edited", pinned by
  `core:tests/architectural/test_pack_manifest_no_author_edit.py`
  (`core:packs/built-in/pack.yaml` header).
- **Authority assumption.** Technical: whoever can change the pin file in
  Core's repository decides what governance content ships. There is no
  signature or publisher identity; open-packs lists "Trust / verified
  distribution" as Planned (`packs:README.md`, Status).
- **Limit of coverage.** [O] The manifest's constituents are 272 entries of
  nine kinds (26 agent_profile, 6 asset, 38 directive, 1 glossary_pack, 14
  paradigm, 23 procedure, 25 styleguide, 121 tactic, 18 toolguide) [X].
  Mission definitions, step contracts and templates are in the tree, and
  therefore in the tree digests, but have no per-constituent hash.
- **Where the value is.** [I] In the guarantee and the pin format. The same
  shape is reused deliberately for service binaries
  (`core:src/kernel/service_pin.py:17-19`, "mirrors
  `charter.offering.packs.pack_pin` without importing it") and by open-packs
  for its Charter pin (`packs:charter.lock.yaml`). This is a stable,
  well-designed pattern.

### G-03, G-04, G-20: composition, activation and org policy

Class 3.

- **Purpose.** Compose built-in, organisation and project layers into one
  offering; let a project choose what is in force; let an organisation
  require or lock items.
- **What exists in Core.** [O]
  - A three-layer graph merge with declared provenance per node and edge
    (`built-in`, `org:<pack>`, `project`) and loud refusal of unknown
    relations (`core:src/charter/offering/drg/merge.py:1-32`).
  - A typed relation vocabulary that keeps lineage (`specializes_from`),
    delegation, augmentation (`enhances` / `overrides`) and `refines` apart
    (`core:src/charter/offering/drg/models.py:83-105`).
  - A fail-closed sanction for overriding a built-in via
    `replaceable-builtins.yaml`
    (`core:src/charter/offering/drg/override_policy.py:1-27`).
  - An activation engine with allow lists, deny lists, presets, cascade over
    graph edges and a "required floor" that refuses deactivating an
    org-required artifact
    (`core:src/charter/activation/activation_engine.py:167-201`).
  - Monorepo scope resolution to the nearest enclosing charter
    (`core:src/charter/activation/scope.py:1-34`).
- **What exists in the Charter model.** [O] Mutability levels `open` /
  `extendable` / `locked`, "tighten, never loosen", declared in a pack
  `policy.yaml`, which "supersede `replaceable-builtins.yaml`"
  (`charter:docs/adr/0012-pack-mutability-policy.md`, decisions 1-5); role
  pins that are tighten-only (`charter:docs/adr/0078-*.md`, decision 3);
  activation documents with revision and `If-Match`.
- **Fragmentation, with consequence.** [X] In the probe project the
  selection is stored twice: `charter.yaml` carries
  `governance.charter.selected_directives: []` and `activations: []`, while
  `activation.yaml` carries `activated_directives`. Core carries a
  ledger-migration subsystem to converge "legacy surfaces"
  (`core:src/charter/activation/activation_ledger.py:768-1142`). The
  override-permission knowledge exists in two incompatible vocabularies, and
  open-packs now ships `policy.yaml` (`packs:packs/foundation/policy.yaml`),
  which Core's descriptor refuses [X]. [I] The composition *semantics*
  (layer order, provenance, tighten-only, fail-closed override) are the
  valuable part and are consistent in intent across both. The
  *representations* have diverged.
- **Authority assumptions.** Organisation policy is whatever pack the
  project's `.kittify/config.yaml` registers. A project that controls its
  own config controls which org policy binds it. [I] This is technical
  permission standing in for organisational authority. It is adequate for a
  single operator and not qualified for "an org enforces on its projects".

### G-06 to G-09: resolving and delivering governance for an action

Classes 5, 5, 2 and 1.

- **Purpose.** Give the actor doing a step the directives, tactics,
  styleguides, toolguides, paradigms, procedures and references that apply
  to that step.
- **Consumers.** [O] `core:src/runtime/next/prompt_builder.py:571-583`
  (mission step prompts);
  `core:src/specify_cli/cli/commands/charter/context.py:231-251` (the
  `charter context` command, which every built-in step contract names as its
  `bootstrap` step: 21 occurrences [X]); and dispatch
  (`core:src/specify_cli/cli/commands/dispatch.py:519`).
- **Inputs.** Repository root or scope, action, mission type or mission
  directory, optional profile, depth
  (`core:src/charter/activation/context.py:161-173`).
- **Outputs.** [X] JSON with `context_schema_version` 1.4.0, `mode`
  (`missing` / `bootstrap` / `compact`), `first_load`, `directives`,
  `all_directives`, `tactics`, `styleguides`, `toolguides`, `references`
  (each with relation, for example `scope`), `diagnostics`,
  `directives_source`, `project_charter`, `org_charter`, and rendered
  `text`.
- **How it resolves.** [O] Seeds per kind are the activation allow list, or
  the catalog default when the key is absent ("NEVER an empty set"), unioned
  with org-required items, minus the effective deny
  (`core:src/charter/activation/action_governance_bundle.py:53-82,
  173-203`). The graph walk from the action node applies `scope` edges and
  follows `requires` eagerly and `suggests` to a depth. Language-scoped
  artifacts are dropped for a project with a language signal (same file,
  `210-229`). A typeless action "resolves to an empty bundle — never
  software-dev" (`core:src/charter/activation/context.py:192-196`).
- **Guarantee as observed.** [X]
  - Default project: 35 directives delivered for `implement` although 12 are
    scoped to it; `directives_source: catalog_fallback`; the action block
    lists `ACTION_ITEM_ATTRIBUTION` (a rule about meeting minutes) first.
  - After `charter activate --preset minimal`: 5 directives, 1 tactic,
    `directives_source: activation`.
  - With `--mission-type research` after `research` was removed from
    `mission_type_activations`: success, compact, 0 directives; no refusal.

  [?] The JSON `directives` list is wider than the 12 scope edges. This line
  did not establish whether the extra 23 come from the documented project
  catalog-fallback merge
  (`core:src/charter/activation/context.py:176-187`) or from `requires` /
  `suggests` closure.
- **Delivery state.** [X] `.kittify/charter/context-state.json` holds one
  timestamp per action (`{"actions": {"implement": "...", "review":
  "..."}}`). The first call returns the full bootstrap (80,809 characters).
  Every later call for that action returns compact identifiers only (6,384
  characters, then 1,374 after narrowing), regardless of which actor or
  session asks and regardless of whether the governance changed in between.
  [I] The mechanism looks like "the actor has been given the guidance", but
  it only records "someone in this checkout asked once". A second agent, a
  resumed session or a changed activation gets identifiers without bodies
  unless it fetches them.
- **Change during work.** Core re-resolves on every call
  (`ensure_charter_bundle_fresh`, `core:src/charter/activation/context.py`,
  near line 236), so a change is reflected in content at the next call [X],
  with no revision, fingerprint or notice in the answer ([X] key list). The
  Charter contract answers `revision` and `governanceFingerprint` on the
  effective action context
  (`charter:contracts/charter/schemas/EffectiveActionContext.yaml:56-79`).
  It rules that "a pack update applies at once" unless the active charter
  pins a version, that updates are "communicated, not gated", and that
  "today a cited fingerprint cannot be resolved back to the guidance it
  named. That is a gap against the stated goal"
  (`charter:docs/adr/0085-*.md`, decisions 1, 4, 5).
- **Authority assumptions.** None. Any caller with read access gets the
  context; nothing asserts that an actor received or accepted it.
- **Where the value is.** [I] In the graph model (typed relations, action
  scope, eager / lazy cadence, language scoping, provenance) and in the
  context JSON shape with explicit diagnostics. The catalog-default rule is
  a recorded design choice with tests behind it, not an accident
  (`core:src/charter/activation/action_governance_bundle.py:58-82` cites the regression it prevents).
  Its side effect is that a default installation delivers quantity instead
  of relevance.

### G-10, G-11: Mission Types as recipes

Class 3; gates class 5.

- **Purpose.** Declare a kind of work as steps, each with a prompt,
  templates, expected artifacts, guards and a default actor.
- **Where one mission type lives (software-dev, in the pack Core runs).**
  [O]
  - `missions/mission_types/software-dev.yaml` (4 fields);
  - `missions/software-dev/mission.yaml`;
  - `missions/software-dev/mission-runtime.yaml` (the step DAG,
    self-described as a "Transitional planning template alongside the
    mission.yaml configuration", lines 5-10);
  - `missions/software-dev/governance-profile.yaml`;
  - `missions/software-dev/expected-artifacts.yaml`;
  - `missions/software-dev/actions/<action>/index.yaml` (a hand list of
    directives and tactics per action);
  - `missions/mission-steps/software-dev/<step>/step.yaml` + `prompt.md` +
    `guidelines.md`;
  - `missions/built_in_step_contracts/<action>.step-contract.yaml`;
  - `action.graph.yaml` (the `scope` edges);
  - plus a hard-coded `_ACTION_PROFILE_DEFAULTS` table in
    `core:src/specify_cli/mission_step_contracts/executor.py:293-303`.
- **Consequences seen.** [O] The step lists disagree between surfaces.
  `missions/README.md` gives "discovery → specify → plan → tasks → analyze →
  implement → review → accept". `mission-runtime.yaml` has `analyze` as "a
  legacy-DAG step with no action index" (lines 16-18).
  `mission-steps/software-dev/` has `tasks-outline`, `tasks-packages`,
  `tasks-finalize`, `charter` and `accept` directories. The action graph has
  `retrospect`. The step file `review/step.yaml` has `agent_profile: null`,
  while the runtime YAML of other mission types names profiles per step. [I]
  A reader, or a pack author who wants to add a mission type, cannot find
  "the recipe" in one place. This is real fragmentation, not a naming
  matter.
- **Gate guarantee.** [O] The shipped review contract's transition gate is
  `fail_open: true`
  (`core:packs/built-in/missions/built_in_step_contracts/review.step-contract.yaml`,
  `gates[0]`), and a later step is described as "Advisory in v1 ... this
  step does not add a new fail-closed transition gate". A "gate" by name is
  advisory by configuration.
- **The Charter model's answer.** [O] One `mission_type` bundle; steps with
  explicit `transitions: [{to, on?, guard?, on_transition?}]`; lifecycles as
  declared state machines; guards as artifacts with a `guard/1` interface
  that "fail closed" when `blocking: true`; "Running, wiring and enforcing
  the machine is the client's concern" (`charter:docs/adr/0050-*.md`
  decisions 1-2, 8-11; `charter:docs/adr/0054-*.md` decisions 1-7).
  Open-packs head ships `lifecycles/work-package.lifecycle.yaml` and five
  guards under `packs:packs/foundation/`. [I] This is a coherent
  consolidation of the same knowledge, but it is a *declaration* that no
  runtime at the pins executes: Core does not read `lifecycle` or `guard`
  kinds (absent from `core:src/charter/offering/artifact_kinds.py:150-162`).

### G-12, G-13, G-14: agent profiles and actor selection

Model class 6; selection class 3.

- **Profile model (adequate).** [O] A profile declares roles, capabilities,
  routing priority, purpose, specialisation boundaries, collaboration
  (handoff-to/from, works-with, output artifacts, operating procedures,
  canonical verbs) and mode defaults
  (`core:packs/built-in/agent_profiles/reviewer-renata.agent.yaml`).
  Twenty-six ship in the pack Core runs. [X] At init they are projected into
  the tool's native surface (`.claude/agents/*.md`, 25 entries) with
  `source_hash`, `file_hash`, `profile_urn`, `source_layer` and
  `projection_version` recorded in `.kittify/agent_profiles_manifest.json`.
  [I] That projection record is a good, small guarantee: drift between pack
  source and installed agent is detectable.
- **Selection (fragmented).** [O] Four mechanisms choose a profile:
  1. an explicit hint (flag, work-package frontmatter, agent string; the
     `profile_source` vocabulary `invocation | flag | agent_string |
     wp_frontmatter`, `events:COMPATIBILITY.md:126-133`);
  2. the frozen mission template's per-step `agent_profile`
     (`core:src/runtime/next/runtime_bridge_composition.py:195-211`);
  3. the hard-coded `(mission, action) → profile` defaults, with a
     role-based fallback over the invocation catalog when the default was
     deactivated
     (`core:src/specify_cli/mission_step_contracts/executor.py:293-340`);
  4. for ad-hoc dispatch, a deterministic keyword router over request text
     (`core:src/specify_cli/invocation/router.py:1-6, 546`).

  The Charter contract adds a fifth, unconsumed design: role-keyed and
  step-keyed selection reads with an ordered rule (role pin, performer, role
  fit, context, tier, depth, priority, tie answered whole), `performer:
  agent | human`, and "`operator` is reserved for a human-performed profile"
  (`charter:docs/adr/0078-*.md`, decisions 1-4).
- **Authority assumptions.** A profile is advisory identity. [X] In Core's
  logs the actor is a bare string in 24,350 lane rows and a structured dict
  in 7,575. Work packages were moved to `approved` by actors named `user`
  (2,063), `claude` (893), `reviewer-renata` (389), `claude-reviewer` (148)
  and about twenty other spellings. Nothing verifies that the named actor is
  the one acting, or that a reviewer differs from the implementer, at the
  governance layer this line read. Review-role checks may exist in
  `core:src/specify_cli/status/review_roles.py`, which was outside its
  scope.

### G-05: decision referral and authorisation

Class 1 in governance; class 5 in events.

- [O] The governance layer has no notion of who may activate, deactivate,
  register a pack or approve. Core: file permission. Charter service:
  possession of the worktree token; pack registration is a deployment switch
  (`charter.registration.enabled`, off by default, `charter:README.md`).
  ADR-0084 separates "authority over the applicable Charter", "maintaining
  local copies", "detecting ... discrepancies" and "deciding how to
  respond", and leaves the last two unallocated
  (`charter:docs/adr/0084-*.md`, decisions 3-4). It also states
  "Representation is unchanged. No contract operation or schema changes"
  (decision 7).
- [O] The event contracts do model decision authority:
  `DecisionAuthorityRole`, `mission_owner_authority_flag`, a rule that
  resolved or overridden ADR-origin decisions "require actor_type=human,
  authority_role=mission_owner", and anomaly kinds
  `authority_policy_violation` and `llm_policy_violation`
  (`events:src/spec_kitty_events/decisionpoint.py:206, 642-685, 773-775`).
  [X] No row in Core's 860 logs exercises it: 983 of 983 resolutions are of
  `planning_interview` origin, which carries no authority fields. The flag
  is also self-asserted by the producer. [I] Class 5: the vocabulary is
  there and is the right vocabulary. It is neither used by the only producer
  this line could inspect nor backed by anything that distinguishes
  authority from a string.
- [O] The repositories' own maintainers record operator rulings as Decision
  Moment ids inside ADRs (for example `DM-01M7B1YH1GF15RD0G4ZPSA8KW9` in
  `charter:docs/adr/0077-*.md`). [I] The practice of referring a decision
  and citing the ruling is alive socially and in documents. It is not a
  capability of the governance software.

### G-15, G-16, G-17: skills and glossary

- **Skills (class 3, harmless today).** [O] Eleven skill directories live in
  Core's Python source (`core:src/charter/offering/skills/`). The built-in
  pack's `skills/` holds only `.gitkeep`. A `skill` artifact kind and a
  `pack_skills` repository exist
  (`core:src/charter/offering/artifact_kinds.py:162`). [X] Init copied 74
  skill files for one agent with `content_hash` and `delivery_mode: copy` in
  `.kittify/skills-manifest.json`. Consequence: the canonical skills are
  versioned with the CLI wheel, not with a pack, so they do not pass through
  pack pinning, activation or layering. This is harmless while skills
  describe the CLI's own workflow. It becomes adverse if skills are meant to
  be organisation-governed assets.
- **Glossary data (class 3).** One built-in glossary pack
  (`core:packs/built-in/glossary_packs/spec-kitty-core.glossary-pack.yaml`);
  seed files per scope with a four-level precedence `mission_local >
  team_domain > audience_domain > spec_kitty_core`
  (`core:src/glossary/scope.py:21-36`); and the Charter model's "glossary
  context of terms addressed as `term:<context>/<term>`"
  (`charter:docs/adr/0049-*.md`, decision 1) with vocabulary reads including
  a Contextive projection and taboos
  (`charter:contracts/charter/openapi.yaml:268-272`). Events also carries
  glossary event contracts (`events:src/spec_kitty_events/glossary.py`, 639
  lines).
- **Glossary semantic-integrity runtime (class 2).** [O] `core:src/glossary`
  (6,383 lines) offers term extraction, conflict classification and
  severity, strictness levels, a generation gate, and an event-sourced
  checkpoint that hashes step inputs and detects "context changes" on resume
  (`core:src/glossary/checkpoint.py:1-16`). Its integration point states
  that "`execute_with_glossary` has **zero production call sites**"
  (`core:src/charter/offering/missions/glossary_hook.py:34`). The live uses
  are a fast scanner on dispatch requests
  (`core:src/specify_cli/invocation/executor.py:701`,
  `core:src/glossary/chokepoint.py:1-9`), the `glossary` CLI and template
  rendering. [I] This is the clearest case of obscured capital in this
  line's scope: a designed answer to "what happens when the meaning of the
  inputs changes mid-work" exists, with tests, and is not connected to the
  mission runtime.

### G-18, G-19: the Charter service and its contract

- **Contract discipline (class 6 as knowledge).** [O] One OpenAPI document
  as "the single source of every charter data transfer object", generated
  server interfaces, a lint ruleset, a bundle and a breaking-change check,
  Gherkin scenarios per feature, refusal codes with stable names
  (`role_pin_conflict`, `profile_enhancement_drops_field`,
  `specialization_cycle`, ...), a rule that versions start at 0.x, and a
  kind taxonomy "served as data" (`charter:README.md`;
  `charter:docs/adr/0077-*.md` decision 1). Open-packs CI proves every pack
  against it with `pack-doctor validate --round-trip --full`
  (`packs:charter.lock.yaml` header).
- **As a capability for anyone (class 2).** Unreleased (`0.2.0-SNAPSHOT`).
  Open-packs had to pin Charter `main` at a commit because "no `service-v*`
  release carries pack-doctor yet" (`packs:CHANGELOG.md`, Unreleased). Core
  does not launch it. The only consumer at the pins is open-packs CI.
- **Conformance (class 5).** [O] "The service must give the same answer as
  core's Python charter for the same input, except where a difference is
  decided and recorded" (`charter:docs/conformance/README.md`). With 111
  open recorded differences [X], "same answer" is the exception clause's
  complement. [I] The register is honest and useful as a list of design
  corrections (the first entry replaces a silent fallback for an unknown
  action with a refusal). It does not qualify the service as a drop-in
  replacement, and it means the cut-over is a behaviour change for every
  Core user, not a transport change.
- **Deliberate strangler or duplication?** Both. Deliberate: Core ADRs
  `2026-10-03-1`, `2026-10-16-1`, and Charter ADR-0008/0010/0055 describe a
  staged replacement behind `charter.offering.api`. Duplicated at the pin:
  pack validation (`core:src/charter/offering/packs/pack_validator.py`,
  2,207 lines, versus `charter:service/pack-validation` and `pack-doctor`),
  layer merge, activation, profile resolution, mission type reading,
  glossary. The seam module itself still describes a different plan: its
  docstring calls itself the "Curated public surface for the
  `spec-kitty-doctrine` wheel", notes that wheel groundwork "was deleted",
  and calls its types "transitional"
  (`core:src/charter/offering/api.py:1-47`). It exports about a dozen
  symbols, not the offering's read surface.

## Kitty Events capabilities

### Capability table

| Id | Capability | Where | Class | Reason |
|---|---|---|---|---|
| E-01 | Status diary contract and shared reducer (history → kanban state) | `events:diary.py`, consumed by `core:status/reducer.py:17-18` | 6 | One implementation shared; 860 of 860 real logs reduce [X] |
| E-02 | Payload schemas, typed models, conformance fixtures | `events:schemas/` (132), `conformance/` (585 manifest entries) | 6 | 1,360 packaged tests pass from a consumer's environment [X] |
| E-03 | Compatibility record and consumer pinning | `events:COMPATIBILITY.md`; `core:tests/contract/spec_kitty_events_consumer/`, version snapshots | 6 as record, 5 as promise | Rule exists; recorded exceptions break it |
| E-04 | One envelope for all events | `Event` 3.0.0; CloudEvents profiles since 11.3.0 | 3 | Three envelope generations; Core writes none of them in full |
| E-05 | Total order | Five keys | 3 | See [ordering](#e-04-e-05-e-07-envelope-ordering-causation) |
| E-06 | Idempotency | Reducer dedup by `event_id`; `work_replay` duplicate / conflict / gap rules | 6 locally, 2 for the durable stream | The durable-stream rules have no consumer in these repositories |
| E-07 | Causation and correlation | Envelope fields | 2 | Present in the envelope; absent from every row Core writes [X] |
| E-08 | Local append with integrity | `events:persistence.py`; `core:status/store.py` | 4 | Two writers; validation, locking and read-back live in Core |
| E-09 | Distribution to other consumers | Fan-out hooks, relay codec, read service | 1 in open core | "open-core registers none" |
| E-10 | Replay and projection | Reducers per family; read service projections | 6 for status, 2 otherwise | Only the status fold is exercised by Core |
| E-11 | Canonical writer service | `events:service/command-cli`; `core:status/write_service_protocol.py` | 2 | Client "has no transport"; service refuses writes |
| E-12 | Durability classes (journal / volatile / durable live-work) | `events:docs/architecture/durability-and-relay.md`, `strict.py`, `zeitgeist_attrs.py` | 6 as design | A purpose-and-lifetime split, stated and enforced by type sets |

### E-01, E-02: the diary contract, reducer and fixtures

Class 6.

- **Purpose.** Turn an append-only per-mission log into the current state of
  its work packages, identically for the CLI and for any other reader.
- **Consumers.** Core (`core:src/specify_cli/status/reducer.py:17-18`
  imports `reduce_parsed` and `status.reduce`). Stated external consumers
  are "the Team Kitty repo dossier", dashboards and a SaaS ingress
  (`events:README.md`; `events:diary.py:3-8`), none of which this line could
  inspect.
- **Inputs and outputs.** Raw JSON rows → a frozen `State` (work packages,
  summary, last event id).
- **Guarantees and enforcement.** [O] Deduplication by `event_id`, keeping
  the first occurrence; deterministic sort by `(at, event_id)`; an
  event-kind partition (transitions folded first, annotations in a second
  pass); an unknown `kind` "fails loud"; rows with an `event_type` key are
  ignored in place; the mission slug taken from a row is sanitised before it
  can reach a path (`events:src/spec_kitty_events/diary.py:44-56,
  2264-2330`). Enforced by the packaged tests
  `conformance/test_status_diary_reducer_replay.py`,
  `test_status_append.py`, `test_status_transition_parity.py` ([X] 1,360
  passed).
- **Residual in Core.** [O] Core still post-processes the shared state:
  cancellation provenance ("added to the CLI after the shared reducer port
  ... until the shared contract carries it",
  `core:src/specify_cli/status/reducer.py:94-104`), implementer attribution
  and a retrospective snapshot. It keeps its own snapshot schema version.
  Small, declared, harmless.
- **Accumulated adaptation, visible in the record.** [O] Seven consecutive
  releases adjust how the reducer arbitrates concurrent or reconstructed
  rows (10.4.0, 10.4.1, 10.4.3, 10.4.4, 10.4.5, 10.4.6, 10.5.1;
  `events:COMPATIBILITY.md:706-983` headings). [I] The reducer is ordering
  wall-clock-stamped rows that arrive through git merges, and each rule
  patches one interleaving. The behaviour is pinned by fixtures, so the
  value is real, but the rule set is the kind of thing a causal order would
  make unnecessary. [?] This line did not test whether a clock-based order
  would reproduce the same states on the 860 logs.
- **Where the value is.** In the fixtures and the reducer's recorded edge
  cases (knowledge) more than in the 2,389-line module.

### E-04, E-05, E-07: envelope, ordering, causation

Classes 3, 3 and 2.

- **Envelope generations.** [O]
  - (a) The Pydantic `Event` 3.0.0 with `event_id`, `event_type`,
    `aggregate_id`, `payload`, `timestamp`, `build_id`, `node_id`, optional
    `lamport_clock`, `causation_id`, `project_uuid`, `correlation_id`,
    `schema_version`, `data_tier`
    (`events:src/spec_kitty_events/models.py:59-150`).
  - (b) The flat diary row.
  - (c) CloudEvents 1.0 rows with extension attributes, a type registry of
    about 38 `*.v1` types and a read-time upcaster
    (`events:docs/architecture/producer-row-schemas/`,
    `producer_contract/registry.json`).

  ADR-0001 records why: "the two shapes stay divergent (#72)" under the
  status quo.
- **What Core writes.** [X] In one file: flat lane rows; annotation rows;
  lifecycle rows with nine keys (`aggregate_id, aggregate_type, event_id,
  event_type, payload, project_slug, project_uuid, schema_version,
  timestamp`); Decision Point rows with four keys (`at, event_id,
  event_type, payload`). A separate project log
  `.kittify/canonical-events.jsonl` holds a `ProjectInitialized` row whose
  `schema_version` is `5.0.0` [X]. [?] The Events README states the envelope
  schema version is `3.0.0`. This line did not resolve what the `5.0.0` on
  Core's lifecycle rows versions.
- **Ordering keys in the package.** [O] Five:

  | Key | Order | Note |
  |---|---|---|
  | `conflict.total_order_key` | `(lamport_clock, node_id)` | |
  | `ordering.canonical_order_key` | `(clocked?, lamport_clock, timestamp, event_id)` | |
  | `total_order` | `(h, c, t, i, s)` over CloudEvents rows | Its contract says it "supersedes that key for rows in that form" and that "no reducer uses it yet" (`events:contracts/total-order.md:9-20`, status "proposed") |
  | `work_replay.replay_order_key` | `(lamport_clock, node_id, sequence, event_id)` | "No client timestamp ever establishes authoritative total order" (`events:src/spec_kitty_events/work_replay.py:22-28`) |
  | the diary's key | `(at, event_id)` | A client timestamp |

  [I] The total-order contract is a careful piece of work: it shows that the
  ADR's informal rule was not transitive and replaces it with a
  lexicographic key. But the reducer that Core actually runs uses the one
  key the package elsewhere says must never be authoritative.
- **Causation.** Core removed its Lamport clock wrappers as "sync-transport
  residue" (`core:src/specify_cli/events/adapter.py:4-6`). `causation_id`
  appears in Core only as an argument to a fan-out hook
  (`core:src/specify_cli/status/emit.py:1391`). [X] No locally written row
  carries `causation_id`, `correlation_id` or a clock. The local history
  therefore supports "what state results" but not "what caused what".

### E-08 to E-11: writing, distribution, replay, the writer service

- **Writing (class 4).** [O] The reference append in Events validates
  fail-closed, serialises with a pinned byte rule and appends with one
  `O_APPEND` write, with two stated residuals ("the torn-tail check is
  advisory under concurrent writers")
  (`events:src/spec_kitty_events/persistence.py:8-31`). Core uses it for
  glossary events (`core:src/glossary/events.py:48-49`) but writes the
  status log with its own store (atomic append, read-back verification,
  directory fsync, symlink refusal;
  `core:src/specify_cli/status/store.py:379-595`) and its own lock module.
  The append guarantee is split between a package function and Core's status
  store, lock and git commit logic.
- **Distribution.** [O] Core's status fan-out "is non-raising and a no-op
  when no transport handler has been registered (open-core registers none)"
  (`core:src/specify_cli/status/emit.py:1531-1535`). The read service's `GET
  /api/v1/events` change stream exists in the contract
  (`events:contracts/mission-status/openapi.yaml:38`); Core pins that
  service "for CI conformance only: the CLI never launches it"
  (`core:pins/README.md`). In open core, distribution of event history is
  git push of the JSONL file. The relay codec, CRDT, conflict, topology and
  `EventStore` modules have no consumer in the four repositories. [X] A
  search of Core's imports finds only `conformance`, `decisionpoint`,
  `decision_moment`, `diary`, `lifecycle`, `mission_next`, `persistence`,
  `project_lifecycle`, `status`, `zeitgeist_attrs` and the top-level
  package.
- **Writer service.** [O] Core ADR `2026-10-22-1` names the Java write
  service the canonical writer. Events' README says "every write **refuses
  fail-closed**" until the write core lands. Core's client module says
  "There is no transport here", and its exports are "a priced dead-symbol
  allowlist entry" until the cut-over
  (`core:src/specify_cli/status/write_service_protocol.py:10-16, 43-46`). A
  status-transition parity corpus between the Python and Java folds ships in
  the package
  (`events:src/spec_kitty_events/conformance/status_transition_parity/`).
  [I] As with Charter, the parity discipline is good and the second
  implementation carries no production load yet.

### E-03: versioning and the independence question

- **Adequate.** One document states every release's contract effect. A test
  pins the documented version to the package version. Core pins
  `>=11.5.0,<12` and keeps a consumer contract test listing each symbol it
  uses, plus JSON snapshots of seven past package versions
  (`core:pyproject.toml:80`;
  `core:tests/contract/spec_kitty_events_consumer/test_consumer_contract.py:1-27`;
  `core:tests/contract/snapshots/`). Core feature-detects package
  capabilities at import and skips with a log line instead of failing
  (`core:src/specify_cli/status/emit.py:102-126`).
- **Not qualified as a promise.** [O] `11.5.0` is "a **breaking
  accept/reject boundary**" shipped as a minor "by ruling D4 ... a recorded
  exception to `contracts/versioning-and-compatibility.md`", with
  "precedent: `8.2.1`". It "supersedes the `10.5.2` 'consumers MUST NOT
  require force' guarantee", and "Whether spec-kitty-saas ingress validates
  ... is not verifiable from this repo" (`events:COMPATIBILITY.md:98-124`).
  The package went from 8.x to 11.5.1 with five majors' worth of boundary
  changes recorded in this file.
- **Independence.** [I] Technically yes: two dependencies, its own PyPI
  line, its own service release line. Semantically no: the lane vocabulary,
  the transition graph, the actor shape and the diary format are Core's,
  moved or mirrored, and the package follows Core's changes at named Core
  commits. A third party could consume the package today to *read* Spec
  Kitty history reliably. It could not use it as a neutral event contract to
  *produce* events without adopting Core's work-package model. Both
  statements are compatible with the README's claim; the second is narrower
  than the README's "any system ... orthogonally".

## Charter service and contract versus Core's in-tree charter

| Responsibility | Core Python (live) | Charter Java (not consumed) | Relation |
|---|---|---|---|
| Pack schema and validation | `offering/packs/pack_validator.py` (2,207 lines), pydantic models | `contracts/packs/schemas`, `service/pack-validation`, `pack-doctor` | Duplicated; schemas diverged ([X] descriptor refusal) |
| Layer merge and override permission | `drg/merge.py`, `override_policy.py` | Closure, mutability levels, `policy.yaml` | Same intent, different vocabulary |
| Activation store | `.kittify/charter/activation.yaml`, authoritative for Core | Service store, authoritative "once a client uses the service" (ADR-0084 decision 1) | Authority rule decided in records; not built into Core |
| Action context | `build_charter_context*` | `GET .../actions/{action}/context` and `/prompt` | Core has first-load state; service has revision and fingerprint |
| Profile selection | Hints, defaults table, router | Role and step selection reads | Service design is a superset |
| Mission types | Eight surfaces | One bundle, declared transitions | Service model retires Core's kinds |
| Glossary | Packs + seed scopes + runtime | Glossary contexts, vocabulary reads | Diverged |
| Conformance between them | — | Divergence register, 111 open | Not equivalence |
| Pins between them | Core → open-packs commit; Core → charter service: none | Open-packs → charter commit | One-directional chain, Core at the stale end |

[I] Deliberate strangler in intent, parallel product in state. The cost that
exists today is not runtime entanglement but doubled design surface and a
content repository (open-packs) that has already switched sides.

## Grouped by execution mechanism rather than by purpose and lifetime

This line looked for places where things are grouped by the mechanism that
carries them rather than by their purpose and lifetime. It recorded eight
such patterns and judged each as beneficial, harmless or adverse.

| Pattern | What is grouped | Judgement | Evidence and counterexample |
|---|---|---|---|
| Everything is a **Charter Pack artifact kind** | Normative rules (directive), how-tos (tactic), style and tool guides, actor models (agent_profile), workflow definitions (mission_type, lifecycle), enforced checks (guard), executables (asset, skill), vocabulary (glossary), model-routing config (routing_catalog), event-type lists (event_registry) | **Beneficial for distribution and integrity; adverse for lifetime and authority** | Beneficial: one pin, one digest, one layering rule, one graph. Adverse: one update rule ("a pack update applies at once") covers a style hint and a running mission's step definition alike, and ADR-0085 has to carve the second out as an open question (decision 6, "Running Mission definitions stay open"). Guards (enforcement) and directives (advice) share override and mutability machinery. Counterexample showing awareness: ADR-0051 makes an event registry "Not activatable ... reference data", and ADR-0050 splits "intent and declarations" from "running, wiring and enforcing". |
| Everything is a **directive** | Engineering principles, commit-signing policy, meeting-minutes rules, supply-chain rules | **Adverse by default, harmless once activated** | [X] `ACTION_ITEM_ATTRIBUTION` and `MINUTES_STAND_ALONE` are delivered for `software-dev/implement` in a default project. With an explicit activation they disappear. |
| Everything is a **row in `status.events.jsonl`** | State-driving transitions, runtime annotations (process ids, notes), lifecycle markers, decision records, retrospective events | **Mildly adverse** | The reducer must partition by shape, ignore some rows and fail on unknown kinds (`events:diary.py:44-56`); four shapes [X]. Counterexample (beneficial): one file per mission makes history travel with the branch and keeps git as the only distribution mechanism. The Events durability classes are a purpose-and-lifetime grouping done well, but they apply to transports, not to this file. |
| Everything is an **event** in one package | Durable work-package history, volatile relay moments, connector health, collaboration presence, analytics, glossary checks, decision points | **Harmless to beneficial** | One versioned vocabulary and fixture corpus; families are separate modules and the strict set and volatile set are explicit. Cost: one package version moves for all families (majors 9→11 driven by different families). |
| Everything under **`charter.activation`** | Interview, compile, context rendering, activation ledger and its migrations, org policy fold, project-doctrine synthesizer (20+ modules), neutrality lint, language inference, pack manager | **Adverse (class 4)** | 119 files; `context.py` carries a banner "ORCHESTRATION SHIM (#2532 de-godding complete — do NOT add new responsibilities here)" after a 3,243-line module was split (`core:src/charter/activation/context.py:3-11`). The grouping is "things that touch the project's charter directory", not one responsibility. |
| One **`actor`** field | Role, profile, tool, model, human name, script name | **Adverse for authority, harmless for display** | [X] 24,350 string actors, about 25 spellings of approver. The structured form `{role, profile, tool, model, profile_source}` exists and is fail-closed on unknown keys (`events:COMPATIBILITY.md:126-140`); it describes provenance of the label, not identity. |
| One **pin lockfile shape** for packs and three services | Content and binaries with different release cadences | **Beneficial** | Same refusal semantics, same vendor command, attestation where available (`core:pins/README.md`, "Provenance"). |
| One **relation graph** for all kinds | Scope, requires, suggests, rejects, refines, specializes_from, tension relations | **Beneficial** | [X] 475 suggests, 355 requires, 201 scope, 15 rejects, 5 specializes_from, 2 refines, 5 tension edges in the pack Core runs; one walk serves context, cascade and consistency checks. Charter ADR-0077 decision 5 adds a typed endpoint table per relation, which removes the main risk of a uniform graph. |

## Evidence on the two working hypotheses

### Hypothesis 1: valuable capital exists but is obscured by entanglement and adaptations

Corroborating:

- The glossary semantic-integrity runtime is built and unconnected
  ([G-17](#g-15-g-16-g-17-skills-and-glossary)).
- Action-scoped governance exists in the graph and is masked by the catalog
  default
  ([G-06](#g-06-to-g-09-resolving-and-delivering-governance-for-an-action)).
- The decision-authority vocabulary exists in Events and is unused by the
  producer ([G-05](#g-05-decision-referral-and-authorisation)).
- Mission Type knowledge is spread over eight surfaces
  ([G-10](#g-10-g-11-mission-types-as-recipes)).
- The diary reducer carries a stack of arbitration patches
  ([E-01](#e-01-e-02-the-diary-contract-reducer-and-fixtures)).

Contrary:

- Much of the capital in this line's scope is **not obscured at all**. The
  Events package installs with two dependencies, and its conformance suite
  runs in seconds from a consumer [X]. Pack pins verify with one call [X].
  `charter context` works on a fresh project with machine-readable
  diagnostics [X].
- Where utility is missing, the cause this line could demonstrate is more
  often **a default or a missing connection** (catalog fallback; zero call
  sites; no registered transport) than entanglement.
- A large part of the visible capital is **unrealised rather than
  obscured**. The Charter Java service, the CloudEvents profile and
  upcaster, the total-order contract, the write service and the declared
  lifecycles and guards are designed, tested and consumed by nothing in
  production at the pins. Their utility is prospective. Treating them as
  existing treasure would overstate it. Treating them as waste would ignore
  that they encode corrected designs (refusal instead of silent fallback,
  transitive ordering, fail-closed guards).

An alternative explanation worth holding: the ecosystem's difficulty in this
area is **duplication ahead of adoption** (two charters, two writers, three
lane machines, five orders). That is a different condition from
calcification, and it calls for a decision about which copy is the record
more than for disentangling.

### Hypothesis 2: Wayfinder's direction and Core's decalcification may converge

This line did not read Wayfinder, so it can only report what these
repositories show.

Corroborating:

- Charter ADR-0084 and ADR-0085 already adopt "the Architect's direction of
  2026-12-01" and separate authority from local copies, discrepancy
  detection and response. They explicitly decline to allocate mechanisms.
  That is the same kind of move as a bounded simplification: name the
  guarantee, defer the arrangement.
- Charter ADR-0050 decision 2 ("running, wiring and enforcing the machine is
  the client's concern") and the Charter README ("Not an event producer")
  draw responsibility lines that would let Core shrink.

Contrary:

- The adoption is in records only: "Representation is unchanged. No contract
  operation or schema changes" (ADR-0084 decision 7, ADR-0085 decision 7),
  and Core has no code path to the service.
- The replacement strategy **adds** surface before it removes any. While a
  remediation of Core simplifies `src/charter`, the Charter repository is
  specifying a different model for the same responsibilities, and open-packs
  content has already left the shape Core reads [X]. A simplification of
  Core's charter that preserved today's pack shape would move *away* from
  the Charter model. One that adopted the Charter model is a migration, not
  a simplification.
- In Events the direction of conformance runs from Core to the package (the
  package mirrors Core), which is the opposite of a contract-led evolution.

## Recommendations

These are this line's recommendations. None is ratified or decided.

- **[Rec] Decide which copy is the record for each multiply-held meaning
  before either line of work proceeds**: lane state machine, mission type
  definition, override permission, activation store, event order. For each,
  the evidence above names the copies.
- **[Rec] Treat the following as guarantees to preserve regardless of
  arrangement**: pack pin with two digests and refusal; authored / generated
  split; layer provenance and tighten-only; typed relation graph; diary
  fixtures and reducer edge cases; compatibility record; durability classes;
  profile projection hashes; context diagnostics.
- **[Rec] Test the cheap connections before larger moves**: (a) whether a
  non-catalog default (for example the action graph's own scope set) gives
  usable governance on a fresh project; (b) whether the glossary gate can be
  attached to one mission step; (c) whether Core can emit one registered
  CloudEvents type beside its legacy rows and still reduce. Each is a
  bounded experiment that would turn a class 2 or 5 into evidence.
- **[Rec] Do not count the Java services as delivered capability in any
  plan** until a pinned release is on a Core runtime path. Count their
  contracts and scenario suites as recorded design knowledge, which they
  demonstrably are.
- **[Rec] If decision authority matters to the Architect's direction, it
  needs a home.** At present it is absent from governance (class 1) and
  nominal in events (class 5). The existing `authority_role` vocabulary and
  Decision Moment ids are the nearest starting material.
- **[Rec] Record the open-packs → Core incompatibility as a current
  constraint**, since it bounds what any pack-content work can deliver to
  users today.

## Limits: what was not examined

- **Wayfinder**, by instruction.
- **Core outside** `src/charter`, `src/glossary`, `packs/`, `pins/`,
  `contracts/` and the Charter and Events import sites. In particular: the
  mission runtime and `next` state machine, `status/review_roles.py`,
  `decisions/`, the invocation executor's internals, and Core's own ADRs
  (titles only).
- **Java source** of either service (counted, not read). Charter
  `kitty-specs`, `kitty-ops`, the lint ruleset, and the scenario contents
  apart from `security.feature` headings.
- **Other consumers.** `spec-kitty-saas`, `spec-kitty-tracker`, Team Kitty
  and any hosted consumer. Every statement that a capability "has no
  consumer" means "none in these four repositories".
- **Seen by name only.** Model and task routing
  (`charter.offering.model_task_routing`, Charter ADR-0080), the
  project-doctrine synthesizer, the neutrality lint, templates and assets.
- **Pack content quality.** Whether the 38 directives or 121 tactics are
  good was not assessed.
- **History.** The clones were shallow, so "accumulated adaptation" rests on
  changelogs, compatibility entries and in-code comments, not on commit
  history.
- **Probe breadth.** The probe used one fresh project with one agent and
  default interview answers. Org packs, monorepo scopes, profile-specific
  context beyond one call and concurrent agents were not exercised. The
  descriptor check shows Core refuses open-packs head `pack.yaml` files; a
  full `charter fetch` of a head pack was not attempted.
- **Unresolved.** Why 35 directives rather than 12 appear for `implement`
  under the default (two candidate causes are named under
  [G-06](#g-06-to-g-09-resolving-and-delivering-governance-for-an-action));
  what `schema_version: 5.0.0` on Core's lifecycle rows versions.

## How the figures were obtained

Every [X] figure comes from one of the probes below. They ran in a throwaway
directory with an isolated home directory, using Core's own virtual
environment where noted (CLI 4.0.0rc9, Events 11.5.0 installed). No clone
was modified.

| Probe | Result |
|---|---|
| Classify the rows of `core:kitty-specs/*/status.events.jsonl` by key set (sample of 400 files) | 15,627 lane rows; 8,526 `kind=annotation`; nine-key lifecycle rows by type (WPCreated 1,137; MissionCreated 258; SpecifyStarted 258; TasksStarted 247; TasksCompleted 247; SpecifyCompleted 241; PlanStarted 241; PlanCompleted 177; ReviewerSelfApproval 5); four-key rows DecisionPointOpened 488 and DecisionPointResolved 504 |
| `spec-kitty init` (one agent, non-interactive) in an empty git repository | `.kittify/` with `activation.yaml` (four mission types), `canonical-events.jsonl` (one `ProjectInitialized` row, `schema_version` 5.0.0), `agent_profiles_manifest.json` (25 entries), `skills-manifest.json` (74 entries) |
| `charter context --action implement --json` before any charter | `mode: missing`; `all_directives` listed; the text tells the user to run interview and generate |
| `charter interview --defaults`, then `charter generate` | `charter.yaml` and `charter.md` written; `references_count` 267; selections empty |
| `charter context --action implement --mission-type software-dev --json`, twice | First: `bootstrap`, `first_load: true`, 80,809 characters, 35 directives, 115 tactics, 12 styleguides, 14 toolguides, `directives_source: catalog_fallback`, 4 diagnostics. Second: `compact`, `first_load: false`, 6,384 characters, same id lists |
| `charter context --action review --profile reviewer-renata` | `bootstrap`, 84,391 characters, 36 directives, 113 tactics |
| `charter activate --preset minimal`, then the `implement` context again | `activation.yaml` rewritten (5 directives, 1 tactic, 1 mission type); context `compact`, 1,374 characters, 5 directives, 1 tactic, `directives_source: activation`; `canonical-events.jsonl` still one row |
| `charter context --action implement --mission-type research` after the narrowing | Success, `compact`, 0 directives, 0 tactics |
| Count edges from `action:software-dev/implement` in `core:packs/built-in/action.graph.yaml` | `scope` → 16 tactic, 12 directive, 4 paradigm, 4 procedure, 1 styleguide, 1 toolguide |
| `load_pack_pin` + `verify_pack_pin` for `built-in` and `internal` | Both true |
| The packaged `spec_kitty_events.conformance` suite, run from Core's environment | 1,360 passed in 3.47 s |
| `spec_kitty_events.diary.reduce` over all mission logs | 860 files; 860 reduce without error |
| `validate_strict_envelope` on the lifecycle rows of the last 150 logs | 1,113 of 1,113 fail `ENVELOPE_SHAPE_INVALID`, missing `build_id, causation_id, correlation_id, data_tier, lamport_clock, node_id` |
| `DecisionPointResolved` payloads in all logs | 983 rows, all `origin_surface: planning_interview`, no `actor_type` or `authority_role`; `resolved_by`: `cli` 683, a no-reply address 183, `operator` 45, others |
| Lane-row actors in all logs | 24,350 string, 7,575 dict; moves to `approved` by `user` 2,063, `claude` 893, `reviewer-renata` 389, `claude-reviewer` 148, about 20 further spellings |
| `PackDescriptor(**yaml)` for open-packs head `packs/{built-in,foundation,qa}/pack.yaml` | All three refused (`schema_version`, `fallback_profile`, `mutability_policy`, `depends_on`: "Extra inputs are not permitted"); Core's pinned `packs/built-in/pack.yaml` loads |
| Search `core:src` for `specversion` | No match |
| Count entries of `charter:docs/conformance/divergences.yaml` by status | 118 entries: 111 open, 4 retired, 3 withdrawn |
| `decision_status` lines of `charter:docs/adr/00*.md` | 85 ADRs; 28 plain "Accepted"; 56 match amendment, supersession, clarification or note wording; 2 start "Proposed" |
| Search `charter:contracts/charter/schemas`, `paths` and `offering/schemas` for `actor`, `approvedBy`, `proposedBy`, `principal` | One file matched (`paths/packs_packId.yaml`), on the word "extractor"; no actor or approver field found |
