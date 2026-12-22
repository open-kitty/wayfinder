---
okf_version: "0.2"
title: "Operation Ancestral Debt, evidence: chain T3: the assurance footprint"
description: "The delegate's report on the tests, gates, baselines and allow-lists removed with Core's governance implementation, and the rule that generated them. Evidence, kept as returned."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, ancestral-debt, core, assurance, gates, tests, ratchets]
related:
  - research/operation-ancestral-debt-2026-12
  - research/operation-ancestral-debt-2026-12/chains
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the
> Operation Ancestral Debt research session on the tests, gates and baselines that protected the governance implementation, 22 December 2026. Its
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

# Chain T3 — the assurance footprint of Core's governance implementation

Operation Ancestral Debt, chain tracer T3. Subject: the tests, gates, baselines and
allow-lists that protected the governance implementation Operation Saving Grace removed
from Core on 21 December 2026, and how assurance and retention became entangled.
Read-only. Roles, not names. Labels: **[Observed]**, **[Historical record]**,
**[Candidate explanation]**, **[Decision]**, **[Proposed remediation]**.

Base `eacde182` (before), tip `e7ad884e` (after). Core = `/home/user/open-kitty/spec-kitty`.
Working files: `t3/…` means `/tmp/claude-0/s/180076782443/scratchpad/t3/…`; `gh/…` means
`/tmp/claude-0/s/180076782443/scratchpad/gh/…`.

---

## 1. Scope and method

**Read.**

- 43 removed test files at `eacde182`, drawn by a seeded stratified sample
  (`random.Random("20261222:T3:<stratum>")`, script `t3/sample.py`): 13 of the 49 deleted
  architectural gates, 10 of 333 `tests/charter/test_*.py`, 8 of 238
  `tests/charter_offering/**/test_*.py`, 6 of 37 `tests/specify_cli/charter*/**/test_*.py`,
  6 of 57 `tests/agent|runtime/**/test_*.py`. Read: module docstring, imports, every test
  name, first assertions (AST digest, `t3/digest.py`), and the decisive assertion in full for
  the examples quoted. Not read line by line: the 16,000 lines of bodies.
- All 49 deleted architectural gates at docstring, feature and test-name level
  (`t3/gatedigest.py`) — a census of that stratum at a shallower depth than the 13.
- 17 introducing commits in full (message and file list), covering 22 of the 49 gate
  files; 4 more by subject line and gate docstring; 19 linked issues and #2196 (GitHub API,
  saved under `gh/issue-N.json`).
- Core charter `.kittify/charter/charter.md` at `eacde182` (Standing Orders, Allowlist
  Policy, ATDD, Testing Requirements, amendment notes); the standing-orders companion
  `docs/development/reference/quality-and-tech-debt-standing-orders.md`; `DIRECTIVE_043`
  and the non-vacuity tactic as first committed (`4d2cbddf17`) and as now in Open Packs
  (`c29d6da`); ADRs `2026-09-14-1` and `2026-09-30-1`; issue #2196.
- All 81 commits of `eacde182..e7ad884e` by subject, shortstat and path composition; bodies
  of 13 of them; the Mission's `research/tracer-tooling-friction.md`,
  `tracer-design-decisions.md`, `tracer-approach.md` (grep hits) and WP01 prompt (grep hits).
- `tests/architectural/data/removed_tests.json` at `e7ad884e` (all 1,973 records, by script;
  ~60 read as text).

**Not read / not done.** No test was run. The 81 commits are a curated, rebase-merged
series (eight large thematic commits, then 73 closeout commits), so a per-commit count
describes the presented history, not the effort. The 229 architectural gate files that
survived were not classified. The other ~1,100 removed test files were not sampled beyond
the 43. Core issue #8399 / "Shattered Glass" and the reachability `>= 156` floor were not
traced, as instructed. Classifications are one reader's; no second reading.

---

## 2. Dated chronology

| Date | Commit / record | What changed | Size |
|---|---|---|---|
| 2026-04-06 | charter § "Regression Vigilance" (text at `eacde182:.kittify/charter/charter.md:814`) | A rename (`--feature`→`--mission`) "has been a persistent source of regressions"; the response is review rules ("reviewers MUST grep"); reason 3: "Subagent-implemented code may not see this charter" | — |
| 2026-05-19 | `fa80fa0f96` | First "shrink-only" text, `test_ratchet_baselines.py`, `_baselines.yaml`, charter "Burn-down Policy"; first two of the 49 gates (`test_runtime_charter_doctrine_boundary`, `test_charter_facades_reexport_offering`) | 4 missions in one commit |
| 2026-06-17 | `4cc509ab9b` | First "sole door" text (read-path investigation) | — |
| 2026-06-26 | `5510442141` | "Single-Authority Resolution Gates (#2181)" | — |
| 2026-06-27 | issue #2196 opened | "These practices have been accumulating as operator standing orders and as session-memory feedback notes… but live *outside* the doctrine system" | — |
| 2026-07-01 | `39697d84e2`, `4d2cbddf17`, `03d19bb988` | Standing Orders source committed; `DIRECTIVE_043` (`enforcement: required`), tactics `architectural-gate-non-vacuity` and `frozen-baseline-shrink-only-ratchet` created; charter v1.3.0 states Standing Order 5 | 8 sections → 15 artifacts |
| 2026-07-19 | `457fc3612e` | Counter-rule for tests added to the companion: "When a test no longer represents the desired design, delete it" | — |
| 2026-07-22 → 08-04 | `d54470c83a` … `467f517dea` | 12 of the 49 gates: glossary pack parity, four failing-first gates of 28 July (two subjects end "the red is the deliverable"), built-in location authority, path-literal authority, three "sole door" durability gates | — |
| 2026-08-11 → 08-31 | `5d2a748c2f` … `fff9003bca` | 11 more: doctrine census, public surface, round-trip, pack manifest, remediation effectiveness, offering↛activation, glossary authority parity, stale path literals (the relocation #3664 falls here) | — |
| 2026-09-14 | `ad084494de`, ADR `2026-09-14-1` | Per-ratchet adjudication of four census ratchets: one count floor deleted, two retired, property gates kept | — |
| 2026-09-30 / 10-01 | `a8121db676`, ADR `2026-09-30-1` | "allowlist ratchets are priced debt"; Standing Order 5 amended: "add a gate only when it can start empty or in the mission that drains it" | — |
| 2026-10-01 → 10-25 | `0fe06c01c2` … `15f4394098` | 17 of the 49 gates, eight of them named "single authority"/"parity"/"derivation" | — |
| 2026-10-16 | `e6c2c174b0`, ADR `2026-10-15-1` | Test absorption ledger: a test retired from `tests/integration` or `tests/e2e` needs a ledger row naming what replaces it | — |
| 2026-11-03 | `1970b5795b` | Last of the 49: `test_drg_urn_identity_parity` | — |
| 2026-12-08 | `fe423b7cf4` | "Purpose before proxy" directive adopted; ATDD separate-red-commit rule amended | — |
| 2026-12-13 | charter v1.11.0 note; `a87c6c909d` | Burn-down Policy becomes Allowlist Policy: no central baseline, no quota, no drain date — "the caps were raised and lowered as routine and nothing read the dates" | — |
| 2026-12-21 | `eacde182..e7ad884e` | Saving Grace: 49 gates and 10 ledgers/support files deleted, 88 architectural files modified, 11 added (3 new gates, 7 new data ledgers) | tests/architectural −20,631 / +23,091 |

Gate dates are from `deleted-gates-intro.tsv`; rule dates were re-derived with `git log -S`
(commands in § 9) and agree with Crime Scene's first-appearance dating.

---

## 3. Typology of what the removed tests asserted (a)

**This is a sample of 43 files out of 1,147 removed Python files under `tests/`; one reader;
primary class only. It cannot separate 10% from 30% within a stratum.**

Classes: (i) behaviour a user or consuming component could observe; (ii) an intended
architectural boundary; (iii) internal structure/topology (import paths, re-exports, which
module is "the one door"); (iv) historical representation or migration shape; (v) parity of
one in-repo copy with another; (vi) a count/ratchet/baseline. Two residual classes were
needed and are reported rather than forced: (c) a content rule over shipped pack data;
(t) the test estate or CI itself.

### 3.1 Tally of the 43-file sample [Observed, one reader]

| Stratum (n) | (i) | (ii) | (iii) | (iv) | (v) | (vi) primary | (c) | files with a (vi) floor or pin as a secondary assertion |
|---|---|---|---|---|---|---|---|---|
| Architectural gates (13) | 3 (A4, A6, A10) | 0 | 5 (A1, A7, A11, A12, A13) | 1 (A3) | 2 (A2, A8) | 0 | 2 (A5, A9) | 4 numeric floors (A1, A3, A10, A12); 2 exact pins (A4, A13) |
| `tests/charter` (10) | 7 (C1–C5, C7, C9) | 0 | 1 (C8) | 1 (C6) | 1 (C10) | 0 | 0 | 1 exact pin (C2) |
| `tests/charter_offering` (8) | 4 (O1, O2, O3, O5) | 1 (O8) | 1 (O6) | 1 (O7) | 0 | 0 | 1 (O4) | 0 |
| `tests/specify_cli/charter_*` (6) | 6 (S1–S6) | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `tests/agent`, `tests/runtime` (6) | 3 (R3, R5, R6) | 0 | 2 (R2, R4) | 1 (R1) | 0 | 0 | 0 | 0 |
| **Total (43)** | **23** | **1** | **9** | **4** | **3** | **0** | **3** | **7** |

Sample ids map to paths in `t3/sample.tsv`.

Reading:

- **Outside `tests/architectural`, the removed tests in the sample mostly asserted
  behaviour** — 20 of 30 (C, O, S, R strata). But "behaviour" here is almost always the
  behaviour of an internal function of the removed package, called directly (private names
  in C3, C4, S1, S3; `CliRunner` only in C9 and A6; 48 patches/mocks in S4, 42 in R4). That
  matches Crossroads X-D's distinction between "asserts an outcome" and "transfers": the
  sentence survives, the test does not.
- **Inside `tests/architectural`, behaviour is the minority** — 3 of 13 in the sample.
- **No sampled file had a count as its primary assertion.** Counts appear as *secondary*
  non-vacuity floors inside gates (4 of 13 sampled gates; by regex 13 of all 49 carry a
  floor constant, 23 an allow-list, 34 a planted-violation self-test, 26 an AST scan).

### 3.2 Census of all 49 deleted gates, by primary assertion [Observed, docstring depth]

| Class | n | Files (short names) |
|---|---|---|
| (iii) one door / single authority / no parallel implementation | 17 | built_in_location_authority, catalog_mission_single_reader, charter_kind_vocabulary_single_authority, charter_pack_path_authority, charter_path_literal_authority, charter_sole_door ×3, drg_writer_discovery, no_raw_activation_membership, org_activation_seam, org_pack_chain_single_authority, pack_level_single_authority, pack_lineage_no_parallel_resolver, pack_tier_token_single_authority, single_language_vocabulary, kind_table_derivation |
| (iii) re-export identity / public-surface census | 4 | charter_activation_api_reexport, charter_facades_reexport_offering, charter_offering_public_surface, doctrine_census |
| (ii) import boundary between layers | 4 | charter_offering_does_not_import_activation, glossary_pack_boundary, runtime_charter_activation_boundary, runtime_charter_doctrine_boundary |
| (v) parity of two in-repo copies | 7 | glossary_authority_parity, glossary_pack_parity, language_excluded_dirs_cover_agent_dirs, override_policy_parity, drg_urn_identity_parity, mission_type_vocabulary_coherence, doctrine_regenerate_graph_roundtrip |
| (iv) migration / stale-path shape | 3 | no_stale_charter_path_literals, no_config_key_spelled_as_module_path, no_dead_cli_paths |
| (c) content rule over shipped pack data (two are ratchets, vi) | 6 | no_authored_applies_edge, no_inert_schema_slots, operating_procedures_resolve, reference_enum_ratchet, builtin_override_policy, pack_manifest_no_author_edit |
| (i) behaviour | 3 | deny_list_survives_upgrade, remediation_effectiveness, no_shipped_layer_label |
| (t) the test estate or CI itself | 5 | lifted_* ×3, pack_skill_fixtures_seed_the_ledger, tmp_path_cache_key_collision_risk |

49 files, 15,722 lines, 333 test functions. 21 of 49 pin package topology (iii); 28 of 49
(iii + v) exist because the package held more than one place where the same fact could be
written.

### 3.3 Decisive assertion, best example per class [Observed, `git show eacde182:<path>`]

- **(i) behaviour** — `tests/architectural/test_remediation_effectiveness.py`: rule C-EFF-1
  "For every preflight check that emits a remediation, executing that remediation in a
  project exhibiting the check's non-passing state MUST change that check's state."
  `tests/architectural/test_deny_list_survives_upgrade.py`:
  `assert read_activation_ledger(tmp_path).items() >= FIXTURE_DENY.items()` after each
  activation-touching migration runs.
- **(ii) intended boundary** — `tests/charter_offering/test_isolation.py`: a subprocess
  `import charter.offering.missions.primitives` with only `src` on the path;
  `assert result.returncode == 0, "charter.offering.missions.primitives pulled in specify_cli at import time…"`.
- **(iii) structure** — `tests/architectural/test_charter_facades_reexport_offering.py:411`:
  `assert facade_obj is offering_obj, (f"{facade_module}.{symbol} must be the same object as {offering_module}.{symbol}. Facade modules are pure re-exports — no wrappers, no aliases, no shims."`
  Also `tests/runtime/test_bridge_composition.py:94`:
  `assert hasattr(composition, name), f"seam is missing relocated symbol {name!r}"`.
- **(iv) migration shape** — `tests/runtime/test_asset_preparation_lock_migration.py:74`:
  `assert not hasattr(bootstrap, "_lock_exclusive")` ("The pre-migration … import is gone");
  `tests/charter/test_bundle_content_hash.py`:
  `assert tuple(BUNDLE_CONTENT_HASH_FILES) == ("charter.yaml",)` ("the historic
  four-legacy-file set is retired").
- **(v) parity** — `tests/architectural/test_language_excluded_dirs_cover_agent_dirs.py`
  (28 lines): "`EXCLUDED_DIRS` hand-copies the agent tool directories, because `charter`
  cannot import `specify_cli`"; `missing = sorted(roots - EXCLUDED_DIRS); assert not missing`.
- **(vi) count** (secondary) — `test_org_pack_chain_single_authority.py:264`:
  `assert len(scanned) >= _SCANNED_FILE_FLOOR, f"only {len(scanned)} files scanned; the gate is vacuous below {_SCANNED_FILE_FLOOR}"`
  with `_SCANNED_FILE_FLOOR = 1200`; `test_no_config_key_spelled_as_module_path.py:57`
  `_MIN_FILES_SCANNED = 2000`.

---

## 4. What each gate was answering (b)

Twenty of the 49 gates traced to the introducing commit; issue read where one is named.
"Removed" = the fix deleted the second copy or routed callers to one authority, and a gate
was added against its return. "Gated" = both copies stayed and the gate keeps them in step.

| Gate | Commit, issue | Defect or motive [Historical record] | Response |
|---|---|---|---|
| charter_kind_vocabulary_single_authority | `0fe06c01c2`, #5409 (P0) | "`_ALLOWED_KINDS` was a hand-copied literal omitting `anti_patterns` … The kind vocabulary lived in several hand-kept lists that drifted apart, guarded only by a brittle three-way equality assertion." | **Removed** (seven mirrors derived from the enum) + gate, empty allow-list. Replaced an earlier parity assertion |
| org_pack_chain_single_authority | `6a74d164a6`, #6006 | "Charter surfaces each decide for themselves which org packs to read, so they disagree"; "Three entry points compute the chain" | **Removed**, partly ("tree-wide migration is follow-up #6012") + gate |
| pack_tier_token_single_authority | `9fea258ac7`, #5825/#5961 | "two spellings and no single home"; "drifting the same way the artifact-kind vocabulary did before #5409" | **Removed**, partly ("Partial resolution … deferred to follow-up #5992") + gate |
| kind_table_derivation | `60dcb912d9`, #5193 | three tables "used to be hand-maintained lockstep copies" | **Removed** + guard that also pins the derived order |
| override_policy_parity | `47955528a6`, #5767 (P1) | consumers hand-copy an allow-list template; "Every consumer whose hand-copied allowlist predates the promotion goes RC=1" | **Removed** (one loader; "old consumer-only predicates are retired") + parity gate between the product and *another test* |
| charter_sole_door ×3 | `467f517dea` | bypasses of the charter door closed by the Mission; gate 3 is "a forward-looking regression guard, NOT proof of a closure" | **Removed**, with "4 named composite-key exclusions" + three gates; the same commit "Re-freezes the golden-count baseline (23->25 …) for this mission's 5 new architectural gate files" |
| drg_writer_discovery | `8bf5114a6f`, #2977/#3075 | "A second field-by-field DRG writer … silently drops new edge fields from org packs" | **Removed** (sites routed to the canonical serializer) + discovery gate, because "the registry is fail-open by design" |
| built_in_location_authority | `873832aa12` | "Collapse ~25 built-in-location call sites onto" one seam | **Removed** + "CI-enforced joins-only ratchet" |
| no_raw_activation_membership, deny_list_survives_upgrade | `a58a8ef830`, #6496 | "Today activation state has several homes: `config.yaml` `activated_*`, the `charter.yaml` its pointer names, and `answers.selected_*`" | **Removed** (one ledger + migration) + one structural and one behavioural gate |
| language_excluded_dirs_cover_agent_dirs | `660b0178b6` | "hand-copies the agent directories because charter cannot import specify_cli" | **Gated** — the copy is forced by a layer rule |
| glossary_pack_parity | `d54470c83a`, #1418 | 104 seed terms migrated to a pack; "the migrated pack must carry the identical value" | **Gated** (seed and pack both kept) |
| glossary_authority_parity | `d7b3556cd3`, #3664 | "standing 3-authority glossary parity" — seed, pack and a Markdown context glossary | **Gated** (a third copy added to the parity) |
| drg_urn_identity_parity | `1970b5795b`, #6741 | graph node URNs "do not match their declared ids, so the activation graph filter never keeps them"; the remedy text "loops" | **Gated** (graph fragments and declared ids both kept; fix `117c1cce9c` teaches the resolver the rule) |
| mission_type_vocabulary_coherence | `99f3fb6ae4`, #6388 (P0) | "built-in `plan` mission type cannot advance past `specify`": manifest keys and step-contract ids are two vocabularies | **Gated**, with a "shrink-only ledger" of tolerated divergences that exist because a byte-compat characterization pins the other families |
| charter_facades_reexport_offering | `fa80fa0f96` | "prevents a future PR from silently replacing a re-export with a sneaky shim" | **Gated** — the facade is a second name for the same object by design |
| remediation_effectiveness | `f1f701d6e8`, #2831 (P0) | an operator "is blocked from implementing and told to run `spec-kitty charter sync` … It clears nothing, the gate refuses identically, and there is no exit" | **Other** — behavioural enforcement; "Per DIRECTIVE_043 the response is a mechanism, not a corrected string" |
| no_config_key_spelled_as_module_path | `ad60728bf9`, #4836 | the module move "rewrote the token `doctrine.` to `charter.offering.`" in operator prose, sending people "to keys that do not exist" | **Other** — fallout of an earlier mechanical relocation; text fixed + permanent gate |
| pack_level_single_authority | `58981ec187`, #6048 | new field "MUST reuse that single authority" | **Other** — preventive, no defect |
| single_language_vocabulary | `ee63e86b7c`, #6444 | a feature request (Kotlin, multi-language) | **Other** — consolidation done with the feature + gate |
| doctrine_census, charter_offering_public_surface, charter_activation_api_reexport, runtime_charter_*_boundary | `5d2a748c2f` #3179; `bad92c8f61` #6188 | "`src/doctrine/` and `src/charter/` are about to be cut into standalone wheels"; "GA-gating in-tree precondition for the charter repository extraction" | **Other** — boundary and surface gates built to make extraction possible |

**Tally (20 gate families, 27 files): removed-the-duplicate 9; gated-the-duplicate 6; other 5.**
Commit bodies were read for 17 of the 20; rows glossary_pack_parity, facades and the
extraction group rest on the subject line, the gate docstring and the issue.

**The hypothesis "the response gated two copies instead of removing one" is contradicted in
the plurality of cases.** [Observed] In nine of twenty the fix did remove or route the
duplicate. What is uniform is narrower and still holds: [Observed] in all nine a permanent
gate was added *as well*, and in all fifteen duplication cases the copies lay inside the
governance package, or between it and its callers, its shipped pack data or the project
files it wrote. No traced response asked
whether the package should hold that vocabulary at all.

[Candidate explanation] The gates are downstream of a generating condition the fixes did
not touch: one package with twelve artifact kinds, three tiers, two sub-layers
(offering/activation), facades, and layer rules that forbid the import which would let a
single definition be shared (`language_excluded_dirs`: "because `charter` cannot import
`specify_cli`"). Each fix reduced one instance; issue #5825 says of the next one that it was
"drifting the same way the artifact-kind vocabulary did before #5409". That is
Compensatory Complexity Accumulation in the glossary's sense ("successive corrections
address consequences without reducing the generating constraint"). It would be refuted by
showing that single-authority defects stopped after the October gates; this chain did not
measure that.

**Three cases where compensation is visible in the record itself** [Historical record]:

1. `mission_type_vocabulary_coherence` carries a ledger of tolerated divergence because
   another test pins it: "a shrink-only ledger of pre-existing, non-plan vocabulary … that
   the non-plan families' byte-compat characterization pins (NFR-001)".
2. `override_policy_parity` is a gate that keeps a *test* (`test_builtin_override_policy`)
   in step with the product.
3. `pack_skill_fixtures_seed_the_ledger` exists because a runtime check "runs only with its
   caller, and most callers sit in nightly-only trees, so #6474's projection test merged
   green and went red in the nightly (#6563)" — a gate compensating for CI lane selection;
   likewise the three `test_lifted_*` gates re-run tests from directories "recorded
   `out_of_matrix` … no per-PR lane selects it".

---

## 5. The rule that generated the gates (c)

**[Historical record] The rule.** `DIRECTIVE_043` "Close Defect Classes by Construction",
first committed 2026-07-01 (`4d2cbddf17:src/doctrine/directives/built-in/043-close-defect-class-by-construction.directive.yaml`),
`enforcement: required`:

- intent: "A repeating defect class signals a missing structural constraint. The correct
  response is to eliminate the recurrence path with a structural mechanism — an AST
  call-site gate, a type invariant, or a shrink-only ratchet — rather than adding another
  process rule or discipline reminder. … process rules merely defer the next occurrence."
- integrity rule: "Adding a process rule or documentation reminder in response to a
  recurrent defect class, without a corresponding structural gate, is non-compliant with
  this directive."
- validation criterion: "For each identified recurrent defect class there exists a CI gate
  (AST, type, or ratchet) that makes the violation a build failure."

Charter Standing Order 5 as first stated (`03d19bb988:.kittify/charter/charter.md:69`):
"Close defect classes by construction with a NON-VACUOUS call-site gate (concrete floor +
self-mutation test + shrink-only allowlist)".

**[Observed] It was applied as the closing step of a fix.** `f1f701d6e8`: "Per
DIRECTIVE_043 the response is a mechanism, not a corrected string". `0fe06c01c2`: "Replace
the three-way lockstep drift guard with a structural single-authority gate". Four gates of
28 July were committed failing-first; two subjects end "the red is the deliverable".

**[Historical record] By what record, under what reasoning.** Issue #2196 (opened
2026-06-27): the practices "have been accumulating as operator standing orders and as
session-memory feedback notes. They are battle-tested across spec-driven missions but live
*outside* the doctrine system, so the tooling cannot activate, enforce, or compile them."
The stated goal was to "catfood our own doctrine". So 1 July formalised a practice already
running: [Observed] 5 of the 49 gates and the first ratchet pre-date it. No ADR records the
adoption of the rule itself; the record is an issue, a Mission dossier
(`61d92b403e`) and three commits under a maintainer identity with an agent co-author
trailer. Who designed and who approved the text is not established by that metadata.

[Historical record] The reasoning against process rules has a visible antecedent in the
charter's own 2026-04-06 section: a rename kept regressing because "New code copies from
old code", strings are "written ad-hoc", and "Subagent-implemented code may not see this
charter". The April response was review rules. July's directive says such rules "merely
defer the next occurrence".

**[Observed] The recipe couples the gate to the continued existence of its subject.** The
tactic `architectural-gate-non-vacuity`, step 1 (text now at Open Packs
`packs/foundation/tactics/architectural-gate-non-vacuity.tactic.yaml`; failure mode present
at `4d2cbddf17` line 76): "Choose a non-zero minimum count of expected compliant call sites
and assert it in the gate. The gate must fail if the live count drops below this floor.
This prevents the gate from trivially passing on a codebase that has lost all relevant
calls (for example, because a refactor replaced them without updating the gate)." Listed
failure mode: "Vacuous gate: all relevant calls are removed; gate trivially passes".
Under this recipe, shrinking or deleting the guarded subject is a red by design. This is
the single most direct mechanism by which assurance and retention were tied together.

**[Observed] Counter-rules existed, and all post-date the bulk of the gates.**

| Date | Record | What it permits or limits |
|---|---|---|
| 2026-07-01 | `DIRECTIVE_043` procedures | "Remove the process rule or discipline reminder once the gate enforces the constraint" — a retirement rule for the *rule the gate replaces*, none for the gate |
| 2026-07-19 | companion § 4 (`457fc3612e`) | "When a test no longer represents the desired design, delete it — do not teach the product to serve the dead usage." Against it, § 7 of the same page: "Never delete a test to make a build pass." |
| 2026-09-14 | ADR `2026-09-14-1` | Per-ratchet adjudication after "The gate punished the behavior it exists to encourage"; one count floor deleted. It argues the deletion inside `DIRECTIVE_043` ("so no future reviewer reads the deletion below as weakening DIRECTIVE_043") |
| 2026-09-30 | ADR `2026-09-30-1` [Decision, by the owner: "we should start considering them very expensive debt"] | Allow-lists are priced debt; "A new gate is added only when it can start empty, or in the same mission that drains it"; cites "an estimated 40 of the last 70 baseline-maintenance commits went to four census ratchets whose measured catch record was at or near zero" |
| 2026-12-13 | charter v1.11.0 [Decision, Operator ruling "Amend and retire"] | No central baseline, quota or drain date: "the caps were raised and lowered as routine and nothing read the dates" |

[Observed] None of these states when a *gate* whose subject is intended to leave should be
retired, or who may decide it. Pawl and Claw records the practice ("Gates whose subject had
gone were retired, with their ledgers"); in Saving Grace each retirement was an
individual record with an FR or a named Operator ruling (§ 6.4). [Observed] 17 of the 49
gates were introduced in October, after the 30 September ruling. Of those read, five
declare an empty allow-list or none (kind vocabulary, org-pack chain, pack tier,
config-key, raw activation membership), which complies with the amended rule; one
(`deny_list_survives_upgrade`) pins an exact allow-list. The amendment priced allow-lists,
not gates.

Other generating rules, as dated by Crime Scene and not re-derived: ratchets and red-first
2026-05-19; diff coverage ≥ 90 % 2026-09-08. [Observed] charter "Testing Requirements":
"pytest with 90%+ test coverage for new code"; "ATDD-First Discipline (binding per C-011)":
"Every implementation work package delivers acceptance tests".

---

## 6. How the assurance made removal expensive (d)

### 6.1 The standing coupling at `eacde182` [Observed]

- 837 of 4,757 Python files under `tests/` import `charter`; 80 of 278
  `tests/architectural/test_*.py` name `src/charter` or `charter.offering|activation`, 29
  import it. (Bring Down the House counted 54 files and 4 baselines at an earlier pin by its
  own rule; populations differ.)
- The task's command returns **18** baseline, allow-list and CI files naming charter paths:
  9 under `tests/architectural` (`_inert_slots_baseline.yaml`,
  `charter_activation_boundary_baseline.yaml`, `charter_offering_public_surface.yaml`,
  `charter_pack_path_allowlist.yaml`, `charter_path_literal_allowlist.yaml`,
  `dead_symbol_allowlist.yaml`, `global_state_allowlist/S2.yaml`,
  `inline_meta_read_allowlist.yaml`, `mission_type_reader_allowlist.yaml`), 3 under `.github`
  (`ci-consumer-census.json`, `ci-foreign-coverage-baseline.json`, `ci-shard-timings.json`),
  6 under `scripts/ci`. Wider: 17 of the 42 data files under `tests/architectural` mention
  charter.
- `.github/ci-module-registry.yml` held a `module: charter` row whose roots reached outside
  the package (`src/kernel/activation_ledger_store.py`, `src/specify_cli/analysis_inputs.py`,
  `src/specify_cli/charter_packs/**`, …).

### 6.2 What the removal had to do to the assurance estate [Observed]

- `tests/architectural`: 59 files deleted (49 gates, 5 support modules, 5 ledgers), **88
  modified**, 11 added. Gate files 278 → 232.
- Ledger lines removed: `dead_symbol_allowlist.yaml` −533/+77,
  `charter_activation_boundary_baseline.yaml` −461, `charter_path_literal_allowlist.yaml`
  −311, `_inert_slots_baseline.yaml` −242, `charter_offering_public_surface.yaml` −199,
  `mission_type_reader_allowlist.yaml` −44, `charter_pack_path_allowlist.yaml` −27.
- CI: `ci-module-registry.yml` −217/+32, `ci-consumer-census.json` −361,
  `scripts/ci/consumer_census.py` −402/+34, `gate_selection.py` −155/+29,
  `ci-shard-timings.json` −6,815/+6,437.
- Numeric floors re-pinned in surviving gates (lower bound; upper-case constants only):
  `_FILES_SCANNED_FLOOR` 1325→960 (destructive-op routing), `_CORPUS_FLOOR_MODULES` 600→489
  and `_CORPUS_FLOOR_NAMES` 3500→3430 (dead symbols), `_FILE_FLOOR` 1825→1472 (retired
  vocabulary), `_MIN_FILES_SCANNED` 2400→1500, `_FILES_SCANNED_FLOOR` 53→33,
  `_REGISTRY_MODULE_FLOOR` 20→18, `INLINE_META_READ_FLOOR` 2→0. Eight re-pins; 23 further
  floor-like constants left with deleted files or were dropped.
- **Seven new data ledgers were added, 21,588 lines**: `removed_tests.json` 13,787,
  `delivered_surface_base.json` 5,406, `cli_tree_base.json` 1,718, `removed_commands.json`
  244, `removed_commands_post_t001.json` 202, `deletion_set.json` 182,
  `added_commands.json` 49. The removal deleted 1,847 ledger lines under
  `tests/architectural` and added 21,588.
- **Three new gates were added**, among them `test_governance_package_absent.py` (325
  lines), whose check (b) is an exact pin: "The live CLI tree equals `cli_tree_base.json`
  minus the declared removals … plus the declared additions …, exactly: an undeclared loss
  or addition fails." Its first upkeep commit is in the same series (`6101384d9d`, "the
  command-tree check records main's tracker removal as upstream", +72 lines).

### 6.3 The 81 commits, classified [Observed; subject + shortstat + path composition]

| Class | Commits | Files touched | Gross + / − |
|---|---|---|---|
| Deletion of product (1, 4, 25, 31) | 4 | 1,791 | +7,072 / −388,179 |
| New behaviour (2, 3, 5) | 3 | 411 | +7,414 / −75,057 |
| **Gate, test, CI, ledger and record upkeep** | **37** | 811 | **+54,979 / −49,548** |
| Fix found by review or by a gate | 23 | 221 | +2,819 / −6,587 |
| Docs | 9 | 143 | +2,269 / −3,499 |
| Style / release / hygiene | 5 | 18 | +34 / −42 |

Per-commit gross churn; not comparable with the net integrated diff. Full table:
`t3/sg81-classified.tsv`.

Of the 37 upkeep commits: 28 concern architectural gates, allow-lists, floors, CI
registries or timings, removal ledgers, or prose/code edited only to satisfy a gate; 7 are
tests following changed behaviour or renames; 2 are Mission records. **37 of 81 commits
(46 %), and 28 of 81 (35 %) on the narrow reading, exist to bring assurance and records back
into agreement after code was deleted.** By lines the upkeep class is the second largest and
is the only class whose insertions exceed its deletions at scale. Commit 6 alone
(`76775a11e1`, "update gates, CI and records") touches 629 files, +40,555/−40,703.
Caveat: the first eight commits are large curated squashes, so the commit ratio understates
them; the line figure is the sturdier one.

Specimens [Historical record, commit bodies]:

- `76a7834463`: "Re-floor the scanned-file floor for the four packaged mission.yaml files
  the closeout deleted (1531 - 4 = 1527)." Deleting four files required editing a gate.
- `3caa8d8915`: "test_destructive_op_routing: the scan floor follows the 4.0.0 migration
  consolidation (969 -> 964 files; floor 965 -> 960)."
- `d4de33ace4`: "The living-surface vocabulary gate forbids the retired path literal outside
  tombstone files" — `AGENTS.md` reworded to satisfy a gate about a path being retired.
- `c8c04fa9a1` then `164801da5c`: a re-export was added because "The seam test requires
  every tasks_move_task_* helper to be re-exported by identity"; the next commit retires
  that check — [Decision] "Operator ruling (21 Dec): it required every new private seam
  helper to be re-exported on tasks_move_task although nothing reaches it there." The same
  check had fired once before for the same reason (`bef5d10cad`, 2026-11-03: "the seam gate
  caught the omission").

### 6.4 The Mission's own account [Historical record, `kitty-specs/core-consumes-only-01MA3P9W/research/tracer-tooling-friction.md@e7ad884e`]

- "the CI routing stack (`.github/ci-module-registry.yml`, `ci-router.yml`,
  `scripts/ci/gate_selection.py` pack fan-out groups, `tests/release/ci_retirement_scrub.json`,
  `.github/ci-shard-timings.json`, the consumer census) is one interlocked transcription:
  removing the `charter` row from the registry alone reds about 90 CI-wiring tests until
  router, scrub, timings and fan-out groups agree."
- "every root change has to be made in all of them by hand, and each gate reports only its
  own slice, so one deletion surfaced as ~80 failures across ~35 test files."
- "the previous red inventory missed gates whose baselines name deleted test files
  (test_timing_coverage_invariant) and the dead-symbol allowlist's 74 rows for deleted
  modules; a gate run by name, not the inventory, is the only reliable census.
  no_dead_src_path_literals needs ~230 doc edits across 44 live docs".
- "measured data (battery timings, files_measured) had to be pruned by hand after deletions;
  there is no prune mode".
- "`retire.py`-style helpers were needed to keep `removed_tests.json` in step with
  deletions; nothing reads that file, so its completeness rests on discipline."

### 6.5 The removed-test map obligation [Observed]

Answering an open point in the recovery: the *obligation* pre-dates Saving Grace, the
*census* does not. ADR `2026-10-15-1` and `scripts/ci/absorption_ledger.py` (`e6c2c174b0`,
2026-10-16) already failed a build on `UNLEDGERED_REMOVAL` when a test file left
`tests/integration` or `tests/e2e` without a row naming its replacement. At `eacde182` no
`removed_tests.json` exists. Saving Grace created it (WP01: "commit a removed-test map
(each file → the deleted module it covered)") and extended the script by 113 lines with a
`subject_retired` row kind whose record must name "the functional requirement or the named
Operator ruling that retired it". So a test whose subject was deliberately removed could not
simply be deleted: the standing rule ("Never delete a test to make a build pass") had to be
answered with a record, 1,973 times.

**Term fit.** *Structural ossification* fits the 21 class-(iii) gates only where the
structure they pinned was incidental; the four layer-boundary gates and the wheel-surface
gates pinned an *intended* boundary and are excluded by the glossary's own definition.
*Incidental-verification rigidity* (CG-MEC-017) fits §§ 6.2–6.4 directly: a
behaviour-preserving deletion surfaced as reds. *Assurance debt* fits the floors, ledgers
and CI transcription. *Inverted assurance* (CG-PAT-013) is **not established**: every traced
gate answered a filed defect or a stated plan; none was shown to be built "from the
mechanism outwards". *Vestigial complexity* does not fit the 49: they were deleted with
their subject, not retained after it.

---

## 7. What survived (e)

**[Observed] Most of the gate estate was kept.** 229 of 278 architectural gate files
survive (82 %); the 49 deleted are 18 %. Present at `e7ad884e`:
`test_destructive_op_routing.py`, `test_git_path_listing_owner.py`,
`test_untrusted_path_containment.py` (+ `untrusted_path_audit/`), `test_layer_rules.py`,
`test_status_events_writes_gate.py`, `test_lock_primitive_ban.py`,
`test_no_follow_symlinks_apply_ban.py`, `test_review_claim_no_frontmatter.py`.

**[Observed] Kept gates did real work on the removal's own new code** (commit bodies):

- `5758a51e82`: the new 4.0.0 migration "unlinked a proven copy with a raw
  `target.unlink()`, outside the one removal chokepoint. It now calls
  guard_destructive_removal … so a copy edited between the plan and the removal is kept and
  reported, not deleted." A user's edited file would otherwise have been deleted.
- `cf0a9bacad`: `git ls-tree --name-only` split on newlines "quoted non-ASCII paths and
  broke the path-listing gate"; a refused Mission "is now reported as in flight … rather
  than read from a guessed directory; an unknown state is never read as finished."
- `3caa8d8915`: new `upgrade/in_flight.py` "bypassed three seams" (hand-joined
  `kitty-specs/<slug>`, its own branch-name regex); seven architectural cases red.
- `3ef14e5ea1`: direct imports "which the status module boundary forbids".

**[Observed] Re-homed guarantees.**

- Four tests deleted as charter tests "had a surviving kernel module as their only subject
  (encoding_recovery, mission_type_key); they were restored unchanged under tests/kernel"
  (`tracer-design-decisions.md`). `8e40fb6b4d` restores "the symlinked .gitignore upgrade
  repro".
- `test_runtime_charter_doctrine_boundary` record: "the import ban is kept by the layer
  rules and test_governance_package_absent".
- `test_governance_package_absent` check (c) is a behavioural replacement: a project
  holding every incumbent governance path "gives the same `next`, `charter context` and
  `agent action implement` output as the same project without it"; "On the base revision
  the sentinel appears (the control…)".

**[Observed] The register as a record of guarantees.** 1,973 records, 817 `subject_deleted`
/ 1,156 `retired`, 547 distinct reasons; two sentences cover 569 records ("tests of the
deleted governance package src/charter" 333; "…doctrine offering src/charter/offering" 236).
131 records match a phrase saying something carries or keeps the guarantee (regex, an upper
bound); 216 cite an Operator ruling; 51 carry "guarantee, consumer, consequence" (Crossroads' figure, reproduced). All
49 deleted gates have a record; every one gives the deletion of the subject as the reason.
For 18 of the 43 sampled files the record is one of those two sentences; for 13 more it is
another one-line reason naming only the deleted area. **Not re-homed, on
the record:** `test_deny_list_survives_upgrade` (a user's exclusions survive every
migration) and `test_remediation_effectiveness` (a named remedy clears its check) are
recorded only as "Its subject is the deleted governance package"; whether the Charter
service owes the equivalent guarantees was not established here.

**[Candidate explanation] The intellectual asset that survives is the incident knowledge in
the gate docstrings**, not the gates: each of the 49 states the defect, the issue number
and the rule in prose (§ 4 was written from them). It is reachable only through
`git show eacde182:<path>`.

---

## 8. The eight questions

**1. Original need.** [Historical record] Recurrent defects of one shape: the same fact
written in several places inside the governance package drifting apart (#5409, #5825,
#6006, #6496, #2977, #6388, #6741), and conventions "every caller must remember". A second
need: with many implementing sessions, rules in prose were not reliably seen
("Subagent-implemented code may not see this charter", 2026-04-06). A third, for the
boundary and surface gates: preparing `doctrine`/`charter` for extraction as wheels (#3179,
#6188).

**2. Introducing choice.** [Observed] Ratchets and the first governance gates on 2026-05-19
(`fa80fa0f96`); the generalising rule on 2026-07-01: `DIRECTIVE_043` (`required`),
Standing Order 5 and the non-vacuity recipe (concrete floor, self-mutation, allow-list).

**3. Assumptions under which it was reasonable.** [Candidate explanation] (a) The package
would stay in Core, so a gate on its internal topology protected a lasting structure;
(b) a structural check is cheaper and more reliable than review when authors are many and
do not share context; (c) a gate that passes on an empty subject is a defect of the gate,
not a sign the subject has rightly gone; (d) CI cost per gate is negligible. (d) was
withdrawn by ruling on 2026-09-30; (a) by the Charter service (repository created
2026-10-13) and the December direction; (c) was never revisited in the recipe.

**4. What enlarged or reinforced it.** [Observed] Each consolidation Mission ended with
"durability gates" (`467f517dea`: five gate files in one Mission); the relocation of
`doctrine` into `charter/offering` (#3664, late August) produced gates about its own
fallout (`no_stale_charter_path_literals`, `no_config_key_spelled_as_module_path`,
`glossary_authority_parity`); meta-gates and CI lane rules produced gates about tests
(`test_lifted_*`, `pack_skill_fixtures_seed_the_ledger`); the offering/activation split
(October) produced a second set of seam, re-export and boundary gates beside the first.
Sixteen of the 49 arrive in August and seventeen in October; distinct agent sessions per
month by commit trailer were 43, 113, 174, 109 for August–November (association only).

**5. What made it expensive to remove.** [Observed] § 6: floors that go red when the scanned
corpus shrinks; allow-lists and baselines keyed to file paths, with stale-entry failures;
a CI routing stack transcribed across five files; timing data with no prune mode; a
standing rule against deleting tests answered by a 13,787-line register; 88 surviving gate
files needing edits; 37 of 81 commits spent on agreement between assurance and code.

**6. When the need ceased.** [Observed] For the 49 gates, on 21 December, with their
subject: every record says so. [Candidate explanation] The need for *in-Core* single-authority
gates over governance vocabulary began to lapse when the responsibility was given another
home — the Charter service repository from 2026-10-13 — yet 9 of the 49 were introduced
after that date (2026-10-14 to 11-03). The wheel-extraction gates (#3179, #6188) lost their
purpose when extraction gave way to removal. Nothing in the gate rule asked for this
reassessment; that is the sense in which Historical Calcification fits. Refuted if a record
shows the October gates were weighed against the service's existence; none was found.

**7. What survived.** § 7: 82 % of gate files; the destructive-operation guard, path-listing
owner, untrusted-path containment, status and layer boundaries, all exercised by the
removal itself; four kernel tests restored; a behavioural absence check; a register that
indexes the rest; and the incident narratives in the deleted files.

**8. Alternatives.** [Proposed remediation]

- State the *guarantee, consumer and consequence* when a gate is added, not when it is
  deleted. 51 of 1,973 records carry all three, 42 of them written at the last review.
- Give every structural gate an ending condition tied to its subject ("retire with
  `src/charter/activation`"), as the Allowlist Policy now does for entries. The gate rule has
  none.
- Replace corpus-size floors with a proof that the scan walked what version control lists
  (the direction `9499290981` takes: "prove scan walks against git instead of count
  floors"), so that deletion is not a red.
- Where a parity gate is the proposed fix, record why the second copy must exist. Six of
  twenty traced responses kept it; one was forced by a layer rule.
- Derive CI routing, timings and census from one source so that removing a module is one
  edit, not "one interlocked transcription".
- Prefer assertions at a boundary a successor would also have. In the sample the removed
  behaviour tests were written against internal functions, so the knowledge had to be
  re-derived rather than carried.

---

## 9. Counterexamples and competing explanations (f)

1. **Duplicates were usually removed, not gated** (9 of 20; § 4). The simple form of the
   compensation hypothesis is wrong for the plurality.
2. **Gates answered real, filed defects**, three of them P0 and user-blocking: #2831 (an
   operator with "no exit"), #6388 (a built-in Mission Type that "cannot advance past
   `specify`"), #5409. They were not speculative.
3. **Some of the 49 asserted user-observable guarantees**: deny entries surviving upgrade;
   remedies that work; CLI JSON vocabulary. Calling the deleted gates "proxies" is false for
   these.
4. **Removed gates had caught real drift.** `286ff15b29` (2026-10-18): a vendored graph was
   "stale: contracts present, nodes missing — caught by regenerate-graph --check and fixed
   in open-packs#45". `d89b1673f9`: a shipped procedure naming a repository-internal path,
   "Caught by test_builtin_pack_provenance_ratchet".
5. **Kept gates caught real defects in day-old code during the removal** (§ 7), including a
   raw unlink of a possibly edited user file. This is the strongest evidence that structural
   gates were doing coordination work no reviewer had done.
6. **Intended boundaries are not ossification.** Four layer-boundary gates and
   `test_isolation.py` pinned a declared direction of dependency; the census and
   public-surface gates were the stated precondition for extracting the package — assurance
   built in order to move the responsibility out, which is the opposite of protecting
   retention. They became costly only because extraction turned into deletion.
7. **Coordination under concurrency.** By commit trailer, up to 18 distinct agent sessions
   committed on one day in September, and 174 distinct sessions committed during October. The charter had recorded in April that
   review rules were not seen by sub-agents. A gate is the one instruction every session
   meets. [Candidate explanation] On this reading the gates were a rational substitute for
   shared context, and their cost at retirement is the price of that substitute rather than
   evidence of misdirected assurance. This chain cannot rank the two readings: no run shows
   what defect rate the same sessions produce without the gates (Crime Scene § 13 makes the
   same limit).
8. **The governance did correct itself**: 2026-09-14, 2026-09-30 and 2026-12-13 each reduced
   the ratchet apparatus by recorded ruling, the first two before most October gates landed.
9. **Against over-reading § 6.3**: part of the upkeep class is ordinary (tests following
   changed behaviour, 7 commits), and a removal of this size would need CI and record edits
   under any regime. The ratio shows cost, not waste.

---

## 10. What could not be established

- Whether single-authority defects declined after the gates (no fix-chain attribution).
- Who designed and who approved `DIRECTIVE_043` and Standing Order 5: commit identity and
  an agent co-author trailer establish neither. Only the 30 September and 13 December
  amendments are recorded as rulings by role.
- Whether the 9 gates introduced after the Charter service repository existed were weighed
  against it.
- Whether the guarantees of `deny_list_survives_upgrade` and `remediation_effectiveness`
  are owed and tested in the Charter service (its history was not read for this chain).
- The share of the 229 surviving gates that still assert something about governance by
  another name, and whether the 88 modified files lost or kept strength.
- How the pre-squash history of Saving Grace distributed effort; only the 81 curated
  commits were visible.
- The typology rests on 43 files; the per-stratum figures are indicative.
- Commit search for "caught by" returned 89 subjects; 11 bodies were read. No rate of real
  catches per gate was computed.

---

## 11. Reproduction commands

```bash
cd /home/user/open-kitty/spec-kitty
S=/tmp/claude-0/s/180076782443/scratchpad
# sample and digests
python3 $S/t3/sample.py                    # seeded stratified sample -> t3/sample.tsv
git show eacde182:<path>                   # each sampled file (copies in t3/files/, t3/gates/)
python3 $S/t3/digest.py 45 $S/t3/files/A1.py ; python3 $S/t3/gatedigest.py 9 700
# rules
git log -S'NON-VACUOUS' --reverse --format='%cs %h %s' eacde182 -- .kittify/charter/charter.md
git log -S'add a gate only when it can start empty' --reverse --format='%cs %h %s' eacde182 -- .kittify/charter/charter.md
git log -S'shrink-only' --reverse --format='%cs %h %s' eacde182 | head
git log -S'sole door' --reverse --format='%cs %h %s' eacde182 | head
git log -S'teach the product to serve the dead usage' --reverse --format='%cs %h %s' eacde182 | head -3
git show 4d2cbddf17:src/doctrine/directives/built-in/043-close-defect-class-by-construction.directive.yaml
git show eacde182:.kittify/charter/charter.md | sed -n '200,266p;851,871p'
# coupling
git grep -l "src/charter\|charter\." eacde182 -- 'tests/architectural/*.yaml' 'tests/architectural/*.json' '.github/*.json' scripts/ci | wc -l   # 18
git grep -l -E '^\s*(from|import) charter\b' eacde182 -- 'tests/**/*.py' 'tests/*.py' | wc -l   # 837
git ls-tree -r --name-only eacde182 tests/architectural | grep -c '/test_[^/]*\.py$'            # 278 (232 at e7ad884e)
# the 81 commits
git log --reverse --format='@%h|%cs|%s' --shortstat eacde182..e7ad884e     # -> t3/sg81.txt, t3/sg81-classified.tsv
git diff -U0 eacde182 e7ad884e -- 'tests/architectural/*.py'              # floors re-pinned
git show e7ad884e:kitty-specs/core-consumes-only-01MA3P9W/research/tracer-tooling-friction.md
# register
git show e7ad884e:tests/architectural/data/removed_tests.json | python3 -c "import json,sys,collections; r=json.load(sys.stdin)['removed_tests']; print(len(r), collections.Counter(x['kind'] for x in r))"
git grep -l "removed_tests" eacde182 -- . ':!kitty-specs'                  # no census before the removal
# sessions per month
git log eacde182 --since=2026-04-01 --format='%cs|%(trailers:key=Claude-Session,valueonly,separator=%x2C)'
# issues
curl -sS https://api.github.com/repos/open-kitty/spec-kitty/issues/5409   # saved as gh/issue-N.json
```
