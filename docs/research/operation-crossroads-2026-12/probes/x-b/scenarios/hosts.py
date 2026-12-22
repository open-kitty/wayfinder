"""Hosts for the three experiment definitions: scripted performers standing in for people
and agents, host implementations of the `builtin:` guards, and stub provisions.

This is the ONLY place in the spike that knows the definitions' identifiers. The scripts
hold no state: each decides what to do from the request (the unit's state and recorded
history) and the files in the work directory, so a script can be killed and asked again.

`variant` switches scripted behaviour for a scenario; `XB_CRASH_AT=step/unit/state` makes
the performer kill the whole process right after its side effect, before it reports back.
"""
from __future__ import annotations

import os
import re
from pathlib import Path
from typing import Any

from xb.capabilities import FAIL, PASS, Host, Performed, Verdict

DEFINITIONS = Path(__file__).resolve().parent.parent.parent / "definitions"


def _write(root: Path, rel: str, text: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _crash_point(req: dict[str, Any]) -> None:
    if os.environ.get("XB_CRASH_AT") == f"{req['step']}/{req['unit']}/{req['unit_state']}":
        print(f"!! process killed inside the performer at {os.environ['XB_CRASH_AT']} "
              "(side effect written, nothing reported back)", flush=True)
        os._exit(17)


def _count(req: dict[str, Any], **match: Any) -> int:
    return sum(1 for h in req["history"] if all(h.get(k) == v for k, v in match.items()))


def _refused_before(req: dict[str, Any], code: str) -> bool:
    return any(h["kind"] == "refused" and h["payload"].get("code") == code for h in req["history"])


# ------------------------------------------------------------------ architectural-research
RITA = {"id": "agent:rita", "kind": "agent", "role": "researcher"}
OTTO = {"id": "agent:otto", "kind": "agent", "role": "reviewer"}


def research_host(workdir: Path, *, grant_pack_code: bool = True, variant: frozenset[str] = frozenset()) -> Host:
    host = Host(workdir, pack_root=DEFINITIONS, grant_pack_code=grant_pack_code)

    def perform(req: dict[str, Any]) -> Performed | None:
        root, step, unit, state = Path(req["workdir"]), req["step"], req["unit"], req["unit_state"]
        if step == "frame-question":
            _write(root, "research/question.md", "# Which parts of Core warrant retention?\n")
            for line in ("L1", "L2"):
                _write(root, f"research/inquiries/{line}.md", f"# line of inquiry {line}\n")
            return Performed(RITA, note="framed the question and opened L1, L2")
        if step == "investigate":
            if state == "proposed":
                return Performed(RITA, [{"unit": unit, "to": "investigating", "event": "start"}])
            cites = "forget-source" not in variant or _refused_before(req, "guard_fail")
            round_no = _count(req, kind="transition", to="challenged") + 1
            _write(root, f"research/evidence/{unit}.md",
                   f"# evidence for {unit}, round {round_no}\n" + ("source: core@eacde182 status/\n" if cites else ""))
            _crash_point(req)
            return Performed(RITA, [{"unit": unit, "to": "challenged", "event": "submit"}],
                             note=f"evidence note for {unit} " + ("with a source" if cites else "WITHOUT a source"))
        if step == "challenge-findings":
            challenger = RITA if "same-performer" in variant else OTTO
            rounds = _count(req, kind="transition", to="challenged")
            if unit == "L1" and rounds == 1 and "no-loop" not in variant:
                return Performed(challenger, [{"unit": unit, "to": "investigating", "event": "more_evidence"}],
                                 note="L1 needs more evidence")
            if "no-opposed-review" not in variant or _refused_before(req, "guard_fail"):
                _write(root, f"research/challenges/{unit}/{challenger['id'].split(':')[1]}.review.md",
                       f"stance: opposed\nround: {rounds}\n")
            to, event = ("accepted", "sufficient") if unit == "L1" else ("rejected", "refuted")
            return Performed(challenger, [{"unit": unit, "to": to, "event": event}], note=f"{unit}: {event}")
        if step == "publish-findings":
            _write(root, "research/findings/README.md", "# Findings\nL1 held. L2 was refuted.\n")
            return Performed(RITA, note="findings published")
        return None

    host.register_performer(None, perform)
    host.grant_authority("human:architect", "architect")
    return host


# ----------------------------------------------------------------------------- retirement
RAY = {"id": "agent:ray", "kind": "agent", "role": "researcher"}
ADA = {"id": "agent:ada", "kind": "agent", "role": "architect"}
IAN = {"id": "agent:ian", "kind": "agent", "role": "implementer"}
PROBE = {"id": "tool:absence-runner", "kind": "tool", "role": "reviewer"}


def retirement_host(workdir: Path, *, grant_pack_code: bool = True, variant: frozenset[str] = frozenset(),
                    isolated: bool = True) -> Host:
    host = Host(workdir, pack_root=DEFINITIONS, grant_pack_code=grant_pack_code)

    def liability(unit: str, covered: bool) -> str:
        check = " check=tests/test_login.py" if covered else ""
        return (f"# liability {unit}\nabsent-pattern: LEGACY_{unit}\n"
                f"guarantee: keep login still works{check}\nguarantee: drop the legacy cache\n")

    def perform(req: dict[str, Any]) -> Performed | None:
        root, step, unit, state = Path(req["workdir"]), req["step"], req["unit"], req["unit_state"]
        if step == "inventory":
            for u in ("L1", "L2"):
                _write(root, f"retirement/liabilities/{u}.md", f"# liability {u}\nabsent-pattern: LEGACY_{u}\n")
                _write(root, f"src/{u.lower()}.py", f"LEGACY_{u} = True\n")
            _write(root, "src/shared.py", "from l1 import LEGACY_L1  # a second use nobody inventoried\n")
            return Performed(RAY, note="inventoried L1, L2")
        if step == "characterise-guarantees":
            if state == "identified":
                covered = "uncovered-guarantee" not in variant
                _write(root, f"retirement/liabilities/{unit}.md", liability(unit, covered))
                _write(root, "retirement/guarantees.md", "# guarantees register\n")
                return Performed(ADA, [{"unit": unit, "to": "characterised", "event": "characterise"}])
            if unit == "L2" and "retain-L2" in variant:
                return Performed(ADA, [{"unit": unit, "to": "retained", "event": "retain"}],
                                 note="L2 is kept on purpose: still needed by the importer")
            return None  # characterised, and nothing to retain: leave it for the next step
        if step == "remove":
            if _refused_before(req, "guard_fail"):
                _write(root, f"retirement/liabilities/{unit}.md", liability(unit, True))
            attempts = _count(req, kind="transition", to="removed")
            (root / f"src/{unit.lower()}.py").unlink(missing_ok=True)
            if unit == "L1" and (attempts >= 1 or "no-residue" in variant):
                _write(root, "src/shared.py", "# the legacy flag is gone\n")
            _crash_point(req)
            return Performed(IAN, [{"unit": unit, "to": "removed", "event": "remove"}],
                             note=f"removed {unit} in {req['provided'].get('isolated-workspace')}")
        if step == "qualify-absence":
            lines = [f"- {r['unit']}: {r['verdict']}: {'; '.join(r['findings'])}" for r in req["declared_runs"]]
            if "new-liability" in variant and not (root / "retirement/liabilities/L3.md").exists():
                _write(root, "retirement/liabilities/L3.md", "# liability L3\nabsent-pattern: LEGACY_L3\n")
            _write(root, "retirement/absence-report.md", "# absence report\n" + "\n".join(lines) + "\n")
            return Performed(PROBE, note="absence report written")
        return None

    host.register_performer(None, perform)
    if isolated:
        host.register_provision("isolated-workspace", lambda ctx: f"(stub) .places/{ctx['unit']}")
    host.grant_authority("human:architect", "architect")
    return host


# ---------------------------------------------------------------------- software-delivery
PAT = {"id": "human:pat", "kind": "human", "role": "planner"}
IVY = {"id": "agent:ivy", "kind": "agent", "role": "implementer"}
REX = {"id": "agent:rex", "kind": "agent", "role": "reviewer"}


def _dependencies(root: Path, unit: str) -> list[str]:
    text = (root / f"tasks/{unit}.md").read_text(encoding="utf-8")
    found = re.search(r"^dependencies:\s*\[(.*?)\]", text, re.MULTILINE)
    return [d.strip() for d in found.group(1).split(",") if d.strip()] if found else []


def delivery_host(workdir: Path, *, variant: frozenset[str] = frozenset(),
                  ready_states: frozenset[str] = frozenset({"done"}), isolated: bool = True) -> Host:
    """The five `builtin:` guards have no supplied implementation and no declared semantics:
    what follows is this host's reading of their names. `ready_states` is the host's choice
    of when a dependency counts as ready, because no definition says."""
    host = Host(workdir)

    def perform(req: dict[str, Any]) -> Performed | None:
        root, step, unit, state = Path(req["workdir"]), req["step"], req["unit"], req["unit_state"]
        if step in ("discovery", "analyze"):
            return Performed(PAT, note=f"{step}: nothing to write")
        if step in ("specify", "plan"):
            _write(root, {"specify": "spec.md", "plan": "plan.md"}[step], f"# {step}\n")
            return Performed(PAT, note=f"{step} written")
        if step == "tasks":
            _write(root, "tasks.md", "# tasks\n")
            _write(root, "tasks/WP01.md", "---\ndependencies: [%s]\n---\n# WP01\n"
                   % ("WP02" if "cyclic" in variant else ""))
            _write(root, "tasks/WP02.md", "---\ndependencies: [%s]\n---\n# WP02\n"
                   % ("WP01" if variant & {"dependent", "cyclic"} else ""))
            return Performed(PAT, note="two work packages written")
        if step == "implement":
            if state == "planned":
                waiting = [d for d in _dependencies(root, unit) if req["units"].get(d) not in ready_states]
                if waiting:
                    return None  # the performer can see it is not its turn
                return Performed(IVY, [{"unit": unit, "to": "claimed", "event": "claim"}])
            if state in ("claimed", "blocked"):
                return Performed(IVY, [{"unit": unit, "to": "in_progress", "event": "start"}])
            _write(root, f"src/{unit}.py", "print('work')\n")
            if "forget-checks" not in variant or _refused_before(req, "guard_fail"):
                _write(root, f"checks/{unit}.ok", "tests passed\n")
            _crash_point(req)
            return Performed(IVY, [{"unit": unit, "to": "for_review"}],
                             note=f"{unit} built in {req['provided'].get('isolated-workspace')}")
        if step == "review":
            if state == "for_review":
                return Performed(REX, [{"unit": unit, "to": "in_review", "event": "start_review"}])
            if "reject-once" in variant and _count(req, kind="transition", to="in_review") == 1:
                _write(root, f"reviews/{unit}.md", "verdict: changes requested\n")
                return Performed(REX, [{"unit": unit, "to": "in_progress", "event": "changes_requested"}],
                                 note=f"{unit}: changes requested")
            _write(root, f"reviews/{unit}.md", "verdict: approved\n")
            return Performed(REX, [{"unit": unit, "to": "approved", "event": "approve"}])
        if step == "accept":
            return Performed(PAT, [{"unit": u, "to": "done", "event": "complete"}
                                   for u, s in sorted(req["units"].items()) if s == "approved"],
                             note="accepted and consolidated (stub)")
        return None

    def has(rel: str, needle: str = "") -> Any:
        def guard(request: dict[str, Any]) -> Verdict:
            path = Path(request["workspace_root"]) / rel.format(unit=request["unit_id"])
            ok = path.is_file() and needle in path.read_text(encoding="utf-8")
            return Verdict(PASS if ok else FAIL, (f"{path.name} " + ("ok" if ok else f"missing or lacks {needle!r}"),),
                           f"host-builtin:{request['guard_id']}")
        return guard

    def dependency_ready(request: dict[str, Any]) -> Verdict:
        waiting = {d: request["unit_states"].get(d) for d in _dependencies(Path(request["workspace_root"]),
                                                                           request["unit_id"])
                   if request["unit_states"].get(d) not in ready_states}
        return Verdict(FAIL if waiting else PASS,
                       (f"waiting on {waiting}; this host counts {sorted(ready_states)} as ready"
                        if waiting else "no unready dependency",), "host-builtin:dependency-ready")

    host.register_performer(None, perform)
    host.register_guard("builtin", "dependency-ready", dependency_ready)
    host.register_guard("builtin", "implementation-ready", has("src/{unit}.py"))
    host.register_guard("builtin", "spec-kitty-pre-review", has("checks/{unit}.ok"))
    host.register_guard("builtin", "review-approved", has("reviews/{unit}.md", "verdict: approved"))
    host.register_guard("builtin", "review-ref", has("reviews/{unit}.md"))
    if isolated:
        host.register_provision("isolated-workspace", lambda ctx: f"(stub) .places/{ctx['unit']}")
    host.register_provision("consolidation", lambda ctx: "(stub) nothing is merged")
    host.grant_authority("human:architect", "architect")
    return host


HOSTS = {"architectural-research": research_host, "retirement": retirement_host,
         "software-delivery": delivery_host}
# The two extension keys of the control that are prose, accepted explicitly by the scenarios.
ACCEPT = {"software-delivery": ("decomposition.dependencies_from", "decomposition.initial_state_recorded_by")}
