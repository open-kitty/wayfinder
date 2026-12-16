# Charter-enabled variant of the answer table: the three guidance hand-offs ask the provider.
exec(open(os.path.join(os.path.dirname(os.environ["TOMB_NEUTRAL"]), "neutral.py")).read())
def _ask(repo_root, *a, action=None, mission_type=None, profile=None, **k):
    from specify_cli.governance_provider import ask
    if mission_type is None and action in ("specify", "plan", "tasks", "implement", "review"):
        mission_type = os.environ.get("BDTH_MISSION_TYPE")
    profile = profile or os.environ.get("BDTH_PROFILE_" + (action or "").upper())
    ans = ask(_P(repo_root), action=action, mission_type=mission_type, profile=profile)
    _log("PROVIDER", f"{ans.mode}:{action}:{ans.artifacts}")
    return types.SimpleNamespace(mode=ans.mode, text=ans.text, context=ans.text, diagnostics=(), references_count=ans.artifacts)
def _ask_scope(repo_root, feature_dir=None, *a, **k): return _ask(repo_root, **k)
NEUTRAL.update({"charter.activation.context.build_charter_context": _ask, "charter.activation.scope_router.build_with_scope": _ask_scope, "charter.activation.api.build_with_scope": _ask_scope})
