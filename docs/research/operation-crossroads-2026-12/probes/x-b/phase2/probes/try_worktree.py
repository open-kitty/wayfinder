"""Capability 3, first contact: call the incumbent's worktree allocation from outside the
CLI on a bare-minimum repository and print what it does or demands.

    venv/bin/python -I probes/try_worktree.py <scratch-repo-dir> [--meta]
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

repo = Path(sys.argv[1])
shutil.rmtree(repo, ignore_errors=True)
repo.mkdir(parents=True)
git = lambda *a: subprocess.run(["git", "-C", str(repo), *a], check=True, capture_output=True, text=True).stdout.strip()  # noqa: E731
git("init", "-q", "-b", "main")
git("config", "user.email", "xb@example.invalid")
git("config", "user.name", "xb")
(repo / "README.md").write_text("x\n")
git("add", ".")
git("commit", "-q", "-m", "init")
slug = "xb-undertaking"
if "--meta" in sys.argv:
    mission = repo / "kitty-specs" / slug
    mission.mkdir(parents=True)
    (mission / "meta.json").write_text(json.dumps({"mission_slug": slug, "mission_id": "01MXB000000000000000000000",
                                                   "mission_type": "software-delivery", "target_branch": "main"}))
    git("add", ".")
    git("commit", "-q", "-m", "mission")

started = time.perf_counter()
from specify_cli.lanes.models import ExecutionLane, LanesManifest  # noqa: E402
from specify_cli.lanes.worktree_allocator import allocate_lane_worktree  # noqa: E402

print(f"import of the allocator: {time.perf_counter() - started:.2f}s; specify_cli.cli loaded: "
      f"{'specify_cli.cli' in sys.modules}; command modules loaded: "
      f"{sorted(m for m in sys.modules if '.commands' in m and m.startswith('specify_cli'))[:5]}")
manifest = LanesManifest(
    version=1, mission_slug=slug, mission_id="01MXB000000000000000000000", mission_branch=f"kitty/mission-{slug}",
    target_branch="main", computed_at="2026-12-21T21:00:00+00:00", computed_from="xb-phase2",
    lanes=[ExecutionLane(lane_id="lane-a", wp_ids=("WP01",), write_scope=(), predicted_surfaces=(), depends_on_lanes=(), parallel_group=0),
           ExecutionLane(lane_id="lane-b", wp_ids=("WP02",), write_scope=(), predicted_surfaces=(), depends_on_lanes=("lane-a",), parallel_group=1)])
for unit in ("WP01", "WP02", "WP01", "L1"):
    try:
        t = time.perf_counter()
        path, branch = allocate_lane_worktree(repo, slug, unit, manifest)
        print(f"allocate({unit}): {path.relative_to(repo)} on branch {branch} in {time.perf_counter() - t:.2f}s; exists={path.is_dir()}")
    except BaseException as refused:  # noqa: BLE001
        print(f"allocate({unit}): REFUSED {type(refused).__name__}: {str(refused).splitlines()[0][:260]}")
print("git worktree list:\n  " + git("worktree", "list").replace("\n", "\n  "))
print("branches: " + git("branch", "--format=%(refname:short)").replace("\n", ", "))
print("left in the caller's repository:", sorted(p.name for p in (repo / ".git" / "hooks").iterdir() if not p.name.endswith(".sample")),
      "| .git/info/exclude:", (repo / ".git" / "info" / "exclude").read_text().splitlines()[-2:],
      "| new top-level entries:", sorted(p.name for p in repo.iterdir() if p.name not in (".git", "README.md", "kitty-specs")))
