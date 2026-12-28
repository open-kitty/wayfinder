---
okf_version: "0.2"
title: "Operation Left Luggage: the coordinator's verification"
description: "Eight load-bearing claims from the lenses of Operation Left Luggage, re-read by the coordinating session in Core main at b003da20, with what held and what was qualified."
doc_status: draft
updated: 2026-12-28T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, left-luggage, verification]
related:
  - research/operation-left-luggage-2026-12/evidence
  - research/operation-left-luggage-2026-12/debrief
---

# Operation Left Luggage: the coordinator's verification

*Research evidence. The coordinating session re-read each claim below in Core
`open-kitty/spec-kitty` at `b003da20c0d9b6eda133e7eff71d01554faa7fd8`. It ran
nothing for this check; the observed runs are the lenses'. This is one
session checking delegates it briefed, not independent verification.*

| # | Claim (lens) | Read at | Result |
|---|---|---|---|
| 1 | `PlacementSeam` locates and does not store (L2) | `src/mission_runtime/resolution.py:3430`, public methods `write_target` `:3473`, `read_dir` `:3496`, `write_dir` `:3566` | **Held.** No read, write, list or exists operation. The class docstring calls itself "the single kind-aware placement authority" and says both projections delegate to the pre-existing leaf resolvers. |
| 2 | The artefact classifier takes the Mission slug from the path (L2) | `src/mission_runtime/artifacts.py:520-540` | **Held.** `parts[mission_index]` after `kitty-specs` is the path's Mission slug; a mismatch with the supplied slug returns `None`. |
| 3 | After consolidation, coordination writes silently go to the primary Mission directory (L2) | `src/mission_runtime/resolution.py:3566-3640` | **Qualified.** The redirect exists, but it is a documented phase rule (#8149: once consolidation has closed, nothing integrates the coordination branch), not a hidden default. The debrief does not list it as silent. |
| 4 | The Target falls back through `origin/HEAD`, the current branch, common names and `"main"` (L1) | `src/specify_cli/core/git_ops.py:354-410` | **Held.** The docstring lists the four steps; the current branch is returned when not in a biased mode, or when it is itself a common primary name. |
| 5 | Op records go to the invoking checkout, else the project root, and are found by enumerating checkouts (L1) | `src/specify_cli/invocation/op_custody.py:72-125` | **Held.** `resolve_op_record_root` falls back to `project_root` for no checkout or a checkout of another repository; `repository_checkouts` enumerates `git worktree list`. |
| 6 | Git-backed discovery of a Mission held elsewhere is gated to explicit `lanes_with_coord` (L3) | `src/mission_runtime/resolution.py:1222-1236` | **Held.** `explicit_planning_rule_applies` requires `topology_source == "explicit"`, `lanes_with_coord`, not landed and a recorded target; the docstring says legacy and landed Missions are not covered. |
| 7 | A miss names `migrate backfill-identity` even when it does not apply (L3) | `src/specify_cli/context/mission_resolver.py:209-231` | **Held, with its reason.** The remedy is deliberate (FR-005, fail closed and loud): from the resolver's viewpoint a cold miss cannot be told apart from a Mission skipped for lacking a `mission_id`. The misleading remedy is the cost of not looking beyond the working tree. |
| 8 | `next` without a handle selects the sole Mission in the main checkout (L1, L3) | `src/specify_cli/cli/commands/next_cmd.py:801-834` | **Held.** `_missing_handle_or_sole_slug` returns `sole_mission_for_selection(main_repo)`, else raises with the candidate list. |

Counts were spot-checked once: `grep -rn 'placement_seam(' src | wc -l` gave
292 at the pin, within the lenses' range of 271 to 292 (they excluded
definitions and comments differently).
