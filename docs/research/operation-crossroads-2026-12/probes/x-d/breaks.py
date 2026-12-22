"""Planted breaks: python breaks.py  -> breaks.log. Each: one source edit, the sampled test + a neighbour set, then `git checkout` of the file."""
import subprocess,re,sys,time
PY='.venv/bin/python'
W='src/specify_cli/'
E=[
("P1","E8 unexplained send-back (record says why work returned)",W+'status/wp_state.py',
 "            if not (ctx.reason and ctx.reason.strip()):\n                return False, \"Transition in_progress -> planned requires reason\"\n","            if False:\n                return False, \"Transition in_progress -> planned requires reason\"\n",
 "tests/status/test_emit.py::TestReasonGuard::test_in_progress_to_planned_requires_reason",
 "tests/status/test_emit.py tests/status/test_transitions.py tests/specify_cli/status/test_wp_state.py tests/unit/status $(grep -rlE --include=*.py 'requires reason|requires_reason' tests)"),
("P2","E3 damaged lane event skipped silently",W+'status/store.py',
 "            event = StatusEvent.from_dict(obj)\n        except (KeyError, ValueError, TypeError, AttributeError) as exc:\n            raise StoreError(f\"Invalid event structure on line {line_number}: {exc}\") from exc\n        transitions.append(event)\n    return EventStream",
 "            event = StatusEvent.from_dict(obj)\n        except (KeyError, ValueError, TypeError, AttributeError) as exc:\n            continue\n        transitions.append(event)\n    return EventStream",
 "tests/status/test_read_events_tolerates_decision_events.py::test_read_events_still_raises_on_malformed_lane_event",
 "tests/status/test_store.py tests/status/test_doctor_log_errors.py tests/status/test_read_events_tolerates_decision_events.py tests/audit/test_audit_classifiers.py $(grep -rlE --include=*.py 'Invalid event structure|not_a_lane|StoreError' tests/status tests/specify_cli/status tests/unit/status)"),
("P3","N2 run re-planned from the live definition, not the one recorded at start",'src/runtime/next/_internal_runtime/engine.py',
 "    if not frozen_path.exists():\n        raise MissionRuntimeError(f\"Frozen template not found: {frozen_path}\")\n",
 "    if not frozen_path.exists():\n        raise MissionRuntimeError(f\"Frozen template not found: {frozen_path}\")\n    from runtime.next.mission_definition import load_mission_definition as _rd  # PLANTED\n    _tp = str(json.loads((run_dir / 'state.json').read_text()).get('template_path', '')).split('#')[0]\n    if _tp and Path(_tp).is_dir():\n        return _rd(Path(_tp)).to_template()\n",
 "tests/runtime/test_analyze_step.py::TestRunOrderIsFrozen::test_frozen_run_without_analyze_still_walks_tasks_to_implement",
 "tests/runtime/test_analyze_step.py tests/runtime/test_bridge_engine.py tests/runtime/test_wp_driven_guard.py tests/unit/mission_loader/test_command.py tests/core/test_non_wp_runtime.py tests/next/test_recorded_definition_only.py tests/next/test_mission_definition.py tests/integration/test_recorded_mission_definition_journey.py"),
("P4","U2 failed upgrade leaves the new version stamped",W+'upgrade/version_stamp_boundary.py',
 "        if stamp is None or outcome.kind is not UpgradeOutcomeKind.FAILED:\n            return\n","        return\n",
 "tests/upgrade/test_version_stamp_boundary.py::test_boundary_restores_when_the_settled_outcome_failed",
 "tests/upgrade/test_version_stamp_boundary.py $(grep -rlE --include=*.py 'version_stamp_boundary|4275|restored' tests/upgrade tests/specify_cli/upgrade tests/e2e tests/specify_cli/cli/commands/test_upgrade*.py)"),
("P5","X8 implementer approves own work",W+'cli/commands/agent/tasks_move_task.py',
 "    if implementer is None:\n        return\n    code = _mt_review_code(st)\n","    return\n    code = _mt_review_code(st)\n",
 "tests/specify_cli/cli/commands/agent/test_move_task_evidence_gate.py::test_single_branch_self_approval_uses_its_alias_code",
 "tests/specify_cli/cli/commands/agent/test_move_task_evidence_gate.py tests/unit/status/test_review_roles_7712.py tests/integration/test_6715_squad_identity_and_evidence.py tests/integration/test_6715_lane_autowalk_guards.py tests/integration/test_7159_implement_claim_profile.py tests/integration/test_owned_acceptance_authority_6023.py"),
("P6","N10 `next` opens a network connection",'src/runtime/next/runtime_bridge.py',
 "    ctx, early_decision = _dn_bootstrap(","    import contextlib as _c, socket as _s  # PLANTED\n    with _c.suppress(OSError):\n        _s.create_connection(('127.0.0.1', 9), timeout=0.2).close()\n    ctx, early_decision = _dn_bootstrap(",
 "tests/next/test_runtime_bridge_unit.py::TestFullLoop::test_offline_no_network",
 "tests/next/test_runtime_bridge_unit.py tests/architectural/test_egress_consent_boundary.py tests/architectural/test_remote_contact_owner.py tests/runtime/test_bridge_engine.py"),
("P7a","X5 bare `next` writes an advance row",W+'cli/commands/next_cmd.py',
 "    _print_decision(decision, json_output, owned=owned)\n\n\n@dataclass" if False else "        raise typer.Exit(1) from exc\n    _print_decision(decision, json_output, owned=owned)\n",
 "        raise typer.Exit(1) from exc\n    _emit_mission_next_invoked(agent, 'success', mission_slug, repo_root, decision, owned=owned)\n    _print_decision(decision, json_output, owned=owned)\n",
 "tests/contract/test_next_no_implicit_success.py::TestBareNextDoesNotAdvance::test_bare_next_does_not_emit_mission_next_invoked",
 "tests/contract/test_next_no_implicit_success.py tests/next/test_next_command_integration.py tests/next/test_query_mode_unit.py $(grep -rliE --include=*.py 'bare.?next|query_mode|query mode' tests/next tests/integration tests/specify_cli/cli/commands tests/agent | head -12)"),
("P7b","X5 bare `next` really advances the run (silently)",W+'cli/commands/next_cmd.py',
 "        raise typer.Exit(1) from exc\n    _print_decision(decision, json_output, owned=owned)\n",
 "        raise typer.Exit(1) from exc\n    import contextlib as _c  # PLANTED\n    with _c.suppress(Exception):\n        runtime_bridge.decide_next_via_runtime(agent, mission_slug, 'success', repo_root)\n    _print_decision(decision, json_output, owned=owned)\n",
 "tests/contract/test_next_no_implicit_success.py::TestBareNextDoesNotAdvance::test_bare_next_does_not_emit_mission_next_invoked",
 "tests/contract/test_next_no_implicit_success.py tests/next/test_next_command_integration.py tests/next/test_query_mode_unit.py $(grep -rliE --include=*.py 'bare.?next|query_mode|query mode' tests/next tests/integration tests/specify_cli/cli/commands tests/agent | head -12)"),
("P8","O8 stale review evidence accepted at consolidation",W+'git/origin_freshness.py',
 "        return ORIGIN_STATUS_STALE if is_evidence else ORIGIN_LANE_STALE\n","        return None if is_evidence else ORIGIN_LANE_STALE\n",
 "tests/orchestrator_api/test_origin_freshness_envelopes.py::test_consolidate_mission_refuses_stale_status_evidence",
 "tests/orchestrator_api/test_origin_freshness_envelopes.py tests/specify_cli/git/test_origin_freshness.py tests/terminus/test_consolidate_sees_teammate_rejection.py tests/terminus/test_accept_sees_teammate_rejection.py tests/consolidation/test_origin_gate.py"),
]
def sh(c,t=600):
    try: r=subprocess.run(c,shell=True,capture_output=True,text=True,timeout=t); return r.stdout+r.stderr
    except subprocess.TimeoutExpired as e: return 'TIMEOUT '+(e.stdout or b'').decode()[-3000:]
only=sys.argv[1:]
log=open('../breaks.log','a')
def out(*a): print(*a,file=log,flush=True)
for id,what,f,old,new,test,nb in E:
    if only and id not in only: continue
    s=open(f).read(); out(f"\n=== {id} {what}\nfile {f}; occurrences {s.count(old)}"); 
    if s.count(old)<1: out('NOT PLANTED'); continue
    i=s.rindex(old); open(f,'w').write(s[:i]+new+s[i+len(old):])
    try:
        out('command: pytest -q',test); r=sh(f"{PY} -m pytest -q -p no:cacheprovider '{test}'"); out('SAMPLED:',[l[:260] for l in r.splitlines() if re.match(r'(FAILED|ERROR|E   )',l)][:4], r.strip().splitlines()[-1])
        t0=time.time(); r=sh(f"timeout -k 5 270 {PY} -m pytest -v --tb=no -n 4 --timeout 120 -p no:cacheprovider -m 'not stress and not timing and not performance' {nb}",520)
        fl=sorted({m.group(1).strip() for m in re.finditer(r'^\[gw\d+\].*? (?:FAILED|ERROR) (tests/\S.*)$',r,re.M)}); npass=len(re.findall(r'^\[gw\d+\].*? PASSED ',r,re.M)); out('observed passed',npass,'failed',len(fl))
        out('command: pytest -q -n 4',nb,f'({time.time()-t0:.0f}s)'); out('NEIGHBOURS:',r.strip().splitlines()[-1][:300],'failed',len(fl))
    finally: open(f,'w').write(s)
    if fl:
        ids=' '.join("'"+x+"'" for x in fl[:12]); r=sh(f"{PY} -m pytest -q -n 4 -p no:cacheprovider {ids}",600)
        still={l.split(' - ')[0].split(' ',1)[1] for l in r.splitlines() if re.match(r'(FAILED|ERROR) ',l)}
        out('re-run unbroken: still failing',len(still)); 
        for x in fl[:25]: out('  ', '(also fails unbroken) ' if x in still else '', x)
out('git diff after:',sh('git diff --stat').strip() or 'clean')
