# Governed lifecycle journey results

Reduced Core `8d34df67` plus Core PR #8257's package and the experimental provider module, against a **source build** of Charter `7c0ff2f` (not a release) over Open Packs `69df85c`. Topology `single_branch`.

## Provider established and answering (pointer present, service up)
```
PASS rc=0 init
   init committed files: 200
PASS rc=0 create
PASS rc=0 next-query
PASS rc=0 finalize-tasks
PASS rc=0 record-analysis
PASS rc=0 status
PASS rc=0 implement
PASS rc=0 mark-status
PASS rc=0 to-for_review
PASS rc=0 review
PASS rc=0 to-approved
PASS rc=0 status2
PASS rc=0 acceptance-verdict
PASS rc=0 accept
PASS rc=0 consolidate
   target has change: True
PASS rc=0 doctor
FAIL rc=1 upgrade-dry
FAIL rc=2 charter-context
FAIL rc=1 dispatch
--- neutral answers used:
    2 charter.activation.active_charter_service_builder._build_active_charter_service
    1 charter.activation.api.resolve_ledger_source
    1 charter.activation.compiler.provision_mission_type_activations
    2 charter.activation.context.build_charter_context
    9 charter.activation.layer_roots.resolve_pack_chain
    3 charter.activation.mission_type_profile_repository.builtin_missions_root
    1 charter.activation.pack_context.resolve_charter_yaml_pointer
    4 charter.activation.skill_preparation.InForceSkills
    4 charter.activation.skill_preparation.pack_skills_matter
    208 charter.spdd_reasons.apply_spdd_blocks_for_project
    1 specify_cli.charter_runtime.preflight.hook.emit_advisory_warnings
    1 specify_cli.charter_runtime.preflight.hook.run_preflight_warn_only
--- governance reached (tripped):
    1 ATTR charter.activation.api.GovernanceDiagnosticCode.SELECTION_MERGED
    1 ATTR charter.activation.api.GovernanceDiagnosticCode.UNKNOWN_SELECTION_DROPPED
    1 CALL charter.activation.compiler.prepare_mission_type_activations
    1 CALL charter.activation.pack_manager.resolve_activation_write_target
    1 CALL charter.profiles.AgentProfileRepository
    1 PROVIDER governed:implement:159
    1 PROVIDER governed:review:154
SUMMARY 16 / 19
```

## Provider established, unreachable, pointer says on_unavailable=refuse
```
PASS rc=0 init
   init committed files: 200
PASS rc=0 create
PASS rc=0 next-query
PASS rc=0 finalize-tasks
PASS rc=0 record-analysis
PASS rc=0 status
FAIL rc=1 implement
PASS rc=0 mark-status
PASS rc=0 to-for_review
FAIL rc=1 review
PASS rc=0 to-approved
PASS rc=0 status2
PASS rc=0 acceptance-verdict
PASS rc=0 accept
PASS rc=0 consolidate
   target has change: True
PASS rc=0 doctor
FAIL rc=1 upgrade-dry
FAIL rc=2 charter-context
FAIL rc=1 dispatch
--- neutral answers used:
    2 charter.activation.active_charter_service_builder._build_active_charter_service
    1 charter.activation.api.resolve_ledger_source
    1 charter.activation.compiler.provision_mission_type_activations
    2 charter.activation.context.build_charter_context
    9 charter.activation.layer_roots.resolve_pack_chain
    3 charter.activation.mission_type_profile_repository.builtin_missions_root
    1 charter.activation.pack_context.resolve_charter_yaml_pointer
    4 charter.activation.skill_preparation.InForceSkills
    4 charter.activation.skill_preparation.pack_skills_matter
    208 charter.spdd_reasons.apply_spdd_blocks_for_project
    1 specify_cli.charter_runtime.preflight.hook.emit_advisory_warnings
    1 specify_cli.charter_runtime.preflight.hook.run_preflight_warn_only
--- governance reached (tripped):
    1 ATTR charter.activation.api.GovernanceDiagnosticCode.SELECTION_MERGED
    1 ATTR charter.activation.api.GovernanceDiagnosticCode.UNKNOWN_SELECTION_DROPPED
    1 CALL charter.activation.compiler.prepare_mission_type_activations
    1 CALL charter.activation.pack_manager.resolve_activation_write_target
    1 CALL charter.profiles.AgentProfileRepository
SUMMARY 14 / 19
```

## Provider established, unreachable, pointer says on_unavailable=report
```
PASS rc=0 init
   init committed files: 200
PASS rc=0 create
PASS rc=0 next-query
PASS rc=0 finalize-tasks
PASS rc=0 record-analysis
PASS rc=0 status
PASS rc=0 implement
PASS rc=0 mark-status
PASS rc=0 to-for_review
PASS rc=0 review
PASS rc=0 to-approved
PASS rc=0 status2
PASS rc=0 acceptance-verdict
PASS rc=0 accept
PASS rc=0 consolidate
   target has change: True
PASS rc=0 doctor
FAIL rc=1 upgrade-dry
FAIL rc=2 charter-context
FAIL rc=1 dispatch
--- neutral answers used:
    2 charter.activation.active_charter_service_builder._build_active_charter_service
    1 charter.activation.api.resolve_ledger_source
    1 charter.activation.compiler.provision_mission_type_activations
    2 charter.activation.context.build_charter_context
    9 charter.activation.layer_roots.resolve_pack_chain
    3 charter.activation.mission_type_profile_repository.builtin_missions_root
    1 charter.activation.pack_context.resolve_charter_yaml_pointer
    4 charter.activation.skill_preparation.InForceSkills
    4 charter.activation.skill_preparation.pack_skills_matter
    208 charter.spdd_reasons.apply_spdd_blocks_for_project
    1 specify_cli.charter_runtime.preflight.hook.emit_advisory_warnings
    1 specify_cli.charter_runtime.preflight.hook.run_preflight_warn_only
--- governance reached (tripped):
    1 ATTR charter.activation.api.GovernanceDiagnosticCode.SELECTION_MERGED
    1 ATTR charter.activation.api.GovernanceDiagnosticCode.UNKNOWN_SELECTION_DROPPED
    1 CALL charter.activation.compiler.prepare_mission_type_activations
    1 CALL charter.activation.pack_manager.resolve_activation_write_target
    1 CALL charter.profiles.AgentProfileRepository
    1 PROVIDER unavailable:implement:0
    1 PROVIDER unavailable:review:0
SUMMARY 16 / 19
```

## The governance block of the implement prompt, provider answering (first 40 lines)
```
Governance for software-dev / implement, working as `implementer-ivan`
From Charter activation `bdth-all`, revision `sha256:e58142480e90`, governance `sha256:0f6f910829d6`.
Every item below applies. Read an item's body before you act on it: `GET <charter>/api/v1/activations/bdth-all/artifacts/<kind>/<id>`.

directives (28):
  - DIRECTIVE_001 [required] (via action)
  - DIRECTIVE_003 [required] (via project)
  - DIRECTIVE_010 [required] (via action)
  - DIRECTIVE_024 [lenient-adherence] (via action)
  - DIRECTIVE_025 [lenient-adherence] (via action)
  - DIRECTIVE_028 [required] (via action)
  - DIRECTIVE_029 [required] (via action)
  - DIRECTIVE_030 [required] (via action)
  - DIRECTIVE_032 [required] (via project)
  - DIRECTIVE_033 [required] (via action)
  - DIRECTIVE_034 [required] (via action)
  - DIRECTIVE_036 [required] (via action)
  - DIRECTIVE_037 [required] (via action)
  - DIRECTIVE_039 [required] (via project)
  - DIRECTIVE_040 [required] (via project)
  - DIRECTIVE_041 [required] (via action)
  - DIRECTIVE_043 [required] (via profile)
  - DIRECTIVE_044 [required] (via profile)
  - DIRECTIVE_045 [required] (via action)
  - DIRECTIVE_046 [required] (via action)
  - DIRECTIVE_051 [required] (via action)
  - DIRECTIVE_052 [advisory] (via project)
  - DIRECTIVE_054 [required] (via action)
  - DIRECTIVE_056 [required] (via action)
  - DISCIPLINED_REFACTORING [lenient-adherence] (via project)
  - RECONCILE_CHANGE_SCOPE_TENSIONS [lenient-adherence] (via project)
  - RED_MAIN_RELEASE_DISCIPLINE [required] (via action)
  - USE_MUTATION_TESTING_TO_VALIDATE_TEST_QUALITY [lenient-adherence] (via project)

paradigms (3):
  - brownfield-onboarding (via project)
  - tests-as-scaffold-not-friction (via action)
  - trunk-based (via action)

styleguides (3):
  - boring-code-review (via action)
```
