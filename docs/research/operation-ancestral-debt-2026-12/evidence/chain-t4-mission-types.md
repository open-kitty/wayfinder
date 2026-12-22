---
okf_version: "0.2"
title: "Operation Ancestral Debt, evidence: chain T4: Mission Types"
description: "The delegate's report on the bundled Mission Types and the configurable surface around them, October 2025 to December 2026. Evidence, kept as returned."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, ancestral-debt, core, mission-types, configurability]
related:
  - research/operation-ancestral-debt-2026-12
  - research/operation-ancestral-debt-2026-12/chains
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the
> Operation Ancestral Debt research session on the bundled Mission Types and their configurability, 22 December 2026. Its
> text is unchanged; only the front matter and this note are added. The
> delegate was started by the session's lead with a written
> [brief](./brief.md). It shares the lead's harness, model family and brief,
> not its context or its conclusions. It is not independent corroboration,
> and nothing in it is decided.
>
> Paths that begin `/tmp/claude-0/s/180076782443/scratchpad/` are the
> research session's scratch space, which no longer exists. `/home/user/…`
> paths are the session's local clones of the public repositories. What the
> session checked and condensed from this report is on the
> [chains](../chains.md) page; where the two differ, this report is the
> delegate's and the page is the session's.
>
> Passages labelled as proposed remediation are the delegate's hindsight.
> They are not proposals of this research, and none is a rule. Some
> figures here were corrected by the later [reviews](./reviews.md); the
> pages carry the corrected ones.

# Chain T4 — bundled Mission Types and the "configurability" surface

*Operation Ancestral Debt, chain tracer report. Read-only. Written 2026-12-22 (UTC).*

## 1. Scope and method

**Subject.** The history, up to their removal by Operation Saving Grace (Core PR #8393, base
`eacde182`, tip `e7ad884e`), of the bundled Mission Types (software-dev, research,
documentation, later plan) and of the surfaces that promised they were configurable:
`mission.yaml` and its loader, the template override tiers, the custom mission loader,
step contracts, composable workflows, the mission-type profile resolver and the bundled
templates. The question is how a system presented as configurable came to hold its
incumbent methodology (specify → plan → tasks → implement → review → merge) as semantics in
code.

**Boundary.** Execution machinery that survives at `e7ad884e` (`runtime/next`,
`mission_definition`, status/lanes, the provider seam) belongs to a parallel session. Where
a removed mechanism left a surviving residue, the path is in section 9 and is not analysed.

**Read.** Core history with `git log`, `git show <rev>:<path>`, `git grep <rev>`,
`git log -S`, `git diff -M` at `v0.6.0`, `v0.11.0`, `v2.0.0`, `v3.0.0`, `v3.1.0`, `v3.2.0`,
`v4.0.0rc1`, `v4.0.0rc9`, `eacde182`, `e7ad884e` and at the commits named below; fifteen
Mission specifications under `kitty-specs/` (heads and requirement tables, not whole
files); Core ADR `2026-07-14-2`; Open Packs history and working tree at `c29d6da`; Charter
service history (log only); thirteen Core issues through the GitHub API (title, dates, body
head; saved under `/tmp/claude-0/s/180076782443/scratchpad/gh/`); Wayfinder `a2c93a2`
(CG-PAT-012, CG-MEC-001/002/005/017/018, Keystone D8 in
`docs/architecture/domain/operational-coordination.md`, the recovery record).

**Not read.** No test was run and nothing was built. Mission plans, task files and review
cycles were not read except where quoted. Issue comment threads were not read. About
thirty Mission records concern this chain; fifteen were read, at the level of their
stated problem, and their implementations were sampled, not audited. Core's own recovery assessment of 28 November
(`docs/reports/architecture-recovery-assessment/2026-11-28/mechanisms/M2.md`) was not read.
Commit identities are recorded metadata; nothing here says who designed or approved a
change unless a record says so, and then by role.

**Labels.** [Observed] seen in a repository or the API. [Historical record] what a record
of the time says. [Candidate explanation] inference, with what would refute it.
[Decision] only with the record. [Proposed remediation] alternatives.

## 2. Dated chronology

| Date | Commit / record | What changed | Size |
|---|---|---|---|
| 2025-10-29 | `bc9ceed9fb` spec `kitty-specs/001-mission-system-architecture/spec.md` | Need stated: "support multiple domains (software development, research, writing, SEO audits, etc.)". Promise: "Adding a new mission requires only creating a new directory, no core code changes"; "Switching missions changes behavior without code changes" | 664 lines |
| 2025-10-29 | `3428436757` "Implement mission system foundation" | `.kittify/missions/{software-dev,research}/`, `mission.yaml` (workflow phases, artifacts, paths, validation, MCP tools), `src/specify_cli/mission.py` | 21 files, +3,058; `mission.py` 343 |
| 2025-11-16 | `kitty-specs/005-refactor-mission-system` (v0.6.0) | Pydantic schema for `mission.yaml`; research "production-ready"; `mission switch` | `mission.py` 520 |
| 2025-12-15 | `2a4eeb406d`, `60bc3bd1c6` (v0.8.0) | Mission becomes per-feature (`meta.json`), not per-project; `switch` deprecated | |
| 2026-01-12/13 | `c2c6cb1e49` … `cf8bbdd73b` (`012-documentation-mission`) | Documentation type added: `mission.yaml`, templates, `doc_generators.py` (621 lines), `doc_state.py` with the first id-keyed branch | |
| 2026-01-25 | `e74320cc83`, Core ADR `2026-01-25-7` | Research deliverables path: `get_deliverables_path`, `if mission == "research"` | 10 files, +1,429 |
| 2026-02-09 | `7d55911620` (`036-kittify-runtime-centralization`) | `runtime/resolver.py`: tiers override > legacy > global > package; `spec-kitty migrate` moves "customized" files to `.kittify/overrides/` | |
| 2026-02-09 | `b549e8c463` (`037-mission-dsl-foundation`) | "mission-DSL v1": states, transitions, guards in YAML, `transitions` library, `mission_v1/` | |
| 2026-02-17/18 | `767ca9131c`, `5309e264e8` | `spec-kitty next`, `runtime_bridge.py`, `mission-runtime.yaml` (step DAG), "7-tier precedence" | bridge 736 lines |
| 2026-02-22 | `e4adfd7c8f` "deferred doctrine framework track" | Second tree `src/doctrine/missions/` (63 files at v2.0.0) beside `src/specify_cli/missions/` (67) | |
| 2026-02-22 | `7605f1577b` (`041-enable-plan-mission-runtime-support`) | Fourth type, `plan` | |
| 2026-04-04 | `623057f978`; `76629ad8b1` (#241) | `doctrine/mission_step_contracts/` (4 shipped contracts, no runtime consumer at v3.1.0); `mission` command renamed `mission-type` | |
| 2026-04-24/27 | `607a39d1ab` (#778), `16c29cce28` (#503), `e056f39870` (#505), `5828ac4783`, `0ccd9055cb` (#502) | "Phase 6": `StepContractExecutor`; software-dev, research, documentation rewritten as "composition"; local custom mission loader | |
| 2026-04-29 | `409f74e6b9` | `missions/_substantive.py`, `is_substantive` | |
| 2026-05-19 | `fa80fa0f96` (four Missions squashed) | `charter/mission_type_profiles.py` (370 lines); composable workflows (`*.workflow.yaml`, `workflow_id`); `test_workflow_software_dev_default_is_byte_stable.py` | 1,289 files |
| 2026-07-14/17 | Core ADR `2026-07-14-2` (Accepted); `b23a1c55ae` (#883) | "two parallel trees and three competing governance surfaces"; `resolve_mission_type_context` as the one resolver; `specify_cli/missions` "should eventually be deleted" | profiles 894 |
| 2026-08-05 | `8462468daa` | Mission data moved `src/doctrine/missions` → `packs/built-in/missions` (Core) | 287 files |
| 2026-08-17 | `4f4b6187bb` (#3386) | Guard registry: four per-type guard functions keyed by id | |
| 2026-09-01/05 | issues #3830, #3831, #3832; `kitty-specs/custom-mission-type-second-class-citizens-01M1FQXD` | First recorded end-to-end use of a non-built-in type (`qa`): three defects, "one theme" | |
| 2026-09-07 | `2f4659c2b5` | mission-DSL v1 runtime "retired in full" | |
| 2026-09-21 | `7a9c35728c`, `460397d664` (`mission-type-canonical-source-01M302V9`) | Planned retirement of `Mission`/`MissionConfig` re-scoped to "extend, not retire" | `mission.py` 845 → 935 |
| 2026-10-09 | `b22e41e586` | `test_pack_mission_config_parity.py`: pack `mission.yaml` must be byte-equal to the `src` copy | |
| 2026-10-13 | `c0f455d068`, `30a183935e` (#3546) | Research requirement kinds DR/AR/QR keyed on `mission_type == "research"` | |
| 2026-10-14 | Open Packs `ab21a1b` "seed the Spec Kitty built-in pack from core" | Mission Types now also in Open Packs | |
| 2026-10-19 | `3f6ef61fc3` (#6451) | Core fetches `packs/built-in` from Open Packs at a pinned commit; `packs/built-in/missions` leaves Core's tree | |
| 2026-10-23 | `8bf146f703` (#5280) | Stale template forks: corrective migration with 69 SHA-256 fingerprints; 19 files "frozen in place" | |
| 2026-10-31, 11-11 | Open Packs `86d9284`, `91b603f` | Mission Types re-authored ("one mission-type file per type"), then split into `foundation`, `writing` | |
| 2026-11-01 | `a4bce597e3` (#6327) | `BUILTIN_TYPE_CAPABILITIES` table | |
| 2026-11-29 | `2546218ac1`, `df8a04b5bb` | Research and documentation labelled experimental (Operator ruling R3) | |
| 2026-12-16 | Wayfinder ADR-0007 (Accepted) | "Mission Types are not intrinsically Core's responsibility" | |
| 2026-12-20/21 | Keystone D8 (Decided direction) | Core "must not infer undertaking semantics from hard-coded Mission Type, step or state identifiers" | |
| 2026-12-21 | `e7ad884e` (Saving Grace) | Removal: see section 3 | |

## 3. What was removed here (verified)

[Observed] `git diff --stat -M eacde182 e7ad884e -- <path>`:

| Path | Files before → after | Deletions |
|---|---|---|
| `src/specify_cli/missions/` | 37 → 13 | 3,308 (25 files changed) |
| `src/charter/offering/missions/` | 14 → 0 | 3,499 |
| `src/charter/activation/mission_type_profiles.py` | 1 → 0 | 1,626 |
| `src/specify_cli/mission_loader/` | 7 → 2 | 1,349 |
| `src/specify_cli/mission_step_contracts/` | 3 → 0 | 886 |
| `tests/specify_cli/mission_step_contracts/` | 11 → 0 | 3,883 |
| `src/specify_cli/mission.py` | 935 lines → 255 | 692 |
| `src/charter/offering/templates/` | 61 → 0 | 4,041 with path-limited rename detection (the brief's 3,634 was not reproduced; the difference is probably renames into `src/specify_cli/assets/templates`, which a path-limited diff counts as deletions) |

The 53 scaffold templates went in `9ce5741594` [Historical record]: "retire templates without
a legitimate Core consumer … init's full copy into .kittify/templates/ was their only
'use'; nothing read them there." The override tier went under ruling (b) of 20 December
[Decision, Operator/Architect, as recorded in
`kitty-specs/core-consumes-only-01MA3P9W/spec.md:383` at `e7ad884e`]: "Approve retirement
of the incumbent Core template override tier. Preserve user-authored material without
maintaining the historical override and precedence machinery … Do not introduce a
replacement override mechanism within Saving Grace."

## 4. Measurement: how much was keyed on a type id or a step name

[Observed] Script `/tmp/claude-0/s/180076782443/scratchpad/t4_measure2.sh <rev>`. Population:
`src/**/*.py`, excluding tests kept under `src` and `upgrade/migrations`. These are text
proxies, not a semantic census; `"research"` and `"documentation"` are also ordinary words
(a step id, a directory name), so the "any id literal" column overcounts and the
"id comparison" column is the firmer one. It still undercounts: table keys such as
`_GUARD_TABLES` and `in (...)` tests are not comparisons.

| Revision (date) | Python files | `software-dev` literal or constant: occurrences / files | Any of the three id literals: occ. / files | Comparison (`==`, `!=`) against a type id: occ. / files | Comparison against a software-dev step name: occ. / files | `(type, step)` tuple keys |
|---|---|---|---|---|---|---|
| v0.6.0 (2025-11-16) | 52 | 16 / 6 | 20 / 7 | 0 / 0 | 0 / 0 | 0 |
| v0.11.0 (2026-01-16) | 83 | 20 / 6 | 33 / 11 | 2 / 1 | 3 / 2 | 0 |
| v2.0.0 (2026-02-24) | 230 | 58 / 22 | 92 / 31 | 12 / 6 | 18 / 5 | 0 |
| v3.0.0 (2026-03-30) | 287 | 57 / 23 | 98 / 33 | 12 / 6 | 21 / 6 | 0 |
| v3.2.0 (2026-06-16) | 907 | 139 / 55 | 223 / 63 | 19 / 9 | 39 / 13 | 21 |
| v4.0.0rc1 (2026-09-13) | 1,141 | 143 / 56 | 201 / 63 | 19 / 14 | 41 / 16 | 21 |
| v4.0.0rc9 (2026-12-16) | 1,335 | 189 / 70 | 255 / 75 | 29 / 16 | 61 / 23 | 27 |
| `eacde182` (2026-12-21) | 1,329 | 190 / 70 | 256 / 75 | 29 / 16 | 61 / 23 | 27 |
| `e7ad884e` (after) | 930 | 87 / 33 | 118 / 45 | 19 / 12 | 51 / 21 | 2 |

Three readings of the table, each [Observed] unless marked:

1. No sampled release shows the id-comparison count falling before Saving Grace. It rose
   from 19 to 29 between rc1 and rc9, a period in which six further Missions of this
   chain were delivered, at least one aimed expressly at the literals (#6315, "Converge
   remaining software-dev-literal lifecycle/rigour gates"). The increase came from
   `requirement_mapping/grammar.py` (+5, research requirement kinds, 2026-10-13) and
   `runtime_bridge*.py` (+5, `d72fccb72a` and `b343743927` of 2026-11-12, `a4f9e17416` of
   2026-12-17).
2. At `e7ad884e` the 19 remaining id comparisons are all against `research` or
   `documentation`; none is against `software-dev`. The incumbent's own branches went;
   the accommodations for the minority types stayed, each now commented "Transitional
   limitation (4.0.0)". The two oldest families among them date from January 2026
   (`doc_state.py`, 2026-01-12/13; research deliverables, 2026-01-25).
3. Step-name comparisons fell little (61 → 51). That is the parallel session's subject;
   it is consistent with Crossroads' reading that Saving Grace "changed the key, not the
   arrangement".

**Test estate** [Observed]: Python test files naming `software-dev`: 13 of 83 (v0.11.0),
63 of 313 (v2.0.0), 354 of 1,728 (v3.2.0), 665 of 3,004 (rc1), 1,053 of 4,757
(`eacde182`, 22%), 643 of 3,647 (`e7ad884e`). Files with a quoted `"research"` at
`eacde182`: 189; `"documentation"`: 113.

**Use in Core's own repository** [Observed] at `eacde182`, 866 `kitty-specs/*/meta.json`:
software-dev 844, research 12, documentation 8, plan 2. No other type id occurs. No
Mission sets `workflow_id` or `template_set`. At least six of the twelve `research`
labels (Missions 002–008) were written by an upgrade on 2026-03-11 (`f2a82bec50`,
"kitty-specs metadata refresh"); the original `meta.json` of Mission 005 (`a020234704`)
carries no mission key. Whether those Missions were run as research is not established.

### 4.1 Branch sites at `eacde182`: what code decided by id

Each quotation is `git show eacde182:<path>`.

1. **Tier order depends on the type** (since `16c29cce28`, 2026-04-25) — `src/runtime/next/runtime_bridge_io.py:677`:
   `tiers = project_tiers + [builtin_tier, global_tier] if mission_type == MISSION_TYPE_SOFTWARE_DEV else project_tiers + [global_tier, builtin_tier]`.
   Docstring: "Stale user-global mission packs from earlier installs must not reintroduce
   the legacy tasks_* DAG". The definition language had no way to say "this definition
   supersedes older copies of itself"; the code said it for one id.
2. **Per-type guard functions** — `src/runtime/next/runtime_bridge_cores.py:859`:
   `_GUARD_TABLES = {"research": _evaluate_research_guards, "documentation": _evaluate_documentation_guards, "software-dev": _evaluate_software_dev_guards, "plan": _evaluate_plan_guards}`,
   each an `if step_id == "specify" … "plan" … ("implement", "review")` chain. Which
   artefact a step must leave, and that `implement` and `review` iterate over work
   packages, were Python, not definition.
3. **Board override** — `runtime_bridge.py:814`: `if inputs.mission_type != MISSION_TYPE_SOFTWARE_DEV: return None`;
   `:1126` "Every other family keeps the #5310 first-contact rule byte-identical".
4. **Work-package mode** — `runtime_bridge_composition.py:509`:
   `if action in ("implement", "review") and (mission == "software-dev" or snapshot.wp_driven)`,
   with the comment "WP-driven = the built-in software-dev or any family whose runtime DAG
   declares `implement`".
5. **Profile per step** — `mission_step_contracts/profile_defaults.py`:
   `_ACTION_PROFILE_DEFAULTS` with 21 `(type, step)` keys and the comment "this table is
   for built-in missions ONLY … expanding this table for arbitrary custom missions is
   forbidden."
6. **Capabilities** — `charter/offering/missions/capabilities.py`:
   `BUILTIN_TYPE_CAPABILITIES = {"software-dev": {"code_producing": True, …}, "research": …, "documentation": …, "plan": …}`;
   "The built-in `code_producing` value comes from this Python table (no shipped
   descriptor declares it)".
7. **Substantive spec and plan** — `missions/_substantive.py:954`
   `if mission_type == "research": return _has_substantive_research_spec(body)`, else an
   FR-row check; `:543` `_PLAN_FIELD_DECLARATIONS` with four type keys.
8. **Requirement kinds** — `requirement_mapping/grammar.py:83`:
   `return kinds | frozenset(_RESEARCH_KINDS) if mission_type == "research" else kinds`.
9. **Deliverables and messages** — `mission.py:699` (default `docs/research/{slug}/` only
   for the id `research`); `tasks_parsing_validation.py:423` (commit-message template
   `research(...)` or `docs(...)`); `mission_create.py:849` ("Documentation state
   initialized in meta.json").

## 5. The eight questions

### Q1. What need or constraint originally motivated it?

[Historical record] Spec 001 (2025-10-29, `bc9ceed9fb`): "A user wants to start a new
research project using Spec Kitty's structured workflow, but the current system only
supports software development." The commit message: "enables Spec Kitty to expand beyond
software development while keeping the powerful structured workflow that makes it
effective." A second, equal-priority need in the same spec: "the existing functionality
to continue working exactly as it does today … Backwards compatibility is critical."

[Observed] Both needs are in the first record, and they pull in different directions:
one asks for other methodologies, the other fixes the incumbent as the reference
behaviour. The spec's own research story keeps the software commands: research is reached
through `/spec-kitty.specify`, `/spec-kitty.plan`, `/spec-kitty.review`,
`/spec-kitty.accept` with different templates. By spec 005 (2025-11-16) the research
"Independent Test" is "a complete research workflow (specify → plan → tasks → implement →
review → accept → merge)".

Later needs, each from a record: documentation, from the Operator's own request to
"dogfood this to rewrite spec kitty docs themselves" (spec 012, 2026-01-12); less upgrade
friction, "the #1 user pain point" (spec 036, 2026-02-09), which produced the tiers; a
user's process that did not fit (#682, 2026-04-18: "I hit this trying to adapt Spec Kitty
to a GitLab-MR flow"); a user's custom mission (#505: "the user's ERP example custom
mission"); and non-software Missions receiving software governance (#883, 2026-04-29).

### Q2. Which implementation or design choice introduced the machinery?

[Observed] Four choices, in order.

- **Extraction, not design** (`3428436757`). "Software-dev mission extracted from existing
  templates"; research "defined as proof of concept". The definition language was the
  shape of what software-dev already had.
- **A definition whose behavioural fields had no reader.** At v0.6.0,
  `workflow.phases` and `validation.checks` are read only by the `mission info` display
  (`cli/commands/mission.py:76,92`); `get_validation_checks` and `has_custom_validators`
  have no caller in `src`. The same holds at v0.11.0, v2.0.0, v3.0.0, v3.2.0, rc1 and
  `eacde182` (plus `mission_v1/compat.py` from v2.0.0 to v3.2.0). The software-dev
  `mission.yaml` at `eacde182` differs from the file of 2025-10-29 in three lines of
  terminology. Its phases (research, design, implement, test, review) never matched the
  commands that ran.
- **Copy on init.** Mission directories were copied into each project
  (`f189764f40`, 2025-11-25, "Mission directory not copied during project init").
  Shipped content thereby became project state.
- **Guards in the bridge** (`5309e264e8`, 2026-02-18). `mission-runtime.yaml` at v2.0.0:
  "WP-level iteration within 'implement' and 'review' steps is managed by the CLI bridge
  layer, not the runtime." `runtime_bridge.py` at v2.0.0 has
  `_WP_ITERATION_STEPS = frozenset({"implement", "review"})` and an `if step_id == "specify" … elif "plan" …` chain.
  The step DAG became data; what a step required stayed in code, keyed by name.

### Q3. Under what architectural assumptions was the choice reasonable?

[Candidate explanation; each is refutable by a contemporaneous record stating otherwise.]

- One product, one repository, one maintainer-operated methodology, no external
  definition authority. In October 2025 there was no Charter service (repository created
  2026-10-13) and no Open Packs (bootstrapped 2026-07-12). Shipping Mission Types inside
  the package was the only distribution available.
- Variation was expected in *content* (templates, prompts, agent context), not in
  *lifecycle*. Spec 001's schema gives every mission the same `commands:` block (specify,
  plan, tasks, implement, review, accept).
- Existing users must see no change. [Historical record] Spec 001: "Existing users must
  not be disrupted."
- For the bridge: the step planner was an external package (`spec-kitty-runtime`
  v0.2.0a0) that planned a DAG and nothing else; guards beside it were the short path.

Under those assumptions an id-keyed branch for the one deviating type (research
deliverables, 2026-01-25) is a proportionate fix. The Core ADR of that day records a real
defect, "Research WPs created artifacts in worktrees that were never merged to main", and
weighs three options. [Observed] It did not use the field the definition already had:
`mission.yaml` at `e74320cc83` declares `paths: deliverables: "findings/"`, and the fix
keys a different default (`docs/research/{slug}/`) on the id. Open Packs'
`research.mission-type.yaml` still carries `deliverables: findings/` at `c29d6da`.

### Q4. Which subsequent changes enlarged, duplicated, reinforced or protected it?

**Enlargement by generations, none of which removed its predecessor at the time**
[Observed]:

| Generation | Introduced | Fate |
|---|---|---|
| v0 `mission.yaml` + `Mission`/`MissionConfig` | 2025-10-29 | Retirement planned 2026-07-14 and 2026-09-21; removed 2026-12-21 (`0aba8445b9`) |
| mission-DSL v1 (states, transitions, guards) | 2026-02-09 | Retired 2026-09-07 (`2f4659c2b5`) |
| `mission-runtime.yaml` + bridge | 2026-02-18 | Survives, reduced (parallel session) |
| Step contracts + `StepContractExecutor` | 2026-04-04 / 04-24 | Removed 2026-12-21 |
| MissionType descriptors + `mission_type_profiles` | 2026-05-19 | Removed 2026-12-21 |
| Pack mission-type files (Open Packs) | 2026-10-14 / 10-31 | Current source |

**Duplication of content** [Observed, file counts by `git ls-tree`]:

- `.kittify/missions` (30 files at v0.6.0) → `src/specify_cli/missions` (45 at v0.11.0).
- From 2026-02-22: `src/specify_cli/missions` (67) and `src/doctrine/missions` (63) at
  v2.0.0; 41 and 148 at v3.2.0. Core ADR `2026-07-14-2`: "The two trees have already
  drifted with no parity guard (see #2628) — and the drift runs specify_cli-ahead".
- From 2026-08-05: `src/specify_cli/missions` (39) and `packs/built-in/missions` (194) at
  rc1.
- 2026-10-14 to 2026-10-19 (5 days): three places — Core `src/specify_cli/missions`, Core
  `packs/built-in/missions`, Open Packs `built-in/missions`.
- 2026-10-19 to 2026-12-21 (63 days): Core `src/specify_cli/missions` (37) and Open Packs.
  From 2026-10-31 Open Packs' head re-authored the format while Core's pin stayed at
  `a79c363` (`packs/built-in.source.yaml` at rc9).
- Two or more copies of the same Mission Type content existed for 302 days
  (2026-02-22 to 2026-12-21).

**Accommodation by branch.** Research composition (`5828ac4783`, 2026-04-26) added
`"research": frozenset({"scoping", "methodology", "gathering", "synthesis", "output"})` to
`_COMPOSED_ACTIONS_BY_MISSION` and `if mission == "research":` guard chains to
`runtime_bridge.py` (+118 lines); documentation (`0ccd9055cb`) the same (+40). The
"composition" rewrite gave each type its own step names as data and its own guard chain as
code.

**The tiers filled with the product's own copies.** [Historical record] `8bf146f703`: "an
older build's 2.0.6 sweep moved the copies into .kittify/overrides/, where they beat the
pack copy at tier 1." The override tier, promised to "a power user [who] has customized a
template" (spec 036), came to hold stale shipped templates. The user-global tier had the
same trouble earlier: the reorder at branch site 1 dates from `16c29cce28` (2026-04-25)
and puts the packaged copy ahead of `~/.kittify/missions` for the id `software-dev`
only. Compensations for the project tier followed in October: a corrective migration
with 69 fingerprints, 19 frozen source files and a guard test.

### Q5. Which tests, gates, ratchets, accommodations, guidance or decisions made it expensive to change or remove?

- **Behaviour preservation as a standing requirement.** [Historical record] Slice F spec
  (2026-05): "FR-014 The `software-dev-default` workflow SHALL produce a byte-identical
  action sequence to today's hardcoded sequence"; C-008 "No silent semantic drift".
  [Observed] `tests/specify_cli/next/test_workflow_software_dev_default_is_byte_stable.py`
  (`fa80fa0f96`) holds `_HARDCODED_SEQUENCE = [("specify","plan"), ("plan","tasks"), ("tasks","implement"), ("implement","review"), ("review","merge"), ("merge", None)]`
  and asserts the YAML reproduces it.
- **Byte-for-byte parity of the software-dev descriptor.** [Observed]
  `tests/doctrine/missions/test_softwaredev_roundtrip.py` (`15fb436a26`, 2026-07-17):
  "Byte-for-byte round-trip parity for software-dev's authored step data (T010,
  NFR-001a)". This and the previous item are candidates for the specimen Common Ground
  CG-PAT-012 lists as "Unlocated"; whether either is the test the Operator meant is not
  established.
- **A parity test between two copies.** [Observed]
  `tests/specify_cli/missions/test_pack_mission_config_parity.py` (`b22e41e586`,
  2026-10-09): "`specify_cli.mission` pins built-in mission types to the `src` copy, so
  the pack copy is only trustworthy while it is byte-equal to it."
- **A retirement turned into an extension.** [Historical record]
  `kitty-specs/mission-type-canonical-source-01M302V9/spec.md` (2026-09-21) opens with
  "retire the `specify_cli/mission.py` `Mission`/`MissionConfig`/`mission.yaml` resolver",
  then "Re-scope (2026-09-21, operator decision)": the charter tier "does not carry
  built-in path/artifact data equivalent to legacy `mission.yaml`, and the two encode
  different concerns … re-scoped to the targeted, behavior-safe fix … Built-ins keep
  their existing legacy path (NFR-001 safe)." NFR-001: "accept + dossier golden shards
  remain green." FR-003 became "Org-aware loader (extend, not retire)". [Observed]
  `mission.py` grew from 845 to 935 lines.
- **Shipped migrations as immutable.** [Decision, Operator, 2026-10-22, as recorded in
  `8bf146f703`]: "keep both shipped migrations byte-identical (DIRECTIVE_044). They
  hard-code the specify_cli/missions path, so the forks are frozen in place as
  migration-only sources." [Observed] The two migrations were deleted on 2026-12-12
  (`b5ad5b5cd8`, "remove the migrations below the 3.2.7 upgrade floor"); the 19 files
  stayed, now because the corrective migration "recognises their copies by fingerprint"
  (`tests/runtime/test_frozen_migration_template_sources.py` at `eacde182`, which "pins
  all 19 frozen files and fails on any change or addition").
- **Count floors over template content.** [Observed] `9ce5741594` had to lower
  `assert len(in_scope) >= 111` to `>= 65` and `>= 12` to `>= 3` in
  `tests/architectural/test_no_dead_doctrine_paths.py` (the floor was `>= 135` at
  `eacde182`), and to replace a test that pinned three placeholder links in a HOW-TO
  template no Core code read.
- **Fixes that named the incumbent as the invariant.** [Historical record]
  second-class-citizens spec, acceptance 3: "behavior is unchanged — built-in defaults
  still resolve exactly as before (see NFR-001)"; acceptance 4 leaves the `plan` type's
  failure in place, "locked by the golden-parity suite". `test_custom_mission_runtime_walk.py`
  (2026-04-25) includes `test_software_dev_specify_dispatch_unchanged`.
- **The architecture note said the work was done.** [Observed]
  `docs/architecture/mission-type-resolution.md:43` (added 2026-07-15) says the runtime
  "holds no hardcoded per-type knowledge"; the measurement in section 4 shows 19 id
  comparisons at v3.2.0 and at rc1.

### Q6. When did the original need disappear, move, or cease to justify the implementation?

The need to *run other methodologies* did not disappear; it grew a real constituency in
2026 (#682, #505, the `qa` type). What moved was the responsibility for *holding and
supplying* definitions.

- [Historical record] 2026-07-14, Core's own ADR: "the `src/specify_cli/missions/` tree
  should eventually be deleted, and `software-dev` should become an ordinary built-in
  doctrine mission type … with no `software-dev-default` special-casing and no hardcoded
  core knowledge of `software-dev`." Core "(an FSM 'semi-prepared for states &
  transitions as config') consumes."
- [Observed] 2026-08-05: the data left `src` for `packs/built-in`. 2026-10-14/19: Open
  Packs became the source and Core a pinned consumer. From 2026-10-19 the bundled
  `src/specify_cli/missions` content had no purpose except four `mission.yaml` files the
  legacy loader pinned and 19 frozen forks.
- [Decision] 2026-12-16, Wayfinder ADR-0007: "Mission Types are not intrinsically Core's
  responsibility." Keystone D8 (Decided direction): Core "must not infer undertaking
  semantics from hard-coded Mission Type, step or state identifiers."

So the direction Saving Grace executed was recorded in Core 160 days before the removal
(2026-07-14 to 2026-12-21), and issue #2652 ("specify_cli/missions retirement — slice
2+") was open from 2026-07-15 to 2026-12-19.

A second observation bears on "ceased to justify". [Observed] The first recorded
end-to-end run of a non-built-in type was on or just before 2026-09-01, 307 days after
the promise, and it found the runtime "special-cases `software-dev` at three disjoint
points" (spec, 2026-09-02). Issue #4906 (2026-09-22): "a correctly driven documentation
or research mission can never be accepted". Issue #3386 (2026-08-13): unknown types run
"under software-dev guard tables — already misfires on the built-in 'plan' type";
`a0d4ccf8d8` (2026-10-18) records that `next` blocked plan Missions at `specify` "even
when [spec.md] was committed". On 2026-11-29 research and documentation were labelled
experimental, with the notice "prefer software-dev for work you need to accept"
[Decision, Operator ruling R3, as recorded in `2546218ac1`].

### Q7. Which useful guarantees or intellectual assets survived the retirement?

- **Authored content.** [Observed] Git's rename detection pairs 17 of the files deleted
  from `src/specify_cli/missions/{documentation,research}/templates` with files under
  `tests/_support/fixtures/open_packs/138e9173…/missions/` at 56–100% similarity (eleven
  at 95% or more). `research/templates/spec-template.md` at `eacde182` (63 lines) against
  Open Packs' `research-spec-template.md` at `c29d6da` (72 lines): 9 lines added, 1
  removed. `evidence-log.csv`: identical. The `content:` of Open Packs'
  `research.mission-type.yaml` is the `agent_context` of the 2025 research `mission.yaml`.
- **Declared semantics that Core still keys by id.** [Observed] Open Packs'
  `research.mission-type.yaml` declares `requirement_kinds` (DR, AR, QR),
  `requires_substantive_spec: true` and `path_conventions`; Core at `e7ad884e` still
  selects those by the id `research` (section 4, reading 2).
- **Refusal instead of silent substitution.** The canonical reader gate
  (`tests/architectural/test_mission_type_reader_invariants.py`, 2026-09-01) survives; it
  forbids a `"software-dev"` fallback in reader modules.
- **Template rendering and the tracer-file formats** (`src/specify_cli/assets/templates`,
  8 files).
- **The record of what was tried**: 28 Mission records and ADR `2026-07-14-2` in Core's
  history.
- Not shown here: whether the 53 retired templates were picked up (Open Packs issue 453
  was not read).

### Q8. What alternative engineering responses would have addressed the need without perpetuating the liability?

[Proposed remediation; hindsight, each conditional on what was knowable then.]

1. **Give each field of a definition a reader or do not ship it.** `workflow.phases`,
   `validation.checks`, `custom_validators` and `paths.deliverables` advertised behaviour
   no code implemented. A definition schema limited to what the executor interprets would
   have made the real extent of configurability visible in October 2025.
2. **Extend the definition when a type deviates.** The January 2026 research fix could
   have read `paths.deliverables`; the October 2026 requirement kinds could have been a
   declared list (the route Charter ADR-0092 took in December).
3. **Qualify with a second, materially different type before claiming generality.** The
   proof-of-concept type copied the incumbent's pipeline, so it could not reveal the
   hard-coding. The `qa` run of September 2026 found in days what thirteen months of
   built-in types had not.
4. **Reference shipped content; do not copy it into projects.** Copy-on-init created the
   drift that the tiers, the migrate sweep, the stale-fork migration and the tier reorder
   then compensated for.
5. **Time-box parity.** ADR `2026-07-14-2` already stated this: parity scaffolding
   "added at the start of the migration and deleted before merge — not by a surviving
   parity gate." The parity and frozen-source tests of October did the opposite.
6. **When a retirement meets a behaviour-preservation requirement, decide which yields.**
   On 2026-09-21 the retirement yielded and the loader grew. Recording the choice as
   "the incumbent's exact artefact sets are not a requirement for types nobody has
   customised" was the alternative.
7. **Retire a generation in the change that supersedes it.** mission-DSL v1 lived seven
   months beside its successor; v0 `mission.yaml` fourteen.

## 6. Each attempt to make it definition-driven, and what became of it

| Attempt | Introduced; stated need | Exercised by a non-software type? | State at `eacde182`; why partial | Fate |
|---|---|---|---|---|
| `mission.yaml` (v0) | 2025-10-29; other domains | Templates and `paths` were read; phases and validation never | Display plus path conventions; 2 importers of `Mission` | Removed |
| mission-DSL v1 | 2026-02-09; "user can only proceed through phases in the order defined by the state machine" | Research and plan YAMLs written (`94114bf296`) | A DAG runtime arrived nine days later as a "Transitional template alongside the v1 state-machine mission.yaml" | Retired 2026-09-07 |
| Override tiers | 2026-02-09; upgrade friction, user customisation | Not type-specific | #4088 (2026-09-08): the override tier "is never consulted" by the accept path; filled with stale shipped copies | Retired, ruling (b) |
| Step DAG (`mission-runtime.yaml`) | 2026-02-18 | Yes: research, documentation, plan, ERP fixture, `qa` | Sequence was data; guards and WP iteration were code | Survives (parallel session) |
| Step contracts | 2026-04-04; consumer 2026-04-24 | 5 research and 7 documentation contracts; software-dev's are un-prefixed (`implement.step-contract.yaml`), the others prefixed (`research-scoping…`) | 8 modules outside the package import it; 33 source files name it; executor "is intentionally a composer, not a command runner": it assembles guidance and profile, it does not decide transitions | Removed with the governance package |
| Custom mission loader | 2026-04-25; #505 | ERP fixture in tests, with executor and advancement "patched out so no DRG load or live invocation writer is exercised"; no custom type in Core's 866 Missions | Loader required a retrospective marker; profile table "for built-in missions ONLY" | 7 → 2 files |
| Composable workflows | 2026-05-19; #682 | One fixture (`our-team-design-first`); `workflow_id` set on 0 of 866 Missions | Maps action name to next action only | YAMLs removed; registry survives |
| `mission_type_profiles` / `resolve_mission_type_context` | 2026-05-19; 2026-07-15 (#883) | Yes: closed the software-dev governance leak for documentation, research, plan | 370 → 1,626 lines in 44 commits; "mixes the process slots with the governance slot" (Bring Down the House) | Removed |
| Guard registry | 2026-08-17; #3386 | Added `plan` | Four per-type Python functions; unknown types handled by a data path added 2026-09-01 (#3704) | Replaced by step-name guards |
| Pack-provided plan declaration | 2026-09-03; #3832 | `qa` | Seam resolved "through the SAME 6-tier precedence chain"; built-ins stayed in a Python dict | Removed |
| Capability contract | 2026-10-17 / 11-01; #6315, #6327 | Custom types could declare | Built-in values in a Python table "no shipped descriptor declares" | Removed |

**The two readings, kept open.** *Kinder:* several of these were working, data-driven
layers (authored step graph, contracts as data, a selectable workflow, one gate bound by
pack data), and Saving Grace removed scaffolding a definition-driven executor will want
again. Evidence for it: the composition path ran through the step-contract executor at
`eacde182`; the DAG ran novel sequences; the capability and plan-declaration seams did let a declared
value win. *Harsher:* each layer made one more aspect *nameable* in data while the
decision stayed in code keyed by id or step name, so what was removed was mostly a second
representation of the incumbent. Evidence for it: section 4.1; the contracts' own content
(`mission: software-dev`, `command: "spec-kitty charter context --action implement"`,
"Execution lanes are the default and only supported git worktree paradigm"); zero use of
`workflow_id`. This chain does not settle it. What it adds is that neither reading can
appeal to use: outside tests, the record shows one non-built-in type run once.

## 7. Counterexamples and competing explanations

1. **Configurability was a real, externally stated need.** #682 was filed by an outside
   collaborator with a concrete process; #505 cites "the user's ERP example"; #3830–#3832
   came from driving a real `qa` Mission. The reading "nobody needed it" is refuted from
   April 2026 onward. For October 2025 to March 2026 no external request was found (32
   commits mention "custom mission"; the earliest is 2026-04-25), so for that period the
   promise ran ahead of demand.
2. **A single well-supported methodology was the product's value.** 844 of 866 of Core's
   own Missions are software-dev, and the product was built with it. Guarding the
   incumbent against regression (spec 001's second P1 story; NFR-001) protected the only
   path in daily use. That was right at the time; the cost appeared only when it was
   applied to retirements.
3. **The definition did drive behaviour in places, before Saving Grace.** Templates and
   prompts per type (from 2025-10); `paths` conventions checked at acceptance (v0.6.0,
   `acceptance.py:395`); the step sequence (from 2026-02-18; Event Horizon ran a novel
   sequence on rc9 unchanged); `agent_profile` on a custom step; the expected-artefact
   manifest gating custom families (`c438da78a8`, 2026-09-01); declared capabilities
   overriding the table (2026-11-01).
4. **Some branches were generalised, not multiplied.** `3864ede8c7` (2026-10-17): "gate
   analysis-currency on an analyze-declaring runtime, not software-dev"; `00850f7e7d`:
   "fire the WP-advance guard for any wp_driven mission, not just software-dev". These
   moved the key from type id to step name two months before Saving Grace did the same.
5. **A dead generation was retired without Saving Grace.** mission-DSL v1, 2026-09-07,
   "in full". Retirement was possible inside the ordinary process when nothing pinned the
   subject.
6. **Not every gate pinned the incumbent.** `test_mission_type_reader_invariants.py`
   forbids the software-dev fallback; `test_mission_type_vocabulary_coherence.py`
   (2026-10-18) caught a real defect class and keeps its exceptions in a "shrink-only
   ledger". The count floors in the dead-path gate exist so that a scan cannot go
   vacuous. The byte-stable workflow test is an ordinary migration safety net for a
   change that moved a constant into YAML.
7. **The id-keyed research branches recorded real differences.** Research output does not
   belong in a sparse-excluded planning directory; research requirements are not
   functional requirements. The branches were truthful about the domain. Their liability
   was their location.
8. **Human direction shaped the chain.** The re-scope of 2026-09-21, the frozen forks of
   2026-10-22, R3 of 2026-11-29 and rulings (b) and "key guards on step ids" of
   2026-12-20 are recorded Operator decisions. The persistence is not attributable to
   contributor practice alone, and nothing here establishes agent motivation.

**Competing explanations for the persistence** [Candidate explanation]:

- *Preservation requirement beats retirement.* Supported by 2026-09-21 and 2026-10-22.
  Refuted if those Missions' plans show the retirement was abandoned for another reason
  (not read).
- *No second user of the generic path.* With one methodology in use, hard-coding was
  invisible. Supported by the 307-day gap and the mocked walk test. Refuted by evidence
  of earlier real custom-type runs outside this repository (not available here).
- *Process definition travelled inside governance*, so it could not be separated cheaply
  (Unencumbered Kitty). Supported by `mission_type_profiles` growth. This chain adds the
  date the two were joined: `b23a1c55ae`, 2026-07-15, by decision of ADR `2026-07-14-2`
  ("Doctrine offers, charter activates and customises, core … consumes").
- *Release pressure.* Not examined.

**Vocabulary.** *The Configurable Monolith / apparent configurability* (CG-PAT-012)
fits, and this chain supplies its missing history: the loop's first step (a concrete use
case extracted into a "generic" schema) is `3428436757`; its accommodation step is
2026-01-12/25; its "tests enforce the historical shape" step is FR-014/NFR-001. The loop
is traced round more than once here (January, April, September, October 2026), which the
catalogue says no case had done; it remains a candidate, since each turn also had a
proportionate local reason. *Methodological entanglement* (CG-MEC-002) fits (research
reached through the software commands; un-prefixed software-dev contract names; the
acceptance triple). *Competing semantic authorities* (CG-MEC-001) fits the two and three
trees with a byte-equality test. *Content Duplication as Capability Compensation*
(CG-PAT-011) fits copy-on-init and the machinery that kept copies honest. *Vestigial
complexity* fits `workflow.phases` and, from 2026-12-12, the frozen forks. *Compensatory
complexity* fits the tier reorder and the 69-fingerprint migration. *Incidental-verification
rigidity* (CG-MEC-017) fits the frozen-source and parity tests. *Repair of a superseded
responsibility* (CG-MEC-005) fits the 2026-09-21 re-scope. *Inverted assurance*
(CG-PAT-013) does **not** clearly fit: these tests were written to protect a migration or
a user-visible behaviour, not from a mechanism outwards. *Capability attrition through
migration* (CG-MEC-018) was not established for this chain. *Historical Calcification*
fits as description only.

## 8. What could not be established

- Whether the 2025 research type was ever run end to end by a user outside this
  repository.
- Why the 2.0.7 upgrade labelled Missions 002–008 `research`.
- Whether #3830 was present from 2026-04-25 or was a later regression (the fix says
  "restore").
- Which test the Operator's "Unlocated specimen" refers to.
- Whether the 53 retired templates and the 16 intellectual skill directories reached
  Open Packs (issue 453 not read).
- The content of Missions' plans, reviews and retrospectives; issue comment threads.
- Any causal weight for release pressure, or for any individual rule or gate; no record
  read here links a gate to a decision not to retire.
- The brief's figure of 3,634 lines for `src/charter/offering/templates` (4,041 measured).

## 9. Reproduction commands

```
cd /home/user/open-kitty/spec-kitty
git diff --stat -M eacde182 e7ad884e -- src/specify_cli/missions | tail -1
git show bc9ceed9fb:kitty-specs/001-mission-system-architecture/spec.md
/tmp/claude-0/s/180076782443/scratchpad/t4_measure2.sh eacde182      # table in section 4
git grep -n -E "(==|!=)\s*([\"'](software-dev|research|documentation)[\"']|MISSION_TYPE_(SOFTWARE_DEV|RESEARCH|DOCUMENTATION))" eacde182 -- 'src/*.py'
git grep -h -o -E '"mission_type": *"[a-z-]*"' eacde182 -- 'kitty-specs/*/meta.json' | sort | uniq -c
git grep -h -o -E '"workflow_id": *"[^"]*"' eacde182 -- 'kitty-specs/*/meta.json' | wc -l
for r in v0.6.0 v2.0.0 v3.2.0 eacde182; do git grep -l -E 'workflow\.phases' $r -- 'src/*.py'; done
diff <(git show 3428436757:.kittify/missions/software-dev/mission.yaml) <(git show eacde182:src/specify_cli/missions/software-dev/mission.yaml)
for r in v2.0.0 v3.2.0 v4.0.0rc1 eacde182; do git ls-tree -r --name-only $r -- src/specify_cli/missions src/doctrine/missions packs/built-in/missions | cut -d/ -f1-3 | sort | uniq -c; done
git show eacde182:kitty-specs/mission-type-canonical-source-01M302V9/spec.md | sed -n 24,30p
git show eacde182:docs/adr/3.x/2026-07-14-2-doctrine-to-core-mission-type-resolution-unification.md
git diff -M --diff-filter=R --name-status eacde182 e7ad884e | grep missions
git -C /home/user/open-kitty/open-packs log --diff-filter=A --reverse --format='%cs %h %s' -- '*/missions/*' ':!packs' | head -3
curl -sS https://api.github.com/repos/open-kitty/spec-kitty/issues/4906
```

## 10. Hand-over: surviving residues at `e7ad884e` (paths only, not analysed)

- `src/specify_cli/missions/` (13 files: `_substantive.py`, `__init__.py`, `_archive.py`, `_create.py`, `_read_path_resolver.py`, `_resolve_planning_branch.py`, `archive_reclaim.py`, `planning_branch_holder.py`, `.contextive.yml`, `plan/{__init__,interview_questions,plan_interview,specify_interview}.py`)
- `src/specify_cli/mission.py`
- `src/specify_cli/mission_loader/__init__.py`, `src/specify_cli/mission_loader/command.py`
- `src/specify_cli/cli/commands/mission_type.py`, `src/specify_cli/cli/commands/workflow.py`
- `src/runtime/next/_internal_runtime/workflow_registry.py`, `workflow_schema.py`
- `src/specify_cli/runtime/resolver.py`
- `src/specify_cli/requirement_mapping/grammar.py`
- `src/runtime/next/runtime_bridge_cores.py` (lines 241, 391), `src/specify_cli/acceptance/summary_core.py`
- `src/specify_cli/cli/commands/agent/mission_create.py`, `mission_finalize_validation.py`, `mission_setup_plan.py`, `tasks_parsing_validation.py`, `workflow_executor.py`
- `src/specify_cli/core/mission_creation_meta.py`, `src/specify_cli/core/constants.py`
- `src/specify_cli/doc_analysis/` (4 files, incl. `doc_state.py`)
- `src/specify_cli/validators/research.py`, `src/specify_cli/cli/commands/research.py`
- `src/specify_cli/review/gate_bindings.py`, `src/specify_cli/dossier/manifest.py`, `src/kernel/mission_type_key.py`
- `src/specify_cli/assets/templates/` (8 files)
- `tests/architectural/test_mission_type_reader_invariants.py`, `tests/architectural/mission_type_reader_allowlist.yaml`
- `tests/architectural/test_no_dead_doctrine_paths.py` (re-pinned floors), `tests/architectural/data/removed_tests.json`
- `tests/_support/fixtures/open_packs/138e91730d117bc327e4c5480bdf7327c2125193/` (116 files)
