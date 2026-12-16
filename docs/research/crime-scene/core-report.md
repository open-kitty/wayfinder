---
title: "Operation Crime Scene: core report (round 1)"
description: The core researcher's round-1 report on the Spec Kitty CLI repository at f8affddd, with its independent review in section 11.
doc_status: draft
updated: 2026-12-08T00:00:00Z
type: Context
kind: Reference
tags: [research, crime-scene, research-evidence]
sidebar:
  order: 20
related:
  - research/crime-scene
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** The round-1 report of the core research stream (`open-kitty/spec-kitty`). It is kept
> as its researcher wrote it. Where it and its own review section differ, the
> review section takes precedence; where it and the
> [synthesis](./00-synthesis.md) differ on a corrected point, the
> [corrections register](./corrections.md) says which reading stands. Read the
> [evidence limitations](./README.md#evidence-limitations) first.

> [!NOTE]
> **Kept as written, with no marked changes.** The text below is the
> researcher's file `report.md` (sha256 `9b2c38d94d12` before these changes). Only this note and the page metadata are added.
> Paths such as `/home/user/...` and `work/...` are the researcher's own
> session paths and are not available to readers.

# Operation Crime Scene: core CLI (open-kitty/spec-kitty)

Proxy optimisation, accidental complexity and enforcement complexity. A read-only forensic assessment.

- **Head examined:** `f8affddd25eec14a0a1be8306854dcc25b30a5c1` (`main`, 2026-12-07 19:53 +0100).
- **History:** unshallowed with `git fetch --unshallow --tags`. That gives 21,970 commits (2025-08-21 to 2026-12-07) and 295 tags (v0.0.1 to v4.0.0rc8).
- **Probes:** run in a detached worktree under the session scratchpad, removed afterwards. Nothing was written to the repository, GitHub or any tracker.
- **Status:** Section 11 holds the independent review's corrections. Where it and the body differ, Section 11 wins. In particular:
  - H6 is downgraded to E3/E4.
  - PR #8024 is unmerged, and head is red on the spawn ceiling.
  - Private-import shares are lower than the draft's union figures.
  - The wall-clock option is withdrawn.

## 0. Limitations (read first)

- **Earlier research missing.** The Operation Legacy, Excavation and Independent Lives write-ups were not available. Their trace on GitHub was searched for and not found under those names. The nearest in-repo prior work is the *architecture recovery assessment* (`docs/reports/architecture-recovery-assessment/2026-11-28/`, PR #7906, closed by the operator's rulings in PR #7920). It contains a test-suite obstruction map. It is used below as a separate, earlier source, and I re-checked its main claims independently.
- **No session transcripts.** I could not see the agents' reasoning, so motive is never stated as fact. Commit messages, PR bodies, code comments and timestamps are the only conduct evidence.
- **Heuristic scanners.** The automated test scanner is heuristic. Its precision was checked on samples, and the categories with poor precision are marked in C.2.
- **Scope of runs.** No whole-suite run was made. The probes covered 5 test files (215 tests) and 2 test files at historical commits.
- **Author dates.** Author dates survive rebase but can be reset. Order evidence (H1) is therefore indicative, not conclusive.

---

## A. Executive forensic assessment

**Verdict: the hypothesis is corroborated in part.** In this repository the main mechanism is not agents gaming metrics. It is **lexical and structural proxies built into enforcement**:

- source-text gates;
- private-name coupling;
- process-count ceilings;
- ledgers keyed to the present tree.

Those proxies make agents do work that serves the proxy rather than the purpose. Agents do that work openly and record it honestly. There is strong evidence of a reinforcing loop (H6) in one subsystem, consolidation. Governance noticed and partly corrected the rate at which gates were added (October 2026).

| Hypothesis | Finding | Highest evidence level |
|---|---|---|
| H1 Procedural proxy (retro-manufactured TDD, commit conventions) | **Weak to moderate.** Of 122 red-first test commits paired with their fix in the same PR, 2 (1.6%) were authored after the fix and ordered before it. 65 (53%) were authored within 2 minutes of the fix, which fits history compaction rather than a test-first record. A probed retro-ordered test was nonetheless **genuinely red at its commit and green after the fix**: the ritual was reconstructed, the purpose was met. Commit-convention and signing rework is **not corroborated in core**: no workflow runs commitlint today, 98% of commits since September are unsigned, and no signing gate exists. | E3 (order), E0 (signing) |
| H2 Quantitative proxy (coverage tests, thresholds just under the line) | **Low prevalence for tests, one strong threshold case.** Coverage-motivated getter and DTO tests exist (for example `tests/kernel/test_errors_coverage.py` and `tests/retrospective/test_wp04_coverage_branches.py`). They are rare: 6 files say so explicitly, and manual samples of flagged tests were mostly behavioural. The **git-spawn ceiling** is the clear case. It was set at 500 against 470 measured, after which successive features measured 488, 518 (then optimised to 498), 834 (then optimised to 497). That work is real optimisation, but the proxy (Linux process count) now drives caching complexity in the guard paths. | E3 / E4 |
| H3 Verification-induced ossification | **Corroborated, moderate prevalence.** Static scan of 52,100 test functions: 10.8% use a private name imported from source and 8.1% call or patch private attributes (an overlapping lower bound; the earlier assessment, with a different metric, gives 27%). Probe: a behaviour-preserving rename of 2 private helpers broke **59 of 215** targeted tests (+1 collection error). Silencing the guard those helpers implement broke **5**. Line-number-keyed and string-keyed ledgers need re-derivation on unrelated PRs. | E4 |
| H4 Assurance mechanism proliferation | **Corroborated.** Architectural gate files grew from 13 (May) to 311 (Dec). 109 of the 310 inspect `tests/`, CI or docs rather than `src/`, so they are gates about verification. 157 reference non-vacuity or self-mutation. Since #7300, consolidation alone has claim-time, gate-time, rollback, teardown and late-window proofs over one guarantee family, plus orchestrator-api re-implementations. | E3 |
| H5 Disproportionate enforcement | **Partly.** Lexical gates have no idea of context: product help text was reworded (#5708) and a test literal split (`".codex/" + "tmp" + "/x"`) only to pass a scanner. Severity is uniform: every gate blocks the PR (or reddens the nightly, which blocks release under R4). Authority to accept a deviation sits in baselines and allowlists edited by the same agents, guarded by meta-gates. Counterpoint: the charter itself names the tension and the October 2026 amendment ("add a gate only when it can start empty") is a proportionality correction. | E3 |
| H6 Reinforcing deterioration | **Corroborated for consolidation** (Section D.3). The loop is complete in at least two independent chains: guard → read cost → ceiling → cache → cache-protection analysis; and fail-closed read → brittle doubles → red nightly → realignment. It is **not shown to be repo-wide**: gate additions fell from 101/month (September) to 22 (November) after governance corrections. | E5 (consolidation), E3 (elsewhere) |

**Strongest mechanisms.**
1. Lexical and structural gates used as a stand-in for semantic invariants.
2. Shrink-only ledgers that outlive their migration.
3. Private-name test coupling encouraged by "every new helper needs tests in the same PR" plus a 90% diff-cover gate.
4. Performance proxies measured on the wrong platform, with a thin margin.
5. Governance text (AGENTS.md, a 136 KB file that CLAUDE.md symlinks to, 4.3× since July) now narrates implementation residuals. That spills enforcement complexity into every agent session's context.

**Demonstrated consequences.**
- #8000/#8002/#8004: the nightly went red, blocking release under ruling R4, because of global subprocess doubles.
- #8003: the spawn-ceiling breach, which pushed a fingerprinted cache into checkout-holder reads (PR #8024).
- #7887: an archive-freeze gate caught a real cross-Mission write. This is a counterexample: the gate helped.
- Repeated re-derivation commits: 52 on one inventory, 52 on `_baselines.yaml`, 50 on `test_no_dead_symbols.py`.

**Credible alternatives (named, not dismissed).**
- (a) Consolidation's complexity is largely **essential**: concurrent git mutation with no-data-loss requirements (#7300 is real data loss at exit 0).
- (b) Fast churn tracks a release push (4.0.0rc), not proxy behaviour.
- (c) Agent authorship explains the volume of PR bodies and test commits independently of incentives.
- (d) Private-name tests can be the cheapest way to pin hard git edge cases.

**Urgency.** **No U0 finding established.** One U0-watch item is reported to the dispatcher: the spawn ceiling (500) has a 3-process margin after #8024, on a test whose red blocks the release candidate under R4. The two remaining R2 data-loss fixes may add git reads. The risk is that a ceiling breach is again met by adding cache complexity inside guard paths under release pressure. Recommendation: U1 (Section G).

---

## B. Governance-to-behaviour matrix (CS1)

Sources:
- `.kittify/charter/charter.md` (800 lines; first committed by 2026-05);
- `AGENTS.md` (the target of the `CLAUDE.md` symlink; 31 KB → 136 KB between 2026-07-01 and 2026-12-07);
- `.github/workflows/*` (20 files);
- `tests/architectural/_baselines.yaml`.

Dates are the first commit of the phrase (`git log -S`).

| Expectation | Purpose | Prescribed conduct | Observable proxy | Enforcement | Severity | Discretion | Evidence to progress | Change over time |
|---|---|---|---|---|---|---|---|---|
| ATDD / red-first (C-011, 2026-05-19) | behaviour pinned before code | failing acceptance test committed separately **before** implementation | commit order; "red-first" in subject | reviewer only (no automated check found) | binding | reviewer | commit order in PR; "Red first" block in PR body | Coexists from 2026-07-10 with directive 046 ("compact into logically sliced commits"), which **reconstructs** order. That is a governance ambiguity, not agent misreading. |
| Diff coverage ≥ 90% (CI 2026-09-08) and "every new branch/helper needs tests" (AGENTS.md 2026-06-14) | new code exercised | tests in the same PR | diff-cover %, Sonar new-code coverage | `ci-aggregate.yml` diff-cover gate (blocking); Sonar reported only | blocking | none recorded | green gate | Pairs with "prefer testable extractions", which steers tests towards private helpers (the earlier assessment, §10). |
| Complexity ceiling 15 (2026-06-14) | readable functions | extract helpers | Ruff C901 / Sonar S3776 | ruff (blocking) | blocking | none | green lint | It produces many small private helpers, each of which then "needs tests". |
| Architectural gates (Standing Order 5, 2026-07-01; amended 2026-10-01) | close defect classes by construction | non-vacuous gate, self-mutation test, empty allowlist | gate exists and is green | `tests/architectural/` (311 files), meta-gates | blocking | baselines in `_baselines.yaml` (shrink-only) | baseline edit with `# justification:` | Additions/month: 13, 25, 35, 69, 82, **101 (Sep)**, 62, **22 (Nov)**. The Oct-1 amendment "add a gate only when it can start empty" coincides with the fall. |
| Burn-down / ratchets (2026-05-19) | debt does not grow | shrink-only baselines | number in YAML | `test_ratchet_baselines.py` | growth fails | justification comment | a YAML edit in the same PR | 52 commits touch `_baselines.yaml`. Entries carry long narrative justifications (§D.2). |
| Terminology canon | precise language | no "feature", no retired terms | absence of strings | `test_no_legacy_terminology.py`, `test_retired_charter_vocabulary.py`, etc. | blocking | none | reword | It causes docstring and help-text rewording (§E-5). |
| Red main / P0 discipline (2026-07-01) | honest release signal | failing repro for every P0 | red nightly, auto-opened issue | `scripts/ci/nightly_escalation.py`; release ruling R4 "no waiver" | release-blocking | operator | green nightly | Any nightly red, including test-double misalignment (#8004), becomes release-blocking. |
| Test scope (`NO_FULL_HEAVY_SUITES`, 2026-09-27) | agent context and time | run targeted tests only | the "Tests run" section of the PR | review | binding | operator may ask for full | listed commands and counts | This moves the blast radius to the nightly (out-of-matrix dirs): #7989 merged green, nightly red. |
| Readable PRs (directive 046, 2026-07-10) | reviewability | rebase, compact, PROGRAM §5 sections | PR body sections | review | binding | reviewer | sections present | Median PR body grew from ~1.4 KB (2026-06) to ~5.9–7.1 KB (2026-09 to 2026-12) (sample of 637 PRs). |
| Commit conventions / signing | history readability / provenance | conventional subjects | commitlint | `commitlint.config.cjs` exists, **no workflow runs it** at head; no signing gate | none now | — | — | Commitlint ignore-patterns were extended twice for tool-generated subjects (#3705, #5885). Signing: not enforced (10,695 N, 227 E since 2026-09). |

**Governance ambiguity versus agent misreading.** Three conflicts are in the rules themselves, not in agents' reading of them:
1. C-011 (separate red-first commit *before* implementation) against directive 046 (compact the history after the fact).
2. "Every helper needs tests" against "assert the observable contract, not internals" (`DIRECTIVE_041`).
3. "Red main is release-blocking" against "run only targeted suites in missions".

The charter acknowledges change-scope tensions explicitly. It does not acknowledge these three.

---

## C. Test-suite assessment (CS2)

### C.1 Population and method

- **Population.** 4,417 `test_*.py` files and **52,100 test functions** (static AST walk, `data/scan_tests.py`; inventory in `data/test_inventory.json`). Test code is 1.39 M lines against 0.53 M lines of `src`, a ratio of 2.6:1.
- **Discovery.** Regex and AST heuristics per function, giving categories in `data/test_inventory.json`.
- **Manual review.**
  - 18 randomly drawn flagged tests: seed 7, 6 each from `dto_getter_like`, `no_assertion` and `absence_check`.
  - 4 purposive files: the coverage-named files, the spawn ceiling, and the pinning inventory.
  - 3 purposive gate files.
- **Probes.**
  - P1, a behaviour-preserving rename.
  - P2, a behaviour mutation.
  - P3, red-first verification at two historical commits.

### C.2 Category counts (automated, with precision notes)

| Category | Count | % of 52,100 | Precision from sample |
|---|---|---|---|
| private name imported from `src` and used | 5,633 | 10.8 | high (AST import of `_x`) |
| private attribute call or patch | 4,225 | 8.1 | medium (overlaps the line above) |
| "snapshot"-like | 3,961 | 7.6 | **low**: domain word "status snapshot"; not snapshot testing. Excluded. |
| DTO/getter-like | 2,801 | 5.4 | ~3/6 trivial (enum values, defaults); low value, low cost |
| absence check (`not in` + retired/legacy words) | 1,248 | 2.4 | **0/6** were old-name-absence tests; behavioural exclusions. Not usable for prevalence. |
| mock interaction | 723 | 1.4 | high |
| no assertion in body | 584 | 1.1 | ~5/6 delegate to `_assert_*` helpers, so a false positive; ~0 truly vacuous |
| source-text read / AST parse | 582 + 421 | 1.9 | high; concentrated in `tests/architectural` (319 of 3,004 tests there) |
| weak-only (`is not None`, `isinstance`) | 374 | 0.7 | not sampled |
| call order (`assert_has_calls`) | 1 | ~0 | — |

Per subsystem, the private-name share is highest in `tests/consolidation` (1,120 of 3,170, 35%), `tests/next` (39%), `tests/coordination` (40%) and `tests/runtime` (35%). It is lowest in `tests/ci` (2%) and `tests/kernel` (4%).

**Do not read these numbers as low-value prevalence.** A private-name test can be the right test for a git edge case. What the numbers measure is **exposure to behaviour-preserving change**.

### C.3 Probe results

| Probe | Change | Targeted tests (5 files) | Result | Reading |
|---|---|---|---|---|
| Baseline | none (head) | 215 | 215 passed | — |
| P1 refactor | rename `_taint_base` → `_derive_taint_base`, `_drop_unreviewed_merges` → `_filter_unreviewed_merges` in `src` only | 215 | **59 failed, 1 error** | Module-level private imports kill whole files; behaviour unchanged. |
| P2 mutation | `_drop_unreviewed_merges` keeps every merge (silences `RESOLUTION_MERGE_UNREVIEWED`) | 215 | **5 failed** | The guard *is* detected (good), by 5 behavioural tests. |
| P3 red-first | test commit `16d5a027d8` vs the next commit `da7c58cd0b` (#5681) | 39 | red at the test commit (1st fail, `-x`); 39 passed after | The test discriminates although it was authored ~2 h after the fix. |

Selection bias: P1 and P2 used files that reference these helpers, chosen *because* they do. The 59/215 ratio illustrates the mechanism and is **not a suite-wide rate**. The earlier assessment found the same direction: 13 of 14 sampled rename-sensitive tests, and 31 of 49 failures on a name alone.

### C.4 High- and low-value examples

- **High value.**
  - The P2-detecting tests in `tests/consolidation/test_resolution_merge_unreviewed.py`.
  - `tests/architectural/test_archive_root_byte_identical.py`, which caught #7887, a real cross-Mission write.
  - `test_no_root_vacuous_denial_tests.py`, which closes a real vacuity class: `chmod` tests are vacuous as root.
- **Low value, low cost.**
  - `tests/kernel/test_errors_coverage.py`: getters of a 10-line class, explicitly "coverage tests".
  - `tests/charter_offering/tactics/test_models.py::test_values`: enum string values.
- **Low value, recurring cost.**
  - `tests/release/test_pinning_inventory_fresh.py` with `pinning_rule_inventory.json`: a transitional record of a one-off CI job retirement (#4334), kept as a permanent freshness gate. Touched by 52 commits, some only to "refresh stale pinning-rule inventory line numbers".
  - `tests/architectural/test_no_dead_symbols.py` with its allowlist: 50 + 37 commits.
- **Coverage-driven, private.** `tests/retrospective/test_wp04_coverage_branches.py`: "Covers the uncovered branches in `_classify_exc`, `_remediation_hint` …".
- **Implementation-sensitive and active obstruction (demonstrated).** Global `subprocess.run` doubles (`SimpleNamespace` without `stderr`) in `tests/specify_cli/test_active_mission_removal.py` broke when #7989 added a bytes-mode git read. Nightly red → #8002 → realigned in PR #8021 to real `git init` repos. The guarantee did not change; only the double did.

---

## D. Churn and evolutionary analysis (CS3)

### D.1 Volumes (first-parent, non-merge; lines added + deleted)

| Month | `src` | `tests` | tests / src | docs, specs, governance |
|---|---|---|---|---|
| 2026-01 | 22 k | 21 k | 0.95 | 92 k |
| 2026-04 | 250 k | 292 k | 1.17 | 373 k |
| 2026-06 | 109 k | 198 k | 1.81 | 286 k |
| 2026-08 | 118 k | 457 k | **3.88** | 803 k |
| 2026-09 | 137 k | 370 k | 2.69 | 539 k |
| 2026-10 | 237 k | 535 k | 2.26 | 555 k |
| 2026-11 | 105 k | 251 k | 2.40 | 761 k |

Tests per unit of source churn rose from about 1 to 2.3–3.9 after the July standing orders. This is an association only: the same months hold the convergence, the 4.0 push and a large test-sanitation mission. Some of that churn is legitimate contract evolution.

### D.2 Hotspots (commits touching the file, 2026-09-01 → head)

| File | Commits | Kind |
|---|---|---|
| `src/specify_cli/_completion_manifest.json` | 100 | generated manifest committed; churn tax on every CLI change |
| `src/specify_cli/consolidation/executor.py` | 87 | core domain |
| `tests/release/pinning_rule_inventory.json` | 52 | transitional ledger (vestigial) |
| `tests/architectural/_baselines.yaml` | 52 | ratchet ledger |
| `tests/architectural/test_no_dead_symbols.py` | 50 | gate |
| `tests/architectural/test_destructive_op_routing.py` | 46 | gate / census |
| `tests/specify_cli/orchestrator_api/test_contract_version.py` | 37 | version pin; bumped by every contract change |

Elsewhere: 106 of 9,955 first-parent subjects since September say "realign / re-pin / stale test / misaligned". In consolidation, `src` grew from 23.7 k lines (Oct 15) to 38.6 k (Dec 7) and its tests from 49.8 k to 83.7 k. UPPER_SNAKE code-like strings across `src` went from 541 to 899 in two months, and in `consolidation/` from 16 to 73.

### D.3 The consolidation loop (H6), reconstructed from issues and commits

```mermaid
flowchart TD
  A["#7300 data loss at exit 0<br/>(frequency unestablished)"] --> B["first-run window proof<br/>pre_landing_window.py +184 LOC, 4 test files"]
  B --> C["nightly red #7954-7956<br/>incl. git-spawn ceiling"]
  C --> D["repair PR #7959"]
  B --> E["residuals #7935, #7944<br/>API path #7940"]
  F["#7979/#7980 planning-branch holder<br/>PR #7989"] --> G["+337 git spawns per run (834)"]
  G --> H["#8003 ceiling 500 breached"]
  H --> I["PR #8024 fingerprinted checkout cache<br/>+ cache-validity analysis vs #7300/#7887/#7931 guards"]
  F --> J["fail-closed root-less git read"]
  J --> K["global subprocess doubles break<br/>#8000 #8002 #8004 nightly red"]
  K --> L["R4: release blocked until nightly green"]
  L --> M["PR #8021 realign doubles + product fallback"]
  I --> N["margin 3 processes"]
  N -.next guard.-> H
```

Every arrow is evidenced by an issue or PR named in the node. The dotted arrow is a forecast, not an observation.

### D.4 Counter-trend

Gate additions per month fell from 101 to 22 after the October amendments. Deletions of 65 gate files in August show the system can remove gates. The pruning was a convergence clean-up, not proportionality review, but it is still evidence that removal is possible.

---

## E. Forensic incident register

Evidence levels E0–E5 as briefed. U = urgency horizon.

| Id | Sources | Governance | Intended benefit | Proxy | Conduct | Artefact | Consequence | EL | Alternatives | Classification | U |
|---|---|---|---|---|---|---|---|---|---|---|---|
| E-1 Retro-ordered red-first | `16d5a027d8`/`da7c58cd0b`, `ee0bc30e85`/`8aeb355937` (#5681) | C-011 vs directive 046 | behaviour pinned first | commit order | test commit authored 2 h / 1 h after the fix, placed before it | two "red-first" commits | none harmful; the probed test discriminates | E3 | compaction moved commits mechanically; development may still have been test-first in an uncommitted state | proxy-induced (ritual), legitimate assurance (purpose) | U4 (+ clarify governance, U2) |
| E-2 Red-first order as reconstruction | 65 of 122 paired commits within 2 min | directive 046 snapshot chain | — | — | history built at compaction | commit order | order carries little evidential weight | E2 | — | deliberate trade-off | U4 |
| E-3 Spawn ceiling hugged | `tests/integration/test_7689_…`; commits `9a34e8bef1`, `0c38a3c2ca`; #8003; PR #8024 | none (test-local rule "raise only for a deliberate read") | Windows nightly not timing out | Linux git-process count ≤ 500 | each breach is met with optimisation to just under 500 (498, 497) | read caches with fingerprint invalidation in holder and guard-adjacent paths | release-blocking red (#8003); a cache layer whose validity must be argued for each protection | E4 | the optimisations are genuine wins; 500 was set with a 30-process margin by intent | legitimate assurance + compensatory implementation + proxy pressure | **U1 (U0-watch)** |
| E-4 Global subprocess doubles | #8000/#8002/#8004; PR #8021 | NO_FULL_HEAVY + out-of-matrix dirs | CLI behaviour verified | green targeted run | PR merged green; nightly red | `SimpleNamespace` doubles, hand-built `.git` dirs | release blocked (R4) until realigned | E4 | the out-of-matrix gap is a known, recorded trade-off | implementation-sensitive verification; active obstruction | U2 |
| E-5 Lexical gate evasion | `43ac64f79a` (#5708), `cfa6813655` | commit-recipe gate; shared-tmp gate | agents are not handed raw `git commit` recipes; no shared /tmp | string absent from `src`/`tests` | product help reworded; literal split `".codex/" + "tmp" + "/x"` | changed user text; obfuscated literal | small; normalises evasion; meta-gates against evasion follow (`test_mutation_ownership_routing.py` "cannot silently evade the census") | E3 | authors recorded it honestly and filed a structural follow-up (#5652) | disproportionate enforcement (false positive), proxy-induced | U2 |
| E-6 Transitional ledger made permanent | `tests/release/pinning_rule_inventory.json`, `test_pinning_inventory_fresh.py`, PR #4334 | Standing Order 5, SC-009 | no guard silently lost when a CI job retires | derived inventory equals tree | 52 re-derivations, line-number refreshes | derived JSON + 5 meta-tests | recurring cost on unrelated PRs | E3 | some rows still protect live rules | legitimate (then) → vestigial (now) | U2 |
| E-7 Private-name coupling | §C.2–C.3; prior map §1 | "every helper needs tests" + diff-cover 90% + C901 ≤ 15 | behaviour covered | coverage / helper tested | tests import private helpers at module level | ~5.6 k functions | rename breaks 59 of 215 targeted (vs 5 for a real mutation) | E4 | edge-case pinning legitimately needs internals sometimes | implementation-sensitive verification; recurring cost | U1 (stop new), U3 (stock) |
| E-8 Coverage-labelled getter tests | `tests/kernel/test_errors_coverage.py`, `tests/retrospective/test_wp04_coverage_branches.py` | coverage gate | new code exercised | diff-cover % | tests written to "cover the uncovered branches" | 6 explicit files | negligible | E2 | contract pinning of a public base error is reasonable | low value, low cost | U4 |
| E-9 #7300 recovery chain | #7300, #7932, #7935, #7940, #7944, #7954–#7959 | R2 (fix data loss before stable) | no deletion of unjudged commits | — | guard + residual issues + nightly repairs | `pre_landing_window.py`, 4+ test files | release work; a ceiling breach in the chain | E5 | data loss is real; the design (deleting coordination branches) creates the window | necessary domain complexity + compensatory (branch deletion design) | U3 (design), U1 (stop the ceiling loop) |
| E-10 Governance in agent context | `AGENTS.md` 31 KB → 136 KB since July | — | agents act correctly | instruction completeness | residual narratives appended per fix | §"Consolidation & Preflight Patterns" ≈ 1 paragraph per fix | context cost every session; rules hard to find | E2 | the narration gives future agents real warnings | vestigial / compensatory documentation | U2 |
| E-11 #7887 archive-freeze catch | #7887, `test_archive_root_byte_identical.py` | archive freeze | landings never rewrite other Missions | byte identity | gate refused; human restored; root cause fixed (#7922) | — | real defect found | E4 (positive) | — | legitimate assurance (counterexample) | — |
| E-12 Signing / commit-message rework | lead only | none found in workflows | — | — | — | — | — | E0 | the lead may concern another repo or a pre-fork period | insufficient evidence | — |

---

## F. Relationship to existing research

- **Architecture recovery assessment (#7906, 2026-11-28; the nearest visible predecessor, possibly the "Legacy" or "Excavation" work).** Its test-suite obstruction map concluded that "the suite obstructs through its arrangement, its naming and its rules, not through wrong failures on small changes", with 27% private references and a quarter of gates dying without a violated invariant. My independent scan and probes **agree in direction** and add three things it did not hold:
  - the ratio between proxy and behaviour sensitivity (59 vs 5);
  - the commit-order evidence for H1;
  - the spawn-ceiling loop, which came after it.

  Its §10 "Incentives" table already names the same rules (helper tests, diff-cover, red-first, shrink-only ratchets). I corroborate it rather than claim discovery.
- **Charter distinction between desirability, obligation and enforcement.** The core charter partly encodes it. Standing Order 1 is "advisory, never a hard gate"; `RECONCILE_CHANGE_SCOPE_TENSIONS` is advisory; and "Exceptions … if exceptions become common: update charter". In practice most technical expectations become **blocking gates** with no recorded proportionality step, and the authority to accept a deviation is a YAML baseline that the implementing agent edits under a meta-gate. That is enforcement without a distinct accepting authority.
- **Proposed Compensatory Complexity Accumulation anti-pattern.** Consolidation fits it (§D.3): each guard's cost is offset by another mechanism (cache, attestation, residual issue) instead of a revisit of the design choice that created the window. I do **not** force it as the only model. Essential complexity (concurrent git mutation) and release-push churn explain part of the growth.

---

## G. Intervention options

None is authorised by this commission; these are inputs.

| Option | Benefit | Evidence | Cost | Risk | Horizon |
|---|---|---|---|---|---|
| **No intervention** | no disruption during Legacy qualification | the loop is slow outside consolidation; gate growth already falling | debt keeps charging (E-6, E-7) | the ceiling loop recurs before 4.0.0 | U4 for most items |
| Re-anchor the spawn ceiling on a wall-clock or Windows budget, or give it documented headroom, with an owner decision before the next R2 fix | stops guards paying a proxy tax inside data-loss paths | E-3 | a one-off operator ruling | a looser ceiling hides real regressions; keep a ratchet | **U1** |
| Rule that new tests enter at the owning public boundary; private-name imports in *new* tests are reviewed, not gated | stops new E-7 stock | E-7, P1/P2 | review attention | adding *another* gate would repeat H4; prefer review guidance | U1 |
| Clarify C-011 vs directive 046: red-first is verified by state (red on base, green on head), not by commit order | removes the motive for retro-ordering | E-1/E-2, P3 | a charter text change (operator) | none to assurance | U2 |
| Give lexical gates a context escape (prose / help text) or turn them into semantic checks | ends reword and split-literal evasion | E-5 | per-gate work | gate weakening if done carelessly | U2 |
| Sunset clause for transitional ledgers (pinning inventory) once their migration closes | removes recurring re-derivation | E-6 | small | losing a still-live pin; disposition each row first | U2 |
| Move residual narratives out of AGENTS.md into ADRs, keeping pointers | smaller session context | E-10 | docs work | losing warnings agents rely on | U2 |
| Successor (5.x) design: avoid the destructive window (#7300 class) instead of proving around it | collapses claim/gate/rollback/teardown proofs | E-9, the earlier assessment | large | — | U3 |
| Retire the stock of private-name tests | lower obstruction | prior map | very large; high risk of losing guarantees | weakening assurance | **defer** (U3/U4: only alongside mechanism retirement, guarantee by guarantee) |

---

## H. Research and educational opportunities

- **Observation.** A single rename-vs-mutation probe pair is a cheap, repeatable measure of *proxy sensitivity / behaviour sensitivity*. It could be sampled per subsystem over time.
- **Hypothesis (untested).** The tests/src churn ratio rising at a governance change (July) reflects instruction-driven test production. A difference-in-differences comparison against stable subsystems such as `kernel/`, whose private-name share is 4%, could test this.
- **Hypothesis.** Lexical gates select for evasion literacy in agents. The meta-gates against "silent evasion" are evidence of an arms race. Measure how many gates exist mainly to police other gates.
- **Established, in this repo.** Retro-ordering of red-first commits exists but is rare (2/122). Commit-order evidence of TDD is mostly reconstructed by policy. Verifying red and green by state is cheap and worked (P3).
- **Teaching case.** #5708: an honest commit that rewords user-facing help to satisfy a scanner, and files the structural fix. "Preserve the purpose, not the ritual" in one diff.

---

## 10. Method register

| Item | Population | Method | Sample | Limits |
|---|---|---|---|---|
| Test inventory | 52,100 functions, 4,417 files | AST + regex | all | heuristic categories; precision in §C.2 |
| Manual classification | flagged tests | random (seed 7) | 18 + 7 purposive | small; 25-point margin |
| Rename / mutation probes | 5 files, 215 tests | in a scratch worktree | 2 probes | chosen files; not generalisable |
| Red-first order | 144 red-first test commits | author-date comparison with the paired fix | 122 paired | author dates can be reset |
| Red-first execution | 2 commits | pytest at the commits | 1 case | single case |
| Governance archaeology | charter, AGENTS.md, workflows | `git log -S`, snapshots | 9 time points | first-appearance dates only |
| Churn | first-parent history 2026 | numstat | all | association only |
| PR body length | 637 closed PRs | API pages 1–3, 8, 15, 22, 30–31 | stratified pages | uneven months (Mar–May and Jul–Aug missing) |
| Issues and PRs | 12 named leads + linked | API read | — | no review threads read beyond bodies |

Data files are in `/home/user/crime-scene-core/data/`.

---

## 11. Independent review and corrections

A separate reviewer with a fresh brief challenged the draft and checked 11 claims against the repository. The original text above is kept. These corrections **take precedence** over it.

| # | Draft claim | Correction | Severity |
|---|---|---|---|
| R1 | Private-name shares of 35% (consolidation), 39% (next), 40% (coordination) and 35% (runtime); 8.1% "private access" as a lower bound | Those shares are the **union** of two categories. **Private imports alone:** consolidation 13.8%, next 30.3%, coordination 21.2%, runtime 12.3%, kernel 1.4%, ci 0.1% (re-computed). `private_access` also matches test-local helpers (`self._seed(`); in a sample of 5, 2 were test-local. So it is an **upper bound**, not a lower bound. The inventory's `top` field is wrong (it holds the second path segment). | material |
| R2 | "Margin of 3 after #8024" | **PR #8024 is open and unmerged at head.** Head is red on the ceiling test (834 > 500; #8003 open). The margin of 3 is a forecast from a proposed change. | material |
| R3 | The ceiling is "hugged" and measured "on the wrong platform" | The Linux process count is a **deliberate**, deterministic, cross-OS early warning for a real Windows cost (see the test's docstring). The history includes a 582 excursion (#7747) that was cut to 488. The ceiling was **never raised**; each breach was met by real optimisation. The **wall-clock re-anchoring option is withdrawn**: it would add timing flakiness. Prefer documented headroom with an owner ruling. | material |
| R4 | #8000/#8002/#8004 red only "because of global subprocess doubles" | True for #8000 and #8002. **#8004 partly caught a real product defect**: `adopt_owned_checkout` let a git refusal escape its documented `None` contract, and the fix was ruled by the operator. Part of #8004 was a mypy import-configuration gate. E-4 should be split. The product half is a counterexample (the gate helped). #8021 merged on 2026-12-08, after the head examined. | material |
| R5 | Pinning inventory: "52 re-derivations", vestigial | 52 counts **every** commit, creation included. About 7 are pure "stale / line-number" refreshes. Several disposition new rows, which is the gate doing its job. "Vestigial" needs a row-by-row disposition first. | minor to material |
| R6 | Gate deletions of 65 in August; the drop follows the October amendment | The reviewer counts **81** August deletions. Counts differ with the counting method (first-parent versus all). October was still 62; the drop is in November, which **coincides with the 4.0 release-candidate freeze**. Attributing it to the amendment is correlation only. | minor (counts), material (causal reading) |
| R7 | Commitlint not relevant | Confirmed: no workflow runs it. **Added as a minor H1/H4 instance:** `tests/charter_offering/missions/test_specify_commit_example_subject.py` and `mission_record_analysis.py` keep template subjects compliant with a commitlint config that nothing executes. That is a proxy kept for a dead gate. | minor |
| R8 | DTO/getter 5.4% | Low precision: it flags CLI `exit_code` assertions. Not for prevalence use. | minor |
| R9 | E-5 "evasion" | Retitle as a **documented false-positive workaround**. Both commits disclose themselves, and #5708 filed the structural fix. "Evasion" imputes motive. | minor |
| R10 | P3 as H1 evidence | It is a single case drawn from the rare set (2 of 122). Illustrative only. "Fits compaction" is an inference. | minor |
| R11 | `_baselines.yaml` 52, `test_no_dead_symbols.py` 50, AGENTS.md growth | Confirmed. | — |

**Revised headline.**
- **H3, H4, H5:** corroborated in part. These stand.
- **H6 for consolidation:** **E3/E4, not E5.** The loop is plausible and partly observed. It is not shown complete, because its last links rest on an unmerged PR (#8024) and on a nightly episode that partly found a real bug.
- **H2:** the spawn ceiling is reclassified from proxy gaming to **a deliberate proxy whose margin is being eroded by genuine new guard reads**. That is compensatory pressure, not gaming.
- **No U0.**
- **Ceiling at U1, for a different reason:** head is red now, the remedy is under review, and the release (R4) waits on it. Not "proxy loop".
- **Interventions:** the private-coupling recommendation (review, not a new gate) and red-first-by-state remain as stated.
