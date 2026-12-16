# Lifecycle journey results (Core 8d34df67)

## unmodified, single_branch
```
PASS rc=0 init
   init committed files: 201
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
PASS rc=0 upgrade-dry
PASS rc=0 charter-context
PASS rc=0 dispatch
SUMMARY 19 / 19
```

## governance removed, single_branch
```
PASS rc=0 init
   init committed files: 199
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
SUMMARY 16 / 19
```

## unmodified, lanes_with_coord
```
PASS rc=0 init
   init committed files: 201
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
PASS rc=0 upgrade-dry
PASS rc=0 charter-context
PASS rc=0 dispatch
SUMMARY 19 / 19
```

## governance removed, lanes_with_coord
```
PASS rc=0 init
   init committed files: 199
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
    1 specify_cli.charter_runtime.preflight.hook.run_preflight_or_abort
    1 specify_cli.charter_runtime.preflight.hook.run_preflight_warn_only
--- governance reached (tripped):
    1 ATTR charter.activation.api.GovernanceDiagnosticCode.SELECTION_MERGED
    1 ATTR charter.activation.api.GovernanceDiagnosticCode.UNKNOWN_SELECTION_DROPPED
    1 CALL charter.activation.compiler.prepare_mission_type_activations
    1 CALL charter.activation.pack_manager.resolve_activation_write_target
    1 CALL charter.drg.resolve_org_dirs
    1 CALL charter.profiles.AgentProfileRepository
SUMMARY 16 / 19
```
