import types
class _NoProfiles:
    skipped_profiles = ()
    def list_all(self, *a, **k): return []
    def get(self, *a, **k): return None
    def __getattr__(self, name):
        _log("NOPROFILES", name)
        return lambda *a, **k: []
NEUTRAL.update({
    "specify_cli.charter_runtime.preflight.hook.emit_advisory_warnings": lambda *a, **k: None,
    "charter.activation.skill_preparation.InForceSkills": lambda ids=frozenset(), *a, **k: types.SimpleNamespace(ids=ids),
    "charter.activation.skill_preparation.prepare_project_skill_activations": lambda *a, **k: [],
    "charter.activation.pack_context.resolve_charter_yaml_pointer": lambda *a, **k: None,
    "charter.activation.active_charter_service_builder._build_active_charter_service": lambda *a, **k: types.SimpleNamespace(agent_profile_repository=_NoProfiles()),
    "charter.activation.active_charter_service_builder.build_active_charter_service": lambda *a, **k: types.SimpleNamespace(agent_profile_repository=_NoProfiles()),
})
class _InForce:
    def __init__(self, ids=frozenset()): self.ids = ids
    is_empty = True
def _missions_root(*a, **k):
    from charter.offering.missions.repository import MissionTemplateRepository
    return MissionTemplateRepository.default_missions_root()
NEUTRAL.update({
    "charter.activation.skill_preparation.InForceSkills": _InForce,
    "charter.activation.mission_type_profile_repository.builtin_missions_root": _missions_root,
    "charter.activation.api.resolve_ledger_source": lambda *a, **k: types.SimpleNamespace(source=None),
})
from pathlib import Path as _P
CONST.update({
    "specify_cli.charter_runtime.lint.findings.SEVERITY_ORDER": {"low": 0, "medium": 1, "high": 2, "critical": 3},
    "charter.bundle.CHARTER_MD": _P(".kittify/charter/charter.md"),
    "charter.bundle.CHARTER_YAML": _P(".kittify/charter/charter.yaml"),
})
_NO_PROVIDER = "Governance: no governance provider is configured for this project."
def _ctx(*a, **k): return types.SimpleNamespace(mode="none", text=_NO_PROVIDER, context=_NO_PROVIDER, diagnostics=(), references_count=0)
NEUTRAL.update({
    "charter.activation.context.build_charter_context": _ctx,
    "charter.activation.scope_router.build_with_scope": _ctx,
    "charter.activation.api.build_with_scope": _ctx,
})
NEUTRAL.update({"specify_cli.charter_runtime.preflight.hook.run_preflight_or_abort": lambda *a, **k: None})
NEUTRAL.update({"specify_cli.charter_runtime.preflight.ambient_warning._reset_surfaced_for_testing": lambda *a, **k: None})
