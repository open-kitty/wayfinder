---
okf_version: "0.2"
title: "Operation Afterimage, evidence: the common squad brief"
description: "The written brief every lens of Operation Afterimage received: the question, the baseline, the settled reference points, what was already known, and the evidence standard."
doc_status: draft
updated: 2026-12-23T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, afterimage]
related:
  - research/operation-afterimage-2026-12/evidence
---

*Research evidence, kept as returned. Paths under `/tmp/claude-0/...` and `/home/user/...` name the research session's working directories, which were not kept. Core is cited at `f40386603b26`.*

## Operation Afterimage — shared squad brief

Unit of work: a research Op (01MAH1K2B5VRBSBWS149BVTWBC), opened by the coordinator. Do NOT open your own Op, and do not change code, open PRs, issues or comments. READ-ONLY on every repository. Do not commit, push or switch branches in /home/user/spec-kitty (it is on branch op/afterimage-research at the baseline). For runs, use throwaway dirs under your own subfolder of /tmp/claude-0/s/477884268762/scratchpad/squad/.

Baseline: open-kitty/spec-kitty main at f40386603b26ee389f828eeb54391cec5fbcff89 (after #8478). Checkout: /home/user/spec-kitty. Product under test: `uv run --frozen spec-kitty` from that checkout (4.0.0rc10); for anything run in another directory use `/home/user/spec-kitty/.venv/bin/spec-kitty`. Released rc9 instrument: `spec-kitty` on PATH (only for profile loading/fresh-vs-upgrade comparison). Never run `uv sync` (the venv is already synced; concurrent syncs break it). Do not run make test-full or broad pytest; targeted single test files only, if at all.

Reference repos (read-only clones): Wayfinder /home/user/open-kitty/wayfinder; Open Packs /home/user/open-kitty/open-packs.

## Research question
Which responsibilities, mechanisms and artefacts associated with incumbent governance or Charter-owned provisioning remain in Core, and which still serve a legitimate architectural purpose?

## Settled reference points (test whether code follows them; don't re-litigate)
- Wayfinder ADR-0007 (docs/adr/0007-...): D-1 Core owns operational interpretation/execution/coordination (resp. 4) and native delivery of relevant material (resp. 5); NOT authoring, offering/discovery/distribution, establishment/selection/applicability (resp. 1-3). D-1a: ungoverned = explicitly supplied definitions, available = present+valid, duplicate id -> intelligible refusal; no layering, no installation-vs-project precedence, no offering resolution. Governed = through Charter, never silent local fallback. I-1: record the consumed definition at Mission creation; it is NOT a cache. I-2: built-in pack retired from Core's distribution (co-installation not forbidden). D-3: provider absent / responds / unavailable kept distinct; no shadow resolver.
- Architect, 22 Dec: "the core's copy needs to be removed, the charter is to supply the definition." Operator: "Core's copy" = Core's own maintained catalogue and provision of definitions, NOT the definition an undertaking recorded.
- #8458: ungoverned path = explicitly supplied definition only, never an implicit fallback.
- #8470 (consolidate refuses a pre-review commit of a supplied Mission Type): open Undertaking II question -> list as AMBIGUOUS, never decide.
- Pack content sources are Open Packs; Core holds only pins.
- A recorded copy as provenance is legitimate; a Core-maintained catalogue or validation AUTHORITY is not (weigh, don't assume).

## Already known — cite, don't re-discover or re-propose
- Issues filed: #8447 (software-dev defaults + step-name keying, incl. 2nd _DEFAULT_MISSION_TYPE in agent/workflow_executor.py ~2237; deferred Undertaking II), #8462 (refusal recommends `report`), #8463 (salvage dead end), #8464 (stale dispatch/doctor text), #8481 (consolidate can't land a reviewed note in another Mission's records), #8446 (mission-type add/record/--amend-requirement-kinds, transitional).
- Shattered Glass (#8399, merged #8459, its open PRs) owns test-gate retirement. Already-identified residue there: three absence gates that outlived their code; tests/architectural/test_charter_no_specify_cli_import.py vacuous over empty src/charter; tests/fixtures/charter_pack_cutover/ (55 files, no reader); a glossary seed and a hook override copy no runtime reads. Confirm/mark as Shattered Glass's, don't re-propose.
- Saving Grace record: kitty-specs/core-consumes-only-01MA3P9W/ (spec.md FR-001..FR-020, R-1 lifecycle stays Core's / FR-016 interim pre-review gate, FR-014 no type-id tables, FR-008 incumbent-paths notice only, C-007 pack provisioning not Core's, R-7 stated profile unverified). tests/architectural/data/removed_tests.json maps removed tests.
- Wayfinder research to reuse: docs/research/operation-ancestral-debt-2026-12/ (census, evidence), operation-clockwork-follow-up-2026-12/, operation-crossroads-2026-12/ + crossroads-synthesis-2026-12.md.

## Distinctions
Do not mistake legitimate receiving-executor responsibilities for residue. Preserve where justified: consumption of Charter-supplied effective definitions; execution, state management, admissibility, refusal; provenance and recorded adherence; standalone execution from explicitly supplied definitions; demonstrably necessary migration behaviour. A consumer, test or historical requirement is evidence to investigate, not sufficient justification.

## Evidence standard
Every finding: file:line at the baseline SHA, plus a traced call path (entry point -> mechanism) or a reproduced run (exact command + observed output). Say what is unverified. Contrary findings (a suspected liability that no longer exists) are valuable — report them.

## Output
Write your findings to /tmp/claude-0/s/477884268762/scratchpad/squad/<lens>.md as a table: ID | Item | Location (file:line) | What it does / reachability (entry point, fresh init vs existing project) | Classification (SUPERSEDED / LEGITIMATE / AMBIGUOUS / ALREADY-KNOWN(#n) / NO-LONGER-EXISTS) | Evidence | Consequence of removal + behavioural check that would verify removal. Then a short "Limitations" section. Return a ≤300-word summary to the coordinator.

Escalation rule (repeat in any brief you give): if a decision, permission or guidance from the Operator is genuinely needed, do not guess — stop and report it to the coordinator, who asks the Operator with AskUserQuestion, problem first.
