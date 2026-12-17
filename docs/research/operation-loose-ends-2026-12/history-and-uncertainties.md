---
okf_version: "0.2"
title: "Operation Loose Ends: history of the tracker integration and remaining uncertainties"
description: "What the inherited tracker integration was for, when its parts arrived and left, its relationship to the earlier agent programme, and what could not be established. Evidence, with inference marked."
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Context
kind: Reference
tags: [research, tracker, history, beads, loose-ends]
related:
  - research
  - research/operation-loose-ends-2026-12
  - research/operation-loose-ends-2026-12/inventory
---

# History of the tracker integration and remaining uncertainties

*Research evidence, 17 December 2026. Not architecture and not a decision.
Core's own clone starts at an import commit (2026-12-15), so earlier
history was read through the GitHub API for `open-kitty/spec-kitty`. Every
statement is marked **Evidence** (with its source) or **Inference**.*

## Purpose, in one paragraph

**Evidence.** The integration began in February 2026 as the command-line
half of a hosted product's tracker feature. Its package described itself
as a "shared task-tracker abstraction layer for Spec Kitty CLI and SaaS"
(package README), and its first decision record wanted every tracker to be
one connector behind a shared interface, so that Jira, Linear, Asana and
GitHub Issues were equally first-class
([ADR 2026-02-11-5][adr-0211-5], *Proposed*, never accepted). The hosted
half went first through the hosted service (March) and was removed from
Core in October. What is left in Core is the part that never depended on
the hosted service: two local providers, Beads (`bd`) and FP (`fp`),
driven through the package's sync engine.

**Inference.** The remaining part is a residue of a commercial
integration, not a capability designed for local use. Its user base, as
far as public records show, was the maintainers and an agent programme
(below).

## Timeline

| Date | What happened | Source |
|---|---|---|
| 2026-02-27 | `spec-kitty tracker` command group and `src/specify_cli/tracker/` added, registered only when the hosted-sync flag was set. Beads and FP present from the first day, beside Jira and Linear. Three decision records added the same day | PR #199 (merge `e06606a38f`); PR #200 |
| 2026-03-04 | Package `spec-kitty-tracker` 0.1.0 on PyPI; 0.2.0 to 0.4.3 follow by 2026-04-27 | PyPI release history |
| 2026-03-31 | Jira, Linear, GitHub and GitLab moved behind the hosted service; the direct Beads/FP path moved to `local_service.py`; Azure DevOps removed | PR #349 (mission 059) |
| 2026-04-11 | Local providers exempted from hosted readiness checks | PR #597 |
| 2026-06-30 | Mission origin binding moved out of `core/mission_creation.py` behind a registry in `core/adapters.py`; `tracker/origin_consumer.py` created | commit `c67f81f788` (closes #614) |
| 2026-08-10 | Egress consent extended to the tracker's local subprocess path; `tracker_egress_verdict` added | commits `9617d49d44`, `63169b4702`; #3108, #3168, #3174 |
| 2026-08-21/22 | Beads "program gateway" (TRK-M1-04) merged; Beads mutations routed through it (WIRE-M2-01). Direct merges, no pull request | commits `d298cd5ede`, `60865eb1b4` |
| 2026-09-01 | Package 0.5.2 on PyPI, carrying the TRK-M1-01 to -08 kernel | PyPI |
| 2026-10-14 | Hosted, sync and drain surfaces removed from Core, including the origin consumer; tracker kept "for local providers (beads, fp)"; the local-subprocess egress gate kept | PR #6206 (closes #6164); `kitty-specs/issue-6164-remove-hosted-from-core/research.md` |
| 2026-11-19 | Decision records of the retired surfaces marked Superseded | PR #7720 |
| 2026-12-11 | `tracker sync publish` and hosted configuration fields removed | PR #8091 |
| 2026-12-11 | The refusal for a leftover pending-origin file reworded; the seam kept on purpose ("a boundary decision") | PR #8081 |
| 2026-12-15 | The organisation that owns the PyPI projects is shutting down; the source of `spec-kitty-tracker` is listed as undecided | Core issue #8285 |

## Decision records

| Record | Status | What it decided |
|---|---|---|
| [2026-02-11-5][adr-0211-5] connector architecture | Proposed, never accepted | Trackers are connectors behind one interface; core models carry no tracker-specific fields |
| 2026-02-27-1 surface gated by the hosted-sync flag | Superseded | `tracker` visible only with the flag |
| 2026-02-27-2 host-owned persistence | **Accepted, still in force** | The package stays protocol-only; durable caches and checkpoints live in the host (`tracker/store.py`) |
| 2026-02-27-3 hosted connectors journey | Superseded | Binding and mapping live in the hosted service |
| 2026-04-04-1 binding context is discovered | Superseded | Users pick discovered resources, never type keys |
| 2026-04-26-2 auth transport boundary | Superseded | One authenticated transport |
| 2026-08-04-1 egress consent boundary | Superseded | Consent is keyed on the record being sent, never on ambient context; only the local-subprocess part survives in `egress_verdict.py` |

All paths are under `docs/adr/` in Core at
[`7e57587`][core]. 2026-02-27-2 is the only one still in force; retiring
the implementation would retire its subject too
([consequences](./retirement.md#historical-records)).

## Relationship to the retired agent programme

**Evidence.**

- Beads and FP were not added for an agent programme. They were in the
  first tracker pull request, six months before any programme work
  (PR #199, 2026-02-27).
- The Beads gateway was. `gateway.py`'s docstring cites "TRK-M1-04 node
  criteria (`docs/BEADS_PROGRAM_GRAPH.json`)". The merge `d298cd5ede`
  added a `HANDOFF.json` naming the work unit `"bead": "TRK-M1-04"`, a
  sandbox under a `spec-kitty-rearchitecture/.sandboxes/` directory, a
  persona-named branch `bead/TRK-M1-04/<persona>/1`, and two adversarial
  review rejections that turned a deny-list into a deny-by-default
  allow-list. The package's 0.5.x "kernel" (TRK-M1-01 to -08) was built
  in the same programme: the handoff names a sandbox clone of the
  package repository at `6f65535`.
- `docs/BEADS_PROGRAM_GRAPH.json` is not in Core. A Core archive note
  names it as "historical program context"
  (`docs/archive/program-evidence/R2-T1-local-legacy-removal/README.md:45`).
  The programme's planning repository is outside `open-kitty` and was not
  reachable.
- A one-time Beads backend for Mission state (epic #1168, 2026-05-19) was
  dropped in September; its closing comment says "Beads exists only as a
  tracker connector". One Mission's metadata still carries Beads ids
  (`kitty-specs/explicit-worktree-commands-01M1A5VJ/meta.json`).
- The fleet bot account first appears in Core two weeks after the gateway
  merge (reported by the Ghost Fleet session, GF-1). The later
  coordinating fleet used GitHub issue labels, not `spec-kitty tracker`
  (`docs/development/agent-fleet.md`).

**Inference.** The programme ran its own work as a Beads graph. The
gateway's rule that the tracker may not assign, close or self-claim an
item protected that graph from the tracker's own sync: lifecycle belonged
to the programme's coordinator, not to whatever the tracker pushed. That
is an agent programme using its own coordination records, not a feature
built for users. Nothing found shows the later fleet bot using the
gateway.

## The origin seam

**Evidence.** The mission-origin registry in `core/adapters.py` was
created to keep the hosted ticket binding out of Core's creation code
(#614). Its only consumer, `tracker/origin_consumer.py`, was removed with
the hosted surfaces in PR #6206. Today:

- `src/specify_cli/tracker/__init__.py` re-exports three provider
  constants and registers nothing; no call of
  `register_pending_origin_consumer` exists in `src/`.
- The side-effect `import specify_cli.tracker` in
  `cli/commands/agent/mission_create.py:1068` therefore registers
  nothing; its comment describes a registration that no longer happens.
- No code writes `.kittify/pending-origin.yaml`. If one is present, Core
  refuses to create a Mission and says to delete or move the file
  (`core/adapters.py:137-148`, as reworded by PR #8081).
- The built-in `specify` prompt still tells agents to delete the file
  after brief intake (fetched built-in pack,
  `missions/mission-steps/software-dev/specify/prompt.md`).

**Inference.** The seam, the import and the refusal have no remaining
producer or consumer in Core. Their retirement does not depend on the
tracker decision, though it is natural to take them together.

## Remaining uncertainties

| Question | Why it is open |
|---|---|
| Where the package's source repository is now | Read access to every candidate location was refused; PyPI names an organisation that no longer serves it |
| Whether the 0.5.x line was released from the canonical repository or from the programme's sandbox | The package carries no VCS metadata; Core's gateway once said the kernel was "not yet published to PyPI" |
| Who used `spec-kitty tracker` outside the maintainers and the programme | No telemetry; no outside issue found. Absence of reports is not absence of use |
| What `docs/BEADS_PROGRAM_GRAPH.json` contained | It lives in the programme's planning repository, outside `open-kitty` |
| Whether the pending-origin seam should be retired | Deferred by PR #8081 as a boundary decision; no tracking issue found |

[adr-0211-5]: https://github.com/open-kitty/spec-kitty/blob/7e5758778cf831b7a218c6a55375a527bf4a8a65/docs/adr/2.x/2026-02-11-5-task-tracker-agnostic-connector-architecture.md
[core]: https://github.com/open-kitty/spec-kitty/tree/7e5758778cf831b7a218c6a55375a527bf4a8a65
