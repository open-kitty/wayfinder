---
okf_version: "0.2"
title: "Completing the responsibility transfer: a retirement proposal"
description: "At Core 5bac870, 17 December 2026: what Core keeps, what is superseded, which guarantees are kept and by whom, what goes, what obstructs it and in what order. Evidence and advice."
doc_status: draft
updated: 2026-12-18T00:00:00Z
type: Context
kind: Reference
tags: [research, core, charter, open-packs, governance, retirement, saving-grace, mission-type, lifecycle]
related:
  - research/governance-responsibility-transfer-2026-12
  - research/governance-responsibility-transfer-2026-12/squad-ledger
  - adr/0007-core-executes-work-and-consumes-established-governance
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
  - adr/0006-component-contracts-and-semantic-authority
  - research/operation-bring-down-the-house/extension
  - research/operation-event-horizon/findings
  - context/architect-disposition-2026-12-17-event-horizon
  - context/architect-correction-2026-12-16-bring-down-the-house-d1
  - plans/open-decisions
---

# Completing the responsibility transfer: a retirement proposal

> [!NOTE]
> **Evidence and advice, not a decision.** View: logical architecture, the
> allocation of responsibilities between Core, Charter and Open Packs. It
> applies [ADR-0007](../../adr/0007-core-executes-work-and-consumes-established-governance.md)
> (Accepted) and does not re-argue it. [ADR-0008](../../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md)
> is cited as **Proposed**. Every statement is labelled: **[O]** observation
> at a pinned revision, **[I]** interpretation, **[H]** hypothesis, **[P]**
> proposal. Nothing here was run against a Charter service; Charter claims
> rest on the earlier records cited. The squad that contributed was started
> by this session and is not independent of it
> ([ledger](./squad-ledger.md)).

> [!IMPORTANT]
> **Revised on 18 December 2026.** [The Architect] and [the Architect's
> delegate] rejected the sequence in sections 5 to 7 below ("The intended 4.0.0 includes the
> retirement of superseded governance machinery"). Section 9 records the
> correction, [the Architect]'s answers that followed and the revised,
> deletion-first sequence. Sections 1 to 8 are kept as written, as
> history. Section 9 is still evidence and advice.

Pinned revisions: Core `main` at
[`5bac870`](https://github.com/open-kitty/spec-kitty/tree/5bac870383203d67ca63daaa811595bdd4132e9f)
(includes #8316 and #8317); open Core pull requests at their heads
(#8331 `3986b4b`, #8332 `433bc2b`, #8333 `e0fd77d`, #8334 `38803c1`);
Open Packs `main` at
[`4e4b2c2`](https://github.com/open-kitty/open-packs/tree/4e4b2c221d23c374b9e2000ef30fe54ccd90242a);
Wayfinder `main` at `4192885`.

## Short answer

1. **The boundary is now real in Core's code, and the incumbent is still the
   default beside it.** [O] #8316 gives the executor an input port
   (`runtime/next/mission_definition.py`, 370 lines, no `charter` import) and
   #8317 keeps the three provider situations apart
   (`core/governance_provider.py`, 248 lines, no `charter` import). Neither
   removes anything: `src/charter` is 77,560 Python lines in 249 files, and
   132 files outside it hold 591 `charter` import statements. About 77 of
   those files sit on the execution and delivery path.
2. **Most of the transfer is supersession, not migration.** [I] Of the
   governance code Core carries, the activation engine, ledger, cascade,
   presets, DRG, layered resolvers, pack fetching and registering, bundle
   freshness gates, model and profile routing are Charter's (offering,
   establishment) and have nothing to move to: they are retired, and the
   consumer keeps the guarantee through Charter. What stays in Core is
   small and already has a shape: the input port, the provider question,
   the Op record, the executor's checks, and native delivery.
3. **Three leaks let governed projects drift onto local governance today,**
   which D-1a and D-3 forbid. [O] `dispatch` and `spec-kitty charter context`
   answer from the local engine whatever the provider state, and a Mission
   created before a project named a provider runs on local resolution with
   no recorded definition. On the ungoverned side, a supplied definition
   silently shadows the built-in pack's definition of the same id: the
   project-over-installation precedence D-1a rules out.
4. **The opposed lens found four guarantees that no earlier record carried
   into the sequence,** and each blocks demolition [O/I]:
   - shipped migrations become unimportable when `charter` goes, because
     supersession still imports the shipped module;
   - a project governed the incumbent way (a `charter.md` and an
     `activation.yaml` but no provider pointer) would be read as ungoverned,
     so unavailability would be read as absence;
   - Core's own slash commands are rendered from the pack that I-2 retires;
   - served pack instructions name `spec-kitty charter …` commands, some of
     which resolve executable assets that nothing yet serves.
5. **The lifecycle is not on this transfer's critical path.** [I] The
   direction is ratified: a Mission Type references its work-package
   lifecycle (the
   [Event Horizon disposition](../../context/architect-disposition-2026-12-17-event-horizon.md),
   D-1 and D-4). Two things hold it back. Its realisation crosses the Events
   contract, whose `Lane` enum fixes the ten states. And consolidation's
   integrity guarantees are written against those lane names. It needs its
   own undertaking after ADR-0008 is decided.
6. **Recommended next undertaking:** a `software-dev` **Mission** in Core,
   "Core consumes only", covering the Core-side work that needs no Charter
   release (phase A below). In parallel, Open Packs content work (phase B)
   and the Charter release conditions, which are Charter's. Demolition is
   the last phase and is mostly deletion.

## 1. What changed since Bring Down the House

The extension's sequence ([§6.2](../operation-bring-down-the-house/extension.md#62-sequence))
named step 2, the input port, as "the real work" and "not written". [O]
It is now partly written: #8316 reads one directory in the packs-contract
layout, records the definition in the Mission with a sha256 digest, and
refuses an unrunnable one with a named `MISSION_DEFINITION_*` code. Step 3,
the provider question, is written for `next`, `implement`, `review` and
`agent mission create` (#8317). #8334 (draft) adds the governed source: a
Charter adapter that writes the provider's definition in the same layout
and records `provenance.yaml`. [I] Release condition 2 of ADR-0007 is
therefore **narrowed, not met**, for four reasons:

- the reader is fed only from `.kittify/mission-types/<id>/`, with one
  fixture (`checks`), not Open Packs' current Mission Types;
- it reads no lifecycle;
- several parsed fields (`requires_substantive_spec`, `path_conventions`,
  `substeps`, `on_demand_steps`) have no consumer;
- `to_template()` makes every definition a linear chain.

The Event Horizon disposition of 17 December supersedes the extension's
recommendation on D-1b ("Core's code, for now"). It also preserves
"definition freezing and hashing" as engineering capital, which is what
#8316 realises.

## 2. Responsibility map

Allocation by function, not by location
([correction](../../context/architect-correction-2026-12-16-bring-down-the-house-d1.md)).
Responsibilities: (1) authoring, (2) offering and distribution,
(3) establishment and applicability, (4) operational execution,
(5) native delivery. Sizes are Python lines at `5bac870`, whole
directories; several files mix rows.

### 2.1 Stays in Core

| Asset | Resp. | Why it is Core's | Condition |
|---|---|---|---|
| `runtime/next/mission_definition.py` (370) | 4 | The executor's statement of what it requires of a definition | One reader of the authored contract (§4.6); the supported subset stated or refused |
| `core/governance_provider.py` (248), #8334's `charter_provider.py` (308) | 4 | Asks the one question and keeps D-3's three situations apart | Catch transport errors only; map only Charter's typed refusals to refusal (§4.8) |
| The recorded definition and its provenance in the Mission | 4 | ADR-0007 §5 first principle and I-1 | Extend to the guidance applied (§3, G-6) |
| Status, lanes, review bookkeeping, approval bound, consolidation (`status/`, `lanes/`, `consolidation/`) | 4 | Coordination and adjudication | The lifecycle's source is a separate undertaking (§5) |
| Op record: `invocation/` records, lifecycle, writer, `kitty-ops/*.jsonl`, `profile-invocation` | 4 | The trail of what was performed | Must work with no provider (§3, G-8) |
| Gate execution (`review.test_command`, pre-review gate) | 4 | Core runs the gate | *Which* gate applies travels in the input definition (§3, G-7) |
| Glossary semantic-integrity pipeline (`src/glossary`, 6,383) | 4 | Checks mission artefacts | Terms come from the provider or a supplied pack; its two `charter` imports go |
| Harness renderers: `tool_surface` per-harness bundles, `skills/` command rendering and manifests | 5 | Native delivery | Sources change (§4.3, §4.9) |
| Core's operating skills and scaffold (`spec-kitty-*`, `spk-run-*`, `spk-gate-*`, `spk-admin-*`, `spk-start-*`, `spk-integrate-*`; `AGENTS.md`, `agent-file-template.md`, `claudeignore-template`, `structure/`) | 5 | Explain how to operate Core | Currently stored under `src/charter/offering/`; move |
| Migration runner and ledger | 4 | Records what ran | Needs import-free retirement (§3, G-1) |
| A thin consumer surface: `charter context --action/--include`, `agent profile show/list` | 5 | Served pack instructions name it (BDtH D-8) | Answers only with the provider's answer, its named unavailability, or explicitly supplied material; never a local resolution |
| Utilities stored in the governance package: `resolution.py` (repository root), `hasher.py`, `encoding_recovery.py`, charter path constants, lint `SEVERITY_ORDER`; `pack_fetch`/`pack_pin` while a build still places packs | none (utility) | Not governance, and used by the upgrade runner, lanes, acceptance, the build hook | Move to `kernel` or the build tooling |

### 2.2 Superseded, and by whom

| Incumbent | Size | Superseded by | Evidence |
|---|---|---|---|
| Activation engine, ledger, cascade, presets, scope, org charter (`charter/activation/*`) | ~30,000 | Charter activation and selections | BDtH extension §8; Charter ADR-0084 (cited there) |
| `mission_type_profiles.py` (1,626), `requirement_kinds`, `shared/scoping`, `language_catalog` | ~1,900 | Charter applicability; the input port for what the executor needs | Extension §5.2 |
| Offering: `offering/drg`, `packs/*`, `resolver.py` (six tiers), `template_catalog`, `pack_paths`, `base`, mission repositories | ~18,000 | Charter's offering; Open Packs authoring | `charter.offering.api` still has no importer outside the package [O] |
| Context assembly and answering (`context*.py`, part of `context_renderers/`) | ~6,500 | Charter's effective action and consultation context | Three earlier operations ran it |
| Governance CLI: `charter activate/deactivate/pack/org/synthesize/status/generate` (`cli/commands/charter/`, 12,116) | | Charter's own surface | Except the thin surface of §2.1 |
| `specify_cli/charter_packs` (2,843), `charter_pack_synthesizer` (1,320), `_charter_pack_collect.py` (1,388), `doctor charter-packs` | | Charter registration and dry run | Bike Shed: dry-run registration caught a stale manifest local checks missed |
| Model-task routing, profile routing (`invocation/router.py`) | ~2,800 | Charter `selectAgentProfile`, model recommendation | Unencumbered Kitty |
| Interview and synthesis (`charter/activation/synthesizer`, `interview`, `compiler`) | ~12,200 | The *outcome* is preserved (§3, G-11); the mechanism is not Core's | D-6 |
| Core's copy of pack-content gates | | Open Packs checks its own (open-packs #413) | #8332 |
| The internal pack loaded by Core | | Open Packs `packs/internal` is already its source; Core stops loading it | #8331 [O] |

### 2.3 Preserved guarantees and their owners

These were found by the opposed lens or recovered from the record. Each is a
guarantee someone relies on. Its incumbent mechanism is retired.

| | Guarantee | Today | Proposed owner | State |
|---|---|---|---|---|
| G-1 | An upgrade from any supported release runs, and recorded migration history stays auditable | 8 shipped migration modules import `charter` at module level [O]: e.g. [`m_unify_charter_activation.py:57-59`](https://github.com/open-kitty/spec-kitty/blob/5bac870383203d67ca63daaa811595bdd4132e9f/src/specify_cli/upgrade/migrations/m_unify_charter_activation.py#L57-L59), [`m_4_0_0rc8_activation_ledger.py:31`](https://github.com/open-kitty/spec-kitty/blob/5bac870383203d67ca63daaa811595bdd4132e9f/src/specify_cli/upgrade/migrations/m_4_0_0rc8_activation_ledger.py#L31). Supersession substitutes by class, so it imports the module | Core | **Blocks demolition.** An import-free tombstone (id, partition, recorded `content_hash`), or a version floor (D-7) |
| G-2 | A governed project is never silently treated as ungoverned | The discriminator is the pointer `.kittify/charter/charter-service.json`. An incumbent-governed project has `charter.md` and `activation.yaml` and no pointer [O] | Core | **Blocks demolition.** Detect incumbent governance without a pointer; refuse and name the move |
| G-3 | A project keeps the governance it authored itself | `.kittify/charter-packs` was refused by Charter with 13 faults (BDtH extension §8) | Charter (accepts a project pack); Open Packs (the authoring format); Core (a one-time export) | ADR-0007 release condition 4. Not met |
| G-4 | An organisation can require material a project cannot deselect | `RequiredArtifactDeactivationError` in `activation_engine.py`; `org-charter.yaml` required lists | Charter (must-have presets) | **Unknown**: no test yet shows Charter refusing a deselection of a must-have item |
| G-5 | A performer can run the command a served instruction names | Open Packs files naming `spec-kitty charter `: 84 [O]. `charter pack asset path` (37, all in `qa`) resolves an executable script in a pack | Open Packs (rewrite), Charter (serve assets), Core (place them: delivery) | **Blocks removal** of the named commands |
| G-6 | What was in force for a piece of work can be reviewed later | Tracked `activation.yaml`/`charter.md`, diffable per commit, readable offline | Charter (revisioned read, fingerprint); Core (record the fingerprint with the Mission, as with the definition) | Proposal. A governed project offline is "unavailable" by design; that loss is a decision (§6, R-5) |
| G-7 | A transition runs the gate bound to it | `review/gate_bindings.py:38-47` resolves through the DRG | Core runs it; the binding travels in the input definition or Charter's `getEffectiveMissionStep` | **Unknown**: one journey step would decide it |
| G-8 | Dispatched work leaves a trail | `invocation/executor.py:32` imports `build_charter_context` at module level | Core | Make `dispatch` work with no provider before removal |
| G-9 | An ungoverned project can still run a Mission after I-2 | Today the built-in pack, read through the incumbent resolver | Product composition provisions; Core reads only an explicit supply | Needs R-2 |
| G-10 | Core's maintainers keep their binding practices in force | The internal pack via `.kittify/config.yaml`; #8331 stops it | Core maintainers, as a governed project of Charter, with Open Packs `internal` | Release condition 3: take Core's repository across |
| G-11 | A team with no pack expertise can establish governance from answered questions | `charter interview` then `generate` | Charter (establishment), Open Packs (a procedure or skill driving Charter's selections) | D-6, unowned |
| G-12 | Narrow fail-closed cases stay loud: scope conflict, configuration integrity | `prompt_builder.py:615-628` re-raises them; #8317 keeps config integrity off the governance reader | Core | Keep as explicit refusals |

### 2.4 Removed entirely

Nothing replaces these, because no consumer guarantee rests on the
mechanism [I]:

- the 12 offering schemas Core copies from the packs contract
  (`offering/schemas/`; keep `occurrence-map`);
- the Python DRG model, loaders and merge;
- the bundle-freshness and preflight gates (`charter_runtime`, 4,673), whose
  subject, Core's compiled bundle, ceases to exist. This includes the `next`
  preflight at [`next_cmd.py:370`](https://github.com/open-kitty/spec-kitty/blob/5bac870383203d67ca63daaa811595bdd4132e9f/src/specify_cli/cli/commands/next_cmd.py#L370),
  which refuses with `CHARTER_PREFLIGHT_FAILED`;
- `BUILTIN_TYPE_CAPABILITIES` (a table of what four named Mission Types can
  do, held in code) and the self-described legacy `step_contracts.py`. The
  definition declares what it needs;
- `kernel/activation_ledger_store.py`, `charter_pack_paths.py`,
  `pack_tiers.py`;
- SPDD block substitution inside Core's renderers;
- tests that pin the incumbent's structure or wording (the
  `CharterPreflightResult` family, prompt-wording assertions, architectural
  gates that pin `charter` as a layer);
- the prose in Core's `CLAUDE.md` and `.kittify/charter/charter.md` that
  describes a "frozen seam" and conformance corpus as direction. ADR-0007
  makes that plan obsolete;
- the incumbent ungoverned reader (`offering/missions` repositories, the
  six-tier resolver) once G-9 is met. It is the one piece that today makes
  D-1a's precedence possible.

## 3. Obstructing dependencies

| | Obstruction | Blocks | Waits for |
|---|---|---|---|
| X-1 | The build hook and `make sync-packs` import `charter.offering.packs` ([`hatch_build.py:56`](https://github.com/open-kitty/spec-kitty/blob/5bac870383203d67ca63daaa811595bdd4132e9f/hatch_build.py#L56)) | Any package removal; I-2 | Nothing: move the fetch to build tooling, or drop it with I-2 |
| X-2 | The default `create`, `next`, `implement` and `review` path resolves through the incumbent ([`mission_creation.py:671-678`](https://github.com/open-kitty/spec-kitty/blob/5bac870383203d67ca63daaa811595bdd4132e9f/src/specify_cli/core/mission_creation.py#L671-L678); `prompt_builder.py` has nine module-level `charter` imports) | Ungoverned independence | G-9: Mission Types supplied explicitly in the contract layout |
| X-3 | Slash commands and command skills are rendered from `packs/built-in/missions/mission-steps/software-dev/*/prompt.md` ([`command_installer.py:99`](https://github.com/open-kitty/spec-kitty/blob/5bac870383203d67ca63daaa811595bdd4132e9f/src/specify_cli/skills/command_installer.py#L99)) | I-2 for all 17 harnesses | Splitting Core's operating commands from step guidance (§4.3) |
| X-4 | Governed leaks: `dispatch` ([`invocation/executor.py:679`](https://github.com/open-kitty/spec-kitty/blob/5bac870383203d67ca63daaa811595bdd4132e9f/src/specify_cli/invocation/executor.py#L679)) and `charter context` ([`context.py:231`](https://github.com/open-kitty/spec-kitty/blob/5bac870383203d67ca63daaa811595bdd4132e9f/src/specify_cli/cli/commands/charter/context.py#L231)) resolve locally; Missions without a recorded definition fall back to local tiers | D-1a and D-3 for governed projects | Nothing for the refusal; Charter for the answer |
| X-5 | G-1 (migrations), G-2 (incumbent governance with no pointer) | Demolition | A Core decision (R-4) |
| X-6 | G-3, G-4, G-5 | Taking governed projects across, Core's own first | Charter release; Open Packs rewrites |
| X-7 | No Charter release reads the packs it ships with (ADR-0007 condition 1) | #8334 in a release; phases C to E | Charter |
| X-8 | Architectural and CI gates pin the layer (`test_layer_rules.py`, `pyproject.toml` packages, `ci-module-registry.yml` `charter` rows) | Demolition | Edited in the same change as the removal; they protect what is retired |
| X-9 | `charter.resolution` is a utility that migrations' `base.py:69`, `dispatch` and acceptance import | Demolition | Nothing: move to `kernel` |

## 4. Points adjudicated

Where the lenses diverged or a claim was consequential, it was checked
against the source. The full ledger with dispositions is in
[squad-ledger.md](./squad-ledger.md).

1. **D-1b, the lifecycle.** The architect lens proposed deciding it as
   "Core's and Events' execution semantics", and recommended removing the
   Open Packs lifecycle file. **Not adopted**: the ratified disposition says
   a Mission Type references its lifecycle, that no universal vocabulary is
   mandated, and that the incumbent lifecycle is one configuration. **Kept
   as evidence of obstruction** [O]:
   - `spec_kitty_events.status.Lane` fixes ten values;
   - consolidation binds the approval stamp, review independence and
     `LANE_MOVED_AFTER_APPROVAL` to particular lanes;
   - the Open Packs file says it describes "core's status model".

   [I] The authored file mirrors Core rather than defining it. Until Core
   reads it there are two representations, which the disposition's D-6
   counts as a liability.
2. **Supplied over built-in.** Three lenses found it; confirmed at
   `mission_creation.py:671-678` [O]. The reader itself honours D-1a: one
   directory, no discovery, an id that mismatches its directory is refused.
   The precedence arises from the incumbent path beside it.
3. **Migrations.** The implementer lens said every migration breaks
   through `base.py`. Corrected: `base.py` imports `charter.resolution`
   lazily, inside a function. The opposed lens's narrower finding stands:
   8 modules import `charter` at module top level, and supersession needs
   the module to import.
4. **"A budget-capped 40 KB" (BDtH).** The opposed lens measured 8,741
   characters for `charter context --action implement` after first load,
   with an explicit truncation notice and `--include` on demand. [I] The
   incumbent has crude prior art for proportionate delivery with
   authoritative access; that design problem is still open (ADR-0007 Risks).
5. **"Fails soft".** Upheld, except G-12's narrow re-raises.
6. **Two readers of one contract.** [O] `mission_definition.py` validates
   the authored layout with its own key names. #8334 writes a
   `<id>.mission-type.yaml` back from Charter's API envelope. That makes
   three expressions of the mission-type shape in Core, none taken from the
   contract. [P] One reader. The governed path should obtain the authored
   files or a contract-defined form, so that Core does not keep a
   translator.
7. **The `on_unavailable` key.** [O] Core defines a policy key in a pointer
   whose schema First Contact and Charter define
   ([write rule](../first-contact-write-rule.md)). Defaulting to `refuse`
   gates `next`, `implement` and `review` for the whole project when Charter
   is down. [I] That is a per-project blanket gate softened by an opt-out.
   D-3 ties the choice to "the applicable obligation and the operation",
   which Core cannot know while the provider is down. This is D-3a, still
   open (R-3).
8. **#8334's error mapping** (draft, not blocked by this proposal). [O]
   `except Exception` maps client defects to `NO_ANSWER`, and every 4xx,
   408 and 429 included, becomes a refusal. Offered to its author as review
   input; not a blocker.
9. **Internal pack doctrine.** [O] Open Packs `packs/internal/procedures`
   already holds `cloud-session-dispatch` and 18 other procedures. Core's
   `packs/internal` is a fetched copy, so the "move" is already done at
   source. #8331 only stops Core loading it. [O] At #8331's head, Core's
   `.kittify/charter/charter.md` (4 places) and `AGENTS.md` (2) still cite
   `NO_FULL_HEAVY_SUITES_IN_MISSION` by id after the pack stops being
   loaded; `CLAUDE.md` no longer does. That is review input for #8331's
   author.
10. **Skills and templates.** [I] Of 46 skill directories under
    `src/charter/offering/skills/`, about 29 explain how to operate Core
    (§2.1). `adversarial-squad`, `spk-practice-*` and `spk-meta-*` are
    independently useful and belong in a pack. `spk-mission-*` goes with the
    Mission Type that uses it. The `architecture/`, `diagrams/`, `guides/`,
    `triage/` and `mission-tracer-files/` templates are pack material that
    Open Packs does not yet carry. Not verified per file.

## 5. Sequencing

Ordinary topic branches on the one product line (D-10). Phases A and B need
no Charter release. Sizes are rough.

| Phase | Content | Owner | Depends on | Size |
|---|---|---|---|---|
| **0** | #8331, #8332 land; #8333, #8334 continue their own qualification | Core (in flight) | — | Written |
| **A. Core consumes only** | A1. Move the utilities (§2.1, X-1, X-9) out of `charter`. A2. Close the governed leaks: `dispatch`, `charter context` and Missions with no recorded definition answer with the provider's answer or its named unavailability, never a local resolution (X-4). A3. Detect incumbent governance with no pointer and refuse, naming the move (G-2). A4. Import-free retirement of migrations (G-1; R-4). A5. Split the command layer: Core's operating commands become Core assets; step guidance comes from the Mission's recorded definition (X-3). A6. The reader states its supported subset or refuses what it cannot execute, including an unknown `lifecycle` key, and the capabilities table becomes a declared field. A7. `dispatch` and the Op trail work with no provider (G-8). | Core | R-2, R-3, R-4 for A3/A4; none for the rest | Weeks. Behaviour-preserving for ungoverned projects except where it refuses a leak |
| **B. Material to its authors** | B1. Mission Types in the contract layout made available to ungoverned projects by explicit supply (G-9; R-2). B2. Independently useful skills and templates into packs (§4.10). B3. Pack instructions stop naming establishment commands; executable assets get a route (G-5). B4. A starter arrangement as a preset (BDtH D-4). B5. The interview as an Open Packs procedure that drives Charter (G-11). | Open Packs; product composition for B1 | B1 before the incumbent reader goes | Content work |
| **C. The provider** | C1. A Charter release reading its own packs (condition 1). C2. #8334 behind phase A's seams; one reader (§4.6). C3. Project-pack route (G-3) and must-have floors shown (G-4). C4. Fingerprint of the applied guidance recorded (G-6). C5. Profiles and pack skills delivered natively from the answer. | Charter (C1, C3, C4 read side); Core (C2, C4 record, C5) | C1 gates C2 to C5 in a release | Charter's schedule |
| **D. Qualification** | Core's own repository taken across, a Mission run with a performer, guidance compared with today's; the governed and ungoverned journeys as tests in Core's suite (conditions 2, 3, 5) | Core maintainers, release owner | A to C | The step that gates E |
| **E. Demolition** | Delete the incumbent ungoverned reader, `src/charter`, its ring (`charter_runtime`, `charter_packs`, synthesizer, governance CLI), their tests and the gates that pin them, in changes that edit `pyproject.toml`, `test_layer_rules.py` and `ci-module-registry.yml` together (X-8) | Core | D; G-1 and G-2 done | Mostly deletion: about 77k source lines and about 850 test files |
| **Separate. Lifecycle** | A Mission Type references its work-package lifecycle; Core interprets it; consolidation's guarantees expressed in shared concepts (acceptance, completion), not lane names; the Events contract adjusted | Core, Events, Open Packs, Charter | ADR-0008 decided; the contract representation (ADR-0008 "Not decided") | Its own undertaking. Under Event Horizon D-7, no new lifecycle-specific machinery meanwhile |

[I] Phase A is worth doing whatever is decided about the 4.0 release. It
makes the governed path honest today and leaves the ungoverned path
unchanged except at the leaks. Phase E is safe only after G-1 and G-2.
Without them, demolition either breaks every upgrade or turns every
incumbent-governed project ungoverned without a word.

## 6. Decisions reserved for [the Architect]

| | Question | Options | Recommendation |
|---|---|---|---|
| **R-1** | Is the lifecycle's transfer part of 4.0? | (a) No. 4.0 runs the incumbent lifecycle as Core's single configured lifecycle, named as such, and Open Packs marks its lifecycle file as a description of that configuration until Core reads it. (b) Yes, in 4.0. (c) Core reads the authored file now, for the incumbent states only | **(a)**. ADR-0008 is Proposed, the contract representation is undecided, and Event Horizon D-7 freezes new lifecycle machinery. (c) builds a reader for one configuration, which D-6 warns against. *Since, 19 December 2026:* main records D-1b as **Decided** ("**Executable.** Mission Types specify or reference executable lifecycle definitions …"; [open decisions](../../plans/open-decisions.md#who-holds-the-legality-of-a-change-of-standing)), and [ADR-0009](../../adr/0009-discover-the-operational-capability-before-its-software-realisation.md) is Accepted. R-1's framing is kept as written |
| **R-2** | Where does an ungoverned project's Mission Type come from once the built-in pack is retired (I-2), and what happens to a duplicate meanwhile? | (a) The project carries it: `init` or an explicit command copies a chosen definition into `.kittify/mission-types/`, and Core reads only there. (b) Core also reads a co-installed pack as explicit supply. (c) Precedence during the transition | **(a)**, with the duplicate refused while the incumbent source still exists. It leaves Core one source, so no precedence can exist. (b) reintroduces two sources; (c) is what D-1a excludes |
| **R-3** | D-3a: is "continue or refuse when the provider cannot be asked" stated per project or per operation, and who owns the key? | (a) Per project in the pointer, as today. (b) Per operation, declared by the provider's answer and recorded, with a project default. (c) Refuse only hand-offs that need a provider input (create), report elsewhere | **(c) now, (b) as the target.** The pointer key belongs to the pointer schema's owner, not Core |
| **R-4** | How shipped migrations retire | (a) An import-free tombstone keeping id, partition and `content_hash`. (b) A version floor: upgrade through an older release first. (c) Both: tombstone for ledger-era migrations, floor below the ledger | **(c)**. It keeps the audit DIRECTIVE_044 asks for, and needs no second release for most projects |
| **R-5** | A governed project offline | (a) Accept: offline is "unavailable", and the recorded definition and fingerprint give later review. (b) A local snapshot of the answer | **(a)**. (b) is the shadow resolver ADR-0007 §3 forbids |
| **R-6** | Who owns establishment by interview (D-6)? | (a) Charter. (b) Open Packs, as a procedure driving Charter. (c) Nobody, retired | **(b)**, with Charter's API. The guarantee is the outcome, not Core's synthesizer |
| **R-7** | Profiles and dispatch routing with no provider (D-9) | (a) None: `dispatch` records the Op without a profile. (b) Explicitly supplied profiles, as with Mission Types | **(a)** for 4.0. (b) extends D-1a's supply to a second kind; decide it on demand |
| **R-8** | What 4.0.0 must contain | (a) Phases A to E. (b) Phases A to D, with demolition in a 4.x release. (c) A and B only, governed use as a preview on the `[charter]` extra | **(b)**, on one condition: in 4.0 the incumbent is unreachable from a governed project (A2, A3), so nothing in 4.0 is a shadow resolver. Demolition then carries no behaviour change |

## 7. Recommended next undertaking

**A `software-dev` Mission in Core: "Core consumes only" (phase A).**

- [I] It is Mission-sized. It needs a specification of the guarantees
  (G-1, G-2, G-8, G-12, D-1a's refusals), seven work packages that touch
  different subsystems, a review gate and more than one sitting. An Op
  would understate it.
- [P] Its specification should start from the guarantees in §2.3, not
  from the incumbent's tests. The tests protecting the retired mechanisms
  should be retired with them, not kept green.
- [P] Before it is specified, [the Architect]'s answers to R-2, R-3 and R-4.
  A1, A2, A5, A6 and A7 do not wait for them.

Alongside it, not in it:

- an Open Packs undertaking for phase B (content);
- Charter's release conditions;
- after ADR-0008 is decided, a lifecycle undertaking scoped as a research
  Mission first, because its contract representation is undecided.

## 8. Limits and counterexamples

- Nothing was executed except two `charter context` measurements and code
  reads. No journey was run on the cut tree; the sizes are whole-file
  judgements.
- PR bodies, CI states and reviews of #8331–#8334 were not read; the heads
  were read as git refs.
- Charter was not run. G-3 and G-4 rest on BDtH §8 and the Rosetta record.
- The squad was started by this session, briefed by it and reads the same
  record. Its convergence is not independent corroboration.
- [I] The brief frames the transfer as Core's to complete. Three of the
  blocking guarantees (G-3, G-4, G-5) are blocked on Charter and Open
  Packs, not Core. Core can make its side honest (phase A) but cannot
  finish the transfer alone.

## 9. Revision of 18 December 2026: deletion first

### 9.1 The correction

The dispatching session relayed an architectural correction from
[the Architect] and [the Architect's delegate] on 18 December 2026. This
page did not receive it from [the Architect] directly. Its operative
sentences, as relayed:

> "The Captain explicitly rejects R-8 option (b): retaining the incumbent
> governance implementation in stable 4.0.0 and deferring demolition to a
> subsequent 4.x release. The intended 4.0.0 includes the retirement of
> superseded governance machinery."
>
> "Released RC9 is the operational instrument, independent of the product
> under development … The development checkout need not remain a
> continuously usable substitute for that instrument throughout
> architectural replacement. Do not introduce compensatory infrastructure
> merely to maintain the incumbent implementation's operational viability
> during its retirement."
>
> "Prefer actual responsibility removal and replacement over prolonged
> coexistence."

*Confirmed by [the Architect] as theirs in the session landing pull
request 74, 19 December 2026.*

On the same day [the Architect] answered four questions in the research
session directly, quoted verbatim in §9.4. Nothing here marks either the
correction or the answers as Accepted in Wayfinder's sense. That act
remains the Architect's (ADR-0001).

### 9.2 How the sequence was re-examined

This page's author wrote the A→E sequence, so it did not re-assess that
sequence alone. A fresh squad was cast whose lenses were not anchored on
§5:

- **`implementer-ivan`, demolition first.** It deleted `src/charter` and
  its ring in a scratch copy of Core at `5b7008c`, took an import census
  and probed start-up.
- **`reviewer-renata`, opposed.** It defended each §5 prerequisite. A
  prerequisite that could not name the consumer guarantee it protects
  fell.
- **`architect-alphonso`.** It designed vertical slices qualified after
  the deletion.

A second, lighter squad then validated [the Architect]'s answer on Mission
Type provisioning: `architect-alphonso`, `researcher-robbie` and
`reviewer-renata` (opposed). The dispositions are in the Mission's
record, `kitty-specs/core-consumes-only-01MA3P9W/research/post-spec-squad.md`
on Core branch `kitty/mission-core-consumes-only-01MA3P9W` (as observed;
revision not pinned).

### 9.3 What fell, what was kept, and why

**[O]** **#8316 closed the gap that justified preparing first.** Its
reader loads Open Packs' authored Mission Types unchanged:
foundation `software-dev`, `research` and `plan`; writing
`documentation`; and `qa`, at `4e4b2c2`. The extension's "critical path
… nobody has written it" no longer holds.

**[O]** **The coordination core already imports without `charter`.** On
the cut copy that covers status, consolidation, mission creation, the
definition reader, the provider states and the migration ledger and
registry. What fails is about 24 import sites on the start-up path and
about 90 files in all, most of them answering "none".

**[I]** **No prerequisite of §5 has to land before the deletion.** Each
one either ships in the same change, follows as a slice, or falls:

| Item of §2.3, §3 and §5 | Guarantee it protects | Verdict |
|---|---|---|
| G-1 migrations | Every supported project can upgrade, and what ran stays auditable | **Kept, changed form.** The tombstone falls: the migration ledger already reports a removed migration's records as retired (`upgrade/ledger.py::retired_records`), as when the 3.2.7 floor was set. [The Architect] asked for one consolidated 3.2.7 → current migration in place of the seven that import `charter` (§9.4), so the floor stays at 3.2.7 |
| G-2 incumbent governance without a pointer | A team's authored governance is never dropped silently | **Kept, in the deletion.** It must key on *authored* material: every `init` seeds `activation.yaml`, which therefore marks nothing (observed). [The Architect] chose refusal with a cleanup and re-initialisation recommendation |
| G-3 project packs, G-6 the record of what applied, G-11 interview | Real guarantees, but they belong to Charter and Open Packs | **After the deletion, elsewhere.** Deleting the code removes no user files |
| G-4 organisation floors | Moot for Core: with no local deselection there is nothing to refuse | **Falls** for Core |
| G-5 commands named in instructions | A performer can run the command an instruction names | **Kept for what Core ships**, plus a thin guidance command (BDtH D-8). The other 84 Open Packs files are Open Packs' to sequence |
| G-7 review gate binding | A bound gate still runs | **Kept, in the deletion.** The only binding is `in_progress->for_review → spec-kitty-pre-review` (observed). It is lifecycle material, and under R-1 it stays with Core's one configured lifecycle, not with a governance graph |
| G-8 Op trail | Dispatched work leaves a record | **Kept, in the deletion.** `dispatch --help` fails today with `charter` blocked (observed) |
| G-9 ungoverned Missions | An ungoverned project can run a Mission | **Kept, in the deletion**, by explicit supply |
| G-10 maintainers' practices | None for consumers | **Falls** (#8331 landed) |
| G-12 loud failures | Integrity faults are never treated as "no answer" | Scope conflict goes with the engine; configuration integrity is already kept by #8317 |
| Leaks: `dispatch`, `charter context`, supplied shadowing built-in | — | **Moot.** No local engine and one source |
| A1 utilities, X-1 build hook, X-8 gates, X-9 | The build and the start-up | **In the deletion change.** Repository-root resolution and encoding recovery have already moved to `kernel` (`87e2ae84`, `8f0c79d0`) |
| A4 tombstone | — | **Falls** (see G-1) |
| *New:* in-flight Missions across the upgrade | Work in progress is never stranded silently | **Kept, in the deletion.** [The Architect]'s answer is quoted in §9.4 |

### 9.4 [The Architect]'s answers of 18 December

Given verbatim to the research session.

*Confirmed by [the Architect] as theirs in the session landing pull
request 74, 19 December 2026.*

1. **Migrations:** "See if we can write a single, consolidated 3.2.7 to
   current migration, note there is no 4.0 yet. Unless we commit to
   4.0.0rc9 -> 4.0.0 as the next sequence and update the project version
   accordingly." [O] Seven migrations import `charter`, at target versions
   3.2.6rc1 to 4.0.0rc8. All of them transform incumbent governance
   state. Core's version is `4.0.0rc10`.
2. **In-flight Missions:** "Warn the operator, do not proceed until they
   have decided. Either: wait until in progress work is completed, then
   upgrade. OR: upgrade and see if the in-flight work can be salvaged."
3. **Authored incumbent governance:** "Refuse, point out the error,
   recommend a cleanup + re-initialization."
4. **Where software-dev comes from:** "install and register the
   foundation + software packs after starting the charter service … the
   charter service needs to ship with an installer that loads the latest
   foundation pack by default, rather than make the cli responsible for
   that."

**The squad's validation of answer 4** (evidence and advice): the
reasoning holds, with qualifications.

- **[O] The allocation is already Decided.** Wayfinder's intended
  product composition
  ([candidate realisations](../../architecture/candidate-realisations.md#the-intended-product-composition),
  Decided, closeout of 14 December) gives "product composition, service
  provisioning and initiation of offering registration" to the Spec Kitty
  aggregator, and says "Only the foundational pack is registered by
  default." The installer is therefore the aggregator's, product
  composition. It may ship with Charter's release ("a new repository … is
  not inherently required"), but it is not behaviour of the Charter
  service. That keeps a bare service neutral (D-10; Charter ADR-0086)
  (as observed; revision not pinned).
- **[O] Nothing does this today.** Charter ships no pack installer and no
  seeding; packs are placed by hand (BDtH extension §8). No Mission Type
  is in force on a fresh activation (Charter ADR-0053 d10).
  `software-dev` lives in the foundation pack (Charter ADR-0048 d13), so
  "foundation + software" is one pack.
- **[P] Registering is not establishing.** An initial Charter is adopted
  explicitly, for instance through a preset (the closeout, Q8).
- **[P] "Latest" should mean latest at install.** It should be recorded
  in Charter's lockfile, and a later move should be reported as a
  governance change, never applied silently (Charter ADR-0085; D-3).
- **[I] The ungoverned path is unaffected and still needs explicit
  supply.** An operator-named copy into the project, with no bundled
  default and no fetching, is consumption, not offering (D-1a).

### 9.5 Revised sequence

| Step | Content | Qualified by | Must for 4.0.0 |
|---|---|---|---|
| **1. The cut** | **Delete** `src/charter` and its ring, the built-in pack pin and the build hook. **Move** the remaining utilities. **Edit** the gates and the package list in the same change. **Add**: the consolidated migration retiring the seven; refusal of authored incumbent governance; the upgrade stop for in-flight Missions; the configured review-gate binding; `dispatch` without the engine | A wheel builds and installs. Nothing references the deleted package. Projects at 3.2.7, rc8 and rc9 upgrade. The coordination suites pass with only tests of deleted code removed | Yes |
| **2. Ungoverned Mission** | Explicit supply of a definition at `init` or later; the recorded definition is the only input | The full journey on Open Packs `software-dev`, with no pack bundled | Yes |
| **3. Native delivery** | Core-owned command shells; step guidance from the recorded definition; a thin guidance command | Every configured harness gets working commands with no pack present | Yes |
| **4. Definitions executed as written** | Refuse fields the executor does not act on, a declared lifecycle among them; read capabilities from the definition | Every current Open Packs type loads; a lifecycle-declaring one is refused | Yes |
| **5. Governed seam** | The provider states, R-3, the thin guidance command answering from the provider, all against a contract double; #8334 untouched | A double covering the three situations | The seam, yes. End to end against Charter: when a Charter release exists |
| **Elsewhere** | The aggregator's installer that registers the foundation pack; the project-pack route; the interview's successor; Open Packs dropping the `charter` step | — | Not Core's |
| **Separate** | Lifecycle transfer (R-1) | — | No |

[I] Steps 1 to 4 can be one Mission (`core-consumes-only-01MA3P9W`, now
re-specified deletion-first), decomposed into work packages at its plan.
The first work package is the cut.

### 9.6 Decisions still for [the Architect]

1. **Version sequence.** Keep `4.0.0rc10` → … → 4.0.0, or commit now to
   "rc9 → 4.0.0" and set the project version to 4.0.0 pre-releases?
   Recommendation: keep the rc line until the cut and steps 2 to 4 pass,
   then cut 4.0.0. The consolidated migration's `target_version` follows
   whichever is chosen.
2. **Placement of the installer.** Accept that the default foundation
   registration is the aggregator's (product composition, possibly shipped
   with Charter's release), not the Charter service's?
   Recommendation: yes; it is already Decided in Wayfinder.
3. **Governed 4.0.0 without a Charter release.** Qualify the governed
   seam against a contract double, and say so in the release notes?
   Recommendation: yes; ADR-0007's release conditions still apply to
   claims of governed support.

**Answers given by [the Architect] on 18 December, to the research
session directly:**

*Confirmed by [the Architect] as theirs in the session landing pull
request 74, 19 December 2026.*

1. Version: "Commit to rc9 → 4.0.0." Per [the Architect]'s answer, the
   next release is 4.0.0, and the consolidated migration targets it.
2. Installer: "I am leaning on charter loads foundation pack by default,
   as an empty service is rather useless, no?" [I] The research
   session's reply: an empty service is useful only to a deployer who
   registers its own packs. The Decided composition already registers the
   foundational pack by default; it places the act with the aggregator.
   Either placement keeps Core out of it. If the service itself seeds the
   pack, the Decided allocation in
   [candidate realisations](../../architecture/candidate-realisations.md#the-intended-product-composition)
   needs the Architect's amendment. That is outside this research.
3. Governed 4.0.0: "Wait for Charter." Per [the Architect]'s answer,
   4.0.0 is not released until a Charter release lets a governed project
   run end to end. The Core Mission still delivers the governed seam
   against a contract double.

### 9.7 Incumbent governance is re-authored, not salvaged (18 December, later)

*Status: evidence and advice. The rulings quoted are [the Architect]'s, given to the Mission session; they are not Accepted in the sense of ADR-0001 until the Architect records them.*

*Confirmed by [the Architect] as theirs in the session landing pull request 74, 19 December 2026.*

**Ruling ([the Architect], round 4, verbatim excerpt).** "Why are we treating incumbent governance as runtime state requiring technical salvage rather than intellectual material that can be re-authored as native pack artefacts? Reusable material can be authored in Open Packs. Project-specific material can be authored in project-local packs. Charter can subsequently establish the appropriate governance. […] If the successor ecosystem cannot yet support this straightforward transition, identify the missing capability in the responsible domain rather than compensating for it inside Core."

**Consequence in Core (Mission `core-consumes-only`, as observed; revision not pinned).** The earlier refusal for authored governance (FR-008, `INCUMBENT_GOVERNANCE_PRESENT`) is retired. `upgrade` prints one informational notice listing which incumbent governance paths exist (existence only), says they are no longer consumed, and points to the re-authoring route. The files are unchanged; there is no gate and no acknowledgement state. Without a provider pointer, Core is an ordinary ungoverned consumer (ADR-0007 D-3).

**Observation: the route exists.** Project authors sort and re-author the material. Open Packs carries authoring guides and validation. Charter registers `org` and `project` packs through `PUT /api/v1/packs/{id}` (spec-kitty-charter ADR-0065 D3) and holds activations (ADR-0020, ADR-0013) (as observed; revision not pinned). Core only reads the pointer and reports "no provider established". Charter #452 refused Core's *incumbent-format* project pack (no `pack.yaml`, singular folders, another graph format); re-authoring removes that cause, so #452 is not a gap for this route.

**Gaps named in their owning domains** (routed through the dispatcher, 18 December):

| Gap | Owner | Evidence |
|---|---|---|
| No Charter release reads current Open Packs | Charter | ADR-0007 release conditions, row 1: Not met |
| Open Packs guides still name `spec-kitty charter pack validate` as the validity authority, a command this Mission removes; the repository's CI validator already uses Charter's schemas | Open Packs | `docs/guides/author-a-charter-pack.md` l.18 and l.195; `scripts/ci/validate-packs.sh` header (as observed; revision not pinned) |

**Third gap (routed 19 December, [the Architect], round 6).**

| Gap | Owner | Evidence |
|---|---|---|
| Step prompts read incumbent governance directly: the software-dev `analyze` prompt tells the agent to load `.kittify/charter/charter.md` and to treat charter conflicts as CRITICAL. After the cut, `.kittify/charter/` is an inert incumbent representation. Core's step-scoped delivery, direct Charter consultation and native guidance are complementary routes; none is exclusive ([the Architect]'s qualification, 19 December, recorded on open-packs#164) | Open Packs | `packs/built-in/missions/mission-steps/software-dev/analyze/prompt.md` (l.22, l.73) (as observed; revision not pinned) |
