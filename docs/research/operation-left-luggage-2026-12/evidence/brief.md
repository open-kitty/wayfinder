---
okf_version: "0.2"
title: "Operation Left Luggage: the common brief"
description: "The common brief every lens of Operation Left Luggage received, as given."
doc_status: draft
updated: 2026-12-28T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, left-luggage]
related:
  - research/operation-left-luggage-2026-12/evidence
  - research/operation-left-luggage-2026-12/debrief
---

*Research evidence, kept as returned by the delegate. Not architecture and not
a decision. Core `open-kitty/spec-kitty` is cited at
`b003da20c0d9b6eda133e7eff71d01554faa7fd8`; code paths are relative to that
repository's root. The [debrief](../debrief.md) is the session's reading of it.*

# Common brief (all lenses)

You are one isolated, read-only lens in a design-and-research investigation for Wayfinder (open-kitty/wayfinder), the architectural knowledge repository of the Spec Kitty ecosystem. DESIGN AND RESEARCH ONLY: change no code, open no PR, push nothing, write to no repository. Write ONLY your report file (path given below) and throwaway material under /tmp/claude-0/s/094344826610/scratchpad/.

## Pins
- Core (product under test): open-kitty/spec-kitty main at `b003da20c0d9b6eda133e7eff71d01554faa7fd8` (2026-12-27), read-only clone at /home/user/open-kitty/spec-kitty (shallow, 400 commits). Do not modify files in it. Code paths are relative to the repo root, e.g. `src/specify_cli/...`. Cite every claim as `path:line` at `b003da20`.
- Wayfinder: /home/user/wayfinder (branch research/undertaking-custody-boundaries off main `ee9d5ee`). Read-only for you.
- The installed `spec-kitty` CLI (4.0.0rc9) is the governance instrument, NOT the product. If you run Core, run Core main's own build: export a copy with `git -C /home/user/open-kitty/spec-kitty archive b003da20 | tar -x -C <scratch dir>` and run it from there with `uv run` (or a venv in scratch), in throwaway git repos under the scratchpad. Never run it inside /home/user/wayfinder or the Core clone.

## Prior research to build on, not duplicate (read the parts you need)
- /home/user/wayfinder/docs/research/operation-switchyard.md (Core at 7b376ae0, 10 Dec): ~40 entry points answer "where does artefact X live"; three status-read doors; ≥10 functions read target/mission branch from meta.json; `routes_through_coordination` 48 call sites; `kitty-specs` constant 334+ uses; `kitty-ops` defined ≥4 times; router (`mission_runtime`) runs git and materialises worktrees; authority fused with resolution; duplicate "landed" signals; simplification items SO-1..SO-19; decisions AD-1..AD-10.
- /home/user/wayfinder/docs/research/operation-afterimage-2026-12/debrief.md and /home/user/wayfinder/docs/research/crossroads-synthesis-2026-12.md (Core e7ad884e / 9d9cb7f1): definition supply, step-name methodology, "step position without work packages lives in one clone" (fresh-clone continuity), work-package machinery strengths.
- Re-verify a prior finding at b003da20 before restating it, and say whether it has changed.

## Wayfinder's intended architecture (consult; do not infer intent from code)
- /home/user/wayfinder/docs/architecture/domain/placement-and-lifetimes.md: Target, Contribution and Coordination destinations are roles, not places; a destination that cannot be determined is refused, not defaulted (candidate); custody is seated in work context; finding is not authority.
- /home/user/wayfinder/docs/architecture/logical-architecture.md (ten responsibilities); /home/user/wayfinder/docs/plans/open-decisions.md entries "Where an undertaking's records are kept", "The Events write port and Core's append module", "The default placement of coordination records", "Custody, the operational record and the Coordination destination".
- Architect rulings of 25 Dec 2026: Events owns persistence and layout of event records; Core addresses Missions by identity only through Events service clients (reads and writes); no interpretation of Core's directory conventions, meta.json or Git topology by Events; "Service-backed recording does not transfer Git commit or publication responsibilities to Events"; a separate owned checkout is not intrinsically an invalid writer. Files: /home/user/wayfinder/docs/context/architect-rulings-2026-12-25-*.md, architect-ruling-2026-12-26-events-full-cut.md.

## Already commissioned (distinguish from current main)
- Core reconstruction: umbrella Mission `kitty-specs/definition-driven-work-package-execution-01MAMCBB/` (tracking issue #8538, "Cloud Kitty"): slices S1 (lifecycle consumption, `kitty-specs/lifecycle-consumption-and-legality-01MAMSVZ/`), S3, S2b (operational facts through Events), S4 (consolidation, acceptance, legacy Missions), S5 (authored states and write transport), S6. "S1b"/"S1b-α" is the slice moving Core's status reads and writes onto the Events 13 service clients (by mission_id), retiring Core status Git publication/merge projection once guarantees recovered; it owns `.kittify/charter/charter.md`, AGENTS.md, ADR 4.x `2026-10-29-1`, `event-ledger-writers-and-readers.md`, `src/specify_cli/services/policies.py`. Find what you can about S1b's scope in kitty-specs/, docs/, and unmerged refs (`git ls-remote origin` lists branches and refs/pull/*; you may `git fetch origin <ref>` with --depth into the clone's object store but do not check it out over main — use `git show <sha>:<path>`).
- Do not recommend preserving a mechanism whose responsibility those slices supersede; say "superseded by S1b/S2b/..." instead.

## Evidence discipline
Mark each statement: [O] observed by running, [R] read in code/docs at the pin, [I] your interpretation, [Rec] recommendation. Keep them distinct. Name limitations (what you did not read or run). Say where you are uncertain. You cannot use the GitHub API for spec-kitty issues; use issue numbers as they appear in code, commit messages, kitty-specs, CHANGELOG.md and docs; if you need an issue's text, say so as a limitation rather than guessing.

Vocabulary: say "undertaking" or "Mission" for the unit of work, "artefact" for its authored material (spec, plan, tasks, work-package prompts, decisions, research, checklists, reviews, guidance), "destination role" for Target/Contribution/Coordination.

Report format: Markdown, headed sections, tables where asked, Mermaid diagrams where asked. Aim for dense and precise, 300–700 lines. End with "Limitations" and "Open questions". Your final message to me should be a short summary (≤25 lines) of your top findings and the report path.
