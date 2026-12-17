---
okf_version: "0.2"
title: "Operation Loose Ends: consequences of retiring the tracker integration, and a bounded retirement proposal"
description: "Consequences of retiring the tracker integration for projects and their data, and a bounded retirement proposal (Option B). Advice, not a decision."
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Context
kind: Explanation
tags: [research, tracker, retirement, loose-ends]
related:
  - research
  - research/operation-loose-ends-2026-12
  - research/operation-loose-ends-2026-12/inventory
  - research/operation-loose-ends-2026-12/history-and-uncertainties
  - adr/0007-core-executes-work-and-consumes-established-governance
---

# Retirement consequences and a bounded proposal

*Research advice, 17 December 2026. Not a decision. Nothing here has been
done: Core was read, not changed. The proposal is ready to execute **if
the Captain authorises it**; until then it is a proposal. Paths are in
Core at [`7e57587`][core].*

## The choice

The Captain named two options. Their cost and benefit, as far as the
evidence goes:

| | A. Vendor the used subset | B. Remove now, design later |
|---|---|---|
| What stays | About 14 package modules (about 2,800 lines) copied into Core, plus Core's 2,600 lines and their tests | Nothing; the knowledge is kept in this research record and the [preserved artefact](./preserved-artifact.md) |
| Who it serves | Users syncing Beads or FP through Spec Kitty. None found outside the maintainers and an earlier agent programme ([history](./history-and-uncertainties.md#relationship-to-the-retired-agent-programme)) | Nobody loses a capability anyone is known to use |
| What it costs | Maintaining a sync engine whose engine path Core's own tests never exercise unmocked ([inventory](./inventory.md#guarantees)); a hosted-era design with no hosted half | One pull request; an upgrade note |
| Fit with the direction | Keeps "the machinery by default", which the commission asks not to do | Leaves interoperability to a design session ([scenarios](./scenarios-and-questions.md)) |

**Advice.** Option B. The used surface is a residue of a hosted product,
its realised guarantees protect a workflow nobody is known to run, and
the scenarios that are actually wanted mostly need far less
([scenarios](./scenarios-and-questions.md#four-kinds-of-interaction-not-one)).
Beads users keep `bd` itself.

## Consequences for existing projects

### Project configuration: the `tracker:` block

**Evidence.** A bound project has, in its committed `.kittify/config.yaml`:
`tracker: {provider, workspace, ownership: {mode, field_owners}, egress}`
and possibly hosted-era keys that Core already ignores
(`tracker/config.py:127-361`). Apart from the tracker itself, one reader
remains: the legacy charter-layout detector looks for `tracker.doctrine`
(`migration/legacy_charter_layout.py:79-164`).

**Recommended treatment.** Leave the block where it is. Core stops
reading it except for the legacy-layout detector, which keeps working.
No migration rewrites a user's committed configuration. The upgrade note
says the block is inert and may be deleted.

### The local cache

**Evidence.** One SQLite file per binding at
`<Spec Kitty home>/trackers/<hash>.db`, holding cached issues, pull
checkpoints and Work Package mappings (`tracker/store.py:15-326`). Created
with the default umask. `unbind` does not remove it.

**Recommended treatment.** Leave it. It is a derivable cache, but the
mappings are the user's own record of which Work Package matched which
external item. The upgrade note names the directory and says it can be
deleted, or read with any SQLite tool. No code deletes it.

### Credentials

**Evidence.** `<Spec Kitty home>/credentials` (POSIX) or
`<Spec Kitty home>/tracker/credentials` (Windows), TOML, mode 0600
(`tracker/credentials.py:26-175`). For Beads and FP it holds `command`,
`cwd` and `actor`, not secrets. **Inference:** the POSIX path is the
historical `~/.spec-kitty/credentials`, which the removed hosted
authentication also used, so an older installation's file may still hold
hosted-era tokens.

**Recommended treatment.** Do not read, rewrite or delete it. The upgrade
note names the path, says Spec Kitty no longer reads it, and advises
deleting it if it holds tokens for services no longer in use.

### The recorded egress decision

**Evidence.** `tracker.egress` lives inside the block and governs only
the tracker's own sync (`tracker/egress_verdict.py`). **Treatment:** it
retires with the block. No other egress path reads it.

### Mission-origin staging

**Evidence.** No code writes `.kittify/pending-origin.yaml`; if one is
present, Core refuses to create a Mission
([history](./history-and-uncertainties.md#the-origin-seam)).
**Recommended treatment.** Retire the seam with the tracker (below). A
leftover file is then ignored, which is what the refusal already asks the
user to make happen. The built-in `specify` prompt's `rm -f` line is
harmless and lives upstream in the packs repository.

### Historical records

**Evidence and treatment.**

- **Shipped migrations stay as they are.**
  `m_4_0_0rc6_charter_pack_cutover` renames `tracker.doctrine` to
  `tracker.ownership` in a project's configuration (`:104-113,732`). It
  touches only the configuration file and needs no tracker code. No
  migration reads the cache or the credentials.
- **Decision records.** Six of the seven tracker records are already
  Superseded. The one still in force, 2026-02-27-2 (host-owned
  persistence), would lose its subject: mark it Superseded by the record
  of the retirement. 2026-02-11-5 stays *Proposed* as history; a note
  says its subject was retired.
- **Docs that describe the surface** are removed or reduced to a pointer:
  `docs/api/cli-commands.md` (tracker section),
  `docs/migrations/tracker-egress-refusal.md` (kept as a historical
  record, with a note; it is already inaccurate, see
  [inventory](./inventory.md#guarantees)), and the passing mentions in
  `isolated-dev-environments.md`, `testing-taxonomy.md`,
  `spec-kitty-cli-runtime.md` and `docs-retrieval-index.yaml`.

## Bounded retirement proposal (Option B)

**Scope: remove the tracker command group, module and dependency. Nothing
else.** Not in scope: Work Package `tracker_refs` / `--tracker-ref`
(unrelated, a free-form reference field), the `spk-team-tracker` retired
skill entry, and anything else that uses the word "tracker" for something
different (listed in the [inventory sources](#sources)).

### Changes

| Area | Change |
|---|---|
| Command | Delete `src/specify_cli/cli/commands/tracker.py`; drop its registration (`cli/commands/__init__.py:405-408,576`) |
| Module | Delete `src/specify_cli/tracker/` (nine files) |
| Origin seam | Delete the side-effect import (`cli/commands/agent/mission_create.py:1062-1069`), the registry and refusal in `core/adapters.py`, its exports (`core/__init__.py:5-6,38-39`) and its call (`core/mission_creation_commit.py:314-335`) |
| Paths | Drop `tracker_dir` (`paths/windows_paths.py:44-45,104`) unless another reader appears |
| Dependency | Remove `spec-kitty-tracker` from `pyproject.toml:70-81`; regenerate `uv.lock`; remove its entry from `.kittify/release/shared-package-compatibility.json:13-20`; drop the ruff-format, mypy-quarantine and mutmut entries (`pyproject.toml:721-726,849,1152,1212,2316,2341-2343,2484`) |
| CI | Remove the tracker paths from `ci-router.yml` (`:550,617,624,722`), `ci-nightly.yml:819`, `ci-windows.yml:55` and `.github/ci-module-registry.yml` (`:492-537,810-824,1266,1341,1558`) |
| Tests | Delete `tests/tracker/`, `tests/contract/spec_kitty_tracker_consumer/`, `tests/agent/cli/commands/test_tracker.py`, `tests/architectural/test_tracker_egress_guards_3108.py`, `tests/docs/test_tracker_egress_upgrade_note_3108.py`; update the architectural lists that name the module (`test_integration_boundary.py:95`, `test_shared_package_boundary.py:78-87`, `test_events_tracker_public_imports.py`, `test_cli_commands_routing.py:54`, `tests/cli/test_lazy_command_module_imports.py:124`, `tests/core/test_adapters.py`) |
| Guard | None. *Revised 17 December 2026:* an earlier draft proposed adding the tracker to the retired-subsystem gate. That is a compensating mechanism with no guarantee behind it, and Core retired such guards for another surface the same day (#8325). The dispatcher withdrew it, and the executed retirement adds no guard |
| Docs | As under [historical records](#historical-records); a changelog fragment in `docs/changelog/unreleased/` with the upgrade note on data |
| Decision record | A short Core record of the retirement, superseding 2026-02-27-2 |

Size, from the existing investigation: about 2,600 lines of module, 441
of command and about 3,100 of tests.

### Sequence and verification

1. One pull request, opened as a draft. The origin seam can go first in
   its own pull request if a smaller first step is preferred: it has no
   producer or consumer and does not depend on the tracker decision.
2. Verify with Core's own policy: `make test-fast`; the architectural
   gates the change implicates (`test_no_retired_subsystems.py`,
   `test_shared_package_boundary.py`, `test_integration_boundary.py`,
   `test_pyproject_shape.py`); `tests/core/` and
   `tests/specify_cli/core/` for the seam; `ruff check`,
   `ruff format --check`, `mypy` on touched files.
3. By hand: `spec-kitty tracker` reports an unknown command;
   `agent mission create` succeeds in a project with a leftover
   `.kittify/pending-origin.yaml` and a `tracker:` block.
4. The Clean Sweep and Saving Grace operations are editing Core; the
   pull request is coordinated with them through the dispatcher.

### Inputs from Operation Open Channel, checked

Three observations offered by Operation Open Channel through the
dispatcher, each checked against source at [`7e57587`][core]:

| Observation | Finding | Effect on the proposal |
|---|---|---|
| Beads now stores its data in Dolt; `issues.jsonl` is only an export | **Not confirmed as a defect.** The package's Beads connector shells out to the `bd` command (`--json list`, `show`, `create`, `update`, `dep add`, `comments add`) and reads no storage file (package `connectors/beads.py`). The gateway's flag list already includes the Dolt-era `--dolt-auto-commit` (`tracker/gateway.py:173`). What stays unverified is whether a current `bd` still emits the JSON shapes the connector validates strictly: no Core test runs a real `bd` ([inventory](./inventory.md#guarantees)) | None. It is one more unverified path, not a new reason |
| Hosted-era text remains: the factory docstring, a reference to a missing `saas_client.py`, a SaaS flag in agent material | The factory docstring (`tracker/factory.py:1-5`) and the `saas_client.py` reference (`tracker/local_service.py:73`) are inside the module and go with it. The flag (`SPEC_KITTY_ENABLE_SAAS_SYNC`) appears in the `spec-kitty-mission-review` skill (`src/charter/offering/skills/spec-kitty-mission-review/SKILL.md:533-537`) about the retired sync scenario, not the tracker | Already in scope (module deletion); the skill text is outside it |
| `issue_matrix.py` hard-codes the repository slug `spec-kitty/spec-kitty` | Confirmed (`src/specify_cli/tasks/issue_matrix.py:189`, `_CANONICAL_REPO_SLUG`, with `priivacy-ai/spec-kitty` as a legacy slug); the repository is now `open-kitty/spec-kitty`. Unrelated to the tracker | Recorded as a finding only; outside the proposal |

### What the proposal does not decide

Whether a future capability exists, what shape it takes, and whether any
of the recovered semantics return: those are for the design session
([questions](./scenarios-and-questions.md#questions-for-a-later-design-session)).

## Sources

- Core at [`7e57587`][core], read by this operation's Core sub-reader,
  with line numbers as given above.
- The other "tracker" uses that are not this subsystem: Work Package
  `tracker_refs` (`tasks_map_requirements.py`, `dossier/hasher.py:195`),
  `skills/retired.py:24`, `lanes/compute.py:308`, Rich progress trackers
  in `accept`, `implement` and `init`.

[core]: https://github.com/open-kitty/spec-kitty/tree/7e5758778cf831b7a218c6a55375a527bf4a8a65
