---
okf_version: "0.2"
title: "Operation Ancestral Debt, evidence: Core-side records recovered"
description: "A delegate's recovery of Core-side records: the Mission record, removal records, closed issues, lane history, decision records and Shattered Glass. Evidence, as returned."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, ancestral-debt, core, saving-grace, records, adr, shattered-glass]
related:
  - research/operation-ancestral-debt-2026-12
  - research/operation-ancestral-debt-2026-12/chains
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the
> Operation Ancestral Debt research session on the Core-side records of the removal, 22 December 2026. Its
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

# Recovery C: Core-side records of the governance machinery removed by Operation Saving Grace

Research reader output for Operation Ancestral Debt. Read-only recovery; nothing in the repository was changed, nothing was posted.

- Repository read: `/home/user/open-kitty/spec-kitty` (`origin/main` = `fc3e52318e`), with `git show <rev>:<path>`, `git log`, `git diff` only.
- GitHub API responses saved under `/tmp/claude-0/s/180076782443/scratchpad/gh/` (fetched 22 Dec 2026 UTC).
- Working files: `/tmp/claude-0/s/180076782443/scratchpad/removed_tests.json`, `removed_commands_post_t001.json`, `sample_records.json`, `adr_index.json`, `adr_table.md`, `closed_issues_section.md`.

**Labels used below.** **[R]** = what a record says (quoted or paraphrased, with its path). **[V]** = verified by this reader (command or API call named). **[C]** = this reader's classification or count from a stated heuristic; not a fact in the record.

## 0. Discrepancies between records and what was verified

| # | Record says | Verified |
|---|---|---|
| 1 | PR #8393 body: `removed_tests.json` has "1939 records, each naming the guarantee, its consumers and the consequence of removal". | [V] At the landed tip `e7ad884e` the file has **1,973** records (1,463 distinct files). 1,939 is the count at commit `0aba8445b9` (closeout, 21 Dec 14:23 UTC); later commits on the PR added 34. On `origin/main` (`fc3e52318e`) it has 1,986 (Shattered Glass added 13). |
| 2 | Same sentence: each record names guarantee, consumers, consequence. | [V] The record schema is `file`, `kind`, `subject`, `reason`, optional `test`, optional `work_package`. There is no guarantee/consumer/consequence field. Only **53 of 1,973** `reason` texts carry the explicit "Guarantee: … Consumers: … Consequence: …" form (49 from the pre-PR review, 2 from WP08, 2 from WP10). 778 records (the WP01 map) carry one-line reasons such as "tests of the deleted governance package src/charter". The Mission's own tracer says of this file: "nothing reads that file, so its completeness rests on discipline" (`kitty-specs/core-consumes-only-01MA3P9W/research/tracer-tooling-friction.md`, entries of 2026-12-20). Later the same day the absorption-ledger gate began to reference its records (`removed_record`, codes `REMOVED_RECORD_DANGLING`, `REMOVED_RECORD_DISAGREES`; WP05 activity log), so some records are now read by a gate; the form of `reason` is still unchecked. |
| 3 | `plan.md` (Scale/Scope): `src/charter` 77,154 lines, measured at `508cf25`. | [V] `508cf25` does not resolve in this clone. `tests/architectural/data/deletion_set.json` at `e7ad884e` records `src/charter`: 423 tracked files, 96,561 lines at base `37ebc756`. The two figures are on different counting bases (not reconciled here). |
| 4 | PR body Blast radius: "3054 files: 72,404 insertions, 520,451 deletions". | [V] GitHub API for the PR: 81 commits, 3,137 files, +78,915 / −527,240. `git diff --shortstat eacde182 e7ad884e`: 3,110 files, +73,961 / −522,286 (git rename detection). The PR-body figure was written when the draft opened and predates the CI folds. |
| 5 | PR body cites commits `2d3a065515`, `fe4e68f656`, `47849d67c7`, `003cd359fd`, `ecc5836416`, … | [V] Those are the PR-branch SHAs (reachable from `refs/remotes/pr/8393`, head `0bed583142`). The rebase-merge rewrote them; on `main` the same commits are `343afa1ac8`, `35d35f6baf`, `d311ad20cb`, `c31d2fa3a2`, `58c7aad7c7`, … The trees are identical (`git diff pr/8393 e7ad884e` is empty) and all 81 subjects match. |
| 6 | PR body self-review: "Checked that no commit or record names a model". | [V] The landed commits carry a `Co-Authored-By` trailer that names a model (for example `e7ad884e`, `0ed403ee0f`). Recorded only as a difference between the statement and the trailers. |
| 7 | Reported shortstats for `bf01d585`, `f991ba12`, `937a51ab`. | [V] Exact match, see section F. |

---

## A. The Saving Grace Mission record on main

Path: `kitty-specs/core-consumes-only-01MA3P9W/` (76 files, 1.68 MB, of which `status.events.jsonl` is 1.08 MB). [V] `git ls-tree -r origin/main`.

Files: `spec.md` (72 KB), `plan.md`, `research.md`, `tasks.md`, `data-model.md`, `quickstart.md`, `contracts/cli-surface.md`, `occurrence_map.yaml`, `issue-matrix.json`, `acceptance-matrix.json`, `analysis-report.md`, `retrospective.yaml`, `lanes.json`, `meta.json`, `status.json`, `status.events.jsonl`, `decisions/` (3 Decision Moments + `index.json`), `research/` (`post-spec-squad.md`, `pending-planning-notes.md`, three tracer files), `tasks/WP01…WP11*.md` each with `baseline-tests.json` and 1 to 3 `review-cycle-N.md`.

### A.1 Identity and timeline [R: `meta.json`; V where marked]

- Mission id `01MA3P9WBX76V126GXP3PZ0XTM`, number 271, type `software-dev`, `change_mode: bulk_edit`, created 2026-12-18T04:24Z, accepted 2026-12-21T09:30Z (`acceptance_mode: pr`), `merged_at` 2026-12-21T09:40Z, `target_branch: feat/core-consumes-only`.
- `mission_base_sha` `bd6146695c` ("test: retire Core's duplicate pack-content gates", 17 Dec); `baseline_merge_commit` `09c76ee62f` (18 Dec 05:27Z) [V: both resolve].
- Topology: settled from `single_branch` to `lanes_with_coord`, 2 code lanes, 11 WPs.
- `purpose_tldr`: "Make Core a consumer of governance only: delete the in-tree governance package, run Missions from recorded definitions, report incumbent governance paths at upgrade for re-authoring as pack material, retire the migrations the deletion breaks, and give Core its own command shells."
- `purpose_context`: "Phase A of the retirement proposal in open-kitty/wayfinder#74 under Wayfinder ADR-0007. Core work that needs no Charter release. Operator answered R-2, R-3, R-4 as recommended on 2026-12-18."
- Status events: 389 rows, first 2026-12-18T04:24Z, last 2026-12-21T10:37Z; all 11 WPs `done` [V: counted from `status.events.jsonl` and `status.json`].

### A.2 Stated objective and governing decisions [R: `spec.md`]

- Evidence base: "Wayfinder PR open-kitty/wayfinder#74, `docs/research/governance-responsibility-transfer-2026-12/`, under Wayfinder ADR-0007 (Accepted)". References section also names: Event Horizon disposition (17 Dec 2026); Wayfinder candidate-realisations, "The intended product composition" (Decided); Charter ADR-0089 (Proposed, cited for C-005 only); ADR-0006 §1 (FR-014); Bring Down the House D-8 (FR-012) and its findings §5.
- Desired outcome: "Core no longer carries governance machinery. The incumbent governance implementation is deleted", and Core runs a Mission only from the definition recorded at its creation (ADR-0007 I-1); obtains it from the provider or from explicit supply (D-1a); asks a provider one question when one is named and keeps the three provider situations apart (D-3); delivers what it runs natively to harnesses.
- "What is preserved is guarantees, not mechanisms": an upgrade path from every supported release; authored governance never silently dropped; in-flight work never silently stranded; dispatched work leaves a trail; a bound review gate still runs; every harness still gets working commands.
- Invariants: "Nothing is resolved, layered, defaulted or fallen back to locally. Unavailability is never read as absence. A definition is executed as written or refused."
- Out of scope: the work-package lifecycle transfer (R-1); anything requiring a Charter release; provisioning or registering packs in a Charter service; changes to PRs #8333 and #8334.
- 20 functional requirements (FR-001…FR-020), 4 NFRs, 8 constraints (C-001…C-008), 6 success criteria. Constraints that shaped the removal: C-003 "No compensating machinery… Released RC9 is the operational instrument meanwhile"; C-004 "No shadow resolver, no bundled default"; C-006 "Shipped migrations are not edited" (retired by removal, history in the ledger); C-007 "Pack provisioning is not Core's".
- Revision history: the first spec (18 Dec) was "phase A of #74: close the governed leaks, keep the incumbent"; it was "rewritten deletion-first after the Operator's correction and answers" the same day. The first version's leak hardening, tombstone and new-floor requirements "fell".

### A.3 Work-package structure [R: `tasks.md`, `lanes.json`; V: status counts]

Phase 1 "the cut" (strict sequence, codebase-wide, tree may be red between WP01 and WP05), Phase 2 "replacement", Phase 3 "polish".

| WP | Title | Depends on | Lane | `for_review` submissions / forced transitions [V] |
|---|---|---|---|---|
| WP01 | Cut 1: delete the governance package and its ring; move what Core owns | – | lane-a | 2 / 1 |
| WP02 | Cut 2: the execution path runs again, from the recorded definition only | WP01 | lane-a | 5 / 4 |
| WP03 | Cut 3: delivery, dispatch, doctor and tooling run without the engine | WP02 | lane-a | 6 / 5 |
| WP04 | Cut 4: retire the migrations the deletion breaks; amend the ledger ADR | WP03 | lane-a | 3 / 1 |
| WP05 | Cut 5: gates, CI and qualification of the cut tree (+ T048: retire the runtime decision-input mechanism) | WP04 | lane-a | 2 / 1 |
| WP06 | Explicit supply of Mission Types | WP05 | lane-a | 3 / 2 |
| WP07 | Closed-world definitions and declared capabilities | WP06 | lane-a | 3 / 2 |
| WP08 | Governed seam and the thin guidance command | WP05 | lane-a | 3 / 2 |
| WP09 | Core command shells and step guidance from the recorded definition | WP05 | lane-a | 1 / 0 |
| WP10 | In-flight Missions, the upgrade notice and the consolidated migration | WP06, WP09 | lane-a | 2 / 1 |
| WP11 | Documentation, release notes and stated losses | WP07, WP08, WP10 | lane-b | 3 / 2 |

`retrospective.yaml` (generated) [R]: `findings_status: has_findings`; 1 "helped" (WP09 no rejection cycles); 10 WPs with 1 to 2 rejection cycles; lane bounces and `--force` overrides on WP02 (2), WP03 (3), WP04 (1); the analysis report had no machine-readable verdict. `gaps: []`, `proposals: []`.

Why cut-first [R: `research.md` R-01]: "An earlier breakdown cut importers subsystem by subsystem while the package still existed. That kept the old and new code side by side for eight work packages, needed duplicate asset trees, and left about 280 tests and seven importers with no owner." Alternatives rejected: strangle import by import; one literal change; "a stub `charter` package: rejected as a shim".

### A.4 Removed, rewritten, relocated, retained [R unless marked]

**Removed** (`plan.md` IC-01/IC-03, `spec.md` US2, `research.md` R-11, `tests/architectural/data/deletion_set.json` at `e7ad884e`):
- Packages and modules: `src/charter` (423 tracked files, 96,561 lines per `deletion_set.json`); the ring in `specify_cli`: `charter_runtime` (22 files, 4,673 lines), `charter_packs` (13, 2,843), `charter_pack_synthesizer` (4, 1,320), `mission_step_contracts` (3, 886), `drg_writers` (2, 239); `kernel/activation_ledger_store.py` (351), `kernel/charter_pack_paths.py` (111), `kernel/pack_tiers.py` (87), `lanes/lane_packs.py` (93), `cli/commands/_mission_type_audit.py`; `cli/commands/charter` reduced from 12,116 lines to the thin `charter context`. `src/glossary` and `kernel/glossary_runner.py` (Operator round 7).
- Capabilities named in US2: the charter command group's establishment and offering commands; the activation engine and ledger; the DRG; the synthesizer and interview; pack fetching and registration; bundle-freshness gates; profile and model selection; SPDD substitution.
- Build: `hatch_build.py` hook, `packs/built-in.source.yaml`, `scripts/sync_packs.py`, `make sync-packs`, `.github/actions/sync-packs`, `.github/actions/restore-open-packs`.
- "Things that end, and the stated losses" (`research.md` R-11): interview and synthesis; `doctor charter-packs`; activation, cascade and presets commands; organisation required floors; project-local packs; agent-profile projection without a provider; pack-skill projection; model-task and profile routing; SPDD block substitution; the glossary DRG bridge.
- Later rulings added: the runtime decision-input mechanism (`requires_inputs`, audit steps, significance/RACI, `next --answer`, `orchestrator-api answer-decision`; ruling (c)); the template override tier (ruling (b)); `dispatch --dry-run` and `--brief` (Operator answer 20 Dec, "Retire both"); `spec-kitty regen` (round 8); bare `migrate` centralisation move (round 12); nine shipped skills (rounds 3, 9, 10); the `retrospective.enabled` opt-out (round 7); the 👤 status marker (round 5); the never-enabled `CHARTER_SERVICE` launch policy (round 5); the four packaged `mission.yaml` files and the type-id fallback, the `Mission`/`MissionConfig` loader, the experimental label on research/documentation, accept's fallback file lists, 53 scaffold templates (21 Dec answers).
- Migrations [V: `git show --name-status 937a51ab`]: 12 registered migration modules deleted (`m_3_2_7_heal_provenance_paths`, `m_4_0_0rc5_heal_template_set_provenance`, `m_4_0_0rc5_retire_single_owner_doctrine_ids`, `m_4_0_0rc6_charter_pack_cutover`, `m_4_0_0rc7_pack_level_backfill`, `m_4_0_0rc7_track_charter_pack_yaml`, `m_4_0_0rc8_activation_ledger`, `m_4_0_0rc8_project_intent_directive_rename`, `m_4_0_0rc8_promote_interview_selections`, `m_4_0_0rc8_repair_historical_sweep_overrides`, `m_4_0_0rc8_retire_stale_mission_template_forks`, `m_unify_charter_activation`) plus six helper modules (`_charter_pack_cutover_{report,resets,skills,snapshots}`, `_charter_pack_gitignore`, `_retired_activation`). Net over the PR: 18 files deleted under `upgrade/migrations/`, one added (`m_4_0_0_remove_pack_rendered_commands.py`).

**Rewritten** (`plan.md` IC-05…IC-08): `runtime/next/mission_definition.py` (closed-world reader, the only executor input); `core/mission_creation*.py`; `core/governance_provider.py` (provider states); `invocation/` (record-only dispatch); `review/gate_bindings.py` (one interim constant); `skills/`, `tool_surface/` (Core shells); `upgrade/` (in-flight stop, salvage, one consolidated migration, incumbent-paths notice); `cli/commands/charter` (thin `charter context`).

**Relocated inside Core** (`deletion_set.json` `moves`; FR-018): `src/charter/offering/skills` → `src/specify_cli/assets/skills`; `src/charter/offering/templates` → `src/specify_cli/assets/templates`; `occurrence-map.schema.yaml` → `src/specify_cli/assets/schemas/`; `src/charter/hasher.py` → `src/kernel/hasher.py` (later moved to `tests/_support/hasher.py`, tracer 20 Dec); `charter/activation/invocation_context.py` → `src/runtime/invocation_context.py`; `CHARTER_MD`, `CHARTER_YAML` constants → `src/kernel/paths.py`; `SEVERITY_ORDER` → `src/specify_cli/analysis_report.py`.

**Relocated or routed outside Core** (records name tracker items; none of the material was moved by this Mission):
- Retired scaffold templates: "53 scaffold templates no Core code reads are retired (`9ce5741594`, originals listed in open-kitty/open-packs#453)"; "Retired templates: open-kitty/open-packs#453 lists the originals for possible recovery; their relocation is not part of this Mission" [R: PR #8393 body]. [V] The string `open-packs#453` occurs nowhere in the tree at `e7ad884e` or on `origin/main`; the only Core-side record of that reference is the PR body. The retiring commit (landed as `0ed403ee0f`) lists what went: 53 files under `agent-onboarding/`, `architecture/`, `diagrams/`, `fragments/`, `guides/`, `sets/`, `structure/`, `triage/`, plus `agent-file-template.md` and `checklist-template.md`.
- Other gaps routed [R: `spec.md` Decisions, `issue-matrix.json`]: open-packs#164 (step prompts read incumbent governance directly); open-packs#427 (research templates shipped but not linked in the pack graph); spec-kitty-charter#810 (Charter supply check); open-packs#433 (prospective decision-input capability; related #412); open-packs#436 (`contracts/` output not declared); spec-kitty-charter#826 and open-packs#443 (requirement kinds); spec-kitty-charter#838 (definition fields that would replace the transitional limitations; PR body); spec-kitty-charter#452 (Charter refused Core's incumbent-format project pack; cited as context); wayfinder#83 (`on_unavailable` ownership), wayfinder#95, wayfinder#119.
- Skills: "Splitting independently useful skills into Open Packs is Open Packs' work (proposal §4.10) and outside this Mission" (`research.md` R-05). `spk-practice-show-me` now "points to the Open Packs toolguides by name" (round 11).
- Interview and synthesis: "Their design, examples and known limitations stay readable in the source history before 4.0.0 and in the existing decision records. The intended successor is an authoring and decision-support capability outside Spec Kitty (candidate home: Open Packs)… nothing about it is committed in this release" [R: `docs/changelog/unreleased/core-consumes-only.breaking.md`].
- Docs: "27 governance pages retired in place (doc_status: deprecated + 4.0.0 banner; content kept as the record) instead of moved to docs/archive" [R: WP11 activity log]. [V] `doc_status: deprecated` pages under `docs/`: 227 at `eacde182`, 258 at `e7ad884e`; sampled pages carry the banner "Retired in Spec Kitty 4.0.0".

**Retained (with reason)**:
- Thin `charter context --action/--include` (FR-012, BDtH D-8) and thin `agent profile show <id>` (FR-020; retained under ruling (a)).
- The one review-gate binding `in_progress->for_review` → pre-review gate, fail-open, as "a single constant of Core's configured lifecycle… recorded as an interim retention that the lifecycle transfer (R-1) removes" (FR-016).
- `spec-kitty workflow` "kept for now: its future is decided with the Mission Type revision" (round 8); `.kittify/overrides/workflows/` still read.
- The decisions ledger and `DecisionGitLog` ("name vestigial; held for the coordinator", tracer 20 Dec); review independence, approval stamps, actor attribution, evidence checks (ruling (c)).
- `project.path_conventions` precedence at acceptance: "Keep, record as transitional" (Operator, 21 Dec).
- Incumbent governance files on disk: never read, never rewritten, reported by existence at upgrade (FR-008).
- `packs.yml` workflow kept, "reduced to its advisory `-m corpus` suite and plugin-validate lanes" (tracer 20 Dec).
- The upgrade floor stays at 3.2.7; the migration ledger keeps retired migrations' history as `retired_records` (FR-006, FR-007).

### A.5 Measurements recorded in the Mission

| Measurement | Value | Where recorded |
|---|---|---|
| `src/charter` size | 77,154 lines (at `508cf25`) | `plan.md` Scale/Scope |
| Ring size | about 21,800 lines; `charter_runtime` 4,673, `charter_packs` 2,843, `charter_pack_synthesizer` 1,320, `mission_step_contracts` 886, `cli/commands/charter` 12,116 | `plan.md` |
| Outside importers of the package | 126 files; "about 24 import sites" on CLI start-up; change set "about 90 files, shallow" | `plan.md`; `research/post-spec-squad.md` §2 row 2 |
| Tests of the removed code | "about 120k lines" | `plan.md` |
| Import-graph reduction | "Removing about 98k lines from the import graph should make it faster; the cut records the measurement and does not assert a gain" | `plan.md` Performance Goals. No start-up timing figure was found in the Mission record by this reader. |
| Migrations importing the package | 7 directly, "at least 5 more" through shared modules | `research.md` R-03 |
| Recorded definitions in this repository | "0 of 867 here have a recorded definition" | `post-spec-squad.md` §4 row 1 |
| `activation.yaml` selections that carry to Charter mechanically | "249 of 259" (`post-spec-squad.md` §7); "96% of entries" (`spec.md`) | as cited |
| Retained slice estimate | "about 1,100 lines" (planning input, "not verified per call site") | `post-spec-squad.md` §2 row 9 |
| Collection after the census | "58169 collected, 0 errors"; 95 collection errors at start | `research/tracer-approach.md` |
| Command tree | "the live tree is exactly base minus the 56 removed paths" (20 Dec) | `research/tracer-design-decisions.md` |
| Floors lowered to measured counts | reachability enumeration 200 → 156; Gate C scope 135 → 111 | tracer design-decisions, 20 Dec |
| Decision-input retirement | 131 retired tests; orchestrator-api contract 1.40.0 → 2.0.0 | tracer design-decisions, 20 Dec |
| CI-wiring coupling | removing the `charter` registry row "reds about 90 CI-wiring tests"; "one deletion surfaced as ~80 failures across ~35 test files" | `research/tracer-tooling-friction.md` |
| Dead-symbol allowlist rows for deleted modules | 74 | tracer tooling-friction |
| Docs naming deleted paths | "~230 doc edits across 44 live docs" | tracer tooling-friction |
| Diff-cover at CI breadth vs `09c76ee62f` | 94% (971 lines, 56 missing) | WP05 activity log |
| Fresh-clone qualification | wheel has 0 `charter/` or `packs/built-in/` entries, no build hook; 229 command paths `--help` rc 0 | WP05 activity log (at lane `fcb45cf350`) |
| Missions that stop the upgrade in this repository | 42 (deleted coordination branch, no landing record) | PR #8393 body, Deferred |

### A.6 Operator and Architect rulings quoted in the record

All in `spec.md` "Decisions recorded" unless noted; verbatim rulings also in `research/post-spec-squad.md` §6 and §7. The record itself notes: "The Operator gave the answers below to this Mission's session directly. The correction was relayed. In Wayfinder's sense (ADR-0001) neither is Accepted until the Architect records it".

- **Correction, 18 Dec (Operator and K4::Navigator, relayed):** "the intended 4.0.0 includes the retirement of superseded governance machinery"; R-8 option (b) rejected; "removal is preferred over coexistence".
- **R-2** (Decision Moment `01MA3PA91P…`): the project carries its Mission Types. **R-3** (`01MA3PADA6…`): refuse only operations needing a provider input. **R-4** (`01MA3PAHHA…`): superseded the same day by "See if we can write a single, consolidated 3.2.7 to current migration, note there is no 4.0 yet." No tombstone.
- **In-flight Missions:** warn, and do not proceed until the operator decides.
- **Second round:** "Commit to rc9 → 4.0.0"; "I am leaning on charter loads foundation pack by default, as an empty service is rather useless"; "Wait for Charter".
- **ATDD-first waiver (verbatim, §6):** "Architect-approved waiver of strict ATDD-first for this Mission. This is a waiver of a prescribed development technique, not of the required assurance obligations. For WP01–WP04, use the recorded baseline and the WP05 qualification checks rather than manufacturing red-green sequences during destructive disentanglement…"
- **Authored governance, premise (verbatim, §6):** "Reconsider the premise of the authored-governance migration problem. We have a successor ecosystem specifically designed to author, distribute, establish and consume governance material. Why are we treating incumbent governance as runtime state requiring technical salvage rather than intellectual material that can be re-authored as native pack artefacts? … Preserve intellectual material and meaningful obligations, not their incumbent representation. We are undertaking a fundamental capability replacement, not attempting to make 4.0 impersonate RC9. If the successor ecosystem cannot yet support this straightforward transition, identify the missing capability in the responsible domain rather than compensating for it inside Core."
- **Round 4 (verbatim, §7):** "Accept the re-authoring investigation and retire FR-008's detection, refusal and cleanup/re-initialisation machinery… This is an informational migration notice, not a governance assessment, refusal condition or additional confirmation gate… Preserve the reasoning behind the removal of FR-008, including the original concern and why the revised responsibility allocation makes the proposed machinery unnecessary."
- **`on_unavailable` (relayed, 18 Dec ~08:05 UTC):** "distinguish operational failure handling from governance exemptions. Core may own the former, not the latter…" Refined 20 Dec: "Align with #8334 now".
- **Installer (relayed):** "Charter should provide an independently useful installation arrangement that provisions and registers the foundation pack… Registration does not imply establishment. Route the architectural amendment to K4."
- **Rounds 5 to 12 (18–19 Dec):** analyze reads governance only through the step-scoped consultation; thin `agent profile show`; review readiness refuses an unrecorded Mission; the 👤 marker dropped; `CHARTER_PROVIDER_NOT_ESTABLISHED` as the no-provider code; round 7 "It should provide all required artefacts, the packs is to contain them… If the charter service isn't supplying them, that is a provisioning bug that needs to be handled in charter", retrospective opt-out dropped, glossary pipeline retired from Core; round 8 `regen` removed, `workflow` kept for now; rounds 9 and 10 two more skills retired; round 11 show-me guides unbundled; round 12 bare `migrate` move removed.
- **Qualification, 19 Dec (relayed, recorded on open-packs#164):** "Removing direct references to the retired local Charter representation must not establish Core-mediated guidance as the exclusive consultation mechanism… Alignment and severity semantics belong to applicable governance material, not the operational executor."
- **Architect's dispositions, 19 Dec:** A1 "4.0.0 refers to the Core CLI release…"; A2 "Ratified. Core 4.0.0 must demonstrate: Standalone undertaking execution without requiring an active external service. Governed undertaking execution against an actual released Charter service. A documented and qualified consumer journey for connecting Core to Charter. Successful Charter integration is a release gate for Core 4.0.0…"; A3 Events services integration is successor work; B4 a documented manual Charter installation is sufficient; G "Continue Saving Grace without introducing additional functionality beyond the agreed release commitments." and "4.0.0 is a coherent architectural increment, not the completion of every architectural ambition."
- **Ruling (c), 20 Dec (verbatim):** "Option 1 approved. Deliberately retire the existing runtime decision-input mechanism for 4.0.0, including unreachable implementation paths, public commands and their dedicated verification machinery… Do not prescribe the incumbent mechanism as the future solution. Investigate the actual need for declared decision inputs and audit steps before committing to their representation or realisation. Preserve applicable independent audit and attribution guarantees. No exception to ruling G is granted. Continue Saving Grace."
- **Ruling (b), 20 Dec (verbatim):** "Approve retirement of the incumbent Core template override tier. Preserve user-authored material without maintaining the historical override and precedence machinery. Project-specific intellectual material should be re-authored and supplied through the intended authoring and governance arrangements… Do not introduce a replacement override mechanism within Saving Grace."
- **Ruling (a), 20 Dec (verbatim):** "Both scope additions are approved within ruling G… Do not reintroduce local governance resolution, template override tiers, independent profile-selection algorithms or parallel dispatch implementations. Charter supplies applicable governance and intellectual material. Core retains responsibility for operational dispatch and its consumer-facing presentation…" Then the Operator answer of 20 Dec for `dispatch --dry-run`/`--brief`: "Retire both".
- **21 Dec, at acceptance:** "Remove in closeout" (packaged `mission.yaml` files and type-id fallback); "Remove where possible" (NFR-004 suppressions).
- **21 Dec, pre-PR review:** remove dependence on known Mission Type ids; "Core has no authority to judge a definition by its id"; "Document the remaining type-specific setup behaviour and defaults as explicitly transitional limitations"; "Record missing expressive capabilities in the appropriate existing tracker without prescribing the incumbent implementation as the desired solution"; "No comprehensive redesign of Core's FSM or execution machinery (that assessment follows Saving Grace)"; templates: "Retire templates without a legitimate Core consumer; keep the necessary execution scaffolding. Identify the retired intellectual material for potential recovery in Open Packs; its relocation is not commissioned in Saving Grace"; `accept` refuses a Mission with no recorded definition; "Core must not manufacture acceptance criteria without an authoritative recorded definition".
- **Architect's disposition, 21 Dec (verbatim):** "Retain #8334's qualified behaviour for 4.0.0 as an explicitly transitional arrangement. Record the discrepancy against Keystone D7 and link the existing Wayfinder decision. Do not claim that continuing under `report` establishes governance adherence when required governance information could not be obtained. Do not introduce a fallback governance mechanism or additional release prerequisite."

### A.7 Transitional limitations listed

[R: PR #8393 body; `docs/guides/how-to/installation/upgrade-to-4-0.md`; `docs/changelog/unreleased/core-consumes-only.changed.md` at `e7ad884e`]

1. `agent mission create` seeds `documentation_state` in `meta.json` for a `documentation` Mission.
2. `setup-plan` runs documentation gap analysis and generator detection for a `documentation` Mission.
3. The spec gate asks a `research` spec for a populated "Research Question & Scope" section and one `DR`, `AR`, `QR` requirement each; every other spec for an `FR` row.
4. A `research` Mission gets the default deliverables path `docs/research/<slug>/`.
5. The suggested commit message for uncommitted planning artifacts starts `research(...)` for a `research` Mission, `docs(...)` otherwise.
6. `DR`/`AR`/`QR` requirement kinds keyed on the id `research` (spec-kitty-charter#826, open-packs#443; later Charter ADR-0092 / #8389).
7. `.kittify/config.yaml` `project.path_conventions` takes precedence over the recorded definition's path conventions at acceptance (kept by Operator ruling).
8. Guards keyed on the step id ("a step named `validate` waits for `audit-report.md`, `publish` for `release.md`, `audit` for `gap-analysis.md` and `design` for `plan.md`").
9. `on_unavailable: report` is transitional for 4.0.0 and departs from Keystone D7 (wayfinder#83, wayfinder#119).
10. The interim review-gate binding (FR-016), until the lifecycle transfer (R-1).
11. PR body "Still keyed on type or fixed lists, not addressed": the `MISSION_CHOICES` display label in `research.py`; acceptance's clarification-marker scan over a fixed list of planning files.
12. PR body Deferred: "Two transition oracles to retire after the 4.0.0 line ships: the declared install diffs and the command-tree base."

"The definition fields that would replace them are logged at open-kitty/spec-kitty-charter#838" [R: PR body].

### A.8 Review records [R]

- Squads (`research/post-spec-squad.md`): three squads on 18 Dec under `procedure:adversarial-squad-deployment`, plus post-tasks, pre-implement and two decision squads. The record states their independence limit: "The orchestrating session started and briefed each delegate, so the delegates are not independent of it or of each other."
- A finding worth carrying forward (§4 row 21): "'Only tests of deleted code are removed' is unverifiable" → disposition "accepted as review evidence. The PR maps each removed test file to its deleted module; no new gate". This is the origin of `removed_tests.json`.
- `issue-matrix.json`: 21 rows; 3 `fixed` (#4893 WP10, #7299 WP06, #7584 WP06), 3 `verified-already-fixed` (#4759, #4931, #4998), 15 `not-applicable` (context references).
- `acceptance-matrix.json`: `overall_verdict: pass`, 20 criteria (FR-001…FR-020).
- `analysis-report.md`: v23, "0 critical, 0 high, 0 medium, 0 low"; frontmatter `verdict: unknown`.

---

## B. The removal records at `e7ad884e`

Directory `tests/architectural/data/` [V: `git ls-tree e7ad884e`]: `removed_tests.json` (848 KB), `removed_commands.json`, `removed_commands_post_t001.json` (13.6 KB), `added_commands.json`, `cli_tree_base.json`, `deletion_set.json`, `delivered_surface_base.json`.

### B.1 `removed_tests.json`

Top level [V]: `mission` ("core-consumes-only-01MA3P9W"), `work_package` ("WP01"), `what` ("test files removed because the code they covered was deleted; kinds: subject_deleted (WP01), retired (later work packages)"), `base_sha` (`37ebc75699db60089e3cde51c4ca004a28c05609`), `command` ("hand-classified in T005 (per-file subject from each file's imports of the deletion set, else its directory's deleted subject); amended after review"), `removed_tests` (list).

Record schema [V]: `file` (always), `kind` (always: `subject_deleted` or `retired`), `subject` (always, free text), `reason` (always, free text, 27 to 1,399 characters, median 123), `test` (745 records: a single test id within a surviving or removed file), `work_package` (1,195 records). There are no fields for guarantee type, disposition, consumer or retained-by; where that information exists it is prose inside `reason`.

Counts at `e7ad884e` [V]:

| Dimension | Counts |
|---|---|
| Records | 1,973 (1,463 distinct files); 1,228 whole-file, 745 single-test |
| `kind` | `retired` 1,156; `subject_deleted` 817 |
| `work_package` × `kind` | (none: the WP01 T005 map) 778 subject_deleted; WP05 501 retired; WP03 381 retired; WP02 142 retired; pre-PR review 45 retired + 9 subject_deleted; WP04 35 retired; WP07 25 retired; WP08 19 retired; landing review 18 subject_deleted + 2 retired; closeout 12 subject_deleted; WP10 4 retired; WP06 1; WP09 1 |
| Distinct `reason` texts | 547 |
| Distinct `subject` texts | 896 |
| Top-level location of removed tests | `tests/specify_cli` 589; `tests/charter` 365; `tests/charter_offering` 341; `tests/runtime` 111; `tests/next` 93; `tests/architectural` 93; `tests/integration` 47; `tests/agent` 42; `tests/retrospective` 38; `tests/cli` 29; `tests/kernel` 21; `tests/acceptance` 21; `tests/missions` 20; `tests/glossary` 16; `tests/contract` 14; others below 12 each |
| Most frequent subjects | `charter.offering` 121; "charter CLI subcommands other than context (removed_commands.json)" 89; `charter.offering.drg` 46; "glossary pipeline (src/glossary)" 41; "dispatch routing, --brief, --dry-run, empty-charter fallback, glossary observation" 39; `charter` 36; "retrospective policy overrides from charter and config" 31; `charter.activation.synthesizer` 25; runtime internals deleted by WP02 (tiered template discovery, org/pack tiers, composition dispatch…) 25 |
| Most frequent reasons | "tests of the deleted governance package src/charter" 333; "tests of the deleted doctrine offering src/charter/offering" 236; "covered a charter subcommand pinned as removed…" 86; "…(fixture or data file of those tests)" 74; ruling (c) decision-input retirement 43; "the glossary pipeline left Core (Operator round-7 ruling)…" 41 |
| Explicit "Guarantee: / Consumers: / Consequence:" form | 53 records (49 pre-PR review, 2 WP08, 2 WP10) |

Growth of the file [V: record count at each commit touching it]: 782 at lane commit `f991ba12` (WP01, all `subject_deleted`); 1,887 at both lane tips and at landed commit `76775a11e1`; 1,939 at `0aba8445b9`; 1,973 at `e7ad884e`; 1,986 on `origin/main`.

**Retained elsewhere vs retired with its subject** [C]. The file has no field for this. Classification by this reader, by regular expression over `reason` (retention phrases such as "covered by/in", "kept in/as", "retargeted", "replaced by", "pinned by", "still checks", "restored"); treat as an estimate:

| Class | Records |
|---|---|
| `kind: subject_deleted` (retired with the deleted subject by definition; 2 of them also name retaining coverage) | 817 |
| `kind: retired`, reason states the behaviour no longer exists and names no retaining test | 805 |
| `kind: retired`, reason names a test, gate or repaired test that still holds the guarantee | 213 |
| `kind: retired`, neither pattern matched (read by hand: mostly "X no longer exists; Y now does Z", some naming a replacing test) | 138 |

So, on this estimate, about 213 to 350 of 1,973 records (11% to 18%) say where a guarantee continues; about 1,620 or more (82%) record retirement with the subject.

### B.2 Seventeen representative records, verbatim

Selected by this reader to span `kind`, work package and reason style; copied from `git show e7ad884e:tests/architectural/data/removed_tests.json`.

1.
```json
{
  "file": "tests/charter/activation/test_activation_engine_freeze_warning.py",
  "kind": "subject_deleted",
  "subject": "charter.activation.activation_engine",
  "reason": "tests of the deleted governance package src/charter"
}
```

2.
```json
{
  "file": "tests/charter_offering/agent_profiles/test_builtin_document_memo.py",
  "kind": "subject_deleted",
  "subject": "charter.offering, charter.offering.agent_profiles, charter.offering.artifact_kinds, charter.offering.drg, charter.offering.pack_paths",
  "reason": "tests of the deleted doctrine offering src/charter/offering"
}
```

3.
```json
{
  "file": "tests/specify_cli/charter_runtime/__init__.py",
  "kind": "subject_deleted",
  "subject": "specify_cli.charter_runtime",
  "reason": "tests of the deleted charter runtime ring (test package support)"
}
```

4.
```json
{
  "file": "tests/architectural/test_issue_matrix_json_migration_completeness.py",
  "test": "test_glossary_pack_names_the_json_artifact",
  "kind": "subject_deleted",
  "subject": "packs/built-in/glossary_packs/spec-kitty-core.glossary-pack.yaml",
  "reason": "Guarantee: the built-in glossary pack named issue-matrix.json. Consumers: none; Core no longer pins or ships the built-in pack (core-consumes-only-01MA3P9W), so the file is gone and the test read a missing path. Consequence: retired; glossary content is Open Packs' concern.",
  "work_package": "pre-PR review"
}
```

5.
```json
{
  "file": "tests/specify_cli/cli/commands/charter/__init__.py",
  "kind": "retired",
  "subject": "charter CLI subcommands other than context (removed_commands.json)",
  "reason": "covered a charter subcommand pinned as removed (activate/deactivate/interview/generate/synthesize/status/pack/org/mission-type/bundle/lint/...); the group keeps only the provider-backed context (FR-012, WP08)",
  "work_package": "WP03"
}
```

6.
```json
{
  "file": "tests/glossary/__init__.py",
  "kind": "retired",
  "subject": "glossary pipeline (src/glossary)",
  "reason": "the glossary pipeline left Core (Operator round-7 ruling); its capability is routed to Charter/Open Packs",
  "work_package": "WP03"
}
```

7.
```json
{
  "file": "tests/specify_cli/invocation/cli/test_dispatch.py",
  "test": "test_dispatch_missing_profile_exits_1_with_routing_error",
  "kind": "retired",
  "subject": "dispatch routing, --brief, --dry-run, empty-charter fallback, glossary observation",
  "reason": "Core routes nothing and loads no governance for an Op (FR-015, C-003): profile routing, the empty-charter generic-agent fallback, --dry-run, --brief governance references, glossary observations and the non-git charter-resolution exit have no behaviour left to verify.",
  "work_package": "WP03"
}
```

8.
```json
{
  "file": "tests/cli/commands/test_retrospect.py",
  "test": "TestCreateHarness::test_create_blocks_on_a_malformed_retrospective_policy",
  "kind": "retired",
  "subject": "retrospective policy override from .kittify/config.yaml",
  "reason": "retrospective policy is the Core default with no override (research R-11); a config block is no longer read, so it cannot be malformed",
  "work_package": "WP02"
}
```

9.
```json
{
  "file": "tests/next/test_internal_runtime_units.py",
  "kind": "retired",
  "reason": "Ruling (c), 20 December 2026: the runtime decision-input mechanism is retired for 4.0.0. Deleted with the runtime decision-input mechanism (audit steps, requires_inputs, significance and RACI evaluation).",
  "subject": "runtime.next._internal_runtime.raci (audit RACI inference and resolution) and the RACI schema models",
  "test": "test_infer_raci_for_prompt_step",
  "work_package": "WP05"
}
```

10.
```json
{
  "file": "tests/specify_cli/upgrade/migrations/test_charter_pack_cutover_keys.py",
  "kind": "retired",
  "subject": "specify_cli.upgrade.migrations.m_4_0_0rc6_charter_pack_cutover",
  "reason": "pinned the charter-pack cutover's key moves; the cutover migration is retired with the governance package (WP04 census)",
  "work_package": "WP04"
}
```

11.
```json
{
  "file": "tests/specify_cli/cli/commands/unit/test_config_show_origin_cli.py",
  "kind": "retired",
  "subject": "`config --show-origin` naming a project override (.kittify/overrides/templates) as a template's source",
  "reason": "Operator ruling (b), 2026-12-20: the Core template override tier is retired; the resolver reads only the Mission's recorded definition, and nothing under .kittify/overrides/ is read, deleted or rewritten. Guarantee recovered: the listing names the file a template is read from; no renderer reads an override any more, so naming one would be false. Replaced by test_a_project_override_file_is_not_named_as_a_source (the recorded copy is named, the user's file is left untouched).",
  "test": "test_a_project_override_is_named_as_the_source",
  "work_package": "WP07"
}
```

12.
```json
{
  "file": "tests/integration/test_governed_seam.py",
  "kind": "retired",
  "subject": "a refused step question stops next before the run advances",
  "reason": "Operator ruling, 21 Dec (\"Align with #8334 now\"): main's #8334 tests cover the same guarantee and are kept instead of the lane's parallel version. Guarantee: next asks the provider about the step it will issue before the run advances, and a refusal (or unavailability under an absent or refuse statement) leaves the run where it was. Consumers: next's governance gate (runtime_bridge._dn_governance_gate, ported from main). Consequence: none; covered by tests/runtime/test_governance_gate_composition.py::test_a_refusal_for_the_next_step_leaves_nothing_behind (stricter: the whole working tree is unchanged and the one question asked is (software-dev, plan)).",
  "test": "test_a_refused_step_question_stops_next_before_the_run_advances",
  "work_package": "WP08"
}
```

13.
```json
{
  "file": "tests/runtime/test_frozen_migration_template_sources.py",
  "test": "test_frozen_template_sources_are_unchanged_and_nothing_new_appears",
  "kind": "retired",
  "subject": "frozen migration-only template forks under specify_cli/missions/*/templates",
  "reason": "Operator ruling (b): WP10 deleted the frozen template trees under src/specify_cli/missions/{documentation,research,plan}/templates/ (19 files and a .gitkeep). Guarantee: those bytes stayed fixed so the 4.0.0rc8 stale-fork cleanup could recognise project copies by fingerprint. Consumers: only that cleanup, retired under Operator ruling (b) of 20 December 2026; nothing in src reads the trees (no caller of Mission.templates_dir, get_template or list_templates for a packaged Mission, no package-data include). Consequence: the wheel, which shipped them as package data, no longer does; init never installed them (its output is unchanged).",
  "work_package": "WP10"
}
```

14.
```json
{
  "file": "tests/specify_cli/acceptance/test_missing_artifacts_from_config.py",
  "test": "test_none_mission_falls_back_to_hardcoded_list",
  "kind": "retired",
  "subject": "specify_cli.acceptance fallback for a Mission with no recorded definition",
  "reason": "Operator answer 21 December 2026 (pre-PR review): accept refuses a Mission with no recorded definition with MISSION_DEFINITION_NOT_FOUND and the fallback file lists are removed. Guarantee: a Mission with no recorded definition was checked against Core's hardcoded optional list (_FALLBACK_OPTIONAL_ARTIFACTS). Consumers: accept and orchestrator-api accept-mission, which now refuse before any list is read. Consequence: the fallback is deleted; tests/specify_cli/acceptance/test_accept_requires_recorded_definition.py pins the refusal (human, --json, orchestrator envelope) and the declared required outputs.",
  "work_package": "pre-PR review"
}
```

15.
```json
{
  "file": "tests/cli/commands/test_owned_checkout_git_calls.py",
  "test": "test_every_command_has_a_pin_and_the_pins_cover_nothing_else",
  "kind": "retired",
  "subject": "exact git-subprocess count pin for owned-checkout commands (tasks status, setup-plan, context resolve)",
  "reason": "Operator ruling 21 December 2026 (Purpose before proxy). Guarantee: no extra git work on the owned-checkout path, checked without a clock. The exact count was a proxy: it went red when 3109128163 (Operator-approved plan check) let the fixture plan pass, so setup-plan took its commit path; the same 31 calls occur on origin/main with a plan main accepts, so no call was added. The real guarantee is covered per PR by tests/integration/test_owned_lifecycle_acceptance_e2e.py (one ownership validation per owned command with a planted control; an owned status read adds no git subprocess beyond the non-owned read) and nightly by tests/performance/test_owned_checkout_perf.py.",
  "work_package": "pre-PR review"
}
```

16.
```json
{
  "file": "tests/specify_cli/cli/commands/agent/test_tasks_move_task_seams.py",
  "test": "test_move_task_reexports_seam_symbol_by_identity",
  "kind": "retired",
  "subject": "identity re-export of every native callable of every tasks_move_task_* seam on tasks_move_task (#5629 split)",
  "reason": "Operator ruling 21 December 2026 (Purpose before proxy). Original purpose: when #5629 split tasks_move_task into tasks_move_task_* seams, existing tests patched and source imported helpers at their old address (tasks_move_task.<name>), so the split pinned every moved helper as an identity re-export there to keep those consumers working and every patch intercepting the real object. Why the assertion is inappropriate now: it required EVERY native callable of every seam, including new private helpers nothing reaches through tasks_move_task, to be re-exported, so a completeness check of one refactor became a permanent constraint that grew the facade on each change (it failed on the FR-016 fold's _mt_unresolved_workspace_reason). Guarantees kept elsewhere: tests/specify_cli/cli/commands/agent/test_tasks_patch_targets_live.py fails a patch whose target is no longer dispatched through its module (checked at retirement: 28 passed; every tasks_move_task.<name> referenced by tests resolves, apart from two planted names in that gate's own negative cases); a source import of a missing name fails at import (checked at retirement: all 114 `from ...tasks_move_task import` names in src resolve). The seam import-cycle check in the same file stays: the seams import tasks_move_task inside functions while tasks_move_task imports them at module scope, so a module-scope import would create a cycle.",
  "work_package": "landing review"
}
```

17.
```json
{
  "file": "tests/missions/test_mission_schema_unit.py",
  "test": "TestGetMissionForFeature::test_a_local_mission_yaml_is_not_looked_up",
  "kind": "subject_deleted",
  "subject": "get_mission_for_feature / get_mission_by_name refusers in specify_cli.mission",
  "reason": "Operator ruling 2026-12-21 (closeout, 'Remove in closeout'): the packaged mission.yaml files and the type-id fallback in core/worktree.py are removed, and with them the last caller of these always-refusing loaders. Core resolving no Mission Type configuration by name now holds by absence; the expected-artifact inventory reads the recorded definition and refuses MISSION_DEFINITION_NOT_FOUND (tests/git_ops/test_worktree.py).",
  "work_package": "closeout"
}
```

### B.3 `removed_commands.json` and `removed_commands_post_t001.json`

`removed_commands.json` [V]: `mission`, `base_sha` (`37ebc756…`), `command` (`tests/_support/base_capture.py --at 37ebc756…`), `what` ("commands the Mission removes; pinned once, never regenerated (additions go to added_commands.json)"), `source` (`contracts/cli-surface.md`, Removed), `commands`: **47** entries, each `{path, reason, backend_module}`:
`agent profile`, `agent profile get`, `agent profile list`, `agent profile show`, `agent retrospect synthesize`, `charter activate`, `charter bundle`, `charter bundle validate`, `charter consistency-check`, `charter deactivate`, `charter fetch`, `charter generate`, `charter interview`, `charter lint`, `charter list`, `charter mission-type`, `charter mission-type list`, `charter new`, `charter org` (+ `add`, `init`, `remove`, `validate`), `charter pack` (+ `assemble`, `asset`, `asset list`, `asset path`, `list`, `path`, `regenerate-graph`, `validate`, `vendor`), `charter preflight`, `charter resynthesize`, `charter status`, `charter synthesize`, `charter validate`, `doctor charter-packs`, `doctor mission-type`, `migrate activation-ledger`, `migrate charter-encoding`, `migrate rewrite-opposed-by`, `profiles` (+ `get`, `list`, `show`).

`removed_commands_post_t001.json` [V]: top-level `mission`, `work_package` ("WP03"), `what` ("commands removed after removed_commands.json was pinned (T001), by a later Operator ruling; WP05's tree check reads these as part of 'removed'"), `base_sha`, `commands` (21), `removed_behaviours` (8), `removed_behaviours_note`. Entry schema: `path`, `reason`, `backend_module`, `ruling`, optional `work_package`, and `option` for behaviours.

- `commands` (21): `glossary` and five subcommands (`conflicts`, `list`, `resolve`, `show`, `validate`; Operator round 7); `regen` (round 8); `doctor provenance` (round 8, WP04); `orchestrator-api answer-decision` (ruling (c), WP05); `tracker` and eleven subcommands, each marked "removed upstream on main by cb7f953327 (chore!: retire the tracker integration), taken in at the closeout rebase; not this Mission's removal".
- `removed_behaviours` (8): bare `migrate` centralisation move (round 12); `next --answer`, `next --decision-id`, `orchestrator-api next --answer`, `orchestrator-api next --decision-id` (ruling (c)); `config --show-origin` no longer names an override file (ruling (b), WP07); `dispatch --dry-run`, `dispatch --brief` ("Operator ruling, 2026-12-21 (T047, "Retire both"; supersedes round 8's restoration)").
- Net of the Mission's own command removals: 47 + 9 = 56 command paths (matches the tracer's "base minus the 56 removed paths"), less `agent profile` and `agent profile show`, which `added_commands.json` re-adds as the thin provider read. `added_commands.json` (8 entries): `mission-type add`, `mission add`, `init --mission-type`, `agent profile`, `agent profile show`, `mission-type record`, `mission record`, `upgrade --in-flight`.

---

## C. Breaking-change record and upgrade guide at `e7ad884e`

### C.1 `docs/changelog/unreleased/core-consumes-only.breaking.md` (18 entries) [R]

1. Governance machinery removed: "interview and synthesis, activation, presets and cascades, organization required floors, project-local packs, the doctrine graph, agent-profile and model routing, SPDD block substitution, the glossary pipeline".
2. `spec-kitty charter` keeps only `charter context`; removed: `activate`, `bundle`, `consistency-check`, `deactivate`, `fetch`, `generate`, `interview`, `lint`, `list`, `mission-type`, `new`, `org`, `pack`, `preflight`, `resynthesize`, `status`, `synthesize`, `validate`.
3. Removed outside the group: `profiles` (`list`, `show`, `get`), `agent profile list`, `agent profile get`, `agent retrospect synthesize`, `glossary` (`list`, `show`, `conflicts`, `resolve`, `validate`), `regen`, `doctor charter-packs`, `doctor mission-type`, `doctor provenance`, `migrate activation-ledger`, `migrate charter-encoding`, `migrate rewrite-opposed-by`.
4. No bundled Mission Type; explicit supply; `MISSION_DEFINITION_NOT_FOUND`.
5. A definition with an unexecuted field is refused (`MISSION_DEFINITION_UNSUPPORTED_FIELD`).
6. Incumbent governance files no longer read: `.kittify/charter/charter.md`, `charter.yaml`, `graph.yml`, `interview/`, `provenance/`, `synthesis-manifest.yaml`, `activation.yaml`, `.kittify/charter-packs/`, `.kittify/glossaries/`, the 3.2.7–rc5 project doctrine layer directory.
7. The template override tier retired (`.kittify/overrides/`, except `workflows/`); "There is no replacement override mechanism."
8. `dispatch` records an Op and nothing else; `--dry-run` and `--brief` removed; governance panel and free-text routing gone.
9. Nine shipped skills retired: `spk-charter-profile-load`, `spk-charter-governance`, `spk-charter-glossary`, `spk-charter-spdd-reasons`, `spec-kitty`, `spec-kitty-runtime-next`, `spk-admin-agent-config`, `spec-kitty-mission-system`, `spk-practice-semantic-compression`; `spk-practice-show-me` no longer bundles the Mermaid and PlantUML guides.
10. Agent-profile files no longer projected (`.claude/agents/*.md`, `.codex/agents/*.toml`); the Claude plugin bundle ships two skills and no agents.
11. Smaller surfaces: the 👤 marker in `agent tasks status`; `retrospective.enabled`; `doctor skills --json` `pack_skills`.
12. Bare `spec-kitty migrate` no longer moves shared files into `.kittify/overrides/`.
13. `orchestrator-api` design context: `charter_sha256` and the local governance block replaced by `definition_digest` and `governance` as `{provider, text}`.
14. Charter interview and synthesis retired "with no replacement in Spec Kitty".
15. The `/spec-kitty.charter` slash command and `spec-kitty-charter` command skill no longer installed.
16. `spec-kitty research` scaffolds only what the recorded definition supplies (open-packs#427).
17. `accept` refuses a Mission that recorded no definition; its own required and optional file lists are gone.
18. Core ships only the scaffold templates it reads: before, 61 templates under `specify_cli/assets/templates` "including architecture and analysis templates (ADR, C4, SWOT, AMMERSE, personas, journeys), Mermaid and PlantUML diagram examples and themes, onboarding, triage, structure maps, the REASONS canvas, a checklist and a how-to guide"; after, `AGENTS.md`, `claudeignore-template`, `vscode-settings.json`, `occurrence-map-template.yaml` and the Mission tracer-file formats; "the rest had no reader in Core and are identified for recovery in Open Packs".

Sibling fragments at `e7ad884e` [V: `git ls-tree`]: `core-consumes-only.changed.md`, `.internal.md`, `.upgrade-notes.md`, `core-consumes-only-upgrade.upgrade-notes.md`, `core-consumes-only-salvage.added.md`, `retire-runtime-decision-inputs.breaking.md`, `mission-definition-input.added.md`, `governance-provider-states.added.md`, `governance-report-notice.added.md`, `charter-provider.added.md`, `retire-internal-pack.internal.md`, `retire-pack-content-gates.internal.md`. `.internal.md` adds two removals not in the breaking list: the calibration gate (`specify_cli.calibration`, which "walked the deleted doctrine-graph resolver over the built-in pack graphs") and the `Mission`/`MissionConfig` loader.

### C.2 `docs/guides/how-to/installation/upgrade-to-4-0.md` [R]

Removed or no-longer-read surfaces the guide names, beyond C.1:
- Decision inputs: `requires_inputs`, `audit_steps`, per-step `raci` refused; `next --answer`, `next --decision-id`, `orchestrator-api answer-decision` gone; "there is no replacement in 4.0" (open-packs#433).
- Charter pairing: qualified on Charter `service-v0.1.0-rc.6` (contract `0.2.0-rc.6`, client 0.2.0rc6); any other contract refused with `CHARTER_CONTRACT_MISMATCH`. [V: `origin/main` has since adopted rc.7, commit `eb876dbcb6`.]
- Upgrade behaviour: `UPGRADE_IN_FLIGHT_MISSIONS` stop with `--in-flight wait|salvage`; `mission-type record` (salvage) with refusal codes; JSON keys `incumbent_governance_paths`, `overrides_no_longer_read`, `generated_copies_kept`, `release_notes`.
- "Limitations in other domains": Charter's adoption flow cannot yet carry a team's own material; Open Packs' `software-dev` `analyze` prompt still tells the agent to read `.kittify/charter/charter.md`; Open Packs' `qa` type's instructions run the removed `spec-kitty charter pack asset path`; Open Packs does not yet declare the `contracts/` output (open-packs#436).
- Section 4, "Recover governance files a release candidate overwrote": "Some 4.0 release-candidate tools could overwrite governance files a team had authored".
- The earlier project layout "(no `pack.yaml`, singular folder names, a different graph format) is not a pack Charter accepts as it is".

---

## D. PR #8393

API: `https://api.github.com/repos/open-kitty/spec-kitty/pulls/8393` (saved `gh/pulls_8393.json`); conversation `…/issues/8393/comments` (2 comments); review comments `…/pulls/8393/comments` (empty list); reviews `…/pulls/8393/reviews` (empty list). [V]

- Title: "Spec Kitty 4.0.0rc10: Core consumes governance and Mission Types, carries none (Operation Saving Grace)". Created 2026-12-21T15:11:45Z, merged 2026-12-21T20:56:30Z, head `feat/core-consumes-only` @ `0bed583142`, base `main` @ `eacde182c8`, `merge_commit_sha` `e7ad884e81`, 81 commits.
- No GitHub review objects and no inline review comments exist on the PR [V]. The review the body describes was done in-session: "each work package was reviewed by a subagent loaded with a reviewer profile, in a fresh context… All of them were briefed by me, the coordinating session, so none is independent of my framing. I wrote some fixes myself… Those were not separately reviewed beyond the gates that cover them." [R]

### D.1 Closed-issue list (61) [V: one API call per issue, saved under `gh/closed/<n>.json`]

The PR body says [R]: "There is no tracking issue for the Mission; #4893, #7299 and #7584 are fixed by it and recorded as fixed in the Mission's issue matrix. #8371, #8374, #8376, #6003, #5817, #5658, #3789, #3551, #3251, #2760, #2480 and #2661 and 33 further issues were added on the Operator's instruction by the 21 Dec Core triage passes (Ops `01MACX3X`, `01MAD0GK`, `01MAD180` and `01MAD3F1`). This branch removes or rewrites the surface each one names; each issue's triage comment gives the evidence." [V] The body lists 3 + 12 + 46 = 61 `closes` lines, so "33 further" undercounts by 13. Sampled triage comments (#2480, #4617, #8243) do carry the stated form: "Superseded by Saving Grace: the surface is removed on `feat/core-consumes-only`… Evidence: …".

**Creation month (verified from API `created_at`):** 2026-07: 5, 2026-08: 5, 2026-09: 21, 2026-10: 13, 2026-11: 12, 2026-12: 5.
**Age at closure (21 Dec 2026):** min 1 d, median 82 d, max 166 d; 20 of 61 were open 90 days or more; 43 for 60 days or more.
**Priority labels:** priority:P1: 14, priority:P2: 29, priority:P3: 18. Labelled `catfooding`: 13; `reliability`: 20; `domain:charter`: 40; `tech-debt`: 12.
All 61: `state: closed`, `state_reason: completed`, `closed_at` 2026-12-21 (verified: True).

#### S1 Charter authoring: interview / generate / synthesize / resynthesize (12 issues; created 2026-09-16 to 2026-12-02)

| # | Created | Age (d) | Labels | Title |
|---|---|---|---|---|
| #4615 | 2026-09-16 | 96 | domain:charter, priority:P2 | charter generate --json reports selected_directives it did not write |
| #4617 | 2026-09-16 | 96 | domain:charter, priority:P1 | A completed comprehensive interview leaves governance entirely at defaults |
| #4909 | 2026-09-22 | 90 | domain:charter, reliability, priority:P1, catfooding, from:qa, domain:cli | [bug] re-running charter interview replaces answers.yaml wholesale — a narrower (default) profile deletes prior answers, hand edits and every selected_* entry, exit 0, no backup |
| #5452 | 2026-09-30 | 82 | domain:charter, reliability, priority:P2, catfooding, from:qa | [bug] charter synthesize overwrites a committed 'charter new' artifact whose name matches a synthesis target — reports conflicts: [], exit 0 |
| #6847 | 2026-10-30 | 52 | domain:charter, reliability, priority:P3 | charter synthesize: concurrent refusals can prune a .failed/ dir another process just reported |
| #6958 | 2026-11-01 | 50 | windows, domain:charter, priority:P1, triage:repro-needed | [3.2.7][Windows] Charter resynthesis fails after activating a project directive |
| #7291 | 2026-11-06 | 45 | domain:charter, priority:P2, from:squad | charter resynthesize: --topic by id can resolve to a registration sidecar, and an owned companion tactic can't be regenerated |
| #7292 | 2026-11-06 | 45 | priority:P2, from:squad | charter synthesize: the additive-only check compares ids, not the path it writes |
| #7581 | 2026-11-12 | 39 | domain:charter, priority:P2 | charter generate writes a reduced charter.yaml when its graph load fails (org-layer edges dangle), instead of refusing |
| #7768 | 2026-11-20 | 31 | domain:charter, priority:P2 | charter resynthesize --topic aborts on every topic when an activated directive is missing from the built-in pack; provenance hashes go stale |
| #7828 | 2026-11-23 | 28 | domain:charter, priority:P1 | charter synthesize resets curated graph.yaml node labels to slug-derived names and re-stamps every artifact's provenance |
| #7977 | 2026-12-02 | 19 | domain:charter, priority:P2 | Charter synthesis reports success but leaves a stale direct-write manifest entry |

#### S2 Charter activation, deactivation, freshness cascade, SPDD activation (5 issues; created 2026-07-08 to 2026-12-14)

| # | Created | Age (d) | Labels | Title |
|---|---|---|---|---|
| #2480 | 2026-07-08 | 166 | domain:charter, status:deferred, priority:P3, tech-debt | charter-layer meta.json reads: route the two charter/activation sites through kernel.meta_decode |
| #2760 | 2026-07-17 | 157 | domain:charter, priority:P3, tech-debt | Freshness cascade doesn't model additive-only overlay validity vs newly-shipped built-in DRG nodes |
| #7911 | 2026-11-29 | 22 | domain:charter, priority:P3, from:qa | charter activate says a directive is already in force, but still rewrites provenance, the synthesis manifest and graph.yaml |
| #7964 | 2026-11-30 | 21 | domain:charter, priority:P2, from:qa | [bug] SPDD/REASONS is active in every project with no activated_* lists, so #877's "opt-in REASONS review gate" now applies to projects that never selected it |
| #8243 | 2026-12-14 | 7 | domain:agent-profiles, priority:P2 | charter deactivate agent-profile writes the deny list but profiles are still projected |

#### S3 Charter context, directive resolution, preflight, write-root, charter.yaml state (10 issues; created 2026-07-10 to 2026-12-20)

| # | Created | Age (d) | Labels | Title |
|---|---|---|---|---|
| #2521 | 2026-07-10 | 164 | workflow, domain:charter, priority:P1, usability | Charter-init harness-freshness preflight + deterministic intake inputs |
| #3356 | 2026-08-12 | 131 | priority:P1 | Anti-drift anchors (DIRECTIVE_032 / glossary / ADR) dropped under prod-scale governance compaction |
| #4000 | 2026-09-07 | 105 | domain:charter, reliability, priority:P1 | charter context: org-pack directives resolve to ids with no body — DirectiveRepository stores raw ids, looks them up normalized (regression from #3816) |
| #4196 | 2026-09-10 | 102 | priority:P2 | Compact charter review context reports success with unresolved selected directive stems on main |
| #4634 | 2026-09-16 | 96 | domain:charter, priority:P3, tidy-up, from:squad | Squad MINOR findings for PR #4629 (ambient charter-preflight warning dedup) |
| #5208 | 2026-09-27 | 85 | domain:charter, priority:P2 | Tag instruction statement authority: INVARIANT / REQUIRED / DEFAULT / EXAMPLE / BACKGROUND |
| #5411 | 2026-09-29 | 83 | domain:charter, reliability, domain:git, priority:P2 | charter write-root check refuses writes from a submodule's main working tree |
| #5449 | 2026-09-30 | 82 | domain:charter, reliability, priority:P1, catfooding, from:qa, domain:cli | [bug] charter context/sync from a subdirectory create a stray <subdir>/.kittify that hides the project — next: MISSION_NOT_FOUND, exit 0 |
| #5544 | 2026-10-01 | 81 | domain:charter, reliability, priority:P2, catfooding, triage:needs-investigation | .kittify/charter/charter.yaml silently rewritten to a 4-line stub during a mission run; downstream errors hide the cause |
| #8371 | 2026-12-20 | 1 | domain:charter, priority:P3, usability | Charter-connected project is told to run `spec-kitty charter generate` on every `next` |

#### S4 Packs, DRG, org/project doctrine layers, pack skills, pack fetch (10 issues; created 2026-08-07 to 2026-12-20)

| # | Created | Age (d) | Labels | Title |
|---|---|---|---|---|
| #3251 | 2026-08-07 | 136 | domain:charter, priority:P3, tech-debt, domain:skills | Follow-ups from #3246: rc35-migration seed authority, importlib.metadata except-audit, PACKS_ROOT fail-closed decision |
| #3805 | 2026-08-29 | 114 | domain:charter, priority:P3, tech-debt | DRG resolver promotes a procedure's soft `references` provenance link to an unconditional unbounded `requires` edge |
| #4984 | 2026-09-23 | 89 | domain:charter, reliability, priority:P1, catfooding, domain:cli, from:dev | [bug] configured missing organization pack fails open across governed consumers |
| #5760 | 2026-10-05 | 77 | domain:charter, domain:agent-profiles, reliability, priority:P1, catfooding, from:qa | [bug] a project doctrine override with one invalid field is silently dropped — charter context --json, profiles show --json and dispatch serve the built-in artifact and preflight --strict passes, exit 0 |
| #5770 | 2026-10-05 | 77 | domain:charter, priority:P2 | doctrine pack assemble drops most org-charter.yaml fields (required_* except directives, skill_namespace, activations, extends, org_name) |
| #5807 | 2026-10-06 | 76 | reliability, priority:P2, domain:skills, from:dev | [follow-up] skill verifier never reports a pack skill that is in force but was never installed |
| #7299 | 2026-11-06 | 45 | priority:P2, from:squad | Pack-path containment: a symlinked skills/ directory is unchecked, and pack-skill escapes appear on no report surface |
| #7423 | 2026-11-08 | 43 | domain:charter, reliability, priority:P2 | Pointer-only org packs are skipped by load_org_drg(strict=False) callers, so each surface sees a different org graph |
| #7584 | 2026-11-12 | 39 | reliability, priority:P3, catfooding | pack_fetch replaces an open-packs cache entry non-atomically, so a concurrent reader can see a half-written tree |
| #8374 | 2026-12-20 | 1 | priority:P3, domain:skills | Pack skills: a wrapper's `expands_to` is now `consumer_command` / `program` with `arguments` in the charter contract (charter ADR-0091) |

#### S5 Glossary pipeline (6 issues; created 2026-09-06 to 2026-11-05)

| # | Created | Age (d) | Labels | Title |
|---|---|---|---|---|
| #3889 | 2026-09-06 | 106 | epic, domain:charter, priority:P2, domain:glossary | Epic: Glossary coherence — post-3.2 lane |
| #5235 | 2026-09-27 | 85 | domain:charter, priority:P2, domain:glossary | Glossary S1: pure charter-owned pack evaluator (glossary_packs/enforcement.py) + cross-pack collision check |
| #5237 | 2026-09-27 | 85 | domain:charter, priority:P2, domain:glossary | Glossary S3: pack-driven terminology gate replaces the 2-term list (incl. #2830 casing sweep) |
| #5239 | 2026-09-27 | 85 | priority:P3, domain:glossary, domain:review | Glossary S6 (optional): wire glossary_check into the step executor and review gate over the pack evaluator |
| #5548 | 2026-10-01 | 81 | domain:charter, priority:P2, tech-debt, tidy-up, from:squad, domain:glossary | Unify the shipped-file fingerprint primitive and move the glossary term-surface memo into the glossary module |
| #7202 | 2026-11-05 | 46 | priority:P3, domain:glossary | SemanticCheckEvaluated recommended_action ignores strictness: off + high conflict records blocked=false with recommended_action=block |

#### S6 Bundled Mission Types, mission load path, type-id rules (7 issues; created 2026-07-15 to 2026-12-20)

| # | Created | Age (d) | Labels | Title |
|---|---|---|---|---|
| #2660 | 2026-07-15 | 159 | domain:charter, priority:P2, tech-debt | specify_cli/missions retirement — Remove software-dev template-selection fallback in mission.py (#2652-F) |
| #2661 | 2026-07-15 | 159 | domain:charter, priority:P2, tech-debt | specify_cli/missions retirement — Delete doctrine→.kittify copy step + specify_cli/missions type-dirs (#2652-D) |
| #4822 | 2026-09-21 | 91 | domain:charter, priority:P2, tech-debt | Unify the mission load-path onto one package root (retire duplicate src/specify_cli/missions/) |
| #4906 | 2026-09-22 | 90 | workflow, reliability, priority:P1, catfooding, from:qa, domain:cli, domain:mission-runtime | [bug] accept hard-requires the software-dev triple (spec.md/plan.md/tasks.md) for every mission type — documentation and research missions can never be accepted |
| #4983 | 2026-09-23 | 89 | domain:charter, priority:P2, catfooding, domain:runtime, domain:mission-runtime, from:dev | [architecture] custom mission runtime lacks canonical dossier, WP, review, accept, and merge lifecycle |
| #5817 | 2026-10-06 | 76 | priority:P3, tech-debt, domain:runtime | Order-dependent failure: test_owned_next_runtime walks fail with "Unknown mission type None" after test_composition_success_skips_legacy_dispatch[tasks] |
| #8376 | 2026-12-20 | 1 | priority:P3, domain:docs | docs/api/missions.md has no section for the `plan` Mission Type |

#### S7 Runtime decision inputs / audit gates (3 issues; created 2026-10-07 to 2026-10-08)

| # | Created | Age (d) | Labels | Title |
|---|---|---|---|---|
| #5853 | 2026-10-07 | 75 | reliability, priority:P3, domain:runtime, from:dev | [bug] next query mode previews a MEDIUM audit gate as approve/reject, but the answer validator refuses approve |
| #5855 | 2026-10-07 | 75 | reliability, priority:P3, domain:runtime, from:dev | [bug] re-polling a pending audit gate re-evaluates significance; runs paused before #5844 keep approve/reject |
| #5941 | 2026-10-08 | 74 | reliability, priority:P1, catfooding, from:qa, domain:runtime | [bug] a blocking audit gate in a custom Mission can never be answered — next --answer refuses 'Audit decisions require mission_owner_id to be set in inputs' and no command sets it; the run is wedged at the gate, exit 1 |

#### S8 Upgrade and migrations that wrote governance state (4 issues; created 2026-09-22 to 2026-10-08)

| # | Created | Age (d) | Labels | Title |
|---|---|---|---|---|
| #4893 | 2026-09-22 | 90 | reliability, priority:P1, catfooding, from:qa, domain:cli, domain:skills | [bug] upgrade from a 3.2.0-era project reports 'Upgrade failed.' (exit 1) after all migrations applied — its own provisioning step trips the tool-surface recheck, leaving agent surfaces undeployed until a second run |
| #5321 | 2026-09-28 | 84 | reliability, priority:P2, from:dev, domain:upgrade | Doctrine-id retirement migrations: answers.yaml never receives successors, and an unparseable surface warning is unreachable when detect() is false |
| #5470 | 2026-09-30 | 82 | domain:charter, reliability, priority:P1, catfooding, from:qa, domain:upgrade | [bug] upgrade of a charter-less 3.0.x/3.1.x project creates a charter.yaml it never had — implement then fails for every WP, upgrade exit 0 |
| #5934 | 2026-10-08 | 74 | domain:charter, domain:agent-profiles, reliability, priority:P2, catfooding, triage:repro-needed, from:qa, domain:upgrade | [bug] upgrade re-run after a failed 3.2.0 upgrade composes an empty charter.yaml — five language agent profiles are never deployed and doctor reports nothing, 'Upgrade complete!' exit 0 |

#### S9 Other rewritten surfaces (retrospect, import floor, typing, CI timing) (4 issues; created 2026-08-18 to 2026-10-10)

| # | Created | Age (d) | Labels | Title |
|---|---|---|---|---|
| #3551 | 2026-08-18 | 125 | priority:P3, tech-debt, from:squad, domain:cli, domain:docs | retrospect category diagnosis: robustness + docs follow-ups (from #3537 landing review) |
| #3789 | 2026-08-28 | 115 | domain:charter, priority:P2, triage:needs-revision, domain:runtime, domain:status | next cold-start import floor: lazy-load runtime_bridge / DoctrineService / status.models (architect-led) |
| #5658 | 2026-10-04 | 78 | priority:P3, tech-debt, domain:ci | Shard-timing capture of the next module fails 2 discovery-contract tests that pass under plain pytest |
| #6003 | 2026-10-10 | 72 | priority:P2, triage:needs-revision, tech-debt, domain:cli, domain:runtime | Narrow mypy --strict leftovers: runtime pydantic payloads, prompt_builder Any return, untyped charter_app decorator |


Grouping by surface is this reader's, from titles and labels [C]. What the dates show: 10 of the 61 were opened in July and August 2026, 21 in September; the two oldest (#2480, #2521) predate the removal by more than five months. Twelve carry `tech-debt`; three of those ask outright to retire or unify the duplicate mission load path that this PR removed (#2660 and #2661, both titled "specify_cli/missions retirement…", July; #4822 "Unify the mission load-path onto one package root (retire duplicate src/specify_cli/missions/)", September).

### D.2 CI folds [R: PR body and the two conversation comments]

- First full run on `a277de478a`: one real failure (`tests/characterization/test_trio_pure_cores.py`: fixtures built a Mission with no recorded definition, which `accept` now refuses); "Fail-fast cancelled 13 shards".
- Folds "each judged for purpose first (Operator, 21 Dec)": working version returned to `4.0.0rc10`; stale references to deleted code removed from gates ("allow-lists, inventory rows, anchors, format/PT baselines, an archived manifest row, a live doc"); gates whose subject was deleted retired with records ("inert schema slots, catalog single reader, charter synthesis no-op, charter `_io`, charter writer scan"); real violations fixed in the branch's own code (destructive guard, `kernel.git`, placement seam, `MISSION_META_UNREADABLE`, dead public symbols made private).
- Accept-fixture sweep: "118 test files that call `accept` and 60 that reach it indirectly found 24 such failures and nothing else".
- FR-016 pre-review gate: three cases that recorded `no_new_failures` although nothing was tested now record `no_coverage`; "Two predate this branch."
- Last full run before merge [R: issue #8399 body]: "`2 failed, 3277 passed`", both of the count/stale-entry kind (`files_measured 228 != table length 226`; a stale `UNROUTED_SRC_ALLOWLIST` entry for the deleted `plan_validation.py`). Fixed by hand in landed commit `c53daf0293` [V: commit subject "drop the routing allowlist entry of the deleted plan_validation module; set the battery timing count to the table"].
- A correction recorded in the body: two tests first called known reds on `main` were not; one was a local artefact ("leftover `src/charter` bytecode in the coordinator's checkout"), the other "is red because of this PR" and was fixed.

### D.3 Operator rulings recorded in the PR [R]

- "Land on rc.6, then adopt rc.7" (Charter qualification; handshake refuses other contracts).
- The working version stays `4.0.0rc10`: "released only once qualified and tested"; the PR "bumps nothing and tags nothing".
- `tests/cli/commands/test_owned_checkout_git_calls.py` retired ("an exact git-process count; the guarantee stays in `test_owned_lifecycle_acceptance_e2e.py` and the nightly perf test").
- The src-reachability guard "keeps its purpose with wheel-package and named-anchor checks instead of `>= 156`"; "the tripped scanned-file floors now prove the walk against `git ls-files`"; "Untripped count floors are left for #8394."
- `test_move_task_reexports_seam_symbol_by_identity` retired (recorded as a specimen on #8399).
- Left to the Operator: "merging, tagging the release, and deleting the remote branches". [V] The three `kitty/mission-core-consumes-only-01MA3P9W*` remote branches still exist.

---

## E. Issues #8394 and #8399, and Operation Shattered Glass

### E.1 #8394 [V: `gh/issues_8394.json`, `gh/issues_8394_comments.json`]

"Gate tests prove non-vacuity with hard-coded counts that break on every legitimate deletion". Open; created 2026-12-21T15:20Z; labels `priority:P2`, `tech-debt`, `domain:ci`, `from:dev`. One comment.
- Body [R]: three kinds: (1) corpus-size non-vacuity floors (`_SCANNED_FILE_FLOOR` and similar at 960 to 1,472; `_CORPUS_FLOOR_NAMES = 3430`; `SANITY_FLOOR = 1000`; inline `>= 156` packages, `>= 262` files, and others in `tests/docs`); (2) exact counts of a declared list (`== 11`, `== 35`, `== 49`, `== 149`, `EXPECTED_PROVIDER_COUNT = 6`); (3) violation-count ratchets ("a different case… each one should name the violations it counts, not only their number"). Proposal: decide first whether each gate should exist; replace floors with named anchors, wheel-package coverage or planted fixtures; replace exact counts with content assertions; keep violation ratchets keyed on named entries. Out of scope: performance budgets and protocol constants.
- Comment (triage, Op `01MACX3X`) [R]: "the general home for count-based non-vacuity proofs. It subsumes #5498's surviving items… Closing #5498 as superseded is put to the Operator." [V] #5498 is closed `not_planned` (2026-12-21).

### E.2 #8399 [V: `gh/issues_8399.json`, `gh/issues_8399_comments.json`]

"Retire hand-synced counts, stale-entry failures and numeric ratchets from the gate suites (umbrella; #8394 covers non-vacuity floors)". Open; created 2026-12-21T19:29Z; labels `priority:P2`, `tech-debt`, `domain:ci`. Three comments.
- Body [R]: four categories with approximate counts from a grep heuristic (±10%): **A** stored counts that must equal another artefact (~8 sites); **B** allowlists, baselines and inventories that fail on a stale entry ("~95 gate files carry a stale-entry assertion"); **C** shrink-only ratchets keyed on a number (~12 constants); **D** non-vacuity floors and exact list counts (#8394; ~41 inline asserts, ~12 named floors, ~20 `len(...) == N`). Phases: 1 = A and B (subject deleted); 2 = D (#8394); 3 = C and B (subject present). Acceptance criteria include "Deleting or renaming a source file, test file, module or CI job never requires editing a number, or a list in an unrelated gate, to keep CI green." Governance section: charter Standing Order #5 ("NON-VACUOUS call-site gate (concrete floor + self-mutation test)") and Allowlist Policy (a) conflict with phases 1 to 3.
- Comment 1, Operator ruling (21 Dec): "Purpose before proxy already overrides it." Applies to Standing Order #5 and Allowlist Policy (a); "This issue's phases may proceed without a prior charter change".
- Comment 2, Operator note (21 Dec): "Standing Order #5 was likely misguided. We might want to revisit it, or drop it entirely." Tracked as #8400 (open) [V].
- Comment 3, specimen: `test_move_task_reexports_seam_symbol_by_identity`, "a remediation assertion that became a permanent constraint"; asks the investigation to "look for more of this class. These are completeness checks written to prove one refactor or migration was finished… which then stayed as standing gates."

### E.3 Shattered Glass pull requests [V: `gh/pulls_84xx.json`; merged state also checked against `origin/main`]

| PR | Title | State | What it retired or replaced | What it explicitly left |
|---|---|---|---|---|
| #8425 (batch 1) | "[#8399] Stop failing gates on counts and stale entries a deletion leaves behind" | merged 2026-12-22T08:35Z (`430ef95577`); 4 commits, +57/−27, 8 files | Four assertions: stored `files_measured` == table length (`test_battery_roster_budgets.py`); every `UNROUTED_SRC_ALLOWLIST` entry matches a tracked file (`test_every_src_file_is_routed.py`); no timing key names a gone file (`test_integration_next_shard.py`, now tolerated to a 10% cap shared with the battery); `_G6_CONSUMER_COUNT = 10` (`test_owned_checkout_single_authority.py`). | "`files_measured` is now unchecked after the producers write it… nothing reads the field"; remaining category B stale-entry checks; category A in the per-module timing tables (`module_test_count`, `validate_module_tables`) and the roster and shard counts. |
| #8429 (batch 2) | "[#8399] Retire four architectural gates the research squad found without proven value" | merged 2026-12-22T10:11Z (`e854dca1df`); +49/−2,833, 21 files | `test_transition_guard_shrink_only.py`; `test_coord_read_residuals_closeout.py` and `_gate_read_callshape.py`; `test_event_log_writes_gate.py` (Operator ruling "retire now"; "that protection is knowingly given up"); `test_commit_recipe_strings.py` (Operator ruling "retire"). Basis: a four-lens research squad (catch history vs friction edits; SonarCloud and dead-code evidence; redundancy against Wayfinder at `bda2dd1`; an opposed lens that planted 18 violations). | ADR `2026-10-14-1` Confirmation section and `docs/architecture/event-ledger-writers-and-readers.md` still describe the event-log gate; `packs.yml` keeps `fetch-depth: 0`. Observed friction: deleting the four gates needed edits in seven other files that list gates by name. |
| #8430 (batch 3) | "[#8399] Retire exemption machinery that no longer exempts anything" | merged 2026-12-22T11:25Z (`c0b868e5b6`); +173/−999, 37 files | Empty exemption loaders and files for `test_clock_call_ban.py`, `test_clock_import_ban.py`, `test_lock_primitive_ban.py`, `test_no_follow_symlinks_apply_ban.py`; two empty os-detect files; text-walk count floors in `test_ratchet_positional_anchor_ban.py` replaced by named files; `test_ruff_pytest_style_baseline.py` no longer fails on an entry whose file was deleted; 34 per-file ignores for deleted files removed from `ruff.toml`; contributor guidance. Ruling: "Drop tool, remove causes" (the stale-allowlist prune tool was never pushed). | The 1,163-path formatter-debt exclude list and its ratchet ("0 defects caught, about 42 friction edits"; needs a repository-wide reformat, #4506, open); the `.py` floor `>= 262` (taken up in #8448); #5199 for closure. |
| #8439 (batch 4) | "[#8399] Remove the uncalled research validators and policy audit log" | merged 2026-12-22T15:06Z (`7c09334e83`); +134/−1,049, 17 files | `specify_cli.validators.research` (418 lines; proposed to Open Packs as a guard asset, open-packs#472) and `specify_cli.policy.audit` (140 lines); 57 dead-symbol allowlist lines; `_CORPUS_FLOOR_NAMES`/`_CORPUS_FLOOR_MODULES` and `_FILES_SCANNED_FLOOR = 960` (destructive-op routing) replaced by a comparison of the scan with `git ls-files` (`_scan_non_vacuity.scan_coverage_shortfall`). The body records the destructive-op floor "was re-pinned after every deletion wave (1428, 975, 969, 964, 960)". | #8427 filed (deferred acceptance invariants never verified; ruled a bug outside Shattered Glass); `skills/render_versions.py` not dead; frozen event-ledger page; whether the version-bump rule applies to a subpackage `__init__.py`. [V] #2321 and #5199 are closed `not_planned` (2026-12-22). |
| #8448 (batch 5) | "[#8394] Prove architectural gates' scan reach against git instead of file-count floors" | **open**, not merged at fetch time; 3 commits, +173/−117, 19 files | Nine gates' file-count floors (`> 100`, `> 40`, `> 1000`, `>= 33` "re-pinned six times (120, 56, 55, 54, 53, 33)", `>= 3`, `>= 1472` "re-pinned eight times", `>= 262`). | "other floors (for example in `tests/docs`, `tests/ci` and a few census gates) remain"; #8399 category C. |
| #8434 | "docs(charter): describe Core 4.0 as it is; Standing Order #5 to one principle" | **open**, not merged; `closes #8400` | Rewrites `.kittify/charter/charter.md`; Standing Order #5 becomes "A gate must name the guarantee it protects and who relies on it; a gate that cannot is not added, and one that no longer can is retired."; Allowlist Policy (a) rewritten ("A stale entry… never fails a gate… No tooling is built to maintain allowlists."); ADR `2026-09-30-1` marked Superseded. | "Gates whose code still fails on a stale entry, such as the hand-curated lists and the dead-symbol `GONE` check, are referred to Shattered Glass under #8399." |

[V] On `origin/main` (`fc3e52318e`): the five retired gate files, `_exemptions/__init__.py`, `_lock_ban_exemptions.py`, `validators/research.py` and `policy/audit.py` are absent (present at `e7ad884e`). `_FILES_SCANNED_FLOOR` is still present in `test_mutation_ownership_routing.py` (33) and `test_overwrite_ownership_routing.py` (3), and `MIN_SCANNED_FILES`-style floors remain in the clock, lock, os-detection, no-follow and root-vacuous scans: that is #8448's unmerged scope.

### E.4 Settled by Shattered Glass (do not reopen)

1. **The charter conflict is ruled**: Purpose before proxy overrides Standing Order #5 and Allowlist Policy (a) (Operator, 21 Dec, #8399 comment). The phases need no prior charter change.
2. **Four gates are retired with recorded rationale and authority** (#8429), two by explicit Operator ruling, including one whose unique protection was "knowingly given up" (the event-log writer ledger).
3. **A stale entry whose subject was deleted no longer fails** the four batch-1 sites and the PT baseline; empty exemption machinery is removed from four ban gates; `ruff.toml` carries no ignores for deleted files.
4. **No prune or maintenance tooling for exemption lists** (Operator, 22 Dec: "Drop tool, remove causes"); the four-step test (guarantee still relevant? evidence non-redundant? exemption mechanism needed? tooling needed?) is the recorded method.
5. **Scan non-vacuity is proven against the tracked tree** (`git ls-files`), not by a count or by named anchors alone, for the dead-symbol and destructive-op gates (#8439, after its reviewers showed anchors passed on a scan that had lost whole subpackages).
6. **Dead production code goes in its own batch**; a module that cannot serve generically as a Mission Type guard is deleted from Core, with research-specific material proposed to Open Packs (open-packs#472).
7. Tracker: #5498, #5199 and #2321 are closed `not_planned`.

### E.5 Left open

- #8399, #8394 and #8400 are all open.
- #8448 (batch 5) and #8434 (charter amendment) are open pull requests.
- #8399 category C (count-keyed ratchets: `INLINE_META_READ_FLOOR`, `_COORD_WRITER_FLOOR`, `_LIVE_HIT_FLOOR`, name-compose and short-id baselines, os-detection counts) is untouched in the four merged PRs.
- Category B for a subject that is still present but no longer violating; the hand-curated lists and the dead-symbol `GONE` check still fail on a stale entry.
- Category A beyond the four batch-1 sites: per-module timing tables, roster and shard counts. No merged PR body reports these done.
- #8394 floors in `tests/docs`, `tests/ci` and the census gates named as out of scope in #8448.
- The formatter-debt exclude list and ratchet (#4506, open).
- #8427 (deferred acceptance invariants) and #8428 (replace the `runtime`/`mission_runtime` import allowlists with an executor-application seam contract), both open.
- The specimen class from #8399 comment 3 (completeness checks from a finished refactor kept as standing gates): one further instance retired (`test_coord_read_residuals_closeout.py`); no survey result for the class is recorded in the PR bodies.
- The squad's synthesis itself is not in the repository: "The four-step answers for each list and each retained safety gate are in the Shattered Glass synthesis, available from the owner session" (#8430 body).

---

## F. Pre-rebase lane history

Remote refs [V: `git branch -r | grep core-consumes`]: `origin/kitty/mission-core-consumes-only-01MA3P9W` (tip `ee3ae2e9c6`, 21 Dec 09:36Z), `…-lane-a` (tip `01775ddd2d`, 21 Dec 08:00Z), `…-lane-b` (tip `572090f1b5`, 21 Dec 09:05Z). No `origin/feat/core-consumes-only` ref exists; the PR head is `refs/remotes/pr/8393` (`0bed583142`).

### F.1 The three named commits [V: `git show --shortstat`]

| Commit | Date (UTC) | Subject | Files | Insertions | Deletions | Reported | Match |
|---|---|---|---|---|---|---|---|
| `bf01d585d2` | 18 Dec 08:31 | refactor(WP01)!: delete the governance package and its ring | 333 | 35 | 91,004 | 91,004 / 35 | exact |
| `f991ba12e9` | 18 Dec 08:33 | test(WP01): delete the tests of deleted code, with a removed-test map | 785 | 4,700 | 176,989 | 176,989 / 4,700 | exact |
| `937a51ab2b` | 19 Dec 16:12 | feat(WP04)!: retire the migrations the deletion breaks; registry imports again | 32 | 124 | 7,723 | 7,723 / 124 | exact |

All three are on lane-a and lane-b only; none is an ancestor of `main`. The WP01 sequence on the lane, five commits in five minutes [V]: `b8deb0bcc2` pin the base-revision facts (7 files, +10,661); `072545f47c` move Core-owned assets and utilities (200 files, +144/−3,240); `bf01d585d2`; `91fa12210d` build without the pack hook and the pin (7 files, +9/−346); `f991ba12e9`. The removal records' `base_sha` `37ebc75699` is the lane-a merge commit immediately before this sequence.

### F.2 Lane base, commit counts, tip-vs-base [V]

- Lane base on `main`: `09c76ee62f` (18 Dec 05:27Z) = `git merge-base` of each of the three branches with `origin/main`, with `eacde182` and with `pr/8393`; it equals `meta.json` `baseline_merge_commit` and `lanes.json` `planning_commit_sha`. `meta.json` `mission_base_sha` is the earlier `bd6146695c` (17 Dec).
- lane-a's tip is an ancestor of lane-b (`git merge-base lane-a lane-b` = lane-a tip), so lane-b is the full implementation history: WP01 to WP10 on lane-a, then WP11.

| Ref | Commits since `09c76ee62f` (all / non-merge / merges / first-parent) | Tip vs `09c76ee62f` |
|---|---|---|
| Mission (coordination) branch | 498 / 498 / 0 / 498 | 75 files, +6,641 |
| lane-a | 660 / 618 / 42 / 257 | 2,907 files, +63,924 / −505,325 |
| lane-b | 708 / 661 / 47 / 454 | 3,004 files, +65,142 / −506,801 |

lane-b first-parent commits by day: 18 Dec 80; 19 Dec 127; 20 Dec 191; 21 Dec 56. Non-merge commits on lane-b that are not on the Mission branch: 200; on the Mission branch and not on lane-b: 37.

### F.3 How the lane history relates to the 81-commit PR branch [V]

1. **Squash.** `0d58638e9e` "feat(kitty/mission-core-consumes-only-01MA3P9W): squash merge of mission" (21 Dec 09:40:32Z), single parent `09c76ee62f`: 3,005 files, +65,191 / −506,801. It equals `meta.json` `merged_commit`. Its tree differs from the lane-b tip by 7 files (+234/−185); which files was not examined. The object is in the clone but no remote ref contains it.
2. **Split and rebase.** The first seven commits of the PR branch all carry author time 21 Dec 09:40 (the squash time) and sit directly on `eacde182` (80 `main` commits after the lane base): one commit per area. Landed SHAs and shortstats:

| # | Landed commit | Subject | Files | + | − |
|---|---|---|---|---|---|
| 1 | `343afa1ac8` | refactor!: remove the governance packages, packs and their tests | 1,496 | 8 | 374,264 |
| 2 | `35d35f6baf` | feat(runtime): run a Mission from its recorded definition and explicit supply | 227 | 3,938 | 39,960 |
| 3 | `d311ad20cb` | feat(core): consult the Charter through one provider seam | 69 | 885 | 15,143 |
| 4 | `c31d2fa3a2` | refactor(cli): reduce Core's command shells and their rendering | 274 | 6,918 | 13,308 |
| 5 | `58c7aad7c7` | feat(upgrade): consolidate the 4.0.0 migration, gate in-flight work, bump to 4.0.0 | 115 | 2,591 | 19,954 |
| 6 | `76775a11e1` | test: update gates, CI and records for the consumes-only Core | 629 | 40,555 | 40,703 |
| 7 | `697b465932` | docs: document the consumes-only Core and add changelog entries | 113 | 2,103 | 3,415 |
| 8 | `bd6b2bbdc5` | chore(core-consumes-only-01MA3P9W): record Mission artefacts and bookkeeping | 77 | 6,936 | 6 |

   Commit 1 alone removes 374,264 lines in 1,496 files: the lane's separate "delete the package" (91,004), "delete its tests" (176,989) and later retirements are folded into it. The per-WP lane commits, including the three in F.1, do not exist on `main`.
3. **Closeout and CI folds.** Commits 9 to 81 (21 Dec 11:10Z to 19:54Z) are individual fixes, retirements and records; 59 commits existed at the first reported CI head `a277de478a`, 22 more followed.
4. **Rebase-merge.** `main` received 81 commits `343afa1ac8…e7ad884e81`; trees identical to the PR branch, subjects identical, SHAs different (committer rewritten at 20:56Z). No commit carries a `cherry picked from` line, although the PR body says #8334 was "brought onto the branch with `cherry-pick -x`"; that provenance is not visible in the landed commit bodies.

Totals for the landed range `eacde182..e7ad884e`: 3,110 files, +73,961 / −522,286 (`git diff --shortstat`).

---

## G. Core's own architecture records about the removed machinery (state at `eacde182`)

[V] `git ls-tree -r eacde182 docs/adr docs/architecture`: 246 Markdown files under `docs/adr` (`1.x` 13, `2.x` 38, `3.x` 139, `4.x` 55, READMEs included, plus one at the top level) and 59 under `docs/architecture`. Between `eacde182` and `e7ad884e` **no ADR was added or deleted and no ADR status changed**; the only ADR touched is `docs/adr/4.x/2026-10-17-1-explicit-migration-ledger.md`, which gained "Amendment 2026-12-19 (Mission core-consumes-only-01MA3P9W, FR-019: retiring shipped migrations with the code they need)". The decision to remove the machinery is not a Core ADR; the Mission cites Wayfinder ADR-0007. `AGENTS.md`/`CLAUDE.md` on main says of the earlier records: "their ADRs remain as history" and "Earlier direction notes in ADRs `2026-10-16-1` and `2026-10-03-1` are history."

### G.1 ADRs under which the machinery was built (65 selected by keyword on file name and title; decision text is each ADR's own `description` frontmatter, verbatim)

Status counts in this selection: 57 Accepted, 5 Proposed, 3 Superseded.

| Date | Status (at eacde182) | ADR file (docs/adr/…) | Title | Decision (the ADR's own `description` frontmatter, verbatim) |
|---|---|---|---|---|
| 2026-01-27 | Accepted | `1.x/2026-01-27-10-per-feature-mission-selection.md` | ADR 10: Per-Feature Mission Selection | Moves workflow-type choice from project setup to each Mission's specify step, letting research, documentation, and software-dev work coexist in one repository. |
| 2026-02-23 | Accepted | `2.x/2026-02-23-1-doctrine-artifact-governance-model.md` | Doctrine Artifact Governance Model | Stores directives, tactics, styleguides, and mission assets as typed schema-validated repository artifacts, and compiles charter bundles from them, not from prose. |
| 2026-02-23 | Accepted | `2.x/2026-02-23-2-living-glossary-context-and-curation-model.md` | Living Glossary Context and Curation Model | Puts term ownership in domain contexts, curation rules in doctrine, and enforcement in a runtime hook, so terminology drift is caught while the work happens. |
| 2026-03-25 | Accepted | `2.x/2026-03-25-1-glossary-type-ownership.md` | ADR: Glossary Primitive Type Ownership and the Kernel Package | Relocates stdlib-only glossary value types into the kernel package so doctrine stops importing from specify_cli and the container dependency direction holds. |
| 2026-04-04 | Accepted | `3.x/2026-04-04-2-mission-type-mission-and-mission-run-terminology-boundary.md` | Mission Type, Mission, and Mission Run Terminology Boundary | Separates three colliding nouns: Mission Type is the reusable blueprint, Mission is the tracked item under kitty-specs, Mission Run is the persisted runtime session. |
| 2026-04-08 | Accepted | `3.x/2026-04-08-1-global-kittify-machine-level-runtime.md` | ADR 1 (2026-04-08): Global `~/.kittify/` as Machine-Level Runtime | Makes ~/.kittify the machine-level runtime that init bootstraps, leaving per-project .kittify directories holding nothing but project-specific state. |
| 2026-04-08 | Accepted | `3.x/2026-04-08-2-package-bundled-templates-sole-source.md` | ADR 2 (2026-04-08): Package-Bundled Templates as Sole Source | Templates resolve only from the installed package: the GitHub tarball download path and the template-root flag are deleted, leaving one env override for maintainers. |
| 2026-04-08 | Superseded | `3.x/2026-04-08-3-global-skill-installation-per-project-symlinks.md` | ADR 3 (2026-04-08): Global Skill Installation with Per-Project Symlinks | Skills live canonically under ~/.kittify/agent-skills/<agent>/ and projects reference them by symlink, with a file-copy fallback where symlinks are unavailable. |
| 2026-04-08 | Accepted | `3.x/2026-04-08-4-charter-doctrine-not-init-time.md` | ADR 4 (2026-04-08): Charter and Doctrine Are Not Init-Time Concerns | Strips the doctrine interview and default application out of init; a charter is authored afterwards via /spec-kitty.charter against an already-created project. |
| 2026-04-14 | Accepted | `3.x/2026-04-14-2-agent-skills-renderer-for-codex-and-vibe.md` | ADR 2 (2026-04-14): Agent Skills Renderer for Codex and Vibe | Adds a scoped renderer emitting per-command SKILL.md packages for Codex and Vibe only, installed additively and tracked through an ownership manifest. |
| 2026-04-15 | Accepted | `3.x/2026-04-15-2-explicit-empty-charter-selections-remain-empty.md` | ADR 2026-04-15-2: Explicit Empty Charter Selections Remain Empty | An empty paradigm, directive, or tool selection compiles to empty; the charter compiler may never silently expand an explicit empty list into shipped defaults. |
| 2026-04-17 | Accepted | `3.x/2026-04-17-1-charter-synthesizer-adapter-seam.md` | Charter Synthesizer — Adapter Seam and Provenance Identity | Defines the synthesizer adapter as a runtime-checkable protocol with optional batch generation, isolating non-deterministic prose behind a deterministic pipeline. |
| 2026-04-17 | Accepted | `3.x/2026-04-17-2-charter-synthesizer-atomicity.md` | Charter Synthesizer — Atomicity via Stage + Ordered Promote + | Synthesis writes into a staging tree, validates, then promotes files in a fixed order with the manifest last, so a crash cannot leave a half-promoted doctrine tree. |
| 2026-04-19 | Accepted | `3.x/2026-04-19-6-harness-owned-generated-artifact-charter-handoff.md` | Harness-Owned Generated-Artifact Charter Handoff Contract | Fixes the layout and identity rules the harness must satisfy for generated doctrine YAML before it is promoted from the staging tree into the live doctrine tree. |
| 2026-04-22 | Accepted | `3.x/2026-04-22-5-glossary-chokepoint-p95-measurement.md` | Glossary Chokepoint p95 Latency Measurement | Confirms the 50 ms p95 budget for the glossary chokepoint with measured sub-linear scaling, keeping the per-step semantic scan off the agent loop critical path. |
| 2026-05-12 | Proposed | `3.x/2026-05-12-2-wp06-charter-encoding-chokepoint-PROPOSED.md` | PROPOSAL: Charter-content encoding chokepoint location (WP06) | Proposes a single charter-content read chokepoint that hard-fails on non-UTF-8 input with an opt-out flag, rather than retrofitting eighteen scattered read sites. |
| 2026-05-16 | Accepted | `3.x/2026-05-16-1-doctrine-layer-merge-semantics.md` | ADR: Doctrine Layer Merge Semantics — Field-Level Merge with Collision Warnings | Doctrine layers combine by field-level overlay with explicit collision warnings, preserving partial project overrides instead of replacing whole artifacts. |
| 2026-05-18 | Accepted | `3.x/2026-05-18-1-monorepo-charter-scope.md` | ADR-8: Monorepo charter scope via `CharterScope` abstraction | Introduces CharterScope to resolve the nearest enclosing configured scope in a monorepo, while single-project behaviour stays byte-identical to the prior path. |
| 2026-05-19 | Accepted | `3.x/2026-05-19-1-retrospective-default-policy-architecture.md` | Retrospective Default-on Policy Architecture | Retrospective generation becomes a deterministic pure-Python module on by default at mission boundaries, because agent invocation is too slow and irreproducible. |
| 2026-05-24 | Accepted | `3.x/2026-05-24-1-charter-freshness-ux-contract.md` | ADR: Charter Freshness UX Contract | Establishes one freshness vocabulary across the charter command family, anchored by a tri-state graph identity carried on every decay report the lint engine emits. |
| 2026-05-24 | Accepted | `3.x/2026-05-24-2-pack-augmentation-vocabulary.md` | ADR: Pack Augmentation Vocabulary — `overrides` and `enhances` as Declarative | Adds mutually exclusive overrides and enhances fields to five doctrine artifact kinds, making full replacement versus field-level augmentation a declared intent. |
| 2026-05-24 | Accepted | `3.x/2026-05-24-3-shipped-to-built-in-cutover.md` | ADR: `shipped` → `built-in` Vocabulary Cutover for Doctrine Layer Label | Renames the doctrine layer label from shipped to built-in across identifiers, messages, and CLI JSON output in one breaking cutover with no deprecation window. |
| 2026-06-26 | Accepted | `3.x/2026-06-26-1-single-authority-seam-and-call-site-gate.md` | ADR: Single-Authority Seam + Call-Site Gate for Resolution Boundaries (Phase | Handle canonicalization and surface-authority choices move behind one sanctioned seam policed by an AST call-site gate; the blind primitive stays blind to avoid recursion. |
| 2026-07-14 | Accepted | `3.x/2026-07-14-2-doctrine-to-core-mission-type-resolution-unification.md` | ADR: Doctrine → Charter → Core Mission-Type Resolution Unification (governance first) | `resolve_mission_type_context` becomes the one charter-mediated mission-type resolver; an unknown type hard-errors instead of defaulting or being inferred from `template_set`. |
| 2026-07-15 | Proposed | `3.x/2026-07-15-1-doctrine-offers-charter-activates-runtime-consumes.md` | ADR: Doctrine Offers, Charter Activates, Runtime Consumes Only Activated (default-charter provisioning) | Doctrine packs stay pure catalogues, charter activation becomes one mechanism covering mission types, gates and assets, and the loop consumes only activated artefacts. |
| 2026-07-16 | Proposed | `3.x/2026-07-16-2-mission-type-step-authority-and-template-vocabulary.md` | ADR: Steps are the mission-type building block; "template" is a doctrine artefact kind | A step is the mission-type building block — the existing ACTION node enriched, not a new node kind — while `template` narrows to one doctrine artefact kind. |
| 2026-07-18 | Proposed | `3.x/2026-07-18-1-charter-yaml-authoring-authority-and-extractor-retirement.md` | ADR: charter.yaml is the authoritative structured source; charter.md is a curated companion; retire the prose→triad extractor | `charter.yaml` becomes the authoritative structured charter owning activation state, `charter.md` becomes a curated companion, and the prose-to-triad extractor retires. |
| 2026-07-19 | Accepted | `3.x/2026-07-19-2-skill-projection-copies-not-symlinks.md` | Skill projection delivers copies, not symlinks | Skill projection always copies files rather than symlinking a machine-global root, ending cross-project action-at-a-distance; stale symlinks convert on the next upgrade. |
| 2026-07-21 | Superseded | `3.x/2026-07-21-1-in-tension-with-drg-edge.md` | in_tension_with and reconciles_tension DRG edges (retiring opposed_by) | Retires `opposed_by` for symmetric, non-transitive `in_tension_with` plus `reconciles_tension` DRG relations, so tension is one traversable graph edge. |
| 2026-07-21 | Accepted | `3.x/2026-07-21-2-glossary-first-order-doctrine-artefact.md` | ADR: promote the glossary to a first-order doctrine artefact (GLOSSARY_PACK kind), retire the runtime glossary, and deliver terminology enforcement as an executable ASSET gate | The glossary is promoted to a charter-activatable `GLOSSARY_PACK` artefact kind, the runtime glossary retires, and terminology enforcement ships as an executable ASSET gate. |
| 2026-07-22 | Accepted | `3.x/2026-07-22-1-gate-binding-content-vs-relationship.md` | ADR: gate bindings reuse `mission_step_contract` — the content-vs-relationship principle | Gate bindings reuse `mission_step_contract` instead of earning a kind: promote only distributable content artefacts, attach relationships and configuration to existing ones. |
| 2026-07-26 | Accepted | `3.x/2026-07-26-1-drg-edges-are-the-canonical-relationship-authority.md` | ADR: DRG edges are the canonical artefact-relationship authority; inline `references:` blocks are pre-DRG residue to be migrated and retired | DRG edges become the only artefact-relationship vocabulary; 559 inline `references:` entries migrate to `*.graph.yaml` fragments and the field closes to relationship growth. |
| 2026-07-26 | Accepted | `3.x/2026-07-26-2-doctrine-artefact-pack-layout-convention.md` | ADR: doctrine artefacts live at `<type>/<pack>/[<category>/]<name>` — misplacement is an error, not invisibility | Doctrine artefacts must sit at `<type>/<pack>/[<category>/]<name>`; a file placed directly under `<type>/` is a loud error rather than silently invisible to the loader. |
| 2026-07-26 | Accepted | `3.x/2026-07-26-3-impacts-edge-subsumes-in-tension-with.md` | ADR: a signed `impacts` edge subsumes `in_tension_with` — one relation, sign carries the direction of effect | A signed `Relation.IMPACTS` edge subsumes `in_tension_with`: one directed relation whose numeric sign carries the direction of effect, with negative values meaning tension. |
| 2026-07-28 | Accepted | `3.x/2026-07-28-1-progressive-disclosure-of-doctrine-context.md` | ADR: doctrine context is delivered as navigable links, not inlined bodies — `when`/`reason` carry the fetch guidance | Doctrine context arrives as navigable links: `requires` edges resolve eagerly and inline, `suggests` edges ship as `when`/`reason` fetch guidance, with an `--include-all` hatch. |
| 2026-08-02 | Accepted | `3.x/2026-08-02-1-charter-wheel-assessment.md` | ADR: Charter-Wheel Assessment — Extractable in Principle, Cut Over Kernel→Doctrine→Charter as One No-Partial Follow-On | `src/charter` carries zero `specify_cli` import edges and is extractable in principle, but the kernel, doctrine and charter wheels must cut over together, never in stages. |
| 2026-08-05 | Accepted | `3.x/2026-08-05-1-mission-type-availability-before-kind-promotion.md` | ADR: Sequence Charter-Activation-Driven Mission-Type Availability Ahead of Mission-Type-as-ArtifactKind; Land It With Mission-Tree Resolution Unification as One Slice | Sequences charter-activation-driven mission-type availability ahead of mission-type-as-ArtifactKind, landed with mission-tree resolution unification as one slice. |
| 2026-08-13 | Accepted | `3.x/2026-08-13-1-built-in-mission-subtree-stays-nested-retire-legacy-step-contracts.md` | ADR: The built-in mission subtree stays nested and self-contained; retire the legacy step-contract surface | Keeps the nested per-type packs/built-in/missions/ bundle canonical (no flattening) and retires built_in_step_contracts in favour of the unified MissionStep model. |
| 2026-08-13 | Accepted | `3.x/2026-08-13-1-mission-type-roster-layering-seam.md` | ADR: Mission-Type Roster Layering Is the Availability Slice, Not the Kind-Promotion Slice | Adds a layered, pack-aware mission-type lookup and a flat org/project roster layout. Availability slice only: mission-type is not promoted to an ArtifactKind. |
| 2026-08-13 | Accepted | `3.x/2026-08-13-2-gates-are-declarative-asset-backed-doctrine-artefacts.md` | ADR: Transition gates are declarative, asset-backed, first-class doctrine artefacts | Replaces the named-Python-handler gate registry with a declarative `gate` kind whose asset runs as an allowlisted interpreter plus argv, confined, after the trust check. |
| 2026-08-13 | Accepted | `3.x/2026-08-13-4-executable-doctrine-runs-only-from-trusted-publishers.md` | ADR: Executable doctrine runs only from trusted publishers (built-in trusted by position; TOFU for the rest) | Gate assets run only from trusted packs: built-in by install position; others via a user-home TOFU store keyed on a local executable-surface hash. Untrusted is BLOCKING. |
| 2026-08-13 | Proposed | `3.x/2026-08-13-5-local-daemon-amortizes-doctrine-parse-and-caches-gate-verdicts.md` | ADR: A local loopback daemon amortizes doctrine parse and caches deterministic gate verdicts (direction) | Direction-setting ADR: a local loopback daemon holds parsed doctrine and a content-hash-keyed verdict cache, making gate execution a warm API call rather than a cold subprocess. |
| 2026-08-13 | Accepted | `3.x/2026-08-13-6-gate-outcomes-carry-severity-operator-strategy-decides-effect.md` | ADR: Gate outcomes carry a typed severity; an operator-configured error-handling strategy decides the CLI effect | Gate outcomes carry a typed severity; an operator strategy maps it to the CLI effect. The default blocks at BLOCKING only; trust failures are always BLOCKING. |
| 2026-08-16 | Accepted | `3.x/2026-08-16-1-pack-metadata-manifest-unification.md` | ADR: Unify Pack Metadata on a Single Manifest — Enumerated Constituents + Delegated Lineage | Unifies the two divergent pack manifests (counts vs enumerated) onto one canonical pack-manifest schema for every pack type, splitting authored lineage from generated constituents. |
| 2026-08-16 | Accepted | `3.x/2026-08-16-2-open-packs-is-source-of-truth-for-built-in-doctrine.md` | ADR: Open-packs Is the Source of Truth for Built-in Doctrine; Core Pins and Fetches It (amended) | Built-in doctrine is authored in spec-kitty-open-packs; core pins it by commit and fetches the verified tree, so consumers see no change (amended 2026-10-19; was a CI re-vendor). |
| 2026-08-16 | Accepted | `3.x/2026-08-16-3-spec-kitty-internal-is-a-public-org-pack-not-force-shipped.md` | ADR: spec-kitty-internal Is One Public Org Pack, Consumed via the Org Tier, Never Force-Shipped | The internal maintainer pack is one public artifact (open-packs catalog #16), consumed as an org-tier pack and kept out of the core wheel — not secret, just not shipped. |
| 2026-08-16 | Accepted | `3.x/2026-08-16-5-operator-config-env-expansion-seam.md` | Operator configuration resolves through one kernel env-expansion seam; committed provenance stores tokens | One kernel ${VAR} expander plus a two-tier .kitty.env seed the process env; committed provenance stores SPEC_KITTY_* tokens, never resolved paths. |
| 2026-08-28 | Accepted | `3.x/2026-08-28-1-project-path-convention-override-precedes-doctrine.md` | ADR: A project path_conventions override precedes the doctrine default, without changing the blocking policy | A project path_conventions override remaps resolved accept directories ahead of the mission-type doctrine default, leaving the #3783 blocking policy unchanged. |
| 2026-08-31 | Accepted | `3.x/2026-08-31-1-expected-artifacts-loader-relocation.md` | ADR: Relocate the expected-artifacts.yaml loader authority into charter, sibling error model | The canonical expected-artifacts.yaml loader moves into charter/activation for one shared authority under C-001, keeping MalformedManifestError and ManifestSchemaError as siblings. |
| 2026-09-14 | Accepted | `3.x/2026-09-14-1-census-floor-ratchet-adjudication.md` | ADR: Census-Floor Ratchets — Per-Ratchet Adjudication (Tripwire, Retire, Retire, Keep-Property) | Per-ratchet verdicts on the #4315 census-floor ratchets: the routed-meta floor is deleted outright, golden-count and shard markers retire, property gates stay. |
| 2026-09-20 | Accepted | `3.x/2026-09-20-1-canonical-mission-type-source.md` | ADR: Org-aware mission-type loader + `path_conventions` doctrine slot (full charter convergence deferred to #2652) | Makes the mission-type loader org-aware and adds an additive `path_conventions` charter doctrine slot; full convergence onto charter mission types is deferred to #2652. |
| 2026-09-21 | Accepted | `3.x/2026-09-21-1-kebab-canonical-doctrine-artifact-slug.md` | ADR: kebab-case canonical doctrine artifact slug — id/slug decoupling, single slug authority, manifest-driven bundle validation | Kebab-case canonical slug for project doctrine artifacts, set by one slug_for authority and a manifest-driven bundle validator; id/slug decoupled, filename migration dropped. |
| 2026-09-27 | Accepted | `3.x/2026-09-27-1-pack-skills-share-commands-through-charter-packs.md` | ADR: pack skills — share and co-maintain agent commands through charter packs | Accepted: a charter-activatable `skill` doctrine kind so teams share and co-maintain agent commands through pack tiers, not private per-user copies. |
| 2026-09-29 | Accepted | `3.x/2026-09-29-1-catalog-languages-states-and-reserved-unknown.md` | ADR: Catalog languages — four states and the reserved unknown value | Accepted: catalog.languages keeps absent, empty and recognised states and gains a reserved unknown value, with a regenerate-only precedence bypass and tech-agnostic doctrine. |
| 2026-09-30 | Accepted | `4.x/2026-09-30-1-allowlist-ratchets-are-priced-debt.md` | ADR: allowlist ratchets are priced debt | Accepted: an allowlist costs CI on every run and keeps a known defect alive, so each entry has an owner and an ending condition; a defect-class gate closes with no allowlist. |
| 2026-10-03 | Accepted | `4.x/2026-10-03-1-charter-read-write-service-strangler.md` | ADR: replace charter reads and writes through a staged Java service strangler | Define the staged transition from the Python charter implementation to a per-worktree Java read service and, later, Java write adapters. |
| 2026-10-05 | Accepted | `4.x/2026-10-05-3-org-packs-ship-their-builtin-override-sanction.md` | ADR: org packs ship their own built-in override sanction | An org pack lists the built-ins it replaces in a pack-root replaceable-builtins.yaml; doctor doctrine honours it for that pack only, and the consumer can revoke it. |
| 2026-10-06 | Accepted | `4.x/2026-10-06-2-charter-offering-active-charter-and-activation-presets.md` | ADR: charter offering, active charter and activation presets | A Charter Pack bundles charter components with activation presets applied by charter activate; the doctrine names are cut over with no aliases or shims. |
| 2026-10-11 | Accepted | `4.x/2026-10-11-2-a-pack-declares-its-level-in-pack-yaml.md` | ADR: a Charter Pack declares its level in pack.yaml | Every Charter Pack declares its level (built-in, org or project) in pack.yaml; loading refuses a pack whose declared level disagrees with where it is configured. |
| 2026-10-12 | Superseded | `4.x/2026-10-12-2-charter-extraction-to-its-own-repository.md` | ADR: the charter becomes an external contract package in its own repository | The charter becomes an external contract package in its own repository, consumed through charter.offering.api; precondition #645 is now GA-gating. Extends 2026-08-02-1. |
| 2026-10-16 | Accepted | `4.x/2026-10-16-1-extract-charter-offering-first-activation-rework-post-ga.md` | ADR: extract the charter offering layer first as the GA gate leg; the activation rework rides the post-GA stable line | Charter extraction splits by seam: offering extracts first as the 4.0.0 GA gate leg; the activation drain/rework moves off-gate to CLI 4.x stable. Amends 2026-10-12-2. |
| 2026-10-17 | Accepted | `4.x/2026-10-17-1-explicit-migration-ledger.md` | ADR: the applied-migration ledger is an explicit, two-partition record that is the execution authority for what has run | An explicit two-partition migration ledger replaces metadata.yaml and the version window as the authority for what has run; selection becomes ledger-diff. |
| 2026-10-19 | Accepted | `4.x/2026-10-19-1-activation-ledger-persists-deactivation.md` | ADR: one activation ledger persists deactivation, and nothing silently reinstalls it | Activation state moves to one git-tracked file, .kittify/charter/activation.yaml, with a persistent deny-list so a deactivated charter artifact stays deactivated. |
| 2026-10-20 | Accepted | `4.x/2026-10-20-1-command-skills-use-spec-conformant-names.md` | ADR: command skills use spec-conformant spec-kitty-<command> names, and Antigravity gets its commands as skills | Command skills are renamed spec-kitty-<command> by one naming authority, Antigravity becomes a command-skill agent, and the home writer is scoped to configured agents. |
| 2026-10-31 | Accepted | `4.x/2026-10-31-1-charter-write-budget-for-repository-scale-projects.md` | ADR: a charter-write budget for repository-scale projects, and why 2 s is not it | A charter write command is budgeted by a structural round-trip count and a ratio to the cost of reading the same project; the 2 s CLI budget stays for typical projects. |


Reading aid, by this reader [C]: the sequence in the table is (a) Feb 2026, doctrine as typed repository artefacts compiled into a charter, and a living glossary enforced by a runtime hook; (b) Apr 2026, package-bundled templates as the sole source, a machine-level `~/.kittify`, charter authored after `init`, the synthesizer; (c) May 2026, layered doctrine with field-level merge, `overrides`/`enhances`, monorepo scope, the freshness contract; (d) Jul to Aug 2026, the DRG as the relationship authority, the `doctrine → charter → core` mission-type seam, "doctrine offers, charter activates, runtime consumes" (Proposed), glossary and gates promoted to doctrine kinds, trusted publishers; (e) 16 Aug 2026, Open Packs becomes the source of truth for built-in doctrine and Core pins and fetches it; (f) Sep to Oct 2026, pack skills, org override sanctions, charter offering and activation presets, pack levels, the activation ledger; (g) Oct 2026, three successive extraction decisions: a staged Java service strangler (2026-10-03-1), the charter as an external contract package in its own repository (2026-10-12-2, Superseded), offering extracted first with the activation rework after GA (2026-10-16-1).

### G.2 Architecture pages on the machinery at `eacde182` [V: titles from frontmatter]

`docs/architecture/06_unified_charter_bundle.md`; `activation-ledger-and-charter-contract.md`; `charter-backend-service-future.md` ("Charter Backend Service (Future — Backlog)"); `charter-pack-usage-journey.md`; `charter-synthesis-drg.md`; `doctrine-kinds.md`; `doctrine-relationships.md`; `governed-profile-invocation.md`; `mission-gates.md`; `mission-system.md`; `mission-type-resolution.md` ("the doctrine → charter → core seam"); `org-doctrine-layer.md`; `profile-load-reliability.md`; `retrospective-learning-loop.md`; `spdd-reasons.md`; `calibration/{documentation,erp-custom,research,software-dev}.md`; plus the living C4 pages `00_landscape/README.md`, `04_implementation_mapping/README.md`, `diagrams/02_containers/README.md`, `diagrams/03_components/README.md`. The PR modified 25 pages under `docs/architecture/` (retired in place with `doc_status: deprecated` and a 4.0.0 banner, or edited); none was deleted [V: `git diff --name-status eacde182 e7ad884e -- docs/architecture`].

---

## H. Pawl and Claw and other prior genealogy or ratchet research in Core

### H.1 Pawl and Claw [V]

- Not on `main`. It lives on the lab branch `origin/claude/jolly-noether-nsp4d6` (tip `258785b8b9`, 14 Dec 2026; 52 commits ahead of its merge-base with `main`), under `custodian-lab/pawl-and-claw/`: `synthesis.md` (427 lines), `wayfinder/README.md`, `wayfinder/findings.md` (224 lines), `wayfinder/0001-wayfinder-pawl-and-claw.patch`, `open-packs/0001-growth-cap-tactic.patch`, `open-packs/README.md`. Commits: `ee24a7a9b1` (first synthesis), `6838c758c5`, `bf8039fcac`, `a8ceace1e2` ("Pawl and Claw pages for Wayfinder, held here because the Wayfinder push was refused"), all 13 Dec. A second lab ref, `origin/claude/custodian-lab-ops` (tip `e32aab80f7`, 19 Dec), preserves the lab dispatcher's Op records and holds no `custodian-lab/` tree.
- What it says [R: `synthesis.md`, `wayfinder/README.md`]: "Custodian Laboratory, 13 December 2026. Commissioned by the Captain under K5… Core `origin/main` at `230580366`. Nothing here is a decision." Question: "Have the architectural ratchets caused significant friction in maintaining the Legacy/Core CLI repository?" Verdict: "No: in the evidence window the friction they caused is real, small and local."
- Stated limits [R]: "One runner, no delegate. The clone's history starts 2026-11-02 (3,003 commits), so 'over time' means the last six weeks… No experiment was run beyond one already-made observation on PR #8189."
- Answer in brief [R]: (1) "Most of what is called a ratchet in Core is an adjustable budget with a one-line toll, and it is adjusted routinely." (2) "The interaction hypothesis is mostly not supported… One weaker chain is real and observed: a gate that measures by test location or import form makes authors add a second test for behaviour another test already covers." (3) "The real costs sit elsewhere: in descriptions that claim more than the mechanism does ('shrink-only', 'drain by'), in historical measurements kept as limits (ratios, floors), and in two gates whose measurement conflicts with another rule." (4) "Several ratchets demonstrably protect value".
- Directly relevant to the removed machinery [R: section C]: the charter activation boundary allowlist "went 235 to 227"; its comment said "Drain target: 4.0.0 GA (charter extraction precondition, #6099)" while "The charter's 2026-12-10 note says the seam work is successor architecture, not a Legacy 4.0.0 gate. The drain target no longer exists as stated."
- Relation to later events [V, C]: Pawl and Claw's window (2 Nov to 13 Dec) ends eight days before Saving Grace. The friction #8394 and #8399 record on 21 Dec arose under a deletion of about half a million lines in one change, a condition outside that window; the Pawl and Claw verdict and the Shattered Glass findings are therefore about different loads, not contradictory measurements. Unshackled Kitty's delegate D summarises it as: "Architectural ratchets caused no significant friction; the only obstructing limit was the git-spawn budget (demoted, #8060)."

### H.2 Other prior research on `main` [V]

- `kitty-ops/research/01MA7986D0FQ78TV4Z8ECPD5PH/` (Operation Unshackled Kitty; last commit `8e17145fb6`, 19 Dec): `research.md`, `A-acceptance-identity.md`, `B-lanes-axes.md`, `C-entrypoints-recovery.md`, `D-genealogy.md`, `E-opposed.md`. `D-genealogy.md` ("Delegate D: evidence genealogy (issue tracker + git history)") is an existing genealogy method applied to the consolidation area, not to governance: 165 classified issues in 11 clusters; nine "Genealogy chains (incident → axis → residual → new issue)"; growth measurements (for example `consolidation/` at about 40.0k lines, "Roughly 7× in 3.5 months"; the AGENTS.md consolidation section from 169 to 6,260 words). Its stated pattern: "every chain adds a *new evidence source or exemption* to the closed-world gate… and each new source becomes the subject of its own trust/residual issues." It also indexes prior Wayfinder research (Independent Lives, Crime Scene, Switchyard, Hidden Treasure, Evolutionary Bridge) and states the gap: "none of these records quantifies the issue tracker as a genealogy (§4) or groups the open backlog by a single structural change (§3)".
- Ratchet ADRs on `main`: `docs/adr/3.x/2026-09-14-1-census-floor-ratchet-adjudication.md` (Accepted; "Per-ratchet verdicts on the #4315 census-floor ratchets: the routed-meta floor is deleted outright, golden-count and shard markers retire…") and `docs/adr/4.x/2026-09-30-1-allowlist-ratchets-are-priced-debt.md` (Accepted; "an allowlist costs CI on every run and keeps a known defect alive, so each entry has an owner and an ending condition; a defect-class gate closes with no allowlist"; proposed as Superseded by open PR #8434).
- Related branches (not read in depth): `origin/kitty/mission-ratchet-baseline-census-gate-remediation-01M3EW3Z`, `origin/issue-6773-decisions-ratchet-deadlock-budget`.
- No file on `main` contains the word "pawl" outside the three Unshackled Kitty files; no genealogy of the governance machinery itself exists in Core [V: `git grep -i -E 'pawl|genealog' origin/main`].

---

## Appendix: commands and sources

- Mission record: `git ls-tree -r origin/main kitty-specs/core-consumes-only-01MA3P9W/`; files read from the working tree at `fc3e52318e`.
- Removal records: `git show e7ad884e:tests/architectural/data/{removed_tests,removed_commands,removed_commands_post_t001,added_commands,deletion_set}.json`.
- Changelog and guide: `git show e7ad884e:docs/changelog/unreleased/core-consumes-only.breaking.md`, `git show e7ad884e:docs/guides/how-to/installation/upgrade-to-4-0.md`.
- API (all under `https://api.github.com/repos/open-kitty/spec-kitty/`): `pulls/8393`, `issues/8393/comments`, `pulls/8393/comments`, `pulls/8393/reviews`, `issues/<n>` for the 61 closed issues, `issues/8394`, `issues/8394/comments`, `issues/8399`, `issues/8399/comments`, `issues/8400`, `pulls/8425`, `pulls/8429`, `pulls/8430`, `pulls/8439`, `pulls/8448`, `pulls/8434`, `issues/{8427,8428,5199,2321,5498,4506}`, `issues/{2480,4617,8243}/comments`, and `search/issues?q=repo:open-kitty/spec-kitty+is:{pull-request,issue}+"Shattered Glass"`.
- Lane history: `git merge-base`, `git rev-list --count`, `git diff --shortstat`, `git show --shortstat` on `origin/kitty/mission-core-consumes-only-01MA3P9W{,-lane-a,-lane-b}`, `pr/8393`, `0d58638e9e`.
- ADRs: every `docs/adr/**/*.md` and `docs/architecture/**/*.md` at `eacde182` read with `git show`; index in `adr_index.json`.
- Not done: the per-commit shortstat of all 661 lane commits (stopped; it required fetching most blobs); the full text of the WP prompts and the 24 review-cycle files was sampled, not read end to end; `status.events.jsonl` was counted, not read; Wayfinder, Open Packs and Charter records cited by the Mission were not opened by this reader.
