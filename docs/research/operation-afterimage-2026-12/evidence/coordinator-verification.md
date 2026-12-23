---
okf_version: "0.2"
title: "Operation Afterimage, evidence: the coordinator's verification"
description: "What the research session itself re-read or re-ran at Core f40386603b26 to verify the lenses' findings, with commands and observed output."
doc_status: draft
updated: 2026-12-23T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, afterimage, verification]
related:
  - research/operation-afterimage-2026-12/evidence
  - research/operation-afterimage-2026-12/debrief
---

# Operation Afterimage, evidence: the coordinator's verification

*Research evidence. Core `open-kitty/spec-kitty` at
`f40386603b26ee389f828eeb54391cec5fbcff89`, read in a checkout on the branch
`op/afterimage-research` at that commit. The product under test is the
checkout's `.venv` (4.0.0rc10), or lens D's wheel installed in a clean venv
where marked. Paths are relative to that checkout's `src/` unless they say
otherwise.*

## Read at the baseline

| Finding | What was read | Observed |
|---|---|---|
| A-03 | `specify_cli/core/mission_creation.py:703`; `core/mission_creation_meta.py:165` | `_require_supplied_definition(governance_root, mission or "software-dev")`; `meta.setdefault(_META_KEY_MISSION_TYPE, mission or "software-dev")` |
| A-17 | `specify_cli/decisions/emit.py:66` | `_MISSION_TYPE = "software-dev"  # default; V1 always software-dev` |
| A-17, B-15 | `grep -rn _DEFAULT_MISSION_TYPE src --include=*.py` | Three definitions: `dossier/rebaseline.py:71`, `cli/commands/reconcile.py:77`, `core/mission_creation_decisions.py:68`. None in `prompt_builder` or `agent/workflow_executor.py` |
| A-09 | `specify_cli/design/context.py:111-134` | Before creation, `_definition` calls `supplied_definition(repo_root, mission_type)` only; no provider call |
| B-06 | `grep -n 'spec-kitty-repo\|EXPERIMENTAL'` in the shipped `spec-kitty-mission-review/SKILL.md` | `cd <spec-kitty-repo>` at lines 543 and 556; the EXPERIMENTAL end-to-end repository at 577 |
| B-10 | `specify_cli/template/manager.py:128-137` | Copies `repo_root/.kittify/memory` into the project after backing up operator content |
| B-11 | `specify_cli/cli/commands/init.py:435-476` | `_has_global_runtime` tests `get_kittify_home()/"missions"`; the docstring of `_prepare_project_minimal` cites "the 4-tier resolver"; called at 1469 and 1789 |
| B-14 | `grep -rn 'MISSION_CHOICES\|DEFAULT_MISSION_KEY' src` | Defined at `core/config.py:38-43`, exported from `core/__init__.py`, read at `cli/commands/research.py:297` |
| C-08 | `specify_cli/status/models.py:466-482` | `actor_identities_independent` returns True when tools differ, or when a segment recorded on both sides (model, profile) differs |
| C-09 | `grep -cE 'governance_provider\|charter_provider\|is_governed\|provided_definition'` over `cli/commands/mission_type.py` and `mission_type_record.py` | `0` and `0` |
| C-11 | `runtime/next/prompt_builder.py:152` | `lines.append("Authority references: project glossary \`docs/context/\`; architecture ADRs \`docs/adr/\`.")` |
| D-05 | `grep -n 'collect_notice\|def _run_planner_json'` in `cli/commands/upgrade.py` | `collect_notice` called at 2154, 3037 and 3048; `_run_planner_json` defined at 3165 and does not call it |
| D-08 | `specify_cli/runtime/asset_preparation.py:128-137` | `"SPEC_KITTY_PACKS_ROOT"` in `_SOURCE_ENV` |
| E-01 | `grep -rn 'workflow_registry\|get_workflow' src` | Only `cli/commands/workflow.py:11` imports it; `tests/architectural/test_no_dead_modules.py:353-356` says `planner.py` imports it |
| E-13 | `grep -rlE '^\s*(import\|from) (toml\|tomli_w\|cryptography)\b' src` | No file for any of the three |
| Scaffold | `specify_cli/assets/templates/AGENTS.md:145-147` | "`.kittify/missions/` - Mission definitions", "`.kittify/charter/charter.md` - Project charter" |
| Workflow ruling | Core `kitty-specs/core-consumes-only-01MA3P9W/spec.md:361` | "`spec-kitty workflow` is kept for now: its future is decided with the Mission Type revision" |
| D-04 code path | `specify_cli/upgrade/in_flight.py:138-158, 323-342`; `runtime/next/runtime_bridge_io.py:654-673` | Branch Missions are assessed through `_runtime_reason`, which reaches `_resolve_run_dir_for_mission`; that resolves the ULID with `_identity._resolve_mission_ulid` before the index lookup |

## Re-run

**D-04, after the upgrade.** On a copy of lens D's run J3 (an rc9 project
with one issued runtime step, upgraded by rc10 from `main`), with an isolated
`HOME` and lens D's wheel venv:

```text
$ git log --oneline -1          # c38869b chore: apply spec-kitty upgrade changes (4.0.0rc9 -> 4.0.0rc10)
$ cat .kittify/runtime/feature-runs.json
{"01MAH1SEHSWKNDZ8RYR6C1AFHR": {..., "mission_slug": "demo-mission-01MAH1SE",
  "run_dir": ".kittify/runtime/runs/4bcab37bbecf479eb535a070edf011ff", ...}}
$ spec-kitty next --agent claude --mission demo-mission-01MAH1SE
Error: Could not read query state for mission 'demo-mission-01MAH1SE': Mission
'demo-mission-01MAH1SE' records no mission-type definition (…/mission-type is
absent); it cannot be run.
$ python -I -c '… runtime_bridge_io._identity._resolve_mission_ulid(…); branch_missions(r) …'
ulid None
[('demo-mission-01MAH1SE', 'kitty/mission-demo-mission-01MAH1SE', (None, False))]
$ git show kitty/mission-demo-mission-01MAH1SE:kitty-specs/demo-mission-01MAH1SE/meta.json
  "mission_id": "01MAH1SEHSWKNDZ8RYR6C1AFHR",
```

The run index holds the Mission's run under its ULID; from `main` the ULID
does not resolve, and the branch Mission is assessed as not in flight. Lens D
reproduced the upgrade itself (its runs J2 and J3).

**D-05.** On a copy of lens D's rc9 snapshot (before any step was issued),
`spec-kitty upgrade --dry-run --json` returned a payload with no
`incumbent_governance_paths` key, while the project holds
`.kittify/charter/activation.yaml`. Lens D's run J4 compares it with the real
`--json` run.

**`dispatch` on `main`.** In a fresh repository on `main`, initialised by the
released rc9, `spec-kitty dispatch "x"` with rc9 and then with rc10 each
opened an Op (`01MAH2DACY25R4T46BA4147Q9G`, `01MAH2DCYMDZTK3PKQ3JMDM4D4`); neither
refused. The initialisation in that scratch project left nothing to commit, so
the observation is limited to a fresh project.
