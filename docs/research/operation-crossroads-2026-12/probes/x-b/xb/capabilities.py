"""What a host can do, kept apart from what a definition declares (Keystone D8).

The executor asks; the host answers through this registry. Nothing here knows a
definition either: the definition-specific performers and guard implementations are
registered by whoever sets the host up (see scenarios/hosts.py).

Pack-supplied guard code ("asset:" implementations) is run only when the host grants it.
Whether such code is trusted is an open decision in Wayfinder; the default here is NO.
"""
from __future__ import annotations

import json
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable

PASS, FAIL, INDETERMINATE, UNAVAILABLE = "pass", "fail", "indeterminate", "unavailable"


@dataclass(frozen=True)
class Verdict:
    verdict: str  # pass | fail | indeterminate | unavailable (the host did not evaluate it)
    findings: tuple[str, ...]
    evaluator: str

    @property
    def passed(self) -> bool:
        return self.verdict == PASS


@dataclass
class Performed:
    """What a performer reports back. A move is a request: the executor still decides."""

    actor: dict[str, Any]
    moves: list[dict[str, Any]] = field(default_factory=list)  # {"unit":, "to":, "event":?}
    note: str = ""


Performer = Callable[[dict[str, Any]], "Performed | None"]
GuardFn = Callable[[dict[str, Any]], Verdict]


class Host:
    def __init__(self, workdir: Path, *, pack_root: Path | None = None, grant_pack_code: bool = False) -> None:
        self.workdir = Path(workdir)
        self.pack_root = Path(pack_root) if pack_root else None
        self.grant_pack_code = grant_pack_code
        self._performers: dict[str | None, Performer] = {}
        self._guards: dict[tuple[str, str], GuardFn] = {}
        self._provisions: dict[str, Callable[[dict[str, Any]], Any]] = {}
        self._authorities: dict[str, set[str]] = {}

    # ------------------------------------------------------------ registration
    def register_performer(self, kind: str | None, performer: Performer) -> None:
        """kind None is the fallback for a step that declares no action kind."""
        self._performers[kind] = performer

    def register_guard(self, scheme: str, name: str, fn: GuardFn) -> None:
        self._guards[(scheme, name)] = fn

    def register_provision(self, name: str, fn: Callable[[dict[str, Any]], Any]) -> None:
        self._provisions[name] = fn

    def grant_authority(self, actor_id: str, authority: str) -> None:
        self._authorities.setdefault(actor_id, set()).add(authority)

    # ------------------------------------------------------------------ asked
    def performer_for(self, kind: str | None) -> Performer | None:
        return self._performers.get(kind) or self._performers.get(None)

    def offers(self, name: str) -> bool:
        return name in self._provisions

    def provide(self, name: str, context: dict[str, Any]) -> Any:
        return self._provisions[name](context)

    def read_unit(self, path: Path) -> dict[str, Any]:
        """The fields a unit's artefact states about itself. The format is the host's business;
        this default reads `key: value` and `key: [a, b]` lines between two `---` lines."""
        fields: dict[str, Any] = {}
        lines = path.read_text(encoding="utf-8").splitlines()
        if lines[:1] != ["---"]:
            return fields
        for line in lines[1:]:
            if line.strip() == "---":
                break
            key, sep, value = line.partition(":")
            if sep:
                value = value.strip()
                fields[key.strip()] = ([v.strip() for v in value[1:-1].split(",") if v.strip()]
                                       if value.startswith("[") and value.endswith("]") else value)
        return fields

    def holds_authority(self, actor: dict[str, Any], authority: str) -> bool:
        return authority in self._authorities.get(actor.get("id", ""), set())

    def evaluate_guard(self, implemented_by: str, guard: dict[str, Any], asset: dict[str, Any] | None,
                       request: dict[str, Any]) -> Verdict:
        scheme, _, name = implemented_by.partition(":")
        registered = self._guards.get((scheme, name))
        if registered is not None:
            return registered(request)
        if asset is not None:
            return self._run_pack_code(guard, asset, request)
        return Verdict(UNAVAILABLE, (f"this host has no implementation of {implemented_by!r}",), "host")

    # ----------------------------------------------------------- pack code
    def _run_pack_code(self, guard: dict[str, Any], asset: dict[str, Any], request: dict[str, Any]) -> Verdict:
        who = f"pack-code:{asset.get('id')}"
        if not self.grant_pack_code:
            return Verdict(UNAVAILABLE, (f"guard {guard.get('id')!r} is implemented by pack-supplied code "
                                         f"({asset.get('path')}); this host has not granted pack code execution",),
                           "host")
        runtime = (asset.get("executable") or {}).get("runtime")
        if runtime != "python" or self.pack_root is None:
            return Verdict(UNAVAILABLE, (f"no runner for runtime {runtime!r}",), "host")
        script = self.pack_root / asset["payload_path"]
        # guard/1 stdin: the key names are the experiment's reading (contract gap G9).
        stdin = json.dumps({"repository_root": str(request["workspace_root"]),
                            "work_unit_id": request["unit_id"], "config": request.get("config") or {}})
        timeout = (guard.get("limits") or {}).get("timeout_seconds", 30)
        try:
            reply = subprocess.run([sys.executable, "-I", str(script)], input=stdin, capture_output=True,
                                  text=True, timeout=timeout, check=False)
        except subprocess.TimeoutExpired:
            return Verdict(INDETERMINATE, (f"timed out after {timeout}s",), who)
        findings: tuple[str, ...] = ()
        try:
            findings = tuple(f.get("message", "") for f in json.loads(reply.stdout).get("findings", []))
        except ValueError:
            findings = (reply.stderr.strip()[-300:] or "no verdict on stdout",)
        verdict = {0: PASS, 1: FAIL}.get(reply.returncode, INDETERMINATE)
        return Verdict(verdict, findings, who)
