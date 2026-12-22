"""Capability 3: the incumbent's lane worktree allocation (specify_cli.lanes.worktree_allocator)
behind the host provision the definitions name, and its guarded removal as the release.

Faked for the incumbent: the work directory must be a git repository with a commit on a named
target branch (the adapter makes one); a mission slug; a lanes manifest (one lane per unit,
built per call, never persisted). Not faked, and not asked for: the incumbent installs two git
hooks, edits `.git/info/exclude` and creates `.kittify/` and a mission integration branch in
the caller's repository.

The executor has no notion of releasing a place, so the adapter releases every place when
the undertaking's outcome is recorded.
"""
from __future__ import annotations

import subprocess
from pathlib import Path
from typing import Any

from specify_cli.lanes.models import ExecutionLane, LanesManifest
from specify_cli.lanes.worktree_allocator import _lane_residue_context, allocate_lane_worktree
from specify_cli.git.destructive_guard import guarded_worktree_remove

PROVISION = "isolated-workspace"
SLUG = "xb-undertaking"


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True).stdout.strip()


def _ensure_repository(repo: Path) -> None:
    if (repo / ".git").exists():
        return
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "config", "user.email", "xb@example.invalid")
    _git(repo, "config", "user.name", "xb")
    _git(repo, "commit", "-q", "--allow-empty", "-m", "the undertaking's place to work")


def allocate(repo: Path, unit: str) -> str:
    _ensure_repository(repo)
    lane = ExecutionLane(lane_id=f"lane-{unit.lower()}", wp_ids=(unit,), write_scope=(), predicted_surfaces=(),
                         depends_on_lanes=(), parallel_group=0)
    manifest = LanesManifest(version=1, mission_slug=SLUG, mission_id=None, mission_branch=f"kitty/mission-{SLUG}",
                             target_branch="main", lanes=[lane], computed_at="", computed_from="xb-phase2")
    path, branch = allocate_lane_worktree(repo, SLUG, unit, manifest)
    return f"{path.relative_to(repo)} (git worktree on {branch})"


def release_all(repo: Path) -> list[str]:
    released = []
    for place in sorted((repo / ".worktrees").glob("*")) if (repo / ".worktrees").is_dir() else []:
        result = guarded_worktree_remove(place, retain=True, context=_lane_residue_context(repo, place, SLUG))
        released.append(f"{place.name}: {result.outcome.value}")
    return released


def install() -> None:
    from xb.capabilities import Host
    from xb.executor import Executor

    plain_provide, plain_judge = Host.provide, Executor.judge

    def provide(self: Any, name: str, context: dict[str, Any]) -> Any:
        if name != PROVISION or not context.get("unit"):
            return plain_provide(self, name, context)
        return allocate(self.workdir, context["unit"])

    def judge(self: Any, **kw: Any) -> Any:
        result = plain_judge(self, **kw)
        if result.ok and not result.info.get("already"):
            result.info["released"] = release_all(self.host.workdir)
        return result

    Host.provide = provide
    Executor.judge = judge
