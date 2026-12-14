---
title: "Evolutionary Bridge: research synthesis"
description: "Delegate lab synthesis of streams A–E: Core modularisation, domain correspondence, upgrade floor, counterflow since 2026-12-09 and Legacy ownership. Evidence and advice only."
doc_status: draft
updated: 2026-12-13T00:00:00Z
type: Context
kind: Reference
tags: [research, core, modularity, events, charter, upgrade, custodian-lab]
related:
  - research/evolutionary-bridge-2026-12
  - architecture/observed-implementation
  - architecture/logical-architecture
  - architecture/candidate-realisations
---

# Evolutionary Bridge: research synthesis

**Status.** Evidence and recommendations. Nothing here is an architectural
decision; decisions belong to the Architect.
**Pins.** Core `07efe7d464f1`; Wayfinder `47f7d41f4ffb`; Charter `9e5949a23be7`;
Events `86df42496c94`.
**Method.** Five read-only workers, each a separate cloud session with a fresh
context (Fable 5.2, medium effort), reported to the dispatcher; the dispatcher
wrote this synthesis. Labels: **[O]** observation (cited), **[I]** interpretation,
**[H]** hypothesis, **[R]** recommendation. Independent review status is at the end.

## 1. Immediate rc9 concerns

1. **#8149 is confirmed, but narrower than first reported.** [O] The reviewer
   ran the full production flow (create → implement → approve → accept →
   `consolidate`, then `acceptance-verdict`) on `coord` and `lanes_with_coord`
   Missions:
   - **Coordination branch kept (`consolidate --keep-branch --keep-worktree`):**
     the verdict exits 0 with `committed`, but lands on the coordination branch
     only; the target still reads the old result. Silent divergence, confirmed.
   - **Plain `consolidate` (the default):** it deletes the coordination branch
     and flattens `meta.json`, and a later verdict commits correctly on the
     target. The earlier claim that the default flow ends in a
     `CoordinationBranchDeleted` traceback is **refuted**.
   - **Deleted-branch traceback:** reached only when `meta.json` still declares a
     coordination branch that no longer exists (older landed Missions, manual
     deletion, synthetic state). Found from source (`_matrix_write_dir` is called
     outside the only `try`), not run on real state. Its remedy text says
     "meta.json has no merged_at" even when it is present
     (`surface_resolver.py:216-230`).
   - **Missions are never PUBLISHED while the target ref exists:** confirmed at
     runtime (`lifecycle_phase.py:294-300`).
   - **Not exercised:** a target of `main` (the reviewer's fixture targets
     `topic`, same rule), `topology_source: default` Missions, and pre-flatten
     landed Missions.

   [R] Classify a landed Mission by the landing marker, not by the target ref
   being absent. Render the deleted-branch case as a refusal with a correct
   remedy. The first regression test is the `--keep-branch` flow, which fails
   today; the plain default flow passes. Check #4169 and #7991 against the same
   fix. No fix PR exists.
2. **#8098 is real but not integrity.** [O]
   - An upgrade from 3.2.7 reports success and leaves no `charter.yaml`.
   - `accept.py:107-110` tells users to run `upgrade` for a migration that no
     longer exists.

   [R] Correct the text with rc9; any repair command is 4.x work.
3. **#8152 item 2: reproduced, for negative or out-of-range integers.** [O]
   The reviewer ran projects stamped 3.2.7 and 4.0.0rc8 alike:
   - `schema_version: -5`: `upgrade --plan-json` blocks (exit 6,
     `project_corrupt`), `--dry-run` does not block, and `upgrade --yes` exits 0
     and re-stamps the schema as 3. A real preview/apply divergence.
   - `schema_version: abc`: treated as absent everywhere; no divergence.
   - The start-version explanation is refused: results are identical at both
     stamps. Stream D likely used a non-integer value, or `--dry-run` rather than
     `--plan-json`.
   - Fixture limit: an rc9 `init` restamped to 3.2.7, not a real 3.2.7 install.

   PR #8156 types the refusal code only and should not close #8152.
4. **#8051 is an rc9 utility item.** [O] A re-run after a gate-FAIL rollback
   refuses `COORD_LATE_PROJECTION_REFUSED`. Nothing is lost, and
   `consolidate --abort` recovers. [R] Name the workaround in the rc9 notes
   (#8128).
5. **#8096 needs an explicit ruling.** [O] A non-coordination status write can
   commit a log that has lost events: the twin of the #5572 guard. [I] It needs
   an edited or truncated working-tree log, so it is not an rc9 blocker.
6. **Upgrade floor: verified as 3.2.7.** [O] `runner.py:159` (confirmed by the reviewer); documented in
   `docs/migrations/upgrade-floor.md`. No code, doc or PyPI release knows a
   "3.7x". The following hold on disposable fixtures built from real PyPI 3.2.7:
   - supported upgrade from 3.2.7 to rc9;
   - idempotent second run, with an identical tree hash;
   - below-floor refusal with no mutation;
   - an actionable refusal message.

## 2. Post-rc9 improvements (Core)

- **Below-floor migration recorded as done without running (F1).** [O]
  `migrate_lifecycle_envelope` is recorded `success` on every 3.2.7 upgrade by
  ledger adoption, but its `detect()` stays True. A test pins this behaviour
  (`tests/upgrade/test_backfill_ledger.py:176`). The manifest's reason for
  keeping it is defeated: its statement is true, but adoption settles the
  migration anyway, so keeping it achieves nothing (`order_manifest.txt:47`), and rc9 still writes the
  "legacy" row shape. The runner traced #8095 to the same rule.
- **`kitty.env` provisioning (F2).** [O] `3.2.8_provision_kitty_env` is settled
  the same way. The doctor remedy `spec-kitty migrate`
  (`_env_file_doctor.py:257`) runs an unrelated prompt.
- **Floor coverage (F3).** [O] The floor gates only `upgrade`. Standalone
  `migrate` subcommands mutate below-floor projects. Within documented scope, but
  it needs a decision.
- **No decision record or changelog section for the floor.** [O] No ADR records
  the floor, and `CHANGELOG.md` has no 3.2.7 section although users are sent to
  that release.
- **Doc Kitty 0.8.0.** [O][R] PR #8155 is sound: adopt it, do not duplicate it.
  Operator choices:
  - Accept the lockfile now resolving a GitHub tarball without an integrity
    hash, or switch to `git+https`.
  - Accept about 36 MB of PDFs on the required deploy path, or drop the `guides`
    PDF.
  - No local mechanism can retire yet.

## 3. Modularisation: the operator's recollection, tested

[O] Intent is documented:
- epic #391 and missions #612–615, opened 2026-04-13;
- `src/kernel` and the layer rules, 2026-03-30;
- `runtime` and `glossary`, 2026-06-01;
- `mission_runtime`, 2026-06-08;
- `05_ownership_map.md:74-80` admits that only glossary and part of runtime were
  extracted.

The four levels from the reference document, per module:

| Module | Physical | Encapsulation | Coherent responsibility | Extractable |
|---|---|---|---|---|
| kernel | yes | no (40 submodules reached) | weakening (domain types used as cycle-breakers) | yes, with caveats |
| charter | yes | partial (seam mostly bypassed; 231 baseline reaches) | yes | importable alone; contract unfrozen |
| glossary | yes | no | yes | nearly |
| mission_runtime | yes | **yes, gated (all inbound imports via root; 415 in `src`)** | yes | **no: 93 upward imports into `specify_cli` (90 deferred, 3 module-level)** |
| runtime | yes | no | partial | **no: 131 upward imports** (the bare root imports, submodules do not) |

[O] Counterexamples:
- **One import cycle.** At subpackage level, `mission_runtime`, `runtime` and
  about 57 `specify_cli` subpackages form one strongly connected component.
- **Upward edges are ledgered exceptions.** Their inversion epic, #2173, is
  closed with the edges present.
- **Two private hubs.** `specify_cli.missions._read_path_resolver` (201 external
  imports) and `core.paths` (341) are the real shared kernel of mission
  resolution.
- **Kernel's wheel would not install.** Its dormant `pyproject.toml` declares
  `dependencies = []`, yet kernel imports ruamel, platformdirs and re2.

[I] The recollection is half right. Deliberate physical modularisation happened;
actual extractability holds for kernel and charter only.

[R]
- **Retain** the enforced, true gates: kernel zero-first-party, charter
  no-`specify_cli`, the `mission_runtime` root-only rule, the `kernel.git` and
  `kernel.clock` owners.
- **Stop describing** runtime and mission_runtime as layers below `specify_cli`,
  or explicitly reopen the port work.
- **Fix or retire** `src/kernel/pyproject.toml`.
- **No new extraction.**

## 4. Domain correspondence: evidence challenging Wayfinder

1. **Transition legality exists in three copies.** [O]
   - Core names the `WPState` objects in `wp_state.py` the "SOLE authority" (`transitions.py:3-7`).
   - The Events Python mirror is pinned at an old Core commit and disclaims authority ("a read-side mirror", `status.py:599-604`).
   - The Events Java port of Core's checks names itself "the lane authority" at the write boundary (`RowRules.java:17`).
   - Core consults the Events validator in one place: whether a backward edge is legal without force (`tasks_transition_core.py:253-293`, #3307).
   - Events' accepted ADR-0002 says "Consumers, core included, adapt", about the events domain generally, not lane legality.

   [I] Three copies with one stale pin and one point of deference, not yet a shown disagreement: no edge-table diff was made. It sits uneasily with ADR-0006 §1.
2. **The write service moves domain rules.** [O] Core ADR 2026-10-22-1 D-3 says
   the CLI owns the decision, yet the service validates against the lane machine.
   [R] Record "who holds transition legality" as one open allocation.
3. **Events' technical contract is described; its semantic contract is not.**
   [O] Envelope 3.0.0, parity and upcast fixtures. [R] Make
   `logical-architecture.md` say which contract is missing.
4. **Charter encodes Core's workflow vocabulary.** [O] `BuiltinGuard.java:8-25`
   enumerates guard ids named after Core's lane predicates, which a client
   implements. Resolution is keyed by mission type and action.
5. **Prompt rendering is not in Charter.** [O] "The charter serves it and does
   not render" (`EffectiveStepPrompt.yaml:5-8`). [R] Correct
   `candidate-realisations.md`.
6. **Integration relocates more than it removes.** [I] At today's contract it
   would remove at most about 40% of Core's ~107K lines of governance code
   (offering and read resolution), add a daemon dependency, and remove offline
   use. Interview, synthesizer, compiler, renderers, ledger and glossary runtime
   (60K+) have no Charter counterpart. Estimates are from module docstrings, not
   the call graph, and should not carry weight in §5 step 6.

[O] Consumer guarantees:
- **Strongest:** the Events contracts (fail-closed, conformance fixtures, bounded
  pin).
- **Meaningful but uncommitted:** the Charter OpenAPI (`0.2.0-SNAPSHOT`).
- **None today:** `charter.offering.api` ("not a runtime door") and the
  `status/adapters.py` seam (no handler registered in open Core).

[O] Competing mechanisms:
- four activation homes in Core, plus Charter's fifth;
- five pack-path resolvers;
- four profile-selection paths;
- status held in three stores: log, `status.json`, frontmatter mirror.

[O] Existing successes:
- the status fold is single-sourced from Events (a real removal);
- `build_charter_context` is one function used by all four callers;
- one status read door.

## 5. 5.0 evolutionary opportunities (smallest steps; none before rc9)

1. Correct Wayfinder items 3 and 5; record items 1 and 2 as one open allocation.
   Owner: Curator and Architect.
2. Write the governance fingerprint on Mission status rows. This answers "what
   applied" with no service.
3. Declare `build_charter_context` as Core's port and drain the 231 activation
   reaches.
4. First diff the three edge tables; then use one source for the transition edge table across Core and Events; the
   others are generated or parity-tested at the current pin. Depends on step 1.
5. Charter: a stateless resolve and a context input not shaped as mission type
   and action ([a designation]).
6. Only after steps 3 and 5: route offering reads and delete the matching Core
   modules in the same increment.
7. If the runtime packages should stand alone: move `_read_path_resolver` and the
   `core.paths` subset down. [H] Removes most of the 93 edges; 90 are already function-local imports, so the 3 module-level ones are the cost.

## 6. Legacy ownership (stream E)

[O] No live Legacy owner remains.
- **Release preparation:** #8128 (rc9 notes, B10) is a draft that waits for an
  approved baseline. Its producing session is not visible.
- **Core landing:** #8156, #8155 and #8150 are ready and green. #8157 and #8158
  belong to an apparently active decalcification session that is not the lab's.
  Fork PRs #8115 and #7975 await workflow approval.
- **Charter:** 23 PRs are open and only #741 has a landing pass. Two scheduled
  tasks of the archived Charter lander remain enabled (merge-capable watch tick
  at 2026-12-13 21:30Z; mutation check at 2026-12-14 05:00Z).
- **Main CI:** nightly #140 on `f9389039` passed. Push checks on `07efe7d4` pass;
  there is no nightly on it yet. Three old-run aggregate failures are not
  diagnosed.

## 7. Decisions for the Architect

1. Ownership of the #8149 fix and of release preparation (#8128) under the
   successor to the Architect's delegate.
2. Charter lander scheduled tasks: disable (recommended) or keep.
3. Upgrade floor: whether "3.7x" was a slip for 3.2.7; whether the floor should
   also gate `migrate` subcommands (F3); whether an ADR should record it.
4. F1: whether `migrate_lifecycle_envelope` is meant to run on 3.2.7 projects.
5. #8096 ruling; #8152 item 2 fixture.
6. #8155: lockfile integrity posture and PDF weight.
7. Whether Wayfinder corrections and the open allocation in §5 step 1 go to the
   Architect now.

## 8. Limitations

- **Workflow fixtures were synthetic.** No full `consolidate` run was used for
  #8149, and the two-hop path from a pre-3.2.7 project was not exercised.
- **Shallow history.** Clones had 50 commits, so history came from the GitHub
  API and ADRs.
- **Stream A could not attach Wayfinder.** Its findings were not de-duplicated
  against earlier research by the worker. They are consistent in direction with
  the Untangled Kitty and Hidden Treasure records, but the dispatcher has not
  checked them claim by claim.
- **Size estimates are approximate.** Governance removal sizes come from module
  docstrings. Hosted consumers were not inspected.
- **Independent review** (a separate fresh-context session): materially sound on source; corrections above applied. The reviewer's CLI setup was refused by its permission layer, so it ran no fixtures: in a later addendum it ran the full flow for §1.1 and fixtures for §1.3, which corrected both; the §1.6 floor behaviours and F1 on real 3.2.7 data remain worker-run only. Not checked by the reviewer: §1.2, §1.4, §1.5, Doc Kitty, §4 items 2, 3, 6, §6.
