"""EXPERIMENT (Bring Down the House, extension): the one question Core asks of a governance provider.

Three situations stay distinguishable (decision D-3 as relayed 2026-12-16):

* no provider established  -> the project has no pointer file; Core proceeds and says so in one line;
* established, responds    -> applicable guidance is delivered proportionately, with its reference;
* established, unavailable -> reported by name; whether the operation continues is the pointer's
  ``on_unavailable`` (``refuse`` or ``report``), a statement made when the project adopted the provider.

Core holds no governance model here: no resolution, no cache of an earlier answer, no fallback.
Built on First Contact's adapter (Core PR #8257): endpoint from the environment, handshake, named refusals.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

POINTER = Path(".kittify") / "charter" / "charter-service.json"
_KINDS = ("directive", "paradigm", "styleguide", "tactic", "procedure", "toolguide")


@dataclass(frozen=True)
class Answer:
    """What Core hands to a prompt: ``mode`` is ``none``, ``governed`` or ``unavailable``."""

    mode: str
    text: str
    artifacts: int = 0


class GovernanceUnavailable(SystemExit):
    """An established provider gave no usable answer and the project said to refuse (not an ``Exception``:
    today's call sites catch every ``Exception`` and print it as a soft line)."""


def read_pointer(repo_root: Path) -> dict[str, Any] | None:
    try:
        return dict(json.loads((repo_root / POINTER).read_text(encoding="utf-8")))
    except FileNotFoundError:
        return None


def _title(item: Any) -> str:
    kind = item.kind.value
    member = getattr(item.body, kind, None) if item.body is not None else None
    return (getattr(member, "title", None) or getattr(member, "name", None) or "") if member is not None else ""


def _render(context: Any, pointer: dict[str, Any], *, profile: str | None, mission_type: str | None, action: str | None) -> str:
    """Proportionate form: every applicable item named once, with what binds it and where its body is; no bodies."""
    scope = " / ".join(x for x in (mission_type, action) if x) or "this project"
    lines = [
        f"Governance for {scope}" + (f", working as `{profile}`" if profile else ""),
        f"From Charter activation `{context.activation_id}`, revision `{context.revision[:19]}`, governance `{context.governance_fingerprint[:19]}`.",
        "Every item below applies. Read an item's body before you act on it: "
        f"`GET <charter>/api/v1/activations/{context.activation_id}/artifacts/<kind>/<id>`.",
    ]
    by_kind: dict[str, list[Any]] = {}
    for item in context.artifacts:
        by_kind.setdefault(item.kind.value, []).append(item)
    for kind in [k for k in _KINDS if k in by_kind] + [k for k in by_kind if k not in _KINDS]:
        lines.append(f"\n{kind}s ({len(by_kind[kind])}):")
        for item in by_kind[kind]:
            force = f" [{item.enforcement}]" if getattr(item, "enforcement", None) else ""
            through = getattr(item, "applies_through", None)
            lines.append(f"  - {item.artifact_id}{force}" + (f" (via {through.value if hasattr(through, 'value') else through})" if through else ""))
    unadopted = getattr(context, "unadopted_requirements", None) or []
    if unadopted:
        lines.append(f"\n{len(unadopted)} requirement(s) of the items above are not adopted by this activation.")
    lines.append(f"\nThis list holds all {len(context.artifacts)} item(s) Charter answered; nothing was left out. Bodies are not included.")
    return "\n".join(lines)


def ask(repo_root: Path, *, action: str | None = None, mission_type: str | None = None, profile: str | None = None, **_: Any) -> Answer:
    pointer = read_pointer(repo_root)
    if pointer is None:
        return Answer("none", "Governance: no governance provider is established for this project.")
    from specify_cli.charter_service.adapter import CharterEndpoint, CharterRefusal, CharterSession

    try:
        with CharterSession(CharterEndpoint.from_env()) as session:
            session.handshake()
            from specify_cli.charter_service.generated.api.activation_api import ActivationApi

            context = session.read(
                lambda api, t: ActivationApi(api).get_effective_consultation_context(
                    pointer["activation_id"], mission_type=mission_type, action=action if mission_type else None,
                    agent_profile=profile, _request_timeout=t,
                )
            )
    except CharterRefusal as refusal:
        message = (
            f"Governance: UNAVAILABLE. This project is governed by Charter activation `{pointer['activation_id']}`, "
            f"and the provider gave no usable answer ({refusal.code}: {refusal.message}). "
            "This is not the same as no governance: obligations may apply that this prompt does not show."
        )
        if pointer.get("on_unavailable", "refuse") == "refuse":
            raise GovernanceUnavailable(message + f"\nRemedy: {refusal.remedy}. (The project's pointer says on_unavailable=refuse.)") from None
        return Answer("unavailable", message)
    return Answer("governed", _render(context, pointer, profile=profile, mission_type=mission_type, action=action), len(context.artifacts))
