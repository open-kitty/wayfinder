---
okf_version: "0.2"
title: "Operation Crossroads, evidence: record of experiment X-D"
description: "A delegate's record for experiment X-D: a sampled classification of Core's tests by what would transfer to another implementation. Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, crossroads, experiment, tests, verification, assurance]
related:
  - research/operation-crossroads-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the Operation
> Crossroads research session, on experiment X-D (a sampled classification of the test estate, with planted breaks) (profile `reviewer-renata`; a top-tier model
> of the lead's own model family), 21 December 2026. Its text is unchanged; only the front matter and this note are
> added. The delegate was started by the session's lead with a written brief. It shares
> the lead's harness and brief, not its context or conclusions. It is not independent
> corroboration, and nothing in it is decided.
>
> Paths that begin `/tmp/claude-0/s/766853066813/scratchpad/crossroads/` are the
> research session's scratch space, which no longer exists. What was kept from it is in
> this record: `prep/` and `u1/` records are the pages of this folder, and `definitions/`,
> `x-b/`, `x-c/`, `journeys/` and `u1/mining/` are under [probes](../probes/); transcripts,
> logs and files from directories named `out` are in an archive there, and the traces'
> scratch files in a second. Paths that
> begin `/home/user/` are the session's read-only checkouts of the repositories, at the
> revisions each record names.

# X-D — verification assets: guarantee or structure?

*A spike record. Research evidence for the Architect's decision; it decides nothing. Subject: Core at B1,
`open-kitty/spec-kitty` `e7ad884e`. Written by one delegate of the session lead, sharing the lead's brief and
yardstick, so not independent of either. All classifications are one reader's; nobody has checked them by a second reading.*

**The caution, first.** 90 test functions out of 24,003 in the nine strata (37,657 in the estate, 3,263 test files) were read.
That is indicative, not a measurement. Ten tests per stratum cannot separate 10% from 40% within a stratum. Every
proportion below has its sample size beside it.

## Hypothesis, budget, exit criteria (as fixed before the baseline existed)

- **Hypothesis:** "In a stratified sample of the merged Core's tests, at least a third assert behaviour observable at a
  boundary a successor would also have (CLI contract, record contents, lifecycle guarantees), and would transfer with
  fixture changes only."
- **Confirms:** at least 1/3. **Refutes:** fewer than 1/10. **Inconclusive:** between. Reported per stratum.
- **Budget:** 90 minutes, hard stop. **Started** 21:01:41 UTC, 21 December 2026 (container clock). **Finished** 21:59:13 UTC (about an hour of the 90 minutes).

## Outcome

**Inconclusive by the criterion as written: 11 of 90 (12%; 95% interval about 7 to 21%).** The result sits just above the
refuting line and well below the confirming one. The confirming arm (a third) lies outside the interval.

What the one number hides, in order of use:

1. **The knowledge is worth more than the tests.** A further 37 of 90 (41%) assert an outcome that a successor would also
   owe, but act through an internal function or patched internals. The sentence survives; the test must be written again.
   Together, 48 of 90 (53%; about 43 to 63%) assert something worth keeping. 42 of 90 (47%) do not transfer at all.
2. **Few of the ready-made tests assert a guarantee.** 29 of 90 (32%) bear on a requirement or guarantee the yardstick
   names. Only 5 of 90 (6%; about 2 to 12%) do that *and* transfer with fixture changes: C7, U3, U7, U9, O8.
3. **Where they are is uneven.** All 11 come from four strata: machine interface 4 of 10, CLI 3 of 10, upgrade 3 of 10,
   consolidation 1 of 10. Status, lanes, `next` and Events gave 0 of 40; architectural tests gave 0 of 10 at any grade.
4. **A small suite outside the draw is the best asset found**: 72 plain-language scenarios that drive the installed CLI
   (below). They were in neither the population nor the sample, because they are not Python tests.

**How far the verdict depends on my reading of "fixture changes only".**

| Reading | Of 90 | Weighted by stratum size | Verdict by the criterion |
|---|---|---|---|
| Strict: the test already acts at the boundary (CLI, orchestrator command) | 11 (12%) | 14% | inconclusive |
| Also counting 6 "thin" tests: one internal call over an on-disk project format, a one-line adapter | 17 (19%) | 20% | inconclusive |
| Counting every test whose assertion survives, whatever must be rewritten | 48 (53%) | 55% | would confirm, but this is not what was hypothesised |

**A second method agrees on the strict figure.** A static scan of all 24,003 functions (`entry_scan.py`) finds 3,346 (14%)
that reach a CLI runner or a CLI subprocess at all, and half of those also patch something. It agrees with 10 of my 11 (it missed
U7, whose helper is in another file), so it undercounts slightly. A test that never touches the boundary cannot pass
the strict reading, so the strict share of the estate is unlikely to be far above 15%.

**The boundary itself is an assumption.** I took "a successor" to be another implementation of the *same* CLI verbs, record
files and orchestrator envelope. The yardstick says some of these are not guarantees: the status store's layout, the nine
states, a worktree per work package, the orchestrator verb set. For a successor that changes them, X2, X3, X9, O3, O9 and O10
fall away or need a rewrite, leaving the 5 of 90 in point 2, whose command lines would still change.

## Method

1. Map by syntax tree over `tests/` (`estate.py`).
2. Nine strata by path rule, first match wins (`draw.py`), then `random.Random("20261221:<stratum>").sample(..., 10)` over the
   functions sorted by file, class and line. The seed was fixed before any test body was read. An extra ten were drawn from
   everything outside the nine strata (Z) and are kept out of every total.
3. Each test read with its helpers; classified in `classify.py`; tables generated from it.
4. All 100 sampled functions were run unbroken: all pass (`run_sample.log`).
5. Breaks planted in my own worktree of `e7ad884e` (`breaks.py`, `breaks.log`).

Repeat: `python3 estate.py src && python3 draw.py && python3 classify.py`.

**Classes.** *Entry:* CLI; API (an `orchestrator-api` command); FILE (one call over an on-disk project format); INT (internal
symbol); MOCK (internal symbol with internals patched, or an assertion on a call); REPO (this repository's own source, CI or
test tooling). *Transfer:* **F** fixture changes only; **R** same assertion, the act or arrangement rewritten; **N** not at all.
A mock-call assertion counts as R only when it maps to a record one could read instead (X5).

## The estate

- 3,647 Python files under `tests/`; 3,263 test files; **37,657 test functions** (parametrised cases not multiplied).
- By kind, first match: architectural 2,326; marked `integration` 8,214; `unit` 12,562; `contract` 585; other markers only
  13,414 (mostly `fast` and `git_repo`); unmarked 556. The markers say how a test runs, not what it asserts: `unit` and
  `integration` do not predict transfer.
- 1,178 functions have golden, snapshot, baseline or parity in their name or path. 8,511 (23%) use a mock or patch in their own body.
- 2,202 functions sit in files whose name carries a four-digit issue number: incident knowledge is filed by incident.
- CI: `.github/ci-module-registry.yml`, 18 modules, each naming source roots, test directories and a shard count, expanded by
  `ci-modules.yml`; 28 out-of-matrix directories; nightly runs the full matrix, stress and performance.
- Outside Python: `tests/scenarios/**/*.feature`, 21 files, 72 scenarios (4 marked work in progress), run nightly by `acceptance-jvm/`.

Clean boundary tests cluster (static scan, tests that reach the CLI with nothing patched): `tests/terminus` 173 of 267 (65%),
`tests/specify_cli/orchestrator_api` 81 of 199 (41%), `tests/integration` 250 of 973 (26%), against `tests/status` 14 of 1,611 (1%),
`tests/lanes` 17 of 1,141 (1%) and `tests/consolidation` 94 of 3,257 (3%). **For a successor, `tests/terminus` is worth more than `tests/consolidation`.**

## Observations per stratum

F, R, N as defined above. *Thin*: one internal call over an on-disk format.

| Stratum | Files / functions | F | R, thin | R, other | N | Asserts a yardstick guarantee | of those F |
|---|---|---|---|---|---|---|---|
| S. status and lifecycle | 200 / 2,426 | 0 | 2 | 4 | 4 | 3 | 0 |
| L. lanes and worktrees | 246 / 2,152 | 0 | 0 | 4 | 6 | 4 | 0 |
| C. consolidation and acceptance | 307 / 4,040 | 1 | 1 | 3 | 5 | 3 | 1 |
| N. next runtime and definition intake | 198 / 1,976 | 0 | 2 | 1 | 7 | 2 | 0 |
| U. upgrade and migration | 207 / 2,323 | 3 | 0 | 5 | 2 | 6 | 3 |
| X. CLI contract and command tree | 595 / 6,752 | 3 | 0 | 5 | 2 | 4 | 0 |
| O. machine interface | 50 / 355 | 4 | 0 | 6 | 0 | 4 | 1 |
| E. events and store | 135 / 1,653 | 0 | 1 | 3 | 6 | 3 | 0 |
| A. architectural | 214 / 2,326 | 0 | 0 | 0 | 10 | 0 | 0 |
| Z. outside the nine strata | 1082 / 13,654 | 0 | 2 | 1 | 7 | 2 | 0 |
| **Nine strata** | 24,003 functions | **11 of 90** | 6 | 31 | 42 | **29 of 90** | **5** |

Entry points across the 90: internal symbol 42, internals patched or a mocked call 16, this repository's own source or CI 11, CLI 9, on-disk file 6, `orchestrator-api` command 6.

#### S. status and lifecycle (10 of 2,426)

| # | Test | Entry | What it asserts | Yardstick | Transfer | Knowledge written only here |
|---|---|---|---|---|---|---|
| S1 | `status/test_mission_lock_key.py::test_write_lock_on_a_bare_directory_coordination_mission_takes_the_transaction_lock_file` | INT | structure: two lock helpers give the same lock path | - | N | legacy bare-directory coordination Missions have two names, so two locks |
| S2 | `missions/test_planning_branch_holder.py::test_the_lookup_can_opt_out_of_root_less_discovery` | MOCK | call not made (spy raises) | - | N | - |
| S3 | `status/test_reducer.py::test_realistic_log_produces_expected_summary` | INT | outcome: event list reduces to the expected standing per package | - | R | - |
| S4 | `status/test_actor_boundary_normalize.py::test_parse_agent_boundary_string_partial_segments_stay_none` | INT | outcome: a missing part of `--agent a:b:c:d` stays absent, not invented | R2 (who made the attempt) | R | #2861: a made-up default was recorded as fact |
| S5 | `missions/test_planning_branch_holder.py::test_root_less_unheld_mission_refuses_at_the_primary_read` | INT | structure: placement seam raises its typed error | - | N | - |
| S6 | `status/test_locking_key.py::test_transaction_lock_key_equals_its_mission_dir_name` | INT | structure: private name composer | - | N | - |
| S7 | `status/test_window_opener.py::test_no_wp_window_key_is_not_recorded_gap` | INT | outcome: a claim with no window is reported "not recorded", not guessed | R3, R4 | R | - |
| S8 | `specify_cli/missions/test_bare_modern_slug_ambiguity.py::test_bare_slug_matching_one_mission_still_resolves` | FILE | outcome: a bare slug naming one Mission resolves | - | R (thin) | #4723: ambiguity collapsed into "not found" |
| S9 | `specify_cli/status/test_reconstruct_wp_view.py::test_never_reclaimed_wp_has_empty_resolved_and_populated_authored` | FILE | outcome: the planned performer is never shown as the actual one | R2, R3 | R (thin) | - |
| S10 | `status/test_status_readers_cross_cwd_parity.py::test_status_readers_agree_across_cwd_and_coord_state` | INT | outcome: seven status readers agree from every directory and checkout state | - | R | readers diverged by current directory |

#### L. lanes and worktrees (10 of 2,152)

| # | Test | Entry | What it asserts | Yardstick | Transfer | Knowledge written only here |
|---|---|---|---|---|---|---|
| L1 | `lanes/test_compute.py::test_diamond_dag_keeps_middle_parallel` | INT | outcome: a diamond of dependencies keeps the middle two parallel | R8 | R | - |
| L2 | `lanes/test_lane_tip.py::test_record_tip_for_wp_planning_lane_never_resolves_a_branch_name` | MOCK | call not made (spy) and no private ref | - | N | a broad except hid the call |
| L3 | `lanes/test_issue_1860_branch_identity_dual_era.py::test_mid8_branch_discovered` | MOCK | structure: private parser over faked git output | - | N | #1860: modern branches silently excluded |
| L4 | `lanes/test_lane_checkout_helper.py::test_a_sparse_pattern_list_without_the_exclusion_stays_refused` | INT | outcome: a landing is refused when a checkout hides files | R4 | R | sparse checkout hides files from a landing |
| L5 | `lanes/test_auto_rebase_record.py::test_record_write_failure_halts_and_leaves_no_unrecorded_merge` | MOCK | outcome: if the record cannot be written, the merge is undone | R1 | R | POSIX post-commit hook has already moved the ref |
| L6 | `specify_cli/workspace/test_process_probe.py::test_no_paths_needs_no_scan` | INT | structure: helper edge case | - | N | - |
| L7 | `lanes/test_issue_1860_branch_identity_dual_era.py::test_modern_meta_drives_mid8_branch` | INT | structure: private branch-name composer | - | N | - |
| L8 | `lanes/test_collapse_report.py::test_to_dict_includes_all_keys` | INT | structure: dictionary keys of an internal class | - | N | - |
| L9 | `lanes/test_lane_tip_record_points.py::test_status_emit_for_review_records_tip_despite_foreign_hook` | CLI | outcome: the commit handed to review is recorded | R4 | R | a foreign git hook occupies the slot |
| L10 | `lanes/test_branch_naming_seam.py::test_lane_branch_name_nnn_plus_mid8_golden_is_idempotent` | INT | structure: golden branch name | - | N | #1949 |

#### C. consolidation and acceptance (10 of 4,040)

| # | Test | Entry | What it asserts | Yardstick | Transfer | Knowledge written only here |
|---|---|---|---|---|---|---|
| C1 | `specify_cli/acceptance/test_acceptance_cores.py::test_target_branch_mismatch_stops` | MOCK | outcome: acceptance blocks when the target branch differs | R4 | R | - |
| C2 | `specify_cli/acceptance/test_acceptance_cores.py::test_without_provenance_the_lane_view_is_unchanged` | INT | structure: list from a private helper is unchanged | - | N | - |
| C3 | `consolidation/test_merge_target_resolution.py::test_resolve_merge_target_branch_explicit_target_wins` | FILE | outcome: an explicit target wins over the recorded one | - | R (thin) | merge once landed on the wrong branch |
| C4 | `consolidation/test_step_window_intent_proof_8030.py::test_pending_heal_branch` | INT | structure: private field reader | - | N | - |
| C5 | `consolidation/test_late_window_base_resume.py::test_first_run_that_integrated_nothing_starts_where_a_resume_would` | INT | structure: private window base | - | N | #7300 |
| C6 | `consolidation/test_executor_coverage.py::test_render_stale_findings_all_grades` | INT | outcome: findings keep their grade label when printed | - | R | Rich silently drops `[high]` as markup |
| C7 | `consolidation/test_refused_seed_commit_backstop.py::test_refused_twice_still_names_both_files` | CLI | outcome: a refused bookkeeping commit stops the landing with its cause and files | R1 | F | #5651: a user's commit-msg hook refuses the tool's own commit |
| C8 | `consolidation/test_in_span_intent_gate_8030.py::test_retarget_record_commit_is_reported` | INT | structure: every internal ref move was reported to an internal gate | - | N | - |
| C9 | `consolidation/test_rollback_authority.py::test_own_move_on_a_settled_branch_re_anchors` | INT | structure: private restore-target map | - | N | an operator commits between two attempts |
| C10 | `consolidation/test_wp_attribution.py::test_approval_window_open_stamp_unchanged_first_claim_rule` | INT | outcome: which commit opened the work an approval covers | R4 | R | migration seeds must not count as a claim |

#### N. next runtime and definition intake (10 of 1,976)

| # | Test | Entry | What it asserts | Yardstick | Transfer | Knowledge written only here |
|---|---|---|---|---|---|---|
| N1 | `runtime/test_bridge_no_compat_delegates.py::test_scan_bridge_imports_ignores_seam_and_unrelated_imports` | REPO | structure: scanner self-test on imports | - | N | - |
| N2 | `runtime/test_analyze_step.py::test_frozen_run_without_analyze_still_walks_tasks_to_implement` | FILE | outcome: a run in flight keeps the definition it started with | E8, R1 | R (thin) | - |
| N3 | `next/test_mission_definition.py::test_a_project_supplies_a_definition_only_by_its_own_directory` | FILE | outcome: a project supplies a definition only from its own directory | R10 | R (thin) | - |
| N4 | `runtime/test_doctor_command_file_health.py::test_globalized_project_with_empty_local_dir_is_healthy` | MOCK | outcome: health check reports nothing missing after commands went global | - | R | #1794: the empty directory stays behind |
| N5 | `mission_runtime/test_placement_seam_owned.py::test_tolerate_flag_none_state_still_fails_closed` | MOCK | structure: placement seam with a faked state | - | N | - |
| N6 | `next/test_engine_plan_advance.py::test_plan_advance_is_exactly_what_next_step_then_issues` | INT | structure: two engine functions agree | - | N | - |
| N7 | `specify_cli/runtime/test_agent_commands_scope.py::test_schema_one_stamp_forces_one_build` | MOCK | structure: number of constructor calls | - | N | - |
| N8 | `mission_runtime/test_package_cold_import.py::test_core_constants_reexports_the_kernel_owned_name` | INT | structure: a constant is re-exported by identity | - | N | - |
| N9 | `mission_runtime/test_coord_remedy.py::test_tracking_ref_present_skips_the_fetch_step` | INT | structure: exact snapshot of remedy text | - | N | - |
| N10 | `next/test_runtime_bridge_unit.py::test_offline_no_network` | INT | none useful: "no network" in the name, only `kind in (...)` asserted | (names R12, does not assert it) | N | - |

#### U. upgrade and migration (10 of 2,323)

| # | Test | Entry | What it asserts | Yardstick | Transfer | Knowledge written only here |
|---|---|---|---|---|---|---|
| U1 | `specify_cli/migration/test_backfill_identity.py::test_no_tasks_dir` | INT | structure: helper edge case | - | N | - |
| U2 | `upgrade/test_version_stamp_boundary.py::test_boundary_restores_when_the_settled_outcome_failed` | INT | outcome: a failed upgrade puts the version stamp back | E9 | R | #4275: a failed upgrade looked done |
| U3 | `integration/migration/test_doctor_rebuild_derived_pin_7210.py::test_fix_rebuilds_lanes_with_the_derived_planning_commit` | CLI | outcome: repair records the base before the work, not the live tip | R4, E9 | F | #7210: the live tip empties the evidence window |
| U4 | `upgrade/test_upgrade_auto_commit_unit.py::test_commit_skipped_on_detached_head` | MOCK | outcome: no commit on a detached HEAD | - | R | `git branch --show-current` prints an empty line |
| U5 | `specify_cli/compat/test_install_method.py::test_source_detected_when_package_file_under_cwd_and_pyproject_exists` | MOCK | outcome: a source install is recognised | - | R | - |
| U6 | `specify_cli/compat/test_detect_runtime.py::test_executable_is_sys_executable_for_non_uv_tool` | MOCK | structure: field equals sys.executable | - | N | - |
| U7 | `upgrade/test_upgrade_worktree_selection.py::test_unknown_worktree_is_refused_before_any_write` | CLI | outcome: unknown worktree refused, exit 2, nothing written in four checkouts | E9 | F | - |
| U8 | `integration/migration/test_wp03_advance_to_approval.py::test_owned_review_base_refuses_on_orphaned_pin` | INT | outcome: a base commit no longer reachable is refused, with the way out | R4 | R | present-but-unreachable git object |
| U9 | `specify_cli/upgrade/test_upgrade_refuses_mission_checkout.py::test_upgrade_is_refused_where_no_review_window_would_cover_it` | CLI | outcome: upgrade refused where no review would cover its commit; nothing written; recovery named | R4, review of record | F | approvals staled by an upgrade commit |
| U10 | `upgrade/test_upgrade_carries_migration_untracks_5443.py::test_only_ignored_present_non_baseline_deletions_are_the_migrations_untracks` | INT | outcome: only the migration's own deletions are committed, not the operator's | E9 | R | #5443 |

#### X. CLI contract and command tree (10 of 6,752)

| # | Test | Entry | What it asserts | Yardstick | Transfer | Knowledge written only here |
|---|---|---|---|---|---|---|
| X1 | `specify_cli/cli/commands/agent/test_tasks_transition_core.py::test_arbiter_persist_signal_true_ignores_issue_matrix_blocker` | INT | structure: private signal | - | N | - |
| X2 | `specify_cli/cli/commands/test_upgrade_command.py::test_existing_force_flag_preserved` | CLI | outcome (weak): `--force` is still accepted | - | F | - |
| X3 | `specify_cli/cli/commands/test_decision_fresh_coord_5113.py::test_list_and_verify_never_materialize` | CLI | outcome: two read commands create nothing | - | F | #5113 |
| X4 | `specify_cli/cli/commands/test_doctor_workspaces_prune.py::test_unproven_only_for_the_process_probe_prints_the_manual_commands` | CLI | outcome: refuses to prune without proof; the printed commands work when run, and keep the tip | R3 | R | paths with a space; no /proc |
| X5 | `contract/test_next_no_implicit_success.py::test_bare_next_does_not_emit_mission_next_invoked` | MOCK | call not made (four internals patched) | R1 (claimed) | R | - |
| X6 | `cli/test_init_backup_then_proceed.py::test_remove_init_scratch_removes_a_plain_resolver_scratch_dir` | INT | structure: private cleanup helper | - | N | - |
| X7 | `specify_cli/cli/commands/test_cutover_guard.py::test_cli_surfaces_guard_error_as_exit_one` | MOCK | outcome: guard error reaches the user as exit 1 | - | R | - |
| X8 | `specify_cli/cli/commands/agent/test_move_task_evidence_gate.py::test_single_branch_self_approval_uses_its_alias_code` | MOCK | outcome: implementer cannot approve own work | review of record, R3 | R | - |
| X9 | `agent/test_context_resolve_unit.py::test_context_resolve_json_envelope_on_unresolvable_mission` | CLI | outcome: error envelope on stdout, empty stderr | - | F | #160 |
| X10 | `specify_cli/cli/commands/agent/test_verdict_attribution_4670.py::test_render_helper_bakes_agent_into_both_approve_and_reject` | INT | outcome: printed verdict commands carry the reviewer's identity | review of record | R | #4670: agent verdicts recorded as the human's |

#### O. machine interface (10 of 355)

| # | Test | Entry | What it asserts | Yardstick | Transfer | Knowledge written only here |
|---|---|---|---|---|---|---|
| O1 | `specify_cli/orchestrator_api/test_check_prerequisites_record_analysis.py::test_record_analysis_sc005a_swallowed_exception_but_written_reports_success` | API | outcome: an error after the write is reported as done, since it was | R1, R3 | R | SK-93 swallowed exception but written |
| O2 | `specify_cli/orchestrator_api/test_single_branch_repo_root_workspace.py::test_lanes_topology_planning_wp_read_only_resolver_reports_target_branch` | INT | outcome: the workspace reported is the target branch | - | R | - |
| O3 | `orchestrator_api/test_consolidate_mission_protected_target.py::test_control_unprotected_target_consolidates` | API | outcome: consolidation lands the file on the target | - | F | - |
| O4 | `specify_cli/orchestrator_api/test_bookkeeping_error_envelope.py::test_transition_surfaces_a_bookkeeping_error_as_a_json_envelope` | API | outcome: a lock timeout becomes an envelope with a code | - | R | #5642 |
| O5 | `specify_cli/orchestrator_api/test_single_branch_repo_root_workspace.py::test_repo_root_refusal_path_maps_invalid_wp_metadata_to_the_error_envelope` | INT | outcome: bad package metadata becomes an envelope | - | R | - |
| O6 | `orchestrator_api/test_issue_4889_caller_independence.py::test_destroyed_lane_refuses_via_orchestrator` | INT | outcome: a destroyed branch refuses and is not silently recreated | R1 | R | #4889 (P0): lost work restarted empty; second caller bypassed the guard |
| O7 | `specify_cli/orchestrator_api/test_consolidate_mission_other_mission_status.py::test_mission_branch_changing_another_missions_status_is_refused` | INT | outcome: landing that changes another Mission's records is refused | R1 | R | #7930 |
| O8 | `orchestrator_api/test_origin_freshness_envelopes.py::test_consolidate_mission_refuses_stale_status_evidence` | API | outcome: consolidation refuses on out-of-date review evidence | R5 | F | a teammate's rejection was already on the remote |
| O9 | `specify_cli/orchestrator_api/test_typed_error_fail_closed.py::test_record_analysis_empty_body_is_structured_not_bare` | API | outcome: empty body gives its own error code | - | F | - |
| O10 | `contract/test_orchestrator_api.py::test_response_contains_mission_slug` | API | outcome: response names the Mission | - | F | - |

#### E. events and store (10 of 1,653)

| # | Test | Entry | What it asserts | Yardstick | Transfer | Knowledge written only here |
|---|---|---|---|---|---|---|
| E1 | `specify_cli/coordination/test_phantom_fanout.py::test_coord_fallback_holds_lock_through_commit_and_restore_but_not_fanout` | MOCK | structure: lock held at each internal step | - | N | announced events that were rolled back |
| E2 | `specify_cli/events/test_sanitizer.py::test_pii_and_timestamps_stripped_together` | INT | outcome: personal data and session times never reach the log | (none in the yardstick) | R | machine name, home path |
| E3 | `status/test_read_events_tolerates_decision_events.py::test_read_events_still_raises_on_malformed_lane_event` | FILE | outcome: a damaged lane event is refused, not skipped | E9 | R (thin) | two writers share one log; skipping by missing field would hide damage |
| E4 | `status/test_emit.py::test_lane_mirror_disabled_on_invalid_meta` | INT | structure: retired mirror switch | - | N | - |
| E5 | `coordination/test_event_prefix.py::test_carry_tail_appends_root_tail_byte_faithful` | INT | outcome: merging two logs loses no line and changes no byte | R1 | R | - |
| E6 | `specify_cli/events/test_decision_log.py::test_next_step_auto_completed_delegated` | MOCK | call made on a mock | - | N | - |
| E7 | `coordination/test_coord_seed.py::test_lock_reentrancy_no_deadlock` | INT | structure: re-entrant lock and internal enum | - | N | - |
| E8 | `status/test_emit.py::test_in_progress_to_planned_requires_reason` | INT | outcome: work cannot be sent back without a reason | R5, S9 | R | - |
| E9 | `coordination/test_commit_outcome_consumer_pin.py::test_every_helper_consumer_still_calls_its_surface_helper` | REPO | structure: named functions still call a named helper | - | N | #5513 |
| E10 | `coordination/test_disposable_residue.py::test_checkout_role_with_an_unreadable_registry_is_the_strictest` | INT | structure: private role classifier | - | N | - |

#### A. architectural (10 of 2,326)

| # | Test | Entry | What it asserts | Yardstick | Transfer | Knowledge written only here |
|---|---|---|---|---|---|---|
| A1 | `architectural/test_no_legacy_terminology.py::test_docs_adr_exemption_is_narrow` | REPO | structure: exemption list of a term scanner | - | N | - |
| A2 | `architectural/test_no_dead_symbols.py::test_no_false_negative_call_accessor_detector_direct_chain` | REPO | structure: dead-code scanner self-test | - | N | - |
| A3 | `architectural/test_universe_store.py::test_invalid_record_is_replaced_by_a_fresh_collection` | REPO | structure: cache of the test collection | - | N | - |
| A4 | `architectural/test_egress_consent_boundary.py::test_allowlist_and_worklist_are_disjoint` | REPO | structure: two allow lists are disjoint | - | N | #3030: 1,322 events of five projects sent without consent |
| A5 | `architectural/test_kernel_no_charter_offering_import.py::test_kernel_holds_no_charter_or_specify_cli_vocabulary` | REPO | structure: kernel names no upper layer | - | N | - |
| A6 | `architectural/test_ci_quality_path_filters.py::test_ci_router_unmatched_src_forces_run_all_not_silent_skip` | REPO | structure: CI routing | - | N | - |
| A7 | `architectural/test_ci_quality_path_filters.py::test_ci_router_docs_only_selects_zero_code_shards` | REPO | structure: CI routing | - | N | - |
| A8 | `architectural/test_dead_symbol_allowlist_loader.py::test_m12_duplicate_mapping_key_is_rejected` | REPO | structure: loader of an allow list | - | N | - |
| A9 | `architectural/test_makefile_tier_topology.py::test_parallel_unsafe_markers_negates_exactly_stress_and_timing_live` | REPO | structure: Makefile expression | - | N | - |
| A10 | `architectural/test_write_surface_placement_guard.py::test_two_ref_partition_per_write_path` | INT | structure: four internal write paths give the same ref | - | N | - |

#### Z. outside the nine strata (10 of 13,654)

| # | Test | Entry | What it asserts | Yardstick | Transfer | Knowledge written only here |
|---|---|---|---|---|---|---|
| Z1 | `specify_cli/config/test_path_conventions_reader.py::test_section_not_a_mapping_raises` | FILE | outcome: a malformed setting is refused by name | - | R (thin) | - |
| Z2 | `docs/test_check_spelling.py::test_us_pass_reports_prose_and_exempts_span_fence_and_anchor` | REPO | structure: docs spelling tool | - | N | - |
| Z3 | `review/test_artifacts.py::test_terminal_lane_rejected_artifact_helper_flags_approved_or_done` | FILE | outcome: an approved package whose last verdict is "changes requested" is flagged | R3, R4 | R (thin) | - |
| Z4 | `kernel/test_git_read_cache.py::test_a_compare_and_swap_update_ref_invalidates_that_ref` | INT | structure: git read cache | - | N | travels with the module `kernel.git` |
| Z5 | `kernel/test_git_listing.py::test_parse_index` | INT | structure: parser of git output | - | N | bytes captured from git 2.43; travels with `kernel.git` |
| Z6 | `ci/test_release_github_distribution.py::test_the_release_is_a_draft_until_every_asset_verified` | REPO | structure: release workflow order | - | N | - |
| Z7 | `kernel/git/test_tracking_branch.py::test_owner_without_a_tracking_ref_is_none` | INT | structure: tracking-branch helper | - | N | travels with `kernel.git` |
| Z8 | `integration/test_mission_close_discard_coord_teardown.py::test_verify_flags_stale_coordination_worktree_registration` | INT | outcome: discard does not claim success while a registration is left | R3 | R | directory gone, git registration left |
| Z9 | `release/test_sonar_workflow.py::test_execution_condition_reports_every_unmet_conjunct_not_merely_the_first` | REPO | structure: CI gate script | - | N | - |
| Z10 | `ci/test_nightly_escalation.py::test_created_issue_body_carries_the_exact_stable_dedup_marker` | REPO | structure: marker text of an issue | - | N | - |

**What each stratum shows** (ten tests each; read as pointers, not rates).

- **Status and lifecycle.** No sampled test uses the CLI, although most assert something about the record. S4, S7 and S9 share
  one idea that is worth stating as a rule: *an unknown is recorded as unknown, never filled in*. That is R3 in practice.
- **Lanes and worktrees.** Six of ten assert the mechanism (private refs, branch names, dictionary keys). The outcomes that
  survive are about not landing hidden, unrecorded or lost work (L4, L5, L9).
- **Consolidation and acceptance.** Large (4,040) and mostly internal: phase functions, private state fields, intent gates. The
  same guarantees are asserted from outside in `tests/terminus`.
- **`next` and definition intake.** N2 is the one sampled test of E8. N3 is one of a good family (`tests/next/test_mission_definition.py`,
  about 25 tests: an unexecutable definition is refused by name). N10 is a finding of its own: see the breaks.
- **Upgrade and migration.** The best stratum for guarantees: six of ten bear on E9 or R4, three transfer as they are. The shape to
  copy is "snapshot every checkout, run, compare": U7 and U9 prove *nothing was written*, not just that an error was printed.
- **CLI contract.** Being about the CLI is not the same as testing it: of ten, three reach the CLI without patched internals, and X5 patches four
  internal functions. X4 is the best single test in the sample: it runs the commands the tool prints and checks they work.
- **Machine interface.** Every one of ten asserts an outcome; four transfer. Two sampled guards (O6, O7) are tested below the command.
- **Events and store.** E2 asserts that personal data never reaches the log. **The yardstick names no confidentiality guarantee**; this one is
  supported today and could be dropped without anybody deciding to.
- **Architectural.** Ten of ten are about this repository's source layout, CI or test tooling. None transfers. Some guard a real purpose
  (A4's parent gate exists because 1,322 events of five projects were sent without consent), and there the purpose, not the scan, is the capital.
- **Outside the strata (Z, not counted).** Three of ten survive. Three more test `kernel.git`: they do not transfer to a rewrite but travel with the
  module if it is extracted. That is a fourth class my scheme lacks: *capital if the module is*.
- **Knowledge.** 37 of 90 carry something written nowhere else that I met, usually an incident number and the circumstance that caused it. Nine of
  those are tests that do not transfer, so discarding by transfer class alone would lose them.

## Planted breaks

Eight sampled tests, nine breaks (X5 twice), in my worktree of `e7ad884e`. Each break is one edit, reverted after. "Others" ran in a hand-picked neighbour set of five to twenty files; every neighbour failure
listed passed again on the unbroken tree. Exact edits and commands: `breaks.py`; results: `breaks.log`. (`breaks.run1.log` is a first run whose wide neighbour sets for P3 to P5 hit an 8-minute limit; its P1 and P2 results stand, and are copied at the top of `breaks.log`.)

| Break | What was broken | Sampled test | Others | Reading |
|---|---|---|---|---|
| P1 / E8 | `status/wp_state.py`: work may be sent back with no reason | **fails** | 4 more of 568 | Protected, all below the CLI |
| P2 / E3 | `status/store.py`: a damaged lane event is skipped | **fails** | 18 more of 337, four of them through the CLI | Well protected |
| P3 / N2 | `_internal_runtime/engine.py`: a run in flight re-plans from the Mission's recorded definition, not the copy taken at start | **fails** | **none of 129** | One test stands between this and silence. Definition continuity (E8) has two layers; the run's own copy is thinly held |
| P4 / U2 | `version_stamp_boundary.py`: a failed upgrade keeps the new version | **fails** | 4 more of 198; one of those (`test_preview_oracle`) looks unrelated | Protected |
| P5 / X8 | `tasks_move_task.py`: the implementer approves own work | **fails** | 16 more of 119, including real-CLI integration tests on `lanes` and `coord` | The best-protected guarantee tried |
| P6 / N10 | `runtime_bridge.py`: `next` opens a network socket | **passes** | none of 172, including the two network architecture gates | **Vacuous.** `test_offline_no_network` asserts only that a decision has one of three kinds. The gates look for HTTP and websocket senders, not a raw socket, so this break is outside their stated vocabulary |
| P7a / X5 | `next_cmd.py`: bare `next` calls the advance recorder | **fails** | none of 185 | Caught only by a mock assertion on a private name. I did not check that a row reaches the record |
| P7b / X5 | `next_cmd.py`: bare `next` really advances the run, quietly | **passes** | 2 of 186, both on a real project (`test_query_mode_does_not_advance_state` and a sibling) | The mock test, in `tests/contract/`, does not protect the guarantee it is named for. Two ordinary tests elsewhere do |
| P8 / O8 | `git/origin_freshness.py`: out-of-date review evidence is accepted | **fails** | 34 more of 119 | Protected at the CLI, the machine interface and below |

**Of eight tests, six failed on the break of what they claim, one is vacuous (N10), and one (X5) failed on a break of the call it watches and passed on a break of the guarantee.** All eight were chosen because I read them as guarantee-asserting
or as claiming one; they are not a random subset, and N10 and X5 were chosen partly on suspicion. The strictly transferable test tried (O8) held. The two that failed me were not
strictly transferable. That is consistent with "a test at the boundary is also the better test", and is far too few to show it.

## The removed-tests record

`tests/architectural/data/removed_tests.json` at `e7ad884e`.

**Shape.** 1,973 records (the pull request's body says 1,939). 817 `subject_deleted`, 1,156 `retired`. Every record has `file`, `kind`, `subject`,
`reason`; 745 name one test, 1,228 a whole file; 1,195 name the work package. 144 records are fixtures, data or package support, not tests; 9 are
feature files. There are 547 distinct reasons, and 1,157 records share a reason with at least ten others: two sentences ("tests of the deleted governance
package `src/charter`", "tests of the deleted doctrine offering") cover 569.

**The claim made for it does not hold.** The pull request says each record names "the guarantee, its consumers and the consequence of removal". A search of the reasons for
all three words finds **51 of 1,973 (3%)**, 42 of them from the last pre-PR review; 95 (5%) use the word "guarantee" at all. The schema has no such fields.
A word search can miss a guarantee stated in other words; the sample of 20 below was read for that and changes the picture little.

**Sample of 20** (`random.Random("20261221:removed")`, `removed_sample.json`). The removed files were read on pre-remediation `main` (`eacde182`).

| # | Removed | Does the record state a guarantee? | Was one there? | Asserted now? |
|---|---|---|---|---|
| 1 | `charter_pack_cutover/_effective_set.py` | no | no: a measuring helper | n/a |
| 2 | `tests/charter/__init__.py` | no | no | n/a |
| 3 | `retrospective/test_policy.py`, non-UTF-8 charter | in part ("malformed-governance-input cases") | yes: bad bytes give a typed refusal, not a crash | not for this input; Core no longer reads it |
| 4 | `mission_step_contracts/test_repository.py` (10 tests) | no | yes: malformed contract skipped with a warning; project override merges | replaced by a stricter rule on B1: a malformed definition is refused (`tests/next/test_mission_definition.py`) |
| 5 | `test_load_requirement_kinds.py` (10) | no | yes: an invalid file is refused, never fallen through | not on B1; Charter has `RequirementKindsStorageTest`, which covers format, not that rule (titles read only) |
| 6 | `test_managed_skills.py`, shared update | yes, briefly | yes: files the user wrote survive an update | yes: `tests/specify_cli/skills/test_installer.py` (`..._preserves_unknown_canonical_content` and siblings) |
| 7, 8, 10 | three YAML fixtures | no | no | n/a |
| 9 | `test_section_selector_graceful_degrade.py` (9) | no | yes: missing guidance is reported honestly, never invented (#3095) | not found on B1 or in Charter |
| 11 | `test_charter_list_required_in_force_6417.py` (5) | the command, not the promise | yes: a rule the organisation requires is shown as in force | not on B1; Charter's journey 4 scenarios cover a neighbouring promise |
| 12 | `test_heal_provenance.py` (13) | in part | yes, small: no absolute paths left in project files | no; the migration is retired |
| 13 | architectural glossary-pack name | **yes, with consumers and consequence** | trivial | n/a |
| 14 | `next --answer` prints one JSON document | the mechanism only | two: answering (retired by ruling) and one clean JSON document on stdout | the second, yes, elsewhere in the same file; the record does not say so |
| 15 | `test_directive_003_implement_to_review.py` | no | no: pack content | n/a in Core |
| 16 | RACI dimension scores | yes, that the mechanism is retired by ruling | no | n/a |
| 17 | `test_context_token_budget.py` (22) | no | yes: over-long context is shortened predictably, with a warning | not found on B1 or in Charter |
| 18 | `mission_loader/test_command.py` | yes, by behaviour, naming its replacement | yes: a run starts only from the recorded definition | yes: same path, six new tests |
| 19 | `governance-in-force.feature` (3 scenarios) | **yes**, naming the promise and its new owner | yes: "the governance in force is what I chose" | not on B1; belongs to Charter |
| 20 | `test_pack_validator.py` (44) | no | yes: schema, duplicate and dangling references are reported | not on B1; neighbouring tests exist in Charter |

Reading the 20: five are support files. Of the 15 that are tests, 11 held a real guarantee (3, 4, 5, 6, 9, 11, 14, 17, 18, 19, 20) and one a small one (12); three did not (13, 15, 16).
The record says so in usable words for 3 of those 12 (6, 18, 19) and in part for 3 more (3, 11, 12). Of the 12, three are still asserted on B1 (6, 14, 18), one by a stricter rule (4), and
eight are not, all because the subject left Core. For two of those (9 and 17) I found no home at all.

**Is it capital a successor could use as a specification?** No. It is a good *index*: complete at file level as far as I sampled, honest about kind, tied to
work packages, and it points at `git show eacde182:<file>`, where the specification really is. As a statement of guarantees it is mostly module names. The 51
fuller records show what it could have been. If guarantees are to be recovered, the 1,973 rows can be cut quickly: drop support files and the two mass reasons' code-shaped
tests, then read the files that name an issue number.

## Residual uncertainty

- One reader, no second rating. The R/N line is the softest: C1, C6, C10, L4, O2, U5 and X7 could be argued down; C9, E1 and E10 up. Moving
  all of them leaves the strict count at 11, because none is F.
- "Would transfer" is a judgement. No second implementation was available to run a test against, so no transfer was demonstrated. X-B's executor would allow it: port U9, O8 and
  a scenario feature and time it.
- Path-based strata overlap. `tests/integration` and most of `tests/terminus`'s reach into acceptance are split between L, N, U and Z; the richest directory
  (`tests/terminus`) fell in L, where it is 267 of 2,152 and the draw missed it. The strict share for L is therefore probably understated.
- Test functions, not cases or run time. A parametrised table of 100 rows counts once.
- The scenarios were read in part and counted, not run (they need a Java 25 toolchain and the pinned Gradle).
- Neighbour sets for the breaks are selected by text search. "Caught by others" is a lower bound; "caught by nothing" holds only for the set run.
- **Bias.** The yardstick was in my hands while classifying, so I may have found its guarantees where a test merely sits near one (toward keeping). Reading many internal tests in a row pushes the
  other way. The removed-tests claim was checked because it was prominent; other claims in that body were not.

## Reusable as they are

No import of the product, checked by search; each needs at most the command name changed:

| Asset | What it gives |
|---|---|
| `tests/scenarios/**/*.feature` and the step list in its README | 72 scenarios in the user's words; only the driver (`acceptance-jvm/.../driver`, `environment`) knows the technology. This is `assurance.md`'s separation of intent from binding, already built |
| `tests/_support/default_mission_journey.py` | A whole Mission from `init` to a finished plan, through the CLI, nothing mocked, no `--force` |
| `tests/integration/cli_mission_fixture_7545.py` | The same idea, smaller; checks that the tool leaves no uncommitted file |
| `tests/_support/two_clone.py`, `git_env.py` | Two people and a remote; a clean git environment. O8's "a teammate rejected it meanwhile" rests on this |
| `tests/terminus/kill_point_support.py` | Kills the process at a named git ref move, through a git hook the product does not know about: a real R1 probe. It imports the mission builder below |
| `tests/_support/legacy_mission.py`, and the 13 recorded `status.events.jsonl` fixtures | Old and damaged records for E9 |
| `tests/fixtures/mission_definitions/checks/` | A small contract-valid definition with prompts |
| `tests/status/fsm_parity_baseline.jsonl` | 2,057 rows: from, to, circumstances, allowed, reason. Not a guarantee (nine states are not), but a ready table for a *software-delivery definition* |

Reusable after replacing imports: `tests/terminus/conftest.py` and `lanes_fixture.py` (accepted, mixed and cancelled Missions on real git; `run_terminus` already runs the real CLI);
`tests/terminus/rollback_harness.py` (ref snapshots before and after). `tests/_factories/coord_mission.py` is tied to the coordination worktree and is not worth carrying.

## The three Open Packs artefacts, as applied

**`test-suite-quality-assessment` (internal procedure).** What it did: "cheapest first" and "static flags are candidates, never verdicts" shaped the work, and the static scan became
the cross-check that tightened the result. "Verify with a planted break" is its best step. I did not run its scan asset. Where it falls short for this question: it ranks the *worst* files,
which is right for repair and wrong for an estimate, where a random draw is needed; its verdicts (KEEP, FIX, RETIRE, SPLIT-BY-KIND) ask whether a test is good for *this* code, and a test can be an excellent KEEP and worth
nothing to a successor (all ten architectural tests). It has no verdict for "keep the sentence, rewrite the act", which was the commonest useful outcome (37 of 90), and none for "travels with the module". It covers pytest and
JUnit but not feature files, so it would have passed over the best asset.

**`delete-the-assertion-not-the-test` (tactic).** The most useful of the three. "Mine the non-obvious coverage first" is why there is a knowledge column, and that column is where most of the capital is. Where it falls short: the tactic
keeps the *setup* and replaces the assertion. Transfer needs the reverse: keep the *assertion and the circumstance*, and discard the setup and the act. Followed literally
it would steer someone to port fixtures. It could also have been applied to the removed-tests record: its gate asks for "a written contract-level reason", which most of the 1,973 rows do not give.

**`041-tests-as-scaffold-not-friction` (directive).** Its first rule (a test that stays green when the code regresses gives no coverage) is what exposed N10 as vacuous, and X5 as watching the wrong thing. The rest governs changes to living tests and gave little here. It treats red on a behaviour-neutral
change as friction; for transfer, a replaced implementation is the largest neutral change there is, and the directive does not say that whole classes of test then end with their mechanism. Wayfinder's `assurance.md` ("Guarantees outlive
mechanisms") does say it, and was the better guide.

**Canary's finding** ("producing an assurance signal is not using it") applied directly: the removed-tests record was produced completely and described as something it is not; no test I found checks what its reasons say, only that rows exist.

**Missing from all of them:** a unit for the thing worth keeping. It is a line of the form *guarantee, circumstance that broke it, boundary where it can be seen, how to break it on purpose*. A short procedure "assess a test estate for transfer" would need: a seeded draw; the F/R/N/travels-with-module verdicts; that line as its output; and a planted break per guarantee claimed.
This is a suggestion from one use, not a tested practice.

**Profiles.** `reviewer-renata` loaded from the instrument and was applied. `qa-test-designer-tessa` is not served by the released instrument without activation (`Error: profile 'qa-test-designer-tessa' is not activated`); it was read at source. It covers
authoring linked test cases, not assessing existing ones; its one useful idea here is the link from each test to a requirement, which became the yardstick column.

## Files

In this directory: `estate.py`, `estate.json`, `draw.py`, `sample.json`, `sample_ids.txt`, `classify.py`, `table.md`, `entry_scan.py`, `entry_scan.out`, `run_sample.log`, `breaks.py`, `breaks.log`, `breaks.run1.log`, `removed_sample.json`.
`src/` is a detached worktree of `/home/user/open-kitty/spec-kitty` at `e7ad884e`, clean after the last break; the lead can remove it with `git worktree remove`.
