---
okf_version: "0.2"
title: "Operation Ancestral Debt, evidence: chain T5: the glossary"
description: "The delegate's report on the glossary package in Core, February to December 2026. Evidence, kept as returned."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, ancestral-debt, core, glossary, terminology]
related:
  - research/operation-ancestral-debt-2026-12
  - research/operation-ancestral-debt-2026-12/chains
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the
> Operation Ancestral Debt research session on the glossary package, 22 December 2026. Its
> text is unchanged; only the front matter and this note are added. The
> delegate was started by the session's lead with a written
> [brief](./brief.md). It shares the lead's harness, model family and brief,
> not its context or its conclusions. It is not independent corroboration,
> and nothing in it is decided.
>
> Paths that begin `/tmp/claude-0/s/180076782443/scratchpad/` are the
> research session's scratch space, which no longer exists. `/home/user/…`
> paths are the session's local clones of the public repositories. What the
> session checked and condensed from this report is on the
> [chains](../chains.md) page; where the two differ, this report is the
> delegate's and the page is the session's.
>
> Passages labelled as proposed remediation are the delegate's hindsight.
> They are not proposals of this research, and none is a rule. Some
> figures here were corrected by the later [reviews](./reviews.md); the
> pages carry the corrected ones.

# Chain T5 — the glossary in Core (2026-02-16 → 2026-12-21)

*Operation Ancestral Debt, chain tracer report. Read-only. Roles, not names. Every statement is labelled **[Observed]**, **[Historical record]**, **[Candidate explanation]**, **[Decision]** or **[Proposed remediation]**. A commit message, a spec or an issue is evidence of what was stated, not of what was true.*

## 1. Scope and method

**Subject.** `src/specify_cli/glossary` (introduced 2026-02-16, `c7202f4d66`), moved to top-level `src/glossary` on 2026-06-01 (`ae2f2af540`), deleted on 2026-12-21 (`343afa1ac8`, part of Core PR #8393): 6,392 lines in 24 files, with its command group, its kernel registry and its tests.

**Read.**

- Core history with `git log`, `git show <rev>:<path>`, `git grep <rev>`, `git diff --numstat` at: `c7202f4d66`, `f0b5172eee`, `25637803c1` (2026-02-27), `v2.0.0`, `v3.0.0`, `v3.1.0`, `6a641841e4` (2026-04-22), `48aea2bc97` (2026-05-31), `ae2f2af540`, `v3.2.0`, `eff6353260` (2026-08-31), `v4.0.0rc1`, `75752b60d2` (2026-12-19), `eacde182` (before removal), `e7ad884e` (after).
- Mission records: `kitty-specs/041-mission-glossary-semantic-integrity/` (spec, plan, research to Finding 4), `glossary-drg-chokepoint-01KPTE0P/spec.md` (head), `doctrine-glossary-architecture-consolidation-01KTNWFC/spec.md` (head), `dead-port-disposition-01M1TZVN/design-notes/WP02-glossary.md` (all), `core-consumes-only-01MA3P9W/` (spec "Decisions recorded" rounds 5–11, WP03 and WP11 task lines).
- Core ADRs `2026-02-23-2`, `2026-03-25-1`, `2026-04-22-5`, `2026-07-21-2` (context and drivers), and `docs/plans/glossary-doctrine-overhaul-program.md`, all at `eacde182`.
- Issues through the GitHub API (saved under `scratchpad/gh/`): #613, #1418, #1549, #1629,
  #1868 (title only), #2599, #2653 (title), #2727, #2822, #2830, #3489, #5235–#5239, #5761,
  #6399, #6562, #6739, #6759, #7065, #7669, and a title search (66 issues with "glossary" in the
  title).
- `tests/architectural/data/removed_tests.json` at `e7ad884e`, filtered for "glossar".
- Open Packs working tree at `c29d6da`; Charter service history at `203b78a47` (ADR-0049 and the contract path list); Wayfinder `docs/architecture`, `docs/adr`, and the prior research lines that name the glossary pipeline.

**Not read.** The 041 work-package prompts and `data-model.md`; plan.md beyond line 150; the June consolidation Mission beyond its spec head; the July glossary-pack Mission folder; PR bodies and reviews; #1868's body and comments; the Open Packs glossary Mission; Charter #518; the SaaS repository and the external product requirements document the 041 research cites. Nothing was run. No test was executed.

**Counting rule.** "Lines" are added lines of `git diff --numstat <empty tree> <rev> -- <paths>`. Package lines and test lines are different populations and are never summed.

## 2. Dated chronology

| Date | Commit / record | What changed | Size |
|---|---|---|---|
| 2026-02-16 | `06e6b1b1d3` spec; `88c0a26811` plan; `c10b2e311b` tasks | Mission 041 "Glossary Semantic Integrity Runtime" specified, planned and split into 11 work packages | spec 163 lines |
| 2026-02-16 | `c7202f4d66` … `05d466e312` | Whole feature implemented the same day: 64 commits touch the package on this one date | — |
| 2026-02-16 | `f0b5172eee` "wire pipeline into execution" | Adds `execute_with_glossary()` as "the concrete production call site" | +706 lines, 8 files |
| 2026-02-23 | ADR `2026-02-23-2` (Accepted); `41db282df4` | "Living glossary": term ownership in `glossary/contexts/*.md`, curation in doctrine, enforcement in the runtime hook | 11 context files at v2.0.0 |
| 2026-02-27 | `25637803c1` | Measuring point | package 5,029 lines / 18 files; path-named tests 13,920 lines / 25 files |
| 2026-03-10/11 | `1298032331` (#274), `6a4795d9d9` | Contextive integration: IDE glossary YAML generated from the Markdown glossary; generated files tracked | 7 `.contextive/*.yml` at v3.0.0 |
| 2026-03-25 | ADR `2026-03-25-1`; `7e736be266` (04-04) | Glossary value types and a runner registry move to `src/kernel` so that doctrine stops importing `specify_cli` | 2 kernel files |
| 2026-04-22 | `6a641841e4` (#759, issue #467) | "Glossary DRG residence and executor chokepoint": a non-blocking scan on every profile invocation | 36 files, +5,641 |
| 2026-04-22 | ADR `2026-04-22-5` | Chokepoint p95 budget of 50 ms confirmed on a synthetic 500-term index | — |
| 2026-05-27 | `a75a612a3c` (#1322) | Seed-file schema validation Mission | — |
| 2026-05-31 | issue #1418 | Design "Glossary as First-Order Doctrine Artifact"; calls the runtime glossary "NOT what we are designing" | — |
| 2026-05-31 | `48aea2bc97` | Measuring point | package 6,351 / 24; path-named tests 18,078 / 42 |
| 2026-06-01 | `ae2f2af540` (#613) | Package moved to `src/glossary`; `specify_cli.glossary` kept as a registered shim | 1 shim file |
| 2026-06-12 | `649781d681` | Consolidation Mission: top-level `glossary/` confirmed "the single canonical surface" (FR-010); runtime scope for a second seed deferred (FR-011) | — |
| 2026-07-04 | `93dcbd7548` | Shim and its test deleted | — |
| 2026-07-16 | issue #2727 | "Retire runtime glossary package": "enforcement role has already lapsed" | — |
| 2026-07-21 | ADR `2026-07-21-2` (Accepted; Deciders: the Operator) | Promote the glossary to a pack kind, **retire the runtime glossary**, ship enforcement as an executable asset gate; four Missions A → D → B → C | — |
| 2026-07-21 → 08-12 | `5019464e3c` adds, `177e062694` deletes `test_glossary_canonical_terms.py` | A casing gate over the seed file lives for 22 days | — |
| 2026-07-22 | `d54470c83a` (#2852, Mission A) | `GLOSSARY_PACK` kind; seed→pack parity gate; import-boundary gate that calls `src/glossary` "the retiring runtime" | — |
| 2026-08-10 | `54108a7c98` | Authored glossary moves `glossary/contexts/` → `docs/context/` | — |
| 2026-08-29 | `d7b3556cd3` | Third authority added to the parity gate (`docs/context/charter.md`) | 324 lines |
| 2026-08-31 | `eff6353260` | Measuring point | package 6,392 / 24; path-named tests 21,067 / 59 |
| 2026-09-07 | `2f4659c2b5`; `dead-port-disposition-01M1TZVN` WP02 | Hook found to have zero production call sites; steady state "documented-but-unwired" accepted; wording pinned by tests | — |
| 2026-09-27 | issues #5234–#5239 | Glossary redesign "ratified with amendment": slices S0–S6 | — |
| 2026-10-01 | `3d5c85d09c` (#5530) | Bundled dashboard removed, with its glossary handler | — |
| 2026-10-14 / 10-19 | Open Packs `ab21a1b`; Core `3f6ef61fc3` (#6451) | Built-in pack seeded into Open Packs from Core; Core then vendors packs from Open Packs at a pinned commit | — |
| 2026-10-19 → 11-18 | `8574e71b6e`, `f31122e2bb` (#6399), `dcbc003f21` (#6706), `47091926c2` (#7065), `45c1e8ffa9` (#7669) | Event-ledger contract adoption, lock batching, strictness recording, checkpoint read cost | among 14 commits to the package in Oct–Nov |
| 2026-11-02 | Charter ADR-0049 (`cd62e4cb9`) | "The pack glossary is the only authored source of vocabulary"; Core's storage replaced, "the terminology check … stays as a consumer" | — |
| 2026-11-15 | Charter `4fbe802cf`, `2a77b8a5a` | Charter serves an activation's vocabulary, with Contextive and "taboos" projections | — |
| 2026-12-17 | Wayfinder governance-responsibility-transfer proposal §2.1 | Pipeline classed "Stays in Core" as the executor's check | — |
| 2026-12-19 | Saving Grace spec, "Round 7 rulings" | **Retired from Core** | — |
| 2026-12-19/21 | #2727, #5236, #5238 closed "not planned: superseded"; #5235, #5237, #5239 closed with #8393 | — | — |
| 2026-12-21 | `343afa1ac8` | Package, command group, kernel runner and tests deleted | 6,392 lines / 24 files |

## 3. The original need and design (question a)

**[Historical record]** The spec (`kitty-specs/041-mission-glossary-semantic-integrity/spec.md` at `c7202f4d66`) opens with its input: "Sprint S2 kickoff prompt for glossary semantic integrity runtime behavior in spec-kitty 2.x". Its problem statement is carried by the user stories, not by a problem section:

- "A mission author wants to ensure semantic consistency in their custom mission by adding glossary checks to critical steps … the runtime automatically enforces glossary resolution before LLM generation."
- "term 'workspace' is ambiguous between 'git worktree directory' and 'VS Code workspace'. The CLI blocks generation, shows up to 3 ranked candidate senses, and prompts the developer".
- "LLM hallucinated term not in any scope … generation blocked in medium/max modes."

**[Historical record]** Design, from the same spec and `plan.md`:

- FR-001: four scopes resolved in order `mission_local → team_domain → audience_domain → spec_kitty_core`.
- FR-002: four conflict types (unknown, ambiguous, inconsistent, unresolved critical).
- FR-005/006: three strictness modes (`off`, `medium`, `max`) with precedence global → mission → step → runtime.
- FR-004/016: "System MUST block LLM generation on unresolved high-severity conflicts".
- FR-008–010, 019: interactive clarification, deferral, checkpoint and resume.
- FR-011: "store all glossary state … in the event log using existing event architecture (no side-channel state files)".
- FR-020: checks "by default for all mission primitives".
- Plan: "Middleware pipeline with 5 layers (extraction → semantic check → generation gate → clarification → resume)", "No LLM in runtime hot path".

**[Historical record]** The plan names its own risk: "⚠️ **Behavior change**: Glossary checks enabled by default (opt-out model) - impacts all mission primitives unless strictness=off".

**[Historical record]** The need was framed outside the repository. `research.md` Finding 2 cites a product requirements document in a separate planning repository ("Feature 007 spec reviewed: …/product-ideas/prd-mission-glossary-semantic-integrity-v1.md") and gives as rationale: "Prevents contract drift between CLI and SaaS (both use same events package)". Issue #1549 (2026-06-01) later speaks of "the SaaS glossary dashboard" as a consumer of two of the events.

**[Historical record]** `research.md` Finding 1 states the central architectural assumption: "Primitives are config-defined (YAML/JSON), not stable Python class hierarchy … Middleware provides one consistent execution choke point for all primitive types", and "Need synchronous gate behavior (block generation, prompt, resume)".

**Assumptions under which the design was reasonable.**

1. **[Candidate explanation]** That the CLI stands in the path between a step's inputs and the model's generation, so that it can block. Refuted if a call site existed where the CLI invoked generation after the pipeline. None was found (§4).
2. **[Historical record]** That a product-wide event contract already defined the glossary events, so the CLI should emit them (Finding 2).
3. **[Historical record]** That teams would populate `team_domain.yaml` and other scopes (User Story 3), giving the scope hierarchy something to resolve.
4. **[Historical record]** That 90% of conflicts would resolve without the user (SC-007).

**[Observed]** No ADR preceded the feature. The first ADR is dated a week later and says so: "This architecture existed in code and tests but lacked a dedicated ADR describing the model and invariants" (`docs/adr/2.x/2026-02-23-2-…md` at `eacde182`).

**[Observed]** The recorded commit identity of the spec commit is a maintainer identity with an agent co-author trailer. That establishes neither who designed the feature nor who approved it.

## 4. Actual use (question b)

### 4.1 The blocking pipeline never had a production caller

**[Historical record]** `f0b5172eee` (2026-02-16), answering a blocking review finding, says: "Created missions/glossary_hook.py with execute_with_glossary() as the concrete production call site for mission primitive executors" and "Added 15 regression tests proving: Pipeline is called from production code path (execute_with_glossary)".

**[Observed]** At `f0b5172eee`, `05d466e312`, `25637803c1`, `v2.0.0`, `v3.0.0`, `v3.1.0`, `6a641841e4^`, `48aea2bc97`, `v3.2.0`, `eff6353260`, `v4.0.0rc1`, `75752b60d2` and `eacde182`, `execute_with_glossary` appears in `src/` only as its definition, its own docstring example and re-exports. No caller. `PrimitiveExecutionContext(` is constructed nowhere in `src/` outside the package at `v2.0.0`, `v3.2.0` or `eacde182`. No YAML under `src/` or `packs/` sets `glossary_check` at any of the six measuring points.

**[Historical record]** Later records say the same, in increasing detail:

- 2026-04-22, the chokepoint Mission's spec still describes the hook as working: "Spec Kitty's governance system already validates terminology at mission-primitive time (the existing `execute_with_glossary` hook…)".
- 2026-07-21, ADR `2026-07-21-2`: "The runtime glossary's dynamic pipeline is provably dead (~2,220 LOC never invoked; the runner is never registered)."
- 2026-09, `dead-port-disposition` WP02 design note: "`execute_with_glossary` has **zero production call sites**" and "no built-in step contract under `packs/` sets `glossary_check` … So the 'enabled by default' claim is enforced **nowhere in the live mission loop**; the hook's tests pin the contract, not live behaviour." The hook's docstring carries that note from `2f4659c2b5` (2026-09-07) to deletion.

**[Observed]** By module-level import closure at `eacde182`, five modules are reachable only through the uncalled hook: `attachment`, `pipeline`, `middleware`, `clarification`, `resolution`, 1,567 of 6,383 Python lines. This is a lower bound: functions in shared modules (`emit_semantic_check_evaluated`, `load_checkpoint`) are also called only from `middleware.py`. Eleven test files import those five modules, 8,132 lines.

**[Observed]** The user guide described the unreached behaviour as real until removal: `docs/guides/how-to/governance/manage-glossary.md` at `eacde182` says "When the runtime detects a conflict … it can block generation until you resolve the inconsistency" and gives `medium` as "Blocks only when HIGH severity conflicts are unresolved".

### 4.2 What did run

**[Observed]** Runtime importers outside the package:

| Revision | Importers (files) |
|---|---|
| `v2.0.0`, `v3.0.0` | `doctrine/missions/glossary_hook.py`, `doctrine/missions/primitives.py`, `cli/commands/glossary.py` |
| `v3.2.0` | `kernel/glossary_runner.py`, `cli/commands/glossary.py`, `dashboard/handlers/glossary.py`, `invocation/executor.py`, `invocation/writer.py`, `cli/commands/dispatch.py`, `template/renderer.py`, `charter/_status_collectors.py` |
| `v4.0.0rc1` | as v3.2.0 without the kernel and status-collector imports |
| `eacde182` | `cli/commands/glossary.py`, `invocation/executor.py`, `invocation/writer.py`, `cli/commands/dispatch.py`, `template/renderer.py`, `state/retention.py` |

**[Observed]** The live path from 2026-04-22 is the chokepoint: `ProfileInvocationExecutor` builds one `GlossaryChokepoint` and scans the request text of every governed Op. The call site's own comment: "Exception guard: any failure returns an error-bundle; the invocation always continues." It is on by default and it never blocks.

**[Observed]** What the chokepoint can find is narrow. It splits the request into single words, looks each up in an index of the `spec_kitty_core` and `team_domain` scopes, and calls `classify_conflict` with `llm_output_text=None`. In `conflict.py` that leaves one reachable conflict type for a matched word: `AMBIGUOUS`, "2+ active senses". Unmatched words are not reported as conflicts; each is written as a `TermCandidateObserved` event. Core's own seed at `eacde182` has 120 terms, no duplicate surface, and 39 single-word surfaces.

**[Observed]** `kitty-ops/` at `eacde182` holds 5,755 Op record files, first added 2026-06-08. The writer appends a `glossary_checked` line "ONLY … when `all_conflicts` is non-empty OR `error_msg` is set". No file contains that line (`git grep -l glossary_checked eacde182 -- kitty-ops`).

**[Candidate explanation]** In Core's own repository the chokepoint could not report a conflict by construction, because only one scope was populated. Refuted by a tracked or local `team_domain.yaml` giving a second active sense to a single-word surface; that file is git-ignored (`.gitignore` line 183) and its presence on any workstation is not observable.

**[Historical record]** For other projects, issue #5236 (2026-09-27): "No init or upgrade path seeds those files, so consumers get **no** terms today." **[Observed]** At `v2.0.0`, `v3.2.0` and `eacde182` no code under `src/` outside the package and its command group writes `.kittify/glossaries/`.

**[Historical record]** What the live path did produce, issue #6739 (2026-10-28): "In a real project most files in `.kittify/events/glossary/` are named `profile-invocation-<id>.events.jsonl`. They belong to an Op, not to a Mission … and are never pruned." **[Observed]** `state/retention.py` imports the glossary event constants at `eacde182` for that pruning.

### 4.3 Populated and consulted in real Missions?

**[Observed]** Tracked glossary data at `eacde182`:

| Path | Size | Commits | Last modified |
|---|---|---|---|
| `.kittify/glossaries/spec_kitty_core.yaml` | 45,519 bytes, 120 terms (94 active, 14 deprecated, 12 draft) | 32 | 2026-11-01 `f8d1811f39` |
| `.kittify/glossaries/planning-and-tracking.yaml` | 3,302 bytes | 2 | 2026-06-12 `649781d681` |
| `.kittify/overrides/missions/glossary_hook.py` | 5,020 bytes | 1 | 2026-04-17 `2db24b362e` |
| `.kittify/traceability/contextive-map.yaml` | 1,944 bytes | 4 | 2026-10-09 `3883254751` |

- Commits per month to `.kittify/glossaries`: Feb 2, Mar 1, Apr 4, May 6, Jun 10, Jul 2, Aug 1, Sep 3, Oct 4, Nov 1. The seed was curated steadily, by hand, as a term list.
- `planning-and-tracking.yaml` is not one of the four scope names; the June Mission deferred making it a runtime scope (FR-011). No scope other than `spec_kitty_core` is tracked.
- `.kittify/events/` is git-ignored (line 66). No glossary event log was ever tracked.
- No Mission record under `kitty-specs/` contains a glossary runtime event. The event-type names occur only in the 041 folder, in one Mission's status notes and in two Op records whose request text is about fixing the event code.

**[Observed]** No record was found of a term conflict caught by the pipeline or the chokepoint. The terminology problems the tracker does record were found by people and review squads and fixed in prose: "'primary' (4 senses) & 'merge' (3 senses)" (#2653), "'Residue' … now has three definitions in code … Follow-up from the pre-merge squad" (#6759).

### 4.4 Competing homes

**[Observed]** Homes for "what a term means", each dated:

| # | Home | From | To | Kept in step by |
|---|---|---|---|---|
| 1 | Authored Markdown: `glossary/contexts/*.md`, then `docs/context/*.md` | 2026-02-23 at the latest (11 files at v2.0.0) | survives (41 files at `e7ad884e`) | docs tests on structure and links |
| 2 | Seed YAML `.kittify/glossaries/spec_kitty_core.yaml` | 2026-02-16 | file survives unread | parity gates 2026-07-22 → 12-21 |
| 3 | Event log `.kittify/events/glossary/` (FR-011 named it the store) | 2026-02-16 | 2026-12-21 | none; #1549 reversed the rule: "The seed file is the record" |
| 4 | Generated Contextive YAML `src/specify_cli/.contextive/*.yml` | 2026-03-10 | survives | generator + drift check (#5289: "1 missing, 2 stale") |
| 5 | DRG nodes `glossary:<id>` built from the seed | 2026-04-22 | 2026-12-21 | builder; `build_glossary_drg_layer` sits on the dead-symbol allowlist at `eacde182` |
| 6 | Built-in glossary pack in Core (`src/doctrine/…`, then `packs/built-in/glossary_packs/`) | 2026-07-22 | 2026-10-19 as an authored file; then a vendored copy | `test_glossary_pack_parity.py` (seed ↔ pack, every key) |
| 7 | Open Packs `packs/foundation/glossaries/spec-kitty-core.glossary.yaml` (309 terms at `c29d6da`) | 2026-10-14 | current | Core's vendor drift check |
| 8 | Charter glossary kind: contexts, terms, effective reads, Contextive and taboo projections | 2026-11-02 (ADR-0049), 2026-11-15 (served) | current | — |
| 9 | Wayfinder `docs/context/glossary.md` (727 lines at `a2c93a2`) — the architecture's own terms, a different vocabulary | history not read | current | — |

**[Historical record]** The gates said what they were for. `test_glossary_pack_parity.py` (2026-07-22): "a **standing** invariant … will go red the moment either side drifts -- until Mission C retires the seed." `test_glossary_authority_parity.py` (2026-08-29): "standing 3-authority glossary parity". `test_glossary_pack_boundary.py` (2026-07-22): the new pack code "MUST NOT import the retiring runtime `glossary` package".

**[Historical record]** The cost of unification by gate, in one issue (#6562, 2026-10-21): "`packs/built-in/` is vendored from `spec-kitty-open-packs` at a pinned, checksummed ref. Editing it in this repository trips `spec-kitty charter pack vendor --check` (drift). `…/test_glossary_pack_parity.py` also keeps `.kittify/glossaries/spec_kitty_core.yaml` byte-identical to the pack, so neither copy can change on its own here." Adding one term and amending another took an issue, a change in another repository, a re-vendor, a Mission (`c275d7fb5d`) and a new regression test (`tests/glossary/test_activation_ledger_terms.py`).
#5761 (2026-10-05) is the same shape for three terms.

**[Historical record]** #5238 (2026-09-27): "two term sources that do not agree: 108 terms in one and 118 in the other. Parity tests exist only to keep them aligned." The two counts were not re-derived here.

**[Observed]** The ecosystem's terminology work happened in homes 1, 6, 7 and 8. Glossary-named commits per month: Open Packs Oct 9, Nov 40, Dec 9; Charter (message grep) Oct 36, Nov 121, Dec 20. The package received 15 commits from October to December.

## 5. Growth of assurance against code (question c)

**[Observed]** Lines at the four points (command in §11):

| Point | Revision | Package lines / files | Tests whose path names the glossary: lines / files | Tests importing `glossary` or `specify_cli.glossary`: lines / files |
|---|---|---|---|---|
| 2026-03-01 | `25637803c1` (02-27) | 5,029 / 18 | 13,920 / 25 | 13,888 / 23 |
| 2026-06-01 | `48aea2bc97` (05-31) | 6,351 / 24 | 18,078 / 42 | 18,244 / 36 |
| 2026-09-01 | `eff6353260` (08-31) | 6,392 / 24 | 21,067 / 59 | 17,718 / 34 |
| 2026-12-20 | `75752b60d2` (12-19), same at `eacde182` | 6,392 / 24 | 21,641 / 65 | 20,274 / 39 |

- The two test columns overlap and are not additive. Their union at `eacde182` is 71 files, 25,285 lines.
- The package total is 6,392 at both late points although 16 files changed between them (+383 / −383). The equality is coincidence as far as this trace can tell; no size ratchet on the package was found.
- **Most of the path-named test volume arrived with the feature**: it stood at 13,920 lines eleven days after introduction and at 21,641 at removal (64% by volume; individual lines were not traced). The ratio of test lines to package lines was 2.8 at the first point and 3.4 at the last.
- Commits per month touching path-named tests: Feb 63, Mar 2, Apr 6, May 9, Jun 7, Jul 23, Aug 32, Sep 33, Oct 23, Nov 20, Dec 3. Against the package's Jul 1, Aug 3, Sep 1, Oct 10, Nov 4, Dec 1. From July the tests were touched about seven times as often as the code. The populations differ (the test paths include tests of glossary packs and of term entries).

**[Observed]** Path-named test lines by place at `eacde182`: `tests/agent/glossary` 11,209 (20 files); `tests/glossary` 3,976 (16); `tests/agent/cli/commands/test_glossary.py` 1,825; `tests/charter/test_glossary*` 746 (4); `tests/architectural/test_glossary*` 686 (3); `tests/charter_offering/glossary_packs` 548 (5); `tests/docs/*glossar*` 374 (2); `tests/kernel/test_glossary*` 332 (2); `tests/charter_offering/missions/test_glossary_hook.py` 275.

**[Observed]** What ten sampled files assert:

| File (added) | Asserts |
|---|---|
| `tests/agent/glossary/test_integration_workflows.py` (Feb; 1,483 lines, 34 tests) | End-to-end behaviour of the pipeline built by `create_standard_pipeline()` on hand-made `PrimitiveExecutionContext` objects — the path no production code reached |
| `tests/agent/glossary/test_event_emission.py` (Feb; 1,570 lines, 92 tests) | Event persistence, ordering, "all 8 canonical event types", and from October the ledger contract's refusals and torn-tail repair |
| `tests/charter_offering/missions/test_glossary_hook.py` (275 lines) | Metadata parsing of `glossary_check`; and `TestDesignStory`, which greps four source sites for the absence of one wording and the presence of another, including `test_hook_carries_the_fr020_enforcement_honesty_note` |
| `tests/architectural/test_glossary_pack_parity.py` (07-22) | Every key of every seed term equals the built-in pack's |
| `tests/architectural/test_glossary_authority_parity.py` (08-29; 11 tests) | One governing term (`doctrine` → `charter`) agrees across seed, pack and one Markdown page; link text and anchors of named referrers |
| `tests/architectural/test_glossary_pack_boundary.py` (07-22) | The pack package does not import the runtime package, with a self-test of the detector |
| `tests/glossary/test_gate_terms.py` (07-23) | Three named terms exist in "BOTH glossary surfaces (pack + orchestration.md)" with guard phrases |
| `tests/glossary/test_activation_ledger_terms.py` (11-01) | Two named terms have the right wording in the seed; "The standing seed<->pack parity gate … is the other half of the proof" |
| `tests/docs/test_glossary_residue_entry.py` (11-02; survives) | A Markdown entry names three senses and three docstrings link to it; "structure and citations, not prose wording" |
| `tests/glossary/test_torn_tail_repair_goldens.py` (10-28) | `glossary.events._repair_torn_tail` reproduces the golden file "the Java port is held to" |

**[Candidate explanation]** Three kinds of assurance are visible, and they differ in worth. (i) Behavioural tests of the unreached pipeline: accurate about the code, silent about the product. (ii) Gates that keep copies of term content equal: real signal while the copies exist (#5289, #4343 "red main: packs/built-in manifest stale after … glossary-pack edit"), and obligation for as long as they exist. (iii) Per-term tests that pin the presence of named entries. Kind (iii) grows with the vocabulary and has no natural end. Refuted for (i) if a defect in the pipeline had reached a user; none was found, and none could have.

## 6. The June extraction and the October commits (question d)

**[Historical record]** #613 (opened 2026-04-13, "Part of #391 — Tech/Functional Debt Remediation"), as rewritten on 2026-06-01: "The functional boundary exists conceptually, but not structurally … `architecture/2.x/05_ownership_map.md` and `…05_ownership_manifest.yaml` still name `src/glossary/` as the target canonical package." And: "Do not use this issue to redesign the glossary model, DRG residence, chokepoint semantics, dashboard glossary UX, or event contracts." An ADR of 2026-05-11 had "explicitly deferred #612 / #613 / #614 out of 3.2.x stabilization".

**[Observed]** `ae2f2af540` (no message body) is a pure move: 23 files renamed out of `src/specify_cli/glossary`, importers rewritten, 89 files changed (+645 / −516). It added:

- `src/specify_cli/glossary/__init__.py` as a shim that aliases 21 submodules and warns "Scheduled for removal in 3.3.0";
- an entry in `architecture/2.x/shim-registry.yaml` (`removal_target_release: "3.3.0"`, `tracker_issue: "#613"`);
- `tests/glossary/test_legacy_import_shim.py` (32 lines);
- edits to `test_layer_rules.py`, `test_no_dead_modules.py`, `test_shim_registry_schema.py`, `_baselines.yaml`.

**[Observed]** The shim is the one file `src/specify_cli/glossary` holds at `v3.2.0`. It and its test were deleted 33 days later by `93dcbd7548` ("delete 5 legacy shim namespaces after proof-backed re-point of ~530 sites"). **[Candidate explanation]** This is transitional complexity that was actually retired on schedule: registered, dated, removed. It is the cleanest episode in the chain.

**[Candidate explanation]** The extraction made the package a named layer (`kernel <- charter <- {glossary, runtime, mission_runtime} <- specify_cli`, as a comment at `e7ad884e:src/kernel/text_decode.py:6` still records), a `pyproject.toml` package, a row in the CI module registry and a subject of layer rules. It was done 50 days before an Accepted decision to retire the package. Refuted if the extraction is shown to have eased the December deletion; the Saving Grace plan lists the layer rules, package list and registry rows as things to edit "in the same change as the package removal".

**[Historical record]** October and November, by issue:

- #6399 (from an Events Mission): Events 10.8.0 adds the "fail-closed reference write path"; "`EVENTS_AVAILABLE` cannot become `True` today" because the package imports a module that does not exist in Events; "Stop falling back on `LedgerTornTailError`".
- #6706, #7704: "Nightly suite red: performance". `pyproject.toml` at `eacde182` line 132 records that a "CI process paid that on its first glossary event".
- #7065: `SemanticCheckEvaluated` "falls back to `"medium"`" before the gate resolves strictness.
- #7669: `load_checkpoint` "globs `*.events.jsonl` over the whole glossary events directory".

**[Observed]** #7065 and #7669 concern `emit_semantic_check_evaluated` and `load_checkpoint`. At `eacde182` both are called only from `src/glossary/middleware.py`, which only the uncalled hook reaches. Each fix landed with regression tests (`test_strictness_parity.py`, 225 lines; `e660f3e99e`), and #7065 with a paragraph in the user guide.

**[Candidate explanation]** These two are *repair of a superseded responsibility* (CG-MEC-005): defects in code with no production path, fixed 15 and 17 weeks after an Accepted ADR had called that code "provably dead" and decided its retirement. Refuted if either function had another caller; the grep finds none. The #6399 work is different in kind: an external contract was about to refuse the package's writes, the chokepoint's writes among them, so the choice was to adapt or to delete.

## 7. Retirement (question e)

**[Decision]** Recorded in `kitty-specs/core-consumes-only-01MA3P9W/spec.md` at `e7ad884e`, "Decisions recorded":

> **Round 7 rulings, 2026-12-19 (Operator):** … **Glossary pipeline retired from Core.** Glossary is governance; `src/glossary`, `spec-kitty glossary` and `kernel/glossary_runner.py` leave Core (WP03), with their tests retired; the capability is routed to Charter/Open Packs. Stated loss (WP11).

and Round 9: "`spk-charter-glossary` is retired as an eighth skill (it teaches `spec-kitty glossary`, removed in round 7; round-3 rule)."

**[Historical record]** The stated reason is one clause: "Glossary is governance". The WP03 task line turns it into a list: importers to cut in five files, the CI registry rows, the per-file `pyproject.toml` entries, "the glossary architectural gates (retire with their subject)", the package list and the layer rules. `removed_commands_post_t001.json` carries five command rows with the ruling.

**[Historical record]** The ruling reversed two recent positions. The Wayfinder proposal of 2026-12-17 listed "Glossary semantic-integrity pipeline (`src/glossary`, 6,383)" as staying in Core ("Checks mission artefacts"), adopted with the opposed lens (squad ledger #34). Charter ADR-0049 decision 17 (2026-11-02): "The terminology check (`chokepoint`, `strictness`, `conflict`) stays as a consumer. The learning and clarification pipeline is retired, subject to a census of what is live". Forward Bearings (2026-12-20) recorded the contradiction with the proposal.

**[Historical record]** What was re-homed and what was not, from the closing notes of 2026-12-19: "The successor is not yet delivered, and this closure does not claim anything here was fixed" (#2727, #5236, #5238). "Need preserved: consumers get meaningful terminology checks from one authoritative term source. It goes with the glossary capability to Charter (establishment and serving of terms) and Open Packs (glossary pack content)" (#5236). #2822 (aliases and banned synonyms) was relocated to open-packs#434.

**[Observed]** Re-homed: the term content (Open Packs, 309 terms in the foundation glossary at `c29d6da`; five packs carry a `glossaries/` folder) and its serving (Charter contract paths `…/artifacts/glossary/…`, `…/vocabulary/terms`, `…/vocabulary/contextive`, `…/vocabulary/taboos`). Not re-homed anywhere found: a check of a performer's request or of a written artefact against the vocabulary in force.

**[Observed]** Left behind in Core at `e7ad884e`:

- `.kittify/glossaries/spec_kitty_core.yaml`, the identical blob (`3fdada91…`), read by no runtime code; `.kittify/glossaries/` is now listed as an incumbent path in `upgrade/incumbent_notice.py`.
- `.kittify/overrides/missions/glossary_hook.py` (a copy of the hook, untouched since 2026-04-17).
- The `glossary` kind of `spec-kitty events tail` and the glossary-log wording in `_event_logs_doctor.py`.
- `manage-glossary.md`, marked `doc_status: deprecated` with a retirement banner.
- `docs/context/` (41 files), the Contextive generator and its generated files, and two docs tests.

**[Candidate explanation]** The first three are vestigial complexity in the glossary's sense ("retained after their original purpose disappears"). Small, and worth a sweep.

**[Observed]** `removed_tests.json` at `e7ad884e`: 115 of 1,973 records name the glossary, over 76 files; 95 `retired`, 20 `subject_deleted`; 65 whole-file, 50 single-test; 18 distinct reasons; 88 attributed to WP03. Two sentences cover 80 of the 115. One record uses the words "guarantee", "consumer" or "consequence". Five records, verbatim:

1. `{"file": "tests/agent/glossary/test_event_emission.py", "kind": "retired", "subject": "glossary pipeline (src/glossary)", "reason": "the glossary pipeline left Core (Operator round-7 ruling); its capability is routed to Charter/Open Packs", "work_package": "WP03"}` (41 records carry this reason).
2. `{"file": "tests/architectural/test_glossary_pack_parity.py", "kind": "retired", "subject": "glossary architectural gates", "reason": "gates on the glossary seed/pack authorities, retired with their subject: the glossary pipeline left Core (Operator round-7 ruling)", "work_package": "WP03"}`.
3. `{"file": "tests/charter_offering/missions/test_glossary_hook.py", "kind": "subject_deleted", "subject": "charter.offering.missions", "reason": "tests of the deleted doctrine offering src/charter/offering"}`.
4. `{"file": "tests/test_template/test_renderer.py", "kind": "retired", "reason": "FR-001 deleted the glossary package and with it the renderer's glossary term-surface annotation and its seed memo; render_template no longer reads glossary seeds.", "subject": "renderer glossary term annotation memo", "test": "test_glossary_seeds_are_parsed_once_per_change", "work_package": "WP05"}`.
5. `{"file": "tests/architectural/test_issue_matrix_json_migration_completeness.py", "test": "test_glossary_pack_names_the_json_artifact", "kind": "subject_deleted", …, "reason": "Guarantee: the built-in glossary pack named issue-matrix.json. Consumers: none; Core no longer pins or ships the built-in pack (core-consumes-only-01MA3P9W), so the file is gone and the test read a missing path. Consequence: retired; glossary content is Open Packs' concern.", "work_package": "pre-PR review"}`.

**[Observed]** Record 3 is the ledger's entry for the hook's own test file, and it files it under the deleted offering package. No glossary record in the ledger says that the blocking pipeline never ran.

## 8. The eight questions

**1. What need or constraint originally motivated it?** **[Historical record]** Consistent meaning of terms across agent-produced Mission artefacts, with ambiguity caught before generation (spec user stories 1 and 2), and a product-wide event contract for glossary events shared with a hosted service (research Finding 2). **[Observed]** The need is real and recurred: #2653, #3080, #5206, #6759 are all cases of one word with several senses.

**2. Which implementation or design choice introduced the machinery?** **[Observed]** One Mission in one day (64 commits on 2026-02-16): a five-layer middleware pipeline, four scopes, four conflict types, three strictness modes, eight event types, checkpoint and resume, a command group, and 13,920 lines of tests by 02-27. **[Observed]** The decisive choice was in `f0b5172eee`: the review finding "wire pipeline into mission execution" was met by creating a function for executors to call, and by tests that call that function. No executor was changed.

**3. Under what architectural assumptions was the choice reasonable?** Those of §3: that the CLI mediates generation; that primitives pass through one choke point; that teams maintain scoped glossaries; that the event contract is the product's. **[Candidate explanation]** The first did not hold in this product, where the performer is an external agent that reads prompts and the CLI does not call a model. The April chokepoint implicitly concedes this: its own issue says "Nothing blocks; no modal dialogs" (#467). Refuted by any production call into a model from the CLI at `v2.0.0`; this trace did not search for one beyond the glossary entry points.

**4. Which subsequent changes enlarged, duplicated, reinforced or protected it?** **[Observed]** In order: the ADR written after the fact (02-23); Contextive generation, a second derived copy of the vocabulary (03-10); kernel types and a runner registry so that a layering rule could hold around the uncalled hook (03-25, 04-04); the chokepoint, DRG nodes, dashboard tile, entity pages and observation surface (04-22 on); seed schema validation (05-27); the package extraction and layer status (06-01); the pack kind as a second term source, with the first kept (07-22); the vendored copy (10-19); the ledger-contract adoption, lock batching and log retention (10-19 → 10-29).

**5. Which tests, gates, ratchets, compatibility accommodations, guidance or decisions made it expensive to change or remove?**

- **[Observed]** Two parity gates and one boundary gate (07-22, 08-29) that made every term change a multi-copy change (#5761, #6562).
- **[Observed]** `TestDesignStory` (09-07), which pins docstring wording at four sites.
- **[Observed]** Per-file `pyproject.toml` entries (from line 438 at `eacde182`), CI registry rows, layer rules, the dead-symbol allowlist (8 glossary lines), a clock-ban exemption file.
- **[Historical record]** The July ADR's own sequence: retirement was Mission C, after a new pack kind (A), a "security-sensitive greenfield subsystem" (D) and an enforcement Mission (B). At 2026-09-30 the plan records "Mission D has not shipped … Mission C has not happened".
- **[Historical record]** #2727's framing: seven consumer surfaces to "migrate or retire *before* the package can be deleted", and a deprecation path because the command group and seed format are "user-facing CLI/HTTP contracts".
- **[Decision]** The Operator's resolution OD6 in September: "accept documented-but-unwired as the steady state" (design note, header).
- **[Observed]** 8,132 lines of tests of the unreached modules, green throughout.

**6. When, if at all, did the original need disappear, move to another domain or cease to justify the implementation?** **[Observed]** The need did not disappear. The *blocking* implementation never met it, from 2026-02-16. **[Historical record]** Enforcement was recorded as lapsed on 2026-07-16 (#2727) and retirement was decided on 2026-07-21. The authored content moved to `docs/context` (08-10), to packs (07-22), to Open Packs (10-14) and to Charter's glossary kind (11-02). **[Decision]** The last holder of a check in Core, the chokepoint, was retired by the round-7 ruling on 2026-12-19 on the ground that the glossary is governance. Five months separate the first Accepted retirement decision from the deletion.

**7. Which useful guarantees or intellectual assets survived the retirement?** **[Observed]** The curated vocabulary (120 seed terms in Core; a 309-term foundation glossary in Open Packs, with `aliases` and `avoid`); the authored `docs/context` pages; the Contextive projection, now also served by Charter; the idea of severity-graded, fail-open observation with a measured latency budget (ADR `2026-04-22-5`); the conflict taxonomy and strictness levels as described in the retained how-to and specs; the torn-tail repair cases as a conformance fixture in Events. **[Observed]** Lost from Core: `spec-kitty glossary list | conflicts | resolve | show
| validate`, seed validation, entity pages, the dispatch-time observation.

**8. Which alternative engineering responses would have addressed the underlying need without perpetuating the liability?** See §10.

## 9. Counterexamples and competing explanations (question f)

1. **The need is legitimate and is not met after removal.** Term overload is the most frequent glossary subject in the tracker, and it was caught late and by hand. The Wayfinder proposal's opposed lens and Charter ADR-0049 both kept a terminology check on the consuming side. The closing notes say plainly that the successor "is not yet delivered".
2. **The chokepoint was a proportionate second attempt.** 363 lines, deterministic, fail-open, measured (p95 2.44 ms at 500 words on a synthetic index), and explicit that it never blocks. Its weakness was data, not design: it read a store that nothing seeded.
3. **The seed file was a real asset, curated for nine months** (32 commits), the source of a docs glossary page, and migrated to the pack with a zero-loss check. Keeping it until the pack existed was right.
4. **Parity gates gave true signal while copies existed.** #5289 found generated Contextive files "1 missing, 2 stale"; #4343 was a red main from an unregenerated manifest. Given two copies, a gate is better than none. The liability is the second copy, not the gate.
5. **The shim was retired on time** (06-01 → 07-04), through a registry with a removal target.
6. **The September Mission told the truth.** It replaced four false statements about runner registration with an accurate note. That is useful assurance about the record, even though it took the form of wording pins.
7. **Most of the test volume was not accretion.** The path-named test body was already 64% of its final size on 2026-02-27. The picture "static code, growing tests" holds for the satellites (packs, parity, per-term tests), not for the pipeline's own suite.
8. **The October ledger work had a second beneficiary.** `glossary.events._repair_torn_tail` became the source of the golden cases that the Events port is held to; `retention.py` reused its path constants.
9. **Competing explanation for the five-month gap.** Not inertia alone: the July decision tied retirement to delivering a better enforcement path first, so as not to lose the casing gate and the user-facing commands. That is a guarantee-preserving sequence. It failed on its prerequisite (Mission D), not on its intent.

**Wayfinder vocabulary.**

- *Competing semantic authorities* (CG-MEC-001): fits closely. "Parity verification then enforces the duplication rather than settling which component owns the meaning" describes §4.4, and #6562 is a specimen in the maintainers' own words.
- *Repair of a superseded responsibility* (CG-MEC-005): fits #7065 and #7669.
- *Inverted assurance* (CG-PAT-013): fits the February hook tests and the September wording pins in outcome ("the tests then protect the implementation's existence"). The catalogue's account of *how* such tests come to be written is not established here.
- *Apparent configurability* (CG-PAT-012): fits the strictness precedence chain and four scopes, documented for users and reachable by no production path.
- *Transitional complexity*: the shim (retired) and the seed↔pack gates (announced as transitional, retired only by deletion of everything).
- *Vestigial complexity*: the orphaned seed, the override copy of the hook, the `glossary` log kind.
- *Content Duplication as Capability Compensation* (CG-PAT-011): fits the seed mirror kept because the chokepoint and command group could not read packs (#5236, #5238).
- *Assurance debt*: fits the 8,132 lines.
- *Historical Calcification*: fits the hook's survival, weakly; the arrangement was reassessed twice (July, September) and consciously kept.
- **Do not fit:** *structural ossification* as the cause of the delay — no behaviour-preserving change was shown to be blocked by these tests; *capability attrition through migration* (CG-MEC-018) — the content survived each move with its delivery, and the capability lost in December was removed by a ruling, not dropped in a migration; *methodological entanglement* (CG-MEC-002) — not examined.

**The intended architecture's view, in three lines.**

1. Vocabulary is authored knowledge: the knowledge domain's problem statement lists "practices, rules, procedures, reusable recipes for kinds of work, vocabulary", and the Charter domain supplies Work context with "Vocabulary for the organisation and its field".
2. No page under `docs/architecture` and no Wayfinder ADR allocates the *checking* of work against that vocabulary to any domain; guarantee D-07 "Semantic integrity" means that facts, assessments, decisions and outcomes stay distinguishable, which is a different thing.
3. The only allocation on record is in the Charter service's own ADR-0049 d17 (the check "stays as a consumer"), which the round-7 ruling superseded for Core; the need now rests on issue notes routed to Charter and Open Packs.

## 10. Alternative engineering responses (question 8)

All **[Proposed remediation]**, stated against the evidence above.

1. **Prove the injection point before building what hangs on it.** One term, one live call from the real Mission loop, one observable block, before four scopes and eight events. The acceptance test for "wired into execution" belongs at the outermost entry (a command or a journey), not at the function that is supposed to be called.
2. **Choose the mechanism the product's shape allows.** Where the performer is an external agent, vocabulary reaches work as material handed to the performer and as a check on written artefacts afterwards. Both forms did operate here: the casing gate over the seed, the terminology test, the taboo projection.
3. **One authored source, the rest generated.** When the pack kind arrived, make the seed a projection of the pack in the same change, or delete it; do not hand-keep two files and gate their equality. ADR-0049 d15 takes this position for Contextive and the banned lists.
4. **A retirement decision closes the repair queue.** After 2026-07-21, a defect in pipeline-only code could be answered "retiring; not fixed" and the code deleted in the same change, rather than fixed with regression tests and documentation.
5. **Delete the unreached part when it is found.** In September the five hook-only modules and their eleven test files could have gone, leaving the chokepoint, the command group and the seed. The alternative taken was to document and pin.
6. **Do not chain a deletion behind new construction.** A → D → B → C made removal of dead code wait for a greenfield, security-sensitive subsystem. Removal of the dead pipeline needed none of A, D or B; only the seed and the commands did.
7. **Record what a deletion leaves unmet, where the architecture is kept.** The need "work is checked against the vocabulary in force" has no allocation in Wayfinder's architecture pages today; it lives in closed issues.

## 11. What could not be established

- Whether any project outside this repository populated glossary scopes, saw a conflict, or used `spec-kitty glossary resolve`. Event logs are git-ignored and no telemetry was read.
- Whether a `team_domain.yaml` existed on any maintainer workstation, and therefore whether the chokepoint could ever have reported a conflict in Core's own Ops.
- Whether Op records before 2026-06-08, kept outside the tracked tree, held a `glossary_checked` line.
- Whether the hosted service consumed any glossary event.
- Why the February review accepted an uncalled function as a production call site. The record shows what was written, not what the reviewer checked.
- The ADR's "~2,220 LOC never invoked": the method is not given. This trace measured 1,567 lines by module closure, a lower bound under a different method.
- "108 terms in one and 118 in the other" (#5238), not re-derived.
- Whether the extraction of 2026-06-01 made the December deletion cheaper or dearer.
- Who now produces the torn-tail golden cases; no source for them was found in Core at `e7ad884e`.
- The reasoning behind round 7 beyond "Glossary is governance". The rounds are recorded as rulings relayed into the Mission's spec; no separate record of the discussion was found.
- The body and comments of #1868, where the hook's wiring was said to be tracked.

## 12. Reproduction commands

Run in `/home/user/open-kitty/spec-kitty`.

```bash
E=$(git hash-object -t tree /dev/null)

# Mission records and the original spec
git log --diff-filter=A --format='%cs %h %s' --reverse -- kitty-specs | grep -i glossar
git show c7202f4d66:kitty-specs/041-mission-glossary-semantic-integrity/spec.md

# Commits per month to the package
git log --format='%cs' -- src/specify_cli/glossary src/glossary | cut -c1-7 | sort | uniq -c

# Runtime importers at a revision
git grep -n -E '^\s*(from|import) (glossary|specify_cli\.glossary)' <rev> -- 'src/*.py' \
  | grep -v 'src/glossary/\|specify_cli/glossary/'

# The hook has no caller
git grep -n -w 'execute_with_glossary' <rev> -- src | grep -v glossary_hook.py
git grep -n -E 'PrimitiveExecutionContext\(' <rev> -- 'src/*.py'
git grep -n 'glossary_check' <rev> -- 'src/*.yaml' 'src/*.yml' 'packs/*.yaml' 'packs/*.yml'

# Package lines; tests whose path names the glossary; tests that import it
git diff --numstat $E <rev> -- src/glossary src/specify_cli/glossary | awk '{a+=$1} END{print a}'
git ls-tree -r --name-only <rev> -- tests | grep -i glossar > paths.txt
git diff --numstat $E <rev> -- $(cat paths.txt) | awk '{a+=$1} END{print a}'
git grep -l -E '^\s*(from|import) (glossary|specify_cli\.glossary)\b' <rev> -- 'tests/*.py'
#   revisions: 25637803c1 48aea2bc97 eff6353260 75752b60d2 eacde182

# Tests of the hook-only modules (8,132 lines, 11 files)
git grep -l -E '^\s*(from|import) glossary\.(pipeline|middleware|attachment|clarification|resolution)\b' \
  eacde182 -- 'tests/*.py'

# Op records with a recorded conflict or scan error (0 of 5,755)
git ls-tree -r --name-only eacde182 -- kitty-ops | wc -l
git grep -l glossary_checked eacde182 -- kitty-ops | wc -l

# Seed history, and the surviving blob
git log --format='%cs %h %s' eacde182 -- .kittify/glossaries/spec_kitty_core.yaml
git rev-parse eacde182:.kittify/glossaries/spec_kitty_core.yaml e7ad884e:.kittify/glossaries/spec_kitty_core.yaml

# Shim life, casing gate life
git log --format='%cs %h %s' --diff-filter=AD --name-status -- \
  src/specify_cli/glossary/__init__.py tests/glossary/test_legacy_import_shim.py \
  tests/architectural/test_glossary_canonical_terms.py

# The ruling and the removed-test records
git show e7ad884e:kitty-specs/core-consumes-only-01MA3P9W/spec.md | sed -n '355,363p'
git show e7ad884e:tests/architectural/data/removed_tests.json \
  | python3 -I -c "import json,sys; r=json.load(sys.stdin)['removed_tests']; \
print(sum('glossar' in json.dumps(x).lower() for x in r), len(r))"

# Issues (saved under scratchpad/gh/)
curl -sS https://api.github.com/repos/open-kitty/spec-kitty/issues/2727
curl -sS https://api.github.com/repos/open-kitty/spec-kitty/issues/2727/comments
```

The module-closure figure in §4.1 comes from an AST walk of `git archive eacde182 src/glossary` starting from the modules that §4.2's importer list names; the extracted copy is under `scratchpad/t5_pkg/`.
