"""Capability 5 (added after phase 1; reported apart from the four): the incumbent's guard
decisions (the state objects behind specify_cli.status.transitions) in place of the host's
own reading of the control's `builtin:` guard names.

The incumbent decides per EDGE over a GuardContext of facts; it has no unit named after a
pack guard id. So every `builtin:` guard on an edge gets the incumbent's verdict for the
whole edge. The pre-review gate is not part of the state guard at all (it lives in
specify_cli.review.pre_review_gate and the CLI's move-task gates): that name keeps the
host's stand-in.

Faked for the incumbent: every FACT. Core establishes them elsewhere (subtask completion
from tasks.md, implementation evidence from the lane branch, the review result from the
review command, the dependency verdict in-lock in the emit path). Here they are read from
the spike's files: a source file means "subtasks complete" and "implementation evidence";
a review file is turned into an object with reviewer, verdict and reference.
"""
from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace
from typing import Any

from specify_cli.core.dependency_graph import dependency_readiness_for_wp
from specify_cli.status.models import GuardContext
from specify_cli.status.transitions import _run_guard

from adapters.dependency_graph import read_unit

NOT_IN_THE_STATE_GUARD = {"spec-kitty-pre-review"}


def context(request: dict[str, Any]) -> GuardContext:
    root, unit = Path(request["workspace_root"]), request["unit_id"]
    built = (root / "src" / f"{unit}.py").is_file()
    review = root / "reviews" / f"{unit}.md"
    text = review.read_text(encoding="utf-8") if review.is_file() else ""
    result = SimpleNamespace(reviewer="agent:rex", reference=f"reviews/{unit}.md",
                             verdict="approved" if "verdict: approved" in text else "changes_requested") if text else None
    declared = read_unit(None, root / "tasks" / f"{unit}.md")["dependencies"]
    return GuardContext(actor="xb", workspace_context="direct:xb", subtasks_complete=built,
                        implementation_evidence_present=built, reason="xb",
                        review_result=result, review_ref=result.reference if result else None,
                        evidence=SimpleNamespace(review=result) if result and result.verdict == "approved" else None,
                        dependency_ready=dependency_readiness_for_wp(unit, declared, request["unit_states"]).satisfied)


def install() -> None:
    from xb.capabilities import FAIL, PASS, Host, Verdict

    plain = Host.evaluate_guard

    def evaluate_guard(self: Any, implemented_by: str, guard: dict[str, Any], asset: Any, request: dict[str, Any]) -> Any:
        scheme, _, name = implemented_by.partition(":")
        if scheme != "builtin" or name in NOT_IN_THE_STATE_GUARD or request.get("to_state") is None:
            return plain(self, implemented_by, guard, asset, request)
        ok, reason = _run_guard(request["from_state"], request["to_state"], context(request))
        return Verdict(PASS if ok else FAIL, (reason or "the incumbent's guard for this edge passes",), "incumbent:wp_state")

    Host.evaluate_guard = evaluate_guard
