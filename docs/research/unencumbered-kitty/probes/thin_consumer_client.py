"""EXPERIMENT (Operation Unencumbered Kitty): Core as a thin governance *consumer*.

Core holds no governance domain model. It keeps a pointer to the project's
activation in a Charter service and asks the service; it records the reference
(revision + governance fingerprint) it was answered under. No fallback: if the
service cannot be asked, that is reported, never read as "nothing applies".
"""
from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import httpx
import yaml

POINTER = Path(".kittify") / "charter" / "service.yaml"  # {url, activation, token_file}


class GovernanceUnavailable(RuntimeError):
    """The governance provider could not be asked, or refused."""


@dataclass(frozen=True)
class Charter:
    url: str
    activation: str
    token: str

    @classmethod
    def for_project(cls, root: Path) -> Charter:
        pointer = root / POINTER
        if not pointer.is_file():
            raise GovernanceUnavailable(f"no governance provider recorded: {pointer} is missing")
        cfg = yaml.safe_load(pointer.read_text()) or {}
        token = os.environ.get("CHARTER_TOKEN") or Path(cfg["token_file"]).expanduser().read_text().strip()
        return cls(cfg["url"].rstrip("/"), cfg["activation"], token)

    def get(self, path: str, **params: str) -> dict[str, Any]:
        try:
            r = httpx.get(f"{self.url}/api/v1/activations/{self.activation}/{path}", params=params,
                          headers={"Authorization": f"Bearer {self.token}"}, timeout=10, trust_env=False)
        except httpx.HTTPError as exc:
            raise GovernanceUnavailable(f"could not ask the governance provider at {self.url}: {exc}") from exc
        if r.status_code >= 400:
            body = r.json() if r.headers.get("content-type", "").startswith("application/") else {}
            raise GovernanceUnavailable(f"{r.status_code} {body.get('code', '')}: {body.get('detail', r.text[:200])}")
        return r.json()

    def action_context(self, mission_type: str, action: str) -> dict[str, Any]:
        return self.get(f"mission-types/{mission_type}/actions/{action}/context")

    def action_prompt(self, mission_type: str, action: str) -> dict[str, Any]:
        return self.get(f"mission-types/{mission_type}/actions/{action}/prompt")

    def profile_selection(self, mission_type: str, action: str) -> dict[str, Any]:
        return self.get(f"mission-types/{mission_type}/actions/{action}/profile-selection")

    def mission_type(self, mission_type: str) -> dict[str, Any]:
        return self.get(f"artifacts/mission_type/{mission_type}")

    def step(self, mission_type: str, step: str) -> dict[str, Any]:
        return self.get(f"artifacts/mission_type/{mission_type}/steps/{step}")
