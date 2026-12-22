---
okf_version: "0.2"
title: "Operation Ancestral Debt, evidence: chain T2: relocation, compatibility and the reference graph"
description: "The delegate's report on the relocations of the governance packages, their compatibility layers and the reference graph's generator. Evidence, kept as returned."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, ancestral-debt, core, relocation, compatibility, drg]
related:
  - research/operation-ancestral-debt-2026-12
  - research/operation-ancestral-debt-2026-12/chains
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the
> Operation Ancestral Debt research session on the relocations, the compatibility layers and the reference graph, 22 December 2026. Its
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

# Chain T2 — relocation, compatibility and migration machinery around the doctrine/charter packages (sub-chain A) and the DRG with its "migration" machinery (sub-chain B)

Operation Ancestral Debt, chain tracer T2. Read-only. Roles, not names. Labels:
**[Observed]** (seen in a repository or the API; commit and path given),
**[Historical record]** (what a record of the time says; quoted),
**[Candidate explanation]** (inference; refutation condition stated),
**[Decision]** (with the deciding role as the record gives it),
**[Proposed remediation]** / alternative.

## 1. Scope and method

**Read.** Core `/home/user/open-kitty/spec-kitty` history up to `eacde182c8` (before removal),
`e7ad884e81` (after) and `origin/main` `fc3e52318e`; first-parent line unless said otherwise.
Records read in full or in the cited section: Core ADR `2026-08-22-2` (at `2d146b7fcf`; the file
is absent from every later tree, see C4), ADR `4.x/2026-10-06-2`, ADR `3.x/2026-07-26-1`, the
status headers of ADR `4.x/2026-10-12-2`, `4.x/2026-10-16-1`, `4.x/2026-10-03-1`,
`3.x/2026-07-18-1`, `3.x/2026-05-16-1`; Mission records `charter-code-topology-01M152G1`
(spec, research, `contracts/canonical-operator-surface-map.md`),
`drg-phase-zero-01KP2YCE` (spec), `excise-doctrine-curation-and-inline-references-01KP54J6`
(spec, first 75 lines), `doctrine-canonical-structure-remediation-01KYEYSD` (spec, first 90
lines), `drg-edge-migration-extractor-retirement-01KYFV8C` (spec, meta, status),
`layered-doctrine-org-layer-01KRNPEE` (overview). GitHub API: #3664 (PR) with 20 comments,
#3732 with 12 comments, #3770, #3818, #6006, #6188, #805, #4573, #6140 (saved under
`scratchpad/gh/`). Open Packs: commit subjects, `scripts/ci/charter_pack_doctor.py`,
`tests/ci/test_graph_edge_identity.py`, two research records. Charter service: ADR-0064 head,
ADR-0008 head, commit `fb87f5162`. Wayfinder: `architectural-coherence/a-historical-correlation.md`
sequence 5 (extended in A-Q4, not repeated), glossary § Research vocabulary.

**Not read.** The 13,344-row occurrence map of M2; the Mission records of M1 and M2b beyond
file lists; `charter-pack-cutover-01M491G6` beyond what ADR `2026-10-06-2` and #3732 quote;
the body of the 69 small "retire/remove" commits (classified by numstat and subject only);
`merge.py`, `org_pack_loader.py` and the DRG tests' bodies; the Charter service code. No test
was run. Nothing was checked out, edited or posted.

**Two lineages.** [Observed] Until 2026-09-05 the work existed on two lines, public `main` and
an "EXPERIMENTAL" line, merged by `2554bd13ad` ("merge: converge EXPERIMENTAL Spec Kitty into
public main"; parents `614c52cb38` public, `f57b06dd87` EXPERIMENTAL). The relocation commits
exist twice: `2b5335cf81` (public, first-parent) and `58105021db` (EXPERIMENTAL replay);
`4e8fc05969` and `e72f8b8a0b`; `36ca5d1b98` and `4e5fab124d`. All measurements below use the
first-parent commit unless the replay is named. Counting both would double-count one change.

## 2. Dated chronology

| Date | Commit / record | What changed | Size |
|---|---|---|---|
| 2026-02-22 | `4e6077bb75`, `e7edcdf760` | `src/specify_cli/constitution/` (12 files) and `src/doctrine/` (116 files) appear | — |
| 2026-04-04 | `623057f978` | second package `src/constitution/` created beside `src/specify_cli/constitution/` | 41k lines (baseline) |
| 2026-04-05 | `e4a1c75bac` (#390) | constitution→charter: `src/constitution`→`src/charter` (13 renames), `src/specify_cli/constitution`→`src/specify_cli/charter` (10), `tests/constitution`→`tests/charter` (15) | 327 files, +9,057/−12,617 |
| 2026-04-13 | `8fe5fa24d4` (#609) | **B**: `src/doctrine/drg/` appears, including `migration/extractor.py` (514 lines), `calibrator.py`, `id_normalizer.py` | drg 1,169 py lines |
| 2026-04-14 | `db451b8fe2` (#627) | **B**: "Phase 1 excision": curation pipeline and scalar inline reference fields removed; structured `references:` blocks stay | in-package +1,072/−2,269 |
| 2026-04-19 | `10f3f80b2e` (#683) | `src/specify_cli/charter/` deleted; one `src/charter` remains | 90 files |
| 2026-05-19 | `fa80fa0f96` | **B**: three-layer DRG (built-in, org, project); `src/specify_cli/doctrine/` added; content dirs `shipped/`→`built-in/` (201 renames); charter facades and their identity gate added | 1,289 files, +69,031/−3,644 |
| 2026-06-01 | `a067c18a14` (#1535) | `mission_step_contracts`→`missions` (17), `src/specify_cli/missions`→`src/doctrine/missions` (12) | 261 files |
| 2026-07-21 | `ce9d20e6ce` | **B**: `hand_authored_overlay.py` added (313 lines; 2,336 by 07-31) | +3,845/−457 |
| 2026-07-26 | ADR `2026-07-26-1`; `1a15bcf6c1` | **B**: Operator-accepted ADR: DRG edges are the only relationship authority; inline `references:` "pre-DRG residue to be migrated and retired"; Mission B2 created as an unspecced sketch | — |
| 2026-08-01 / 08-05 | `873832aa12`, `8462468daa` | built-in content `src/doctrine`→`packs/built-in` (276 + 193 renames) | 486 + 287 files |
| 2026-08-22 → 08-28 | ADR `2026-08-22-2`; PR #3664 (`46ad687de0`, `5dfd7d004f`) | **A**: planning Mission `retire-doctrine-term-01M0JMK9`, waves M1–M6, zero-occurrence audit at 4.0 | 59 files, +7,318 (PR comment) |
| 2026-08-29 | `c5884fd317`, `d7b3556cd3` (PR #3791) | **A**: M1 authority flip; CR-01 reader; transition guard and archive gate | 26 + 7 files |
| 2026-08-29 | `2b5335cf81` | **A**: M2 "retire the doctrine package — relocate to charter/offering"; CR-02…CR-07 | 792 files, +4,492/−3,314 |
| 2026-08-30 | `4e8fc05969` | **A**: M2b offering↔activation split | 607 files, +4,022/−3,312 |
| 2026-08-31 | `fff9003bca` (#3818) | **A**: gate against stale `src/charter/<moved>` path literals | +657 |
| 2026-09-03 | `36ca5d1b98`, `243217daf8`, `8447cd0867` (#3770) | **A**: expected-artifacts loader authority moved into charter; gate | 9 + 7 + 8 files |
| 2026-09-05 | `2554bd13ad` | convergence merge; ADR `2026-08-22-2` and the planning dossier leave the tree | 56 files, −7,638 |
| 2026-09-30 | `6bb119d0d0` | **A**: `src/doctrine.py` shim deleted in a dead-code sweep | −115 |
| 2026-10-03 | `e3dc6f8fbb` | ADR proposes a Java service strangler for charter reads and writes (accepted 10-19) | — |
| 2026-10-06 | ADR `2026-10-06-2` | **A**: [Decision] repository owner: full cutover, "no aliases, no shims" | — |
| 2026-10-09 | `6d3d4dd336`, `0f6b6a8545`, `b89f353c89`, `139499c56c`, `ec62c35de3` (#3732) | **A**: cutover; aliases removed; one upgrade migration; `tests/doctrine`→`tests/charter_offering` (325 renames); `src/specify_cli/doctrine` split three ways | 373 + 49 + 892 + 99 + 33 files |
| 2026-10-12 → 10-19 | ADR `2026-10-12-2` | external Python package plan: Accepted 10-12, Superseded 10-19 | — |
| 2026-10-14 | `bad92c8f61` (#6188) | **A**: `charter.activation.api` seam, two gates, 236-row shrink-only baseline | 19 files, +855/−12 |
| 2026-10-19 | `3f6ef61fc3` (#6451) | built-in and internal packs leave Core; fetched from Open Packs at a pin | 648 files, −53,179 |
| 2026-11-01 | `f8d1811f39` | Core's built-in pin last advances (Open Packs `a79c363`, dated 10-31) | — |
| 2026-11-05 / 11-07 | Charter ADR-0064, `fb87f5162`; Open Packs `b718609`, `b07f21f` | **B**: graph documents become the only source of relationships; Open Packs migrates | — |
| 2026-12-21 | `343afa1ac8` (Saving Grace) | governance packages, packs and tests removed | (baseline) |
| 2026-12-22 | `fe85bd4289` (#8399) | **A**: M1 transition guard retired, after the package it guarded | −420 |

## 3. Measurements

### 3.1 The August relocation (`2b5335cf81`)

[Observed] `git show -M50 --name-status 2b5335cf81`: 261 renames, all `src/doctrine/**` →
`src/charter/offering/**` (186 byte-identical, 75 with edits); 8 added; 517 modified; 6
deleted. Modified files by area: tests 349, `tests/architectural` 35, `src` 128. Whole commit
+4,492/−3,314 (net +1,178). Inside the governance source paths: +876/−959 (net −83).
Python in the moved package: 96 files, 20,872 lines before; 95 files, 20,796 lines after.

[Observed] What stopped existing: the dormant `spec-kitty-doctrine` wheel groundwork
(`src/doctrine/pyproject.toml`, `hatch_build.py`, `tests/doctrine/test_hatch_build.py`,
`tests/architectural/test_doctrine_wheel_closure.py`). [Historical record] the map calls it
"never built/published". No governance responsibility ended. The subject's first verb is
"retire"; the diff is a relocation plus six compatibility accommodations plus one new gate.

[Historical record] The record does not hide this. Spec `charter-code-topology-01M152G1`:
"This is an architectural refactor, not a term flip", and the retired thing is a token:
"wave M2 of `retire-doctrine-term`". The ambiguity is in the commit subject only.

### 3.2 Compatibility accommodations: lifetime, consumer, removal condition

| # | Accommodation | Introduced | What it protected | External consumer evidenced? | Removal condition recorded | Actually removed | Pinned by | At `e7ad884e` |
|---|---|---|---|---|---|---|---|---|
| CR-01 | `governance.doctrine`→`governance.charter` reader, read-both, warn once | `c5884fd317` 08-29 | project `charter.yaml` in consumer repositories | none cited | ADR 08-22-2: "M1, remove M6" at 4.0 | 10-09 `6d3d4dd336`: replaced by refusal + migration | not counted | gone |
| CR-02 | hidden deprecated `spec-kitty doctrine` CLI group | `2b5335cf81` 08-29 | operators, saved prompts, skills | none cited | same | 10-09 "(no alias)" | 2 tests (`test_doctrine_charter_cr02_compat.py`, 116 lines) | two absence gates survive (below) |
| CR-03 | tracker `doctrine` / `--doctrine-mode` → `ownership` | same | tracker config; hosted payload ("Machine payload = downstream contract") | named, not evidenced | same | 10-09 (`git log -S doctrine_mode -- src`) | 2 named tests | gone |
| CR-04 | config `doctrine.org.packs` → `charter_packs.org.packs` (third shape over the older `organisation_packs`) | same | `.kittify/config.yaml` | **Core's own repository**: #4573 records the warning "on every invocation in the spec-kitty repo itself" | same | 10-09 | 6 tests (135 lines) | gone |
| CR-05 | URN `doctrine:<kind>:<id>` → `charter:` | same | event-log records; a fixture in the events package | "durable event-log contract" named | same | 10-09 in `src` | 2 named tests in 2 files | 5 test files still spell it |
| CR-06 | `src/doctrine.py` PEP 562 `__getattr__` shim, force-included in the wheel | same | "pre-existing external/legacy callers" (docstring) | **none**: the sweep report found "0 `import doctrine` / `from doctrine import` hits in src, tests or scripts" | shim registry: `removal_target_release: "3.3.0"`, `tracker_issue: "#805"` | 09-30 `6bb119d0d0` (32 days) | no test of the names the spec lists exists | gone |
| CR-07 | `.kittify/doctrine` dual-root reader, `src/kernel/doctrine_root.py` | same | project overlay directory | none cited | "M3 performs the actual on-disk data move" | 10-09 | 6 tests (96 lines) | gone |
| — | one `xfail` (`tests/charter/test_interview_mapping_mission_alias.py`) | 08-29 | deferred to M2b | — | "deferred to M2b" | 08-30 `4e8fc05969` | — | gone |
| — | charter facades (`charter.X` re-exporting the offer side) and identity gate | `fa80fa0f96` 05-19 | `specify_cli` importers | internal only | none found | 12-21 | `test_charter_facades_reexport_{doctrine→offering}.py` | gone |
| — | `charter.activation.api` + 236-row baseline + 2 gates | `bad92c8f61` 10-14 | a planned external package | internal only | "Drain an entry by routing the consumer through charter.activation.api" | 12-21 at 227 rows | 255 + 461 lines | gone |
| — | M1 shrink-only transition guard | `d7b3556cd3` 08-29 | the M1–M5 transition | — | ADR: "M6 deletes every reservation control" | 12-22 `fe85bd4289` | 442 lines | **present** |
| — | cutover migration `m_4_0_0rc6_charter_pack_cutover` + 4 helpers | `6d3d4dd336` 10-09 | un-upgraded projects | — | "rewritten once, not shimmed" | 12-21 | 2,279 src lines; 117 + 108 test functions; 55 fixtures | fixtures remain |

Supporting observations.

- [Observed] CR-06's recorded removal release, 3.3.0, was never cut: tags run `v3.2.7`
  (2026-09-10) → `v4.0.0rc1` (2026-09-13); `git tag -l 'v3.3*'` is empty. Its `tracker_issue`
  "#805" on the public tracker is an unrelated dev-tooling issue closed 2026-04-28
  (`gh/issues_805.json`). So the removal condition named a release and an issue that could
  not trigger it. The shim went because a dead-code review found no caller.
- [Observed] Five of the test names the M2 spec lists as its independent tests have no
  definition at `2b5335cf81` or `v4.0.0rc1` (`test_doctrine_import_shim_warns`,
  `test_charter_api_is_canonical_surface`, `test_org_pack_config_doctrine_key_warns`,
  `test_topology_map_set_equality_and_closure`, `test_cli_route_map_set_equal_and_canonical`).
  Equivalent tests under other names were not searched for.
- [Observed] CR-07 put a governance directory alias into `kernel` "because both
  `charter.synthesizer.*` … and `specify_cli.doctrine_synthesizer.apply` … need to resolve the
  same project-local root" (`src/kernel/doctrine_root.py` docstring at `2b5335cf81`).
- [Historical record] ADR `2026-10-06-2`: "Earlier renames left compatibility layers with no
  end date. The `spec-kitty doctrine` group, the `doctrine.*` config keys and the
  `.kittify/doctrine/` read root each warn once and keep working, with no removal milestone,
  so in practice they are permanent." The same ADR: "ADR `2026-08-22-2` … is not in the
  repository."
- [Observed] Both statements are true of the tree at the time. The removal milestone (M6 at
  4.0) was recorded in ADR `2026-08-22-2`, and `git diff --name-status 614c52cb38 2554bd13ad`
  shows that ADR and the 55-file planning dossier deleted by the convergence merge eight days
  after they landed. The M1, M2 and M2b Mission records survived (present on both lines).
- [Observed] After the cutover, what guards the removed names is itself machinery that
  outlived the code: `test_retired_charter_vocabulary.py` (471 lines, added 10-09),
  `test_no_deprecated_doctrine_command_in_guidance.py` (191), `test_lifted_cli_doctrine_retirement.py`
  (69; it also keeps the April `curate` / `promote` commands unknown) are all present at
  `fc3e52318e`. `tests/fixtures/charter_pack_cutover/` (55 files, 314 KB) is present at
  `fc3e52318e`; a grep of `src tests scripts .github` for its directory and file names finds
  only the removed-tests ledger. `test_charter_no_specify_cli_import.py` is byte-identical
  across the removal and scans `_SRC / "charter"`, which has 0 files at `e7ad884e`; not run.
- [Historical record] #6140 (2026-10-13): four days after it landed, the vocabulary gate was
  red on `main` because the changelog line announcing that the command group "is gone"
  contained the retired name.

### 3.3 The programme's own measure

[Observed] The ADR's audit metric reproduces exactly: `git grep -a -i -o doctrine 2621a56d06`
with the four exclusion roots gives 48,245, the figure the PR records. The same command gives
42,407 at `eacde182c8` and 38,506 at `e7ad884e81`; token-bearing pathnames 719 → 113 → 95
(719 also reproduces). In `src/` alone: 1,186 at `eacde182c8`, 157 at `e7ad884e81`. The mandated terminal
entrypoint `scripts/audit_retired_term_zero.py` has no history. Waves M3–M6 have no Mission
directory under those names. The "zero at the 4.0 boundary" contract was never run.

### 3.4 Commits worded as retirement

Command: first-parent commits to `eacde182c8` touching the governance source paths whose
**subject** matches `retir|excis|remov|delet|prune|drop ` (90 commits; the brief's
message-body grep gives 126). Classified by numstat inside those paths (`-M50`).

| Class | Rule | Count |
|---|---|---|
| Relocation | ≥ 20 renames | 1 |
| Net removal | deletions − additions ≥ 100 lines | 8 |
| Replacement that grew the package | ≥ 100 changed lines, additions ≥ deletions | 7 |
| Mixed | ≥ 100 changed lines, deletions > additions by < 100 | 5 |
| Small | < 100 changed lines in the packages | 69 |

- Relocation: `2b5335cf81`.
- Net removal: `d59eab230b` (clarify slash command, −390), `db451b8fe2` (curation and scalar
  inline refs, +1,072/−2,269), `a04b6b85be` (stray files, −211), `2aff71e970` (dead
  `charter.generator` and `extractor`, −654), `95c5b925a6` (RTK toolguide content, −140),
  `3d5c85d09c` (dashboard; another subsystem, −210 here), `28206fc4b1` (dead parser and
  template resolver, −468), `619b756d56` (pack residue with no caller, −274).
- Replacement that grew: `ec843dd7f8` (+417/−124), `96e225d076` (+137/−55), `867a414a94`
  ("retire template_set field", +1,743/−89), `ce9d20e6ce` ("retire opposed_by", +952/−293),
  `e2a189d9e5` (+140/−130), `fd11449ac3` (+137/−109), `3088b6065a` (+280/−176).
- Mixed: `bce473bbc6` ("remove Anthropic SDK … synthesis is the harness's job", +151/−196),
  `a5da01ddd6` (standalone governance verbs), `11db4480ed`, `2f4659c2b5`, `05ffa37d56`.

Reading by subject, the commits that end a governance **responsibility or capability** are
four: `db451b8fe2`, `bce473bbc6`, `a5da01ddd6` and `0189965d78` ("remove the charter sync
no-op compatibility command", in the small class). Three more remove code a review found
dead. [Candidate explanation] A count of "retirements" taken from commit subjects for these
packages would overstate responsibility retirement by roughly an order of magnitude; it would
be refuted by reading the 69 small diffs and finding capability removals among them.

### 3.5 Physical moves, February to December

| # | Date | Move | Renames | Other files modified | Shims / gates added |
|---|---|---|---|---|---|
| 1 | 04-05 | constitution → charter, two packages | 32 src, 20 tests | 79 src, 25 tests | migration `m_3_1_1_charter_rename` (named in the April spec) |
| 2 | 04-19 | duplicate `src/specify_cli/charter` removed | 0 (7 deleted) | 25 | — |
| 3 | 05-19 | content dirs `shipped/` → `built-in/` | 201 | (inside a 1,289-file commit) | facades + identity gate + runtime boundary gate |
| 4 | 06-01 | step contracts and missions into `src/doctrine/missions` | 29 | — | — |
| 5 | 08-01, 08-05 | built-in content → `packs/built-in` | 469 | 97 src, 145 tests, 16 arch | 5 gate files added |
| 6 | 08-29 | `src/doctrine` → `src/charter/offering` | 261 | 128 src, 349 tests, 35 arch | CR-02…07, 1 gate, 1 xfail |
| 7 | 08-30 | `src/charter/*` → `src/charter/activation` | 102 | 120 src, 333 tests, 25 arch | 1 gate the next day (#3818) |
| 8 | 09-03 | expected-artifacts loader → charter | 0 | 3 src, 4 tests | 1 shim, 1 gate, 1 ADR |
| 9 | 10-09 | `src/specify_cli/doctrine` split three ways; `tests/doctrine` → `tests/charter_offering` | 49 src, 369 tests | 279 src, 321 tests, 63 arch | migration, 3 gates; aliases removed |
| 10 | 10-14 | entry-point seams (no file moves) | 0 | 12 src | 1 seam module, 2 gates, 236-row baseline |
| 11 | 10-19 | `packs/built-in` → Open Packs | 0 (577 deleted) | 52 | pin lockfile, digest check |

[Observed] One file's path history: `sync.py` was added at `src/specify_cli/constitution/`
(02-22), was at `src/constitution/` (04-04), `src/charter/` (04-05) and
`src/charter/activation/` (08-30), and was deleted on 12-21 (`git log --follow -M40`).

[Observed] Churn in the governance path set (source, tests and `packs/built-in`; first-parent,
2026-01-01 to `eacde182c8`; 1,412 commits). Lines added plus deleted, counted twice: with
rename detection (`-M50`) and with `--no-renames`.

| | with `-M50` | `--no-renames` | difference | share of raw churn that is untouched relocation |
|---|---|---|---|---|
| Python | 390,857 | 644,543 | 253,686 (≈126,843 lines moved untouched) | 39% |
| Other files | 219,785 | 385,085 | 165,300 (≈82,650 lines) | 43% |

By month (Python, lines moved untouched): April 8,332; August 52,203; October 65,380; every
other month under 1,000. For scale: `src/charter` held 77,154 Python lines in 248 files at
`eacde182c8`; `tests/charter` + `tests/charter_offering` held 150,509. Besides the untouched
lines, the seven relocation commits (rows 1, 5, 6, 7, 9) changed 37,349 Python lines in these
paths with rename detection on; that figure includes new work in the same commits (the 10-09
acceptance suite and migration), so it is an upper bound on rewrite cost, not a measure of it.

[Observed] The package did not shrink after its "retirement": `src/doctrine` + `src/charter`
held 54,130 Python lines on 2026-08-28; `src/charter` held 54,776 after M2b and 77,154 on
2026-12-20 (about 7,600 of the growth is `src/specify_cli/doctrine` absorbed on 10-09, per
ruling OD-9 in #3732).

## 4. Sub-chain A — the eight questions

**A-Q1. Need.** [Historical record] Two needs are recorded, by different parties, a few days
apart. ADR `2026-08-22-2` (Operator as decider): two words for one layer "is not a distinction
users need, it leaks into CLI, config, skills, profiles, docs and code topology, and it
contradicts the single-canonical-authority principle". #3732 (opened 2026-08-25 after a
standup announcement; body rewritten 2026-09-27): "'doctrine' reads badly to an
Anglo-American audience, and military vocabulary is a real problem for words that install
into a customer's own infrastructure." A maintainer identity recorded on 2026-08-28 that the
two "are on colliding axes": "token extinction" against "product rebrand".
[Decision] Product owners, relayed by a maintainer identity on #3732, 2026-08-28: "product
*and* code both rename."

**A-Q2. Choice that introduced the machinery.** [Historical record] ADR option B over option
A ("Rename user-facing language only … Pros: small diff. Cons: leaves `src/doctrine/`, IDs,
config keys and docs as a second authority") and over option C ("Hard break now … breaks
installed projects and external consumers with no migration"). Option B's completion test is
a count: "zero case-insensitive content occurrences and zero matching tracked pathnames in
current `HEAD`". [Observed] That choice is what turned a customer-facing wording need into a
261-file package move, an occurrence map of 13,344 rows, six alias layers and a transition
guard. [Decision] The two-module split was added at review "per operator" (#3664 comment,
2026-08-23).

**A-Q3. Assumptions under which it was reasonable.** [Historical record] (a) The offer and
activation layers were to stay in Core as Python: the same month's wheel ADR (`2026-08-02-1`)
judged `src/charter` "extractable in principle". (b) A 3.x deprecation window would exist
before a hard 4.0 boundary ("Bounded compatibility: a 3.x warning window"). (c) Installed
projects and external importers existed and must not break. [Observed] (b) did not hold: the
first 4.0 release candidate was tagged 15 days after M2, and no 3.3 was cut. (c) was evidenced
for persisted project state (config keys, directory, event URNs) and not for Python importers.
[Candidate explanation] Under (a)–(c) aliases with a registered end were a defensible
transitional arrangement; refuted if a record shows the 4.0 date was already fixed on 08-22.

**A-Q4. What enlarged, duplicated or protected it.** [Observed] In order: M2b the next day
(102 renames, 480 modified files); a gate for the stragglers the two moves left (#3818:
"That tax was paid on #3800, #3806, and #3807"); at least nine first-parent follow-up
commits in ten days re-pointing moved paths (`e8a663da17`, `12cb70f3d6`, `35983f3267`,
`8fc118ffeb`, `2ba5e6d536`, `d79e93942d` "retarget mypy from the relocated src/doctrine to
the src/doctrine.py shim", `fe41936f12`, `a953051ccc`, `d2ab774ad5`); the loader relocation
with its own shim, gate and ADR; the October cutover; the seams.
[Observed] Extension of Wayfinder's "five plans for one move" (sequence 5 of
`a-historical-correlation.md`): the code record shows which plan each structure served and
what each plan left. `charter.offering.api` and the public-surface gate (`5d2a748c2f`,
2026-08-11) served the wheel plan. `charter.activation.api`, its two gates and the 236-row
baseline (`bad92c8f61`, 2026-10-14) served the external-Python-package plan: #6188 calls
itself "the GA-gating in-tree precondition for the charter repository extraction". That
plan's ADR (`2026-10-12-2`) carries "Superseded (2026-10-19, operator ruling) … nothing
Python moves", five days after the seam landed. The baseline then drained from 236 to 227
rows in ten weeks (13 further commits touch it or its gate, 6 of them on the landing day)
until deletion. At `eacde182c8` no file outside `src/charter` imports
`charter.offering.api`; 27 import `charter.activation.api`; 310 import lines outside the
package still name an activation module other than the seam.
[Observed] The cutover (10-09) and the seams (10-14) both landed between the proposal of a
Java service strangler (10-03) and its acceptance (10-19).

**A-Q5. What made it expensive to change or remove.** [Observed] (i) Each move rewrote
several hundred test files (349, 333, 321 modified; 369 renamed) and 25–63 architectural
gate files, because gates and tests name module paths as strings (#3818: "(path, line)
tuples in `tests/architectural/`, mock-target strings … markdown doc links"). This fits
**incidental-verification rigidity (CG-MEC-017)** and, for the path-literal allowlists,
**structural ossification**: the verification pinned where code lived. (ii) A rule in the M2
spec: "Architectural baselines/allowlists … **retargeted, never deleted** (retiring a token
must not silently drop a gate)", so each move carried every gate with it. (iii) Each removal
left an absence gate (three survive on `main`). (iv) The record that held the removal
conditions was lost at the convergence merge, so the October decision had to restate the
vocabulary "in full rather than amending it".

**A-Q6. When the need disappeared or moved.** [Observed] The customer-facing naming need was
met on 2026-10-09 and did not disappear. The need for a *layout* of the Python package ended
in steps: 2026-10-19 (operator ruling: "the Python charter stays in core until it is
retired"), and the Architect's direction of 2026-12-18 that led to deletion (relayed in
Wayfinder; not re-read here). The alias layers' need ended on 10-09 by decision. [Candidate
explanation] The M1 transition guard lost its purpose when M6 was dropped (no later than
10-06) and stayed 11 more weeks: **vestigial complexity** fits that guard. **Transitional complexity** fits
CR-01…CR-07 as designed; they became open-ended only when their end condition left the tree.

**A-Q7. What survived.** [Observed] The vocabulary decision (Charter Pack, activation preset,
active charter) is in use in Open Packs (`docs/guides/author-a-charter-pack.md`,
`packs/built-in/presets`); the Charter service was not checked. The property that the
governance package imported only `kernel` survived every move (gate
`test_charter_no_specify_cli_import.py`, added 2026-08-03) and is what Wayfinder's records
credit for a clean deletion. The October ruling's method survived as practice: "Persisted
project state is rewritten once, not shimmed"; Wayfinder records #8086 generalising it. The
archive-preservation gate born in M1 (`test_archive_root_byte_identical.py`, 124 lines on
08-29, 1,699 at `fc3e52318e`) outlived the programme. Crime Scene credits "the archive-freeze gate" with catching a real
cross-Mission write (#7887); that it is this file was not verified.

**A-Q8. Alternatives.** [Proposed remediation] (1) ADR option A plus a rename of persisted
names by one upgrade migration: the October ruling reached this shape in six weeks, after two
package moves it did not need. (2) Decide the home of the code before moving it: the wheel
question (08-02), the term question (08-22) and the service question (10-03) were each
answered by a move or a seam inside one quarter. (3) Record an alias's end as a condition a
tool reads at release time, not as a release number in a registry or a wave in a plan.
(4) Keep the governing ADR in the tree whose behaviour it governs across a repository
convergence. (5) Let a gate that names module paths resolve them from the import system, so a
move does not need a second gate to catch its own stragglers. None of these is intended
architecture; Wayfinder decides that.

## 5. Sub-chain B — the DRG and its "migration" machinery

### 5.1 Facts

[Historical record] Purpose, `drg-phase-zero-01KP2YCE/spec.md` (2026-04): governance context
"depends on implicit inline references scattered across doctrine artifact YAML files
(`tactic_refs`, `directive_refs`, `references`, `opposed_by`) and action index files … not
queryable as a graph, not independently testable, and not calibrated per action." Phase 0
"introduces the Doctrine Reference Graph (DRG) as an explicit, validated, queryable graph
model that replaces the implicit reference web. It ships alongside the existing inline
references --- Phase 1 deletes the inline references after Phase 0 proves parity."

[Historical record] The migration was specified as one-off. Commit `8fe5fa24d4` message:
"graph.yaml lifecycle clarified: bootstrap-then-authoritative. Migration generates it in
Phase 0 … Post-Phase 0 it becomes the authoritative source for governance wiring." Spec
scenario 3: "Post-Phase-0, `graph.yaml` becomes the authoritative source and can be edited
directly." The April excision spec: "no fallback, no backwards compatibility, just excise
it"; goal "the only source of truth for doctrine relationships is `src/doctrine/graph.yaml`".

[Observed] The excision removed the scalar fields only. Built-in YAML files with a top-level
`tactic_refs:` went 17 → 0 across 2026-04-14; files with a top-level `references:` block went
53 → 47 and then grew: 77 (04-30), 88 (05-31), 116 (06-30), 139 (07-31), 151 in
`packs/built-in` (10-18). The extractor that reads them grew with them: 514 lines (04-13),
889 (06-30), 1,447 (07-31), 1,941 (08-28), 2,166 (11-30). Commits per month on
`drg/migration` source: 2, 5, 5, 23, 15, 11, 3, 1 (April to November).

[Historical record] Core named the result itself. ADR `2026-07-26-1` (Accepted; decider the
Operator): the doctrine layer "has **two authorities for one concept**"; "every fragment is
stamped `generated_by: drg-migration-v1`, and `drg/migration/extractor.py` *derives* edges by
walking the inline `references:` blocks … supplemented by `drg/migration/hand_authored_overlay.py`
for edges that have no inline source. So the inline blocks remain the de-facto authoring
surface for most of the graph, and the graph is largely a **build output** of the surface it
was meant to replace." It lists four consequences "observed empirically", among them a
hand-copied kind enum that had drifted in four schemas and a printed migration hint naming a
file that no longer existed, repeated at 18 sites.

[Observed] `hand_authored_overlay.py` (added 2026-07-21, five days before that ADR) holds 122
`DRGEdge(` and 13 `DRGNode(` entries in 2,223 lines of Python. [Historical record] Its
docstring: content hand-authored in the YAML fragments would be dropped by a regeneration,
so the registry repeats it "so a pure extractor regeneration never silently regresses";
"Growing this list is a deliberate, reviewed edit". The same content therefore existed in a
YAML fragment, in Python, and in tests comparing the two.

[Observed] The decided remedy did not run in Core. Mission B2
(`drg-edge-migration-extractor-retirement-01KYFV8C`; "Make all 774 DRG edges authored, and
retire every mechanism that re-derives them"; "Absorb and **delete** both Python edge
registries and the calibrator") has `event_count: 0` and no work packages at `eacde182c8`.
Its spec says "⏸ NOT YET SPECCED — deliberately", on Operator guidance of 2026-07-26 to spec
missions one at a time, with an estimate of "11–14 agent-days, ~365–390 files". After that
date the migration package took 42 more first-parent source commits, including content wiring done by
editing Python (`3e76ae2822` … `43096c4408`, "feat(#3063/family-A…E)", 2026-07-29) and
complexity and duplicate-literal refactors under a byte-identical golden lock (`b0292bae9b`,
`63d20dd48a`, 2026-08-11; `test_doctrine_regenerate_graph_roundtrip.py`).

[Observed] The remedy ran elsewhere. Charter service ADR-0064 ("Relationships are authored
only in a pack's graph documents"; operator ruling of 2026-11-05) and `fb87f5162`
(2026-11-06); Open Packs `b718609` (2026-11-05, "move artifact reference fields into the
graph documents") and `b07f21f` (2026-11-07, "complete the graph-only migration against
charter fb87f51"). Open Packs files with a top-level `references:`: 191 on 2026-11-01, 0 from
2026-11-09. [Historical record] Open Packs research, 2026-11-20: "hand-edit the graph files
(no generator exists; the `generated_by: drg-migration-v1` headers are frozen labels)".

[Observed] When the migration last had work. In Core's tree the built-in content left on
2026-10-19. From then Core's CI job "built-in / DRG regenerate-graph --check" ran the
extractor and overlay against a fetched snapshot. The pin last moved on 2026-11-01 to Open
Packs `a79c363` (dated 10-31; not reachable from any ref in the local Open Packs clone),
which still holds 151 `references:` files. The extractor's last source commit is 2026-11-03.
So for the seven weeks to removal the freshness check compared an unchanged generator with an
unchanged snapshot, while the content's own repository had dropped the source format on
11-07.

[Observed] "Migration" was also a runtime dependency. At `eacde182c8`, outside the package:
`charter.activation` (`activation_ledger`, `identity_index`, `resolver`, `pack_context`,
`project_registration`, `synthesizer/project_drg`), `charter.offering` (`directives/repository`,
`agent_profiles/operating_procedures`, `packs/pack_validator`, `packs/pack_assembler`,
`drg/org_governance`, `drg/project_scan`) and `charter.drg` import
`drg.migration.id_normalizer` (URN and directive-id normalisation) or extractor internals,
three of them private names (`_GOVERNANCE_PROFILE_SCOPE_FIELDS`,
`_project_profile_reference_edges`, `_discover_built_in_nodes_in_dir`). `project_scan.py`
derives project-tier edges at run time through the extractor's helper. The CLI door is
`spec-kitty charter pack regenerate-graph`. 38 test files import the migration package.

[Observed] Runtime consumers of the DRG at `eacde182c8`: 84 source files outside the drg
package import `charter.offering.drg` or `charter.drg` (31 in `charter.activation`, 18 under
`specify_cli/cli`, 2 in `runtime/next` for prompt building, doctor, lint, preflight, dispatch
(`invocation/empty_charter.py`), mission loader, step-contract executor, review gate bindings,
tool-surface providers, 4 upgrade migrations, 2 in `glossary`). 237 test files import it;
`tests/charter_offering/drg/` holds 51 files and 15,640 lines, of which the four migration
test files hold 3,632 lines and 131 test functions.

[Observed] What replaced it in Core: `src/specify_cli/core/governance_provider.py` (371
lines), `core/charter_provider.py` (498) and `cli/commands/charter.py` (104) at `e7ad884e81`.
[Historical record] `governance_provider.py`: "Core holds no copy of the activation and no
fallback resolver".

### 5.2 The eight questions

**B-Q1. Need.** [Historical record] As quoted: relationships between governance artefacts
that can be queried, validated ("no dangling references, no unknown relation types, no
malformed URNs") and sized per action; and, for the three-layer step, organisations that
"must either fork the CLI to embed their governance standards, or repeat the same
configuration in every project" (`layered-doctrine-org-layer-01KRNPEE`). Neither record cites
an adopter outside the maintainers; whether one existed was not established.

**B-Q2. Introducing choice.** [Observed] A graph file produced by an extractor from the
existing inline fields, to be compared against the legacy context builder for parity
(`8fe5fa24d4`), with the generator kept as the way to rebuild the file. [Historical record]
The phase was designed so that the fix for a calibration failure "is adjusting the migration
calibrator inputs or the action index files and regenerating `graph.yaml`".

**B-Q3. Assumptions.** [Candidate explanation] The choice was sound while (a) the inline
fields were about to be deleted and (b) the graph would then be edited directly. A parity
oracle is a legitimate use of a one-off generator. The assumption that failed is (a): only
the scalar fields went. This reading is refuted if a record shows the structured
`references:` block was kept deliberately in April; ADR `2026-07-26-1` calls its survival
"the residue this ADR addresses", which suggests it was not.

**B-Q4. What enlarged it.** [Observed] New node kinds and relations were added by extending
the extractor (mission types, step contracts, templates, assets, glossary packs, skills,
governance-profile scope: the function list at `eacde182c8` has `extract_mission_type_edges`,
`extract_governance_profile_scope_edges`, `extract_template_instantiation_edges`,
`_emit_skill_nodes`, `_emit_glossary_pack_nodes`); sharding into per-kind fragments (#2680);
relations the inline shape cannot express, which produced the overlay; the org and project
tiers, which produced `merge.py` (1,486 lines), `org_pack_loader.py` (1,140),
`override_policy.py` (657) and a second, run-time use of the extractor's helpers; a writer
registry with two completeness gates because four sites serialised the graph independently
(`src/specify_cli/drg_writers/registry.py` docstring). The package went from 1,169 Python
lines (04-13) to 11,085 (11-30).

**B-Q5. What made it expensive.** [Observed] Byte-identical freshness checks in CI and in an
architectural test; golden counts; shipped-graph equality canaries in five test files that
"must merge this overlay into its 'expected' side"; the fragment header `generated_by`;
private-name imports from the activation layer; and the estimate attached to the remedy
itself (365–390 files). [Historical record] B2's own notes show the assurance problem: "The
overlay merge overwrites on `(source, target, relation)`, so a half-done migration passes a
diff-style proof", and "a byte proof would pressure the migrator into deleting authored
content to pass". **Competing semantic authorities (CG-MEC-001)** fits closely: two holders
of one meaning, with parity checks enforcing the duplication. **Content Duplication as
Capability Compensation (CG-PAT-011)** fits the overlay: content copied into Python because
the generator could not compose hand-authored edges. **Assurance debt** fits the freshness
gate in its last seven weeks. **Repair of a superseded responsibility (CG-MEC-005)** fits
only partly: the August refactors improved a mechanism an accepted ADR had marked for
retirement, but no record shows a blocker framing them; say "investment in the incumbent",
not CG-MEC-005.

**B-Q6. When the need moved.** [Observed] The need for a *generator* was to end at Phase 1
(2026-04-14) by its own specification, and was declared residue by decision on 2026-07-26.
The need for a *graph with reference integrity* never ended; it moved to the Charter service
and Open Packs between 2026-10-19 and 2026-11-07.

**B-Q7. What survived.** [Observed] The model: typed, validated edges between artefacts as
the only relationship authority (Charter ADR-0064, ADR-0025, ADR-0027); the acronym; the
per-kind `*.graph.yaml` and `drg/fragment.yaml` documents, now authored; the integrity checks,
now in the provider (`pack-doctor`: PACK, CLOSURE, REFERENCES, RELATIONS, ROUND_TRIP, per
`open-packs/scripts/ci/charter_pack_doctor.py`) with non-vacuity fixtures; the rule "one edge
per unordered component pair" (`open-packs/tests/ci/test_graph_edge_identity.py`). The
analysis in ADR `2026-07-26-1` and B2's carried constraints (for example "Never sweep
`directive-references` (68) … it is the seed set for the entire charter governance closure")
are knowledge worth keeping; whether the Charter service migration used them was not checked.

**B-Q8. Alternatives.** [Proposed remediation] (1) Delete the generator in the change that
makes its output authoritative; a generator kept "for regeneration" keeps its input alive.
(2) Where a format is being replaced, remove the whole format, not the fields that happened
to be named: the April excision listed three scalar fields and left the general one.
(3) When hand-authored content meets a generator, stop generating; do not teach the
generator to remember the hand-authored content. (4) Keep general-purpose functions (URN
normalisation) out of a package named for a transition, so the transition can end.
(5) Treat a remedy estimated at hundreds of files as a signal to move the authority, which
is what happened when the content and the resolver left Core.

## 6. Counterexamples and competing explanations

1. **The graph was a genuine need and its guarantee was kept.** [Observed] Dangling
   references between directives, tactics and procedures are a real failure class; the Charter
   service and Open Packs carry the same guarantee today with five named checks and failing
   fixtures. The DRG is not an example of machinery without purpose. What was liability was
   the generator and its overlay, about 4,500 of 11,085 lines, plus their tests.
2. **The relocation programme was planned with unusual care and bounded several things
   correctly.** [Observed] The xfail lasted one day. The dormant wheel was deleted, not
   carried. The CR-06 shim was registered with a removal release and went in 32 days. The
   offer↛activate import rule was kept across the move by a new gate, planned as step S1
   before the first `git mv`. [Historical record] The pre-merge review of the plan found gaps
   in it, and they were folded before merge.
3. **Aliases protected real persisted state.** [Observed] Config keys, a project directory and
   event-log URNs live in users' repositories; option C would have broken them, and the
   October cutover still needed a 943-line migration with 225 test functions. Preserving
   readers for six weeks was defensible. The one alias with no evidenced consumer was the
   Python import shim.
4. **Removal conditions were recorded.** [Observed] ADR `2026-08-22-2` names an owner and a
   removal wave for every alias. The October statement that they had "no removal milestone"
   describes a tree from which that ADR had been removed by a repository convergence, not a
   failure to plan.
5. **A human ruling reversed the alias approach quickly.** [Decision] The repository owner,
   2026-10-06, 38 days after M2: "The old names are removed, not deprecated"; "Removes four
   permanent compatibility layers instead of adding more." This is retirement by decision,
   consistent with Wayfinder's stream C finding that removal follows rulings.
6. **Some moves were responsibility transfers, not churn.** [Observed] Rows 5 and 11 of § 3.5
   moved content toward and then into its own repository, which Wayfinder records as a
   counterexample to accumulation. Counting them with the package renames overstates
   "moving without changing".
7. **Competing explanations for the number of moves.** [Candidate explanation] (a) Changing
   direction by the human authority, as Wayfinder's sequence 5 already suggests: wheel (08-02),
   term (08-22), service (10-03), external package (10-12), service wins (10-19). (b) A
   product-vocabulary need that arrived mid-programme (08-25). (c) Two lines of development
   converging on 09-05. (d) Speed: plan merged 08-28, three waves landed by 08-30. Each fits
   some rows; none was tested against the others. No record read here shows an agent choosing
   to move code on its own judgement; every move traces to an ADR, an issue ruling or a
   Mission.
8. **Where the vocabulary does not fit.** The Configurable Monolith (CG-PAT-012), inverted
   assurance (CG-PAT-013), methodological entanglement (CG-MEC-002) and capability attrition
   through migration (CG-MEC-018) were not found in this chain on the evidence read. Historical
   Calcification fits the M1 guard and the surviving absence gates; it does not fit the alias
   layers, which were reassessed and removed within six weeks.

## 7. What could not be established

- Whether any party outside the maintainers imported `doctrine`, ran `spec-kitty doctrine`
  from saved prompts, or shipped an org pack. No telemetry; #4573 shows only Core's own
  repository as a consumer of one alias. Absence of reports is not absence of use.
- Why the convergence merge kept the EXPERIMENTAL tree without the ADR and dossier; the merge
  message says only "Preserve the exact EXPERIMENTAL tree".
- Who chose the word "retire" in the M2 subject, and whether any record later counted that
  commit as a retirement.
- How many tests pinned CR-01, CR-03 and CR-05 exactly (counted by named tests only).
- Whether the surviving gates named in § 3.2 pass, skip or are vacuous at `fc3e52318e`;
  nothing was run.
- Whether Open Packs or another consumer used Core's `regenerate-graph --pack-root` after
  2026-10-19; the Open Packs record of 11-14 says it "targets core's `packs/built-in/`".
- Whether the Charter service's graph-only migration reused Core's B2 analysis.
- The cost in review and CI time of each move; only file and line counts were measured.
- Rename detection at 50% similarity under-counts moves that also rewrote more than half a
  file and cannot see a move split across commits; the 39% figure is a lower bound on
  relocation and says nothing about value.

## 8. Reproduction commands

```
cd /home/user/open-kitty/spec-kitty
# the move
git show -M50 --name-status --format= 2b5335cf81 | awk -F'\t' '{print substr($1,1,1)}' | sort | uniq -c
git show -M50 --shortstat --format= 2b5335cf81
# two lineages
git log -1 --format='%H %P' 2554bd13ad
git diff --name-status 614c52cb38 2554bd13ad -- kitty-specs/retire-doctrine-term-01M0JMK9 docs/adr/3.x/2026-08-22-2-*
# accommodations: life of a file
git log --first-parent --full-history --diff-filter=AD --name-status --format='%cs %h %s' eacde182c8 -- src/doctrine.py src/kernel/doctrine_root.py
git show 6bb119d0d0^:docs/migrations/shim-registry.yaml ; git tag -l 'v3.3*'
git log --first-parent --format='%cs %h %s' -S'doctrine_mode' eacde182c8 -- src
# the programme's audit metric
git grep -a -i -o doctrine <rev> -- . ':!kitty-specs' ':!kitty-ops' ':!.kittify/missions' ':!.kittify/migrations/mission-state/quarantine' | wc -l   # 2621a56d06, eacde182c8, e7ad884e81
# retirement-worded commits (P = governance source paths)
P="src/doctrine src/charter src/specify_cli/charter src/specify_cli/doctrine src/specify_cli/constitution src/specify_cli/doctrine_synthesizer src/specify_cli/charter_runtime src/constitution"
git log --first-parent --format='%h %cs %s' eacde182c8 -- $P | grep -i -E '^[0-9a-f]+ [0-9-]+ .*(retir|excis|remov|delet|prune|drop )'
# churn with and without rename detection (aggregator: scratchpad/t2_agg.py)
Q="$P src/specify_cli/charter_packs src/specify_cli/charter_pack_synthesizer tests/doctrine tests/charter tests/charter_offering tests/constitution tests/doctrine_synthesizer tests/charter_pack_synthesizer packs/built-in"
git log --first-parent --since=2026-01-01 --numstat -M50 -l20000 --format='@%h %cs %s' eacde182c8 -- $Q
git log --first-parent --since=2026-01-01 --numstat --no-renames   --format='@%h %cs %s' eacde182c8 -- $Q
# activation seam
git show bad92c8f61:tests/architectural/charter_activation_boundary_baseline.yaml | grep -c '^- '   # 236; 227 at eacde182c8
# DRG: size by date, inline references by date, importers
git show <rev>:src/charter/offering/drg/migration/extractor.py | wc -l
git grep -l -E '^references:' <rev> -- 'src/doctrine/**/*.yaml'      # packs/built-in after 2026-08-05
git grep -n -E 'drg\.migration|hand_authored_overlay|generate_graph' eacde182c8 -- src
git show eacde182c8:kitty-specs/drg-edge-migration-extractor-retirement-01KYFV8C/status.json
git show eacde182c8:packs/built-in.source.yaml
cd ../open-packs && git log --format='%cs %h %s' b718609 -1 && git grep -l -E '^references:' <rev> -- packs | wc -l
cd ../spec-kitty-charter && git show HEAD:docs/adr/0064-graph-documents-are-the-only-source-of-relationships.md | head -60
```

Intermediate files in the scratchpad: `t2-numstat-M.txt`, `t2-numstat-N.txt`, `t2_agg.py`,
`t2-retire-subjects.txt`, `t2-retire-class.txt`, `t2-renames-src.txt`; API responses in `gh/`.
