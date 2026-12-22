---
okf_version: "0.2"
title: "Operation Ancestral Debt, evidence: verification of the census and chronology"
description: "A verifier's re-derivation of 146 claims on the census and chronology pages of Operation Ancestral Debt. Evidence, kept as returned."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, ancestral-debt, review, verification]
related:
  - research/operation-ancestral-debt-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of a verifier, asked to re-derive every checkable claim on the census and chronology pages from the repositories, 22 December
> 2026. Its text is unchanged; only the front matter and this note are
> added. The reviewer was started by the research session with a written
> task, on the same harness and model family, without the session's context
> or conclusions. It is a structured self-check, not independent review.
>
> It describes the **first draft**. The pages were rewritten afterwards, so
> its quotations, line numbers and headings no longer match them. What was
> done about each finding is in [reviews](./reviews.md). Paths that begin
> `/tmp/claude-0/s/180076782443/scratchpad/` are the session's scratch
> space, which no longer exists.

# Verification report 1: census.md and chronology.md (Operation Ancestral Debt)

Verifier run of 22 December 2026. Every figure below was re-derived from the
primary sources (Core clone at `fc3e52318e`, Open Packs at `c29d6da`, Charter at
`203b78a47`, Wayfinder working tree, GitHub API read-only). The session's working
files were not used as inputs; `evidence/classify.py` rules were re-implemented and
run on a fresh `numstat -z` / `name-status -z`. Nothing was checked out, committed
or edited. `B=eacde182c899cac434fd64e08293af5fe5b30e51`,
`T=e7ad884e81fc68688d7131fc9a81c4669f154c2f`.

## Tally

- Claims checked: 146
- CONFIRMED: 117
- WRONG: 3
- IMPRECISE: 19
- NOT VERIFIABLE / not re-derived: 7

## 1. WRONG

| # | Claim (page, section) | Source checked | Result |
|---|---|---|---|
| W1 | census.md, "What the categories hide": "A2 mixes two things: code that existed only to call the governance package (for example `charter_runtime`, 4,673 lines, and `charter_packs`, 2,843) ... so A1 understates the governance implementation" | classify.py rule applied to fresh numstat | **WRONG.** The line counts are right (4,673 and 2,843 removed lines of `.py` under `src/specify_cli/charter_runtime/` and `src/specify_cli/charter_packs/`), but both packages are classified **A1, not A2**: the rule `re.match(r'src/specify_cli/(charter|...)', p)` matches `charter_runtime` and `charter_packs`. They are the 4th and 5th largest components of A1 (after `src/charter/activation` 45,323, `src/charter/offering` 25,395, `src/specify_cli/cli` 15,784). A2's largest parts are `src/specify_cli/cli` 5,827, `src/runtime/next` 5,070, `tool_surface` 2,572, `specify_cli/runtime` 2,216, `invocation` 2,019. The two examples therefore do not support "A1 understates". |
| W2 | chronology.md, Timeline 2026-04-05: "Constitution renamed charter: 324 files" | `git show --shortstat e4a1c75bac` | **WRONG: 327 files** (+9,057 −12,617) at git's default and at `-M50% -l0`; 389 with `--no-renames`. 324 appears only at `-M30%`. |
| W3 | chronology.md, "Size over time", row "Tests of doctrine and charter": 108k (1 Sep), 135k (13 Oct), 157k (20 Dec) | fresh `git diff --numstat <empty-tree> <rev> -- tests/doctrine tests/charter tests/charter_offering` | **WRONG by 1k in three cells: 109k (109,062), 136k (136,243), 158k (158,141).** The page appears to have added separately truncated parts (48+60, 78+57, 99+58). 1 May 29k, 1 Jul 52k, 1 Dec 161k confirmed. 1 Mar is 981 lines, shown as 0. |

Commands:

```sh
cd /home/user/open-kitty/spec-kitty
# W1
git -c diff.renameLimit=0 diff -M50% -l0 --numstat -z $B $T > numstat.z   # then apply classify.py's cat() to
#   src/specify_cli/charter_runtime/*.py and src/specify_cli/charter_packs/*.py -> both return "A1..."
python3 -c "import re;print(bool(re.match(r'src/specify_cli/(charter|drg_writers|mission_step_contracts|calibration)','src/specify_cli/charter_runtime/lint/x.py')))"   # True
# W2
git show --shortstat --format= e4a1c75bac                                  # 327 files changed, 9057 insertions(+), 12617 deletions(-)
git -c diff.renameLimit=0 show -M50% -l0 --shortstat --format= e4a1c75bac  # 327
git show -M30% --shortstat --format= e4a1c75bac                            # 324
# W3
E=$(git hash-object -t tree /dev/null)
for d in 2026-09-01 2026-10-13 2026-12-20; do r=$(git rev-list -1 --first-parent --before="$d 00:00:00 +0000" origin/main); \
  git diff --numstat $E $r -- tests/doctrine tests/charter tests/charter_offering | awk -v d=$d '{a+=$1} END{print d,a}'; done
# 2026-09-01 109062 / 2026-10-13 136243 / 2026-12-20 158141
```

## 2. IMPRECISE

| # | Claim (page, section) | Source checked | Result |
|---|---|---|---|
| I1 | census.md, "Read together": "Of the 73,961 lines added, 5,369 are production Python" | fresh numstat | 5,369 is `.py` under `src/` counted by **destination** path. The page's own table (classified by source path) gives A1+A2+A3 added = 163+4,288+930 = **5,381**. Either is defensible; the two do not agree on the page. |
| I2 | census.md, relocation table: "`tests/charter*/` → `tests/kernel/`, `tests/runtime/`, `tests/specify_cli/assets/`: 15" | fresh name-status, 101 R pairs | **14** pairs go to those three destinations (kernel 4, runtime 1, specify_cli/assets 9). The 15th is `tests/charter/fixtures/spdd_active/.gitkeep` → `tests/_support/fixtures/open_packs/138e9173…/missions/plan/templates/.gitkeep`, an empty-file pairing (R100) to the Open Packs fixture, not a surviving test. Groups still sum to 101. |
| I3 | census.md, relocation table: "Others 8: Renames of surviving tests and one retained event fixture" | same | The 8 are 5 test renames, 1 production module moved into tests (`src/specify_cli/retrospective/events.py` → `tests/retrospective/legacy_proposal_events.py`), and **2 empty `.gitkeep` pairings** (`src/charter/offering/skills/spec-kitty-setup-doctor/scripts/.gitkeep` → `kitty-specs/…/tasks/.gitkeep`; `src/specify_cli/missions/plan/templates/.gitkeep` → `src/specify_cli/assets/skills/…/scripts/.gitkeep`). With I2, 3 of the 101 "moved" files are zero-byte rename-detection artefacts. |
| I4 | census.md, relocation table: "`src/charter/offering/` (skills and their references) → `src/specify_cli/assets/`: 60 ... Skills Core still ships" | same | 60 confirmed, but 52 are skills; **7 are templates** (`AGENTS.md`, `claudeignore-template`, 3 `mission-tracer-files/*`, `occurrence-map-template.yaml`, `vscode-settings.json`) and **1 is a schema** (`occurrence-map.schema.yaml`). |
| I5 | census.md: "Only 53 entries state a guarantee, its consumers and the consequence of removal" | `git show $T:tests/architectural/data/removed_tests.json` | 53 entries carry the label `Guarantee:`. Of those, **46** also carry `Consumers:` and `Consequence`; 7 (one repeated reason) state a guarantee only. A loose test (the three words anywhere, case-insensitive) gives **51**. |
| I6 | census.md: "Its fields are `file`, `kind`, `subject` and `reason`" | same | Those four are on all 1,973 entries; **1,195 entries also carry `work_package` and 745 also carry `test`** (745 entries are individual tests, not files; 1,463 distinct files). |
| I7 | census.md: "Category D is the one category that grew substantially" | re-run classification | D: −1,845 +21,671. But C also grew (−12,175 +17,299, net +5,124) and G is all growth (+6,945). |
| I8 | census.md, "Read together": "The directives, tactics, procedures and Mission Types had already left Core for Open Packs before the base" | `git ls-tree $B src/specify_cli/missions`; numstat | Mostly so (`3f6ef61fc3`), but 28 non-Python Mission Type files (documentation 12, research 9, plan 6, software-dev 1) were still under `src/specify_cli/missions` at the base and were deleted or moved by the removal (chronology says as much for 17 of them). |
| I9 | chronology.md, Timeline 2026-02-23 to 04-04: "Core pull request 348 ... lands at once: 521 files, 41,384 lines" | API `pulls/348`; `git show --shortstat 623057f978` | 521 files / +41,384 (−725) is **one commit** of that pull request (`623057f978`, "feat(057): doctrine stack, constitution, and agent profiles"). Pull request 348 as a whole: **38 commits, 712 files, +69,822 −992**, merged 2026-04-04T17:32:19Z. The start date 02-23 is the `created_at` of spec 045's `meta.json`; the branch's own history is not in the clone (landed commits carry author dates from 30 March). |
| I10 | chronology.md, "Size over time": "The whole tree grew ninefold in ten months" | fresh series | No reading gives nine. `src`: 64,814 (30 Jan, not in the table) → 539,097 = **8.3×** over 10.6 months; from the table's first column (1 Mar, 115k) it is 4.7×. `src`+`tests`: 116,693 → 2,006,202 = 17×. |
| I11 | chronology.md, "Size over time": cell values | fresh series | Cells are truncated, not rounded: `src` 218,769 → "218k", 445,839 → "445k"; `src/doctrine` 15,595 → "15k", 57,695 → "57k"; `src/charter` 86,608 → "86k", 96,561 → "96k"; `tests/architectural` 88,657 → "88k". Also the "20 Dec" column is commit `75752b60d2` (19 Dec 18:36 +01:00), not the base `eacde182`; the prose under the table says "at the base" (base `src` = 539,693, same to the k). |
| I12 | chronology.md, "Five periods" 4: "A service was decided on 3 October" | Core ADR `2026-10-03-1` at `$B` | The ADR's status line: "Accepted (2026-10-19) ... **Proposed 2026-10-03**". The Timeline row correctly says "(proposed)". |
| I13 | chronology.md, Timeline 2025-08-22: "First check-in carries `memory/constitution.md`, 50 lines, filled in by an agent from a prompt. No Python" | `git show 22c8928889` | 50 lines confirmed (numstat). But (a) `22c8928889` ("Initial checkin") is the second commit; the root is `223b2e1fb5` (21 Aug); (b) at that commit the file is a placeholder template with an update checklist and there is **no constitution command prompt** (only `templates/commands/{plan,specify,tasks}.md`; `templates/commands/constitution.md` arrives in `31f2b3e4cc`, 2025-09-18); (c) the tree has one Python file, `src/specify_cli/__init__.py` (870 lines), none for the constitution. |
| I14 | chronology.md, Timeline 2026-01-12, 01-25: "`c2c6cb1e49`, `e74320cc83` ... each is accommodated by a branch on the type's identifier" | `git show` both | `e74320cc83` confirmed (`if mission == "research"`, `if mission_key == "research"`). `c2c6cb1e49` adds only `mission.yaml` and task files; the documentation branch (`meta.get("mission") != "documentation"` in `doc_state.py`) arrives later in the same Mission (present at merge `cf8bbdd73b`, 2026-01-13). |
| I15 | chronology.md, Timeline 2026-07-01: "a fix without a structural gate is 'non-compliant'" | `git show 4d2cbddf17:src/doctrine/directives/built-in/043-…directive.yaml` | Title, `enforcement: required` and the word confirmed. The rule reads: "Adding a **process rule or documentation reminder** in response to a recurrent defect class, without a corresponding structural gate, is non-compliant". It is not about "a fix". |
| I16 | chronology.md, Timeline 2026-07-26: "its generator is residue to retire" | ADR `2026-07-26-1` at `$B` | "two authorities for one concept" and Deciders "Operator" confirmed. "Residue" in the ADR names the **inline `references:` blocks** ("pre-DRG residue to be migrated and retired"); the same-day amendment extends retirement to the generator's edge passes ("Full retirement, not reference passes only"). |
| I17 | chronology.md, "What the code did after each decision": Commits column 273 / 249 / 89 / 28 under "Change to the Python of `src/charter`" | `git log $B --since=… --no-merges -- src/charter` vs `-- 'src/charter/*.py'` | Added/Removed are Python only (confirmed exactly: 14,931/5,368; 14,354/5,278; 1,817/1,632; 593/1,164). The Commits column counts commits touching **any** file under `src/charter`; commits touching its Python are **214 / 196 / 57 / 21**. |
| I18 | chronology.md, "What survived": "The interview and synthesizer (9,072 lines)" | numstat of `$B` tree | 9,072 is `src/charter/activation/synthesizer/` alone (27 files). `src/charter/activation/interview.py` is a further 829 (together 9,901). |
| I19 | chronology.md, "What survived": "Each of the 49 deleted gates states the defect, the issue and the rule it answered" | `git show $B:<path>` for the 49 | 49 confirmed. **15 of the 49 contain no issue number anywhere in the file** (`#NNN` or `issues/NNN`), e.g. `test_no_authored_applies_edge.py`, `test_builtin_override_policy.py`, `test_kind_table_derivation.py`, `test_org_activation_seam.py`. "Each ... the issue" overstates. |

Lesser points, same class:

- chronology.md, Timeline 2026-05-19: "the first two governance gates" — no gate file had a lineage word in its name before `fa80fa0f96` (confirmed), but by the page's own naming rule the commit adds **three** (`test_activation_registry_schema.py`, `test_charter_facades_reexport_doctrine.py`, `test_runtime_charter_doctrine_boundary.py`).
- chronology.md, "What survived": the 82 are "44 templates ..., 12 schemas, 11 skill files and a few diagrams and defaults" — 44/12/11 confirmed; the remaining **15** are 4 diagrams, 1 `defaults.yaml` and 10 others (3 corpora, 2 neutrality lists, 2 workflows, the model-to-task routing catalog, `ERROR_CODES.md`, `.contextive.yml`).
- chronology.md, "What survived": of the seven identical-content files, one is the zero-byte `src/glossary/py.typed` (the empty blob).
- chronology.md, Timeline: the 2026-10-14 row is placed before the 2026-10-12/13 row.

## 3. NOT VERIFIABLE or not re-derived

| # | Claim | Why |
|---|---|---|
| N1 | chronology.md: "two commit messages mention the service" (of 273) | Criterion unstated. `git log -i --grep=service` gives 9 (most are class names such as `ActiveCharterService`); I count 3 that refer to a separate service or the `spec-kitty-charter` repository (`bad92c8f61`, `d6706eac74`, `59d190a71f`). |
| N2 | census.md: "The lane was squashed" | Consistent with the record (seven first commits share one author timestamp, 2026-12-21T09:40:32Z; lane tips are not ancestors of main), but the act itself leaves no object to check. |
| N3 | chronology.md, 2026-07-26: "The remedy never starts in Core; Charter and Open Packs carry it out in November" | Negative over all Core history plus two other repositories; not re-derived. |
| N4 | chronology.md: "Three of them caught real defects in the removal's own new code" | Rests on chains.md, outside the two pages. |
| N5 | chronology.md: "the guarantees of two behavioural gates recorded only as 'Its subject is the deleted governance package'" | The phrase is verbatim in 38 entries of `removed_tests.json`; which two are "behavioural" rests on chains.md. |
| N6 | chronology.md: "a check of work against the vocabulary in force" not carried | Not re-derived. |
| N7 | chronology.md, 2026-02-16: glossary blocking path "has no production caller, then or later" | Spot-checked only at `25637803c1`, `v3.2.0`, `v4.0.0rc1`, `$B`: no caller of `execute_with_glossary` outside its own module/re-exports; the module's own note at rc1 says "zero production call sites". Not checked at every revision. |

## 4. CONFIRMED

### census.md

| Claim | Source | Result |
|---|---|---|
| PR 8393 title; merged 2026-12-21T20:56:30Z | API `pulls/8393` | CONFIRMED |
| Rebase-merge of 81 commits, no merge commit, one parent each, one committer timestamp | `git rev-list --count`, `--merges`, `%P`, `%cI` over `$B..$T` | CONFIRMED (81; 0 merges; all committed 2026-12-21T21:56:28+01:00) |
| Base `eacde182…` (main, 20 Dec); = API `base.sha`; = merge-base of pr/8393 and main | API; `git merge-base` | CONFIRMED |
| Result `e7ad884e…`, parent `164801da5c`; = API `merge_commit_sha` | API; `git log -1 --format=%P` | CONFIRMED |
| Head `0bed5831…` | API `head.sha`; `refs/remotes/pr/8393` | CONFIRMED |
| Head and result trees identical, `d8e680d03e` | `git rev-parse <rev>^{tree}` | CONFIRMED |
| `bf01d585` −91,004 +35; `f991ba12` −176,989 +4,700; `937a51ab` −7,723 +124; subjects | `git show --shortstat` | CONFIRMED (same with and without rename detection) |
| The three are not on main; on lane-a and lane-b | `git merge-base --is-ancestor`, `git branch -r --contains` | CONFIRMED |
| Lane b contains lane a; base `09c76ee62f`; 708 commits; 3,004 files +65,142 −506,801 | `git merge-base`, `rev-list --count`, `diff --shortstat` | CONFIRMED (default rename detection; `--no-renames` gives 3,159 / +81,534 / −523,193) |
| Seven commits by area, then 74 | `git log --reverse $B..$T` | CONFIRMED |
| `343afa1ac8` removes 374,264 lines | `git show --shortstat` | CONFIRMED (1,496 files, +8) |
| Three lane commits ≈ half | arithmetic | CONFIRMED (275,716 / 522,286 = 53%) |
| Source record: head `a277de47`, 59 commits, 3,127 / +78,099 / −527,179 | Wayfinder context page; `git rev-list --count $B..a277de47` | CONFIRMED |
| `--no-renames`: 3,211 / 87,361 / 535,686 | `git diff --no-renames --shortstat` | CONFIRMED |
| GitHub: 3,137 / 78,915 / 527,240 | API | CONFIRMED |
| `-M50% -l0`: 3,110 / 73,961 / 522,286 | `git diff` | CONFIRMED |
| Net 448,325 in each row | arithmetic | CONFIRMED |
| 1,838 D / 255 A / 916 M / 101 R | name-status | CONFIRMED |
| Tree 43,431 → 41,848 files | `git ls-tree -r` | CONFIRMED |
| Category table, all 13 rows and total (removed, added, files, deleted outright) | own parser + classify.py rules | CONFIRMED, every cell: A1 106,107/163/358/355; A2 27,332/4,288/214/43; A3 11,499/930/38/26; A4 13,111/782/219/122; B1 314,596/10,168/1,588/1,069; B2 18,780/1,417/138/54; B3 2,001/1,215/34/21; C 12,175/17,299/260/135; D 1,845/21,671/18/5; E 10,978/6,756/39/6; F 3,538/2,319/125/0; G 0/6,945/75/0; H 324/8/4/2 |
| A1–A3 = 144,938, 28% | arithmetic | CONFIRMED (27.75%) |
| B1–B3 = 335,377, 64%; ratio 2.3 | arithmetic | CONFIRMED (64.2%; 2.31; all B1–B3 files are `.py`) |
| Removal records 14,233; removed-tests record 13,787 | numstat | CONFIRMED (13,787 + 244 + 202) |
| New baseline and golden data 12,522 | numstat | CONFIRMED as the sum of eight files (`delivered_surface_base.json` 5,406, `cli_tree_base.json` 1,718, `declared_diffs.json` 1,745, `install_hashes.json` 1,385, four `tests/core/golden/mission_create_*.json` 2,268). All paths matching `baseline|golden` plus the two `*_base.json` give 12,826. |
| Open Packs fixture copy 10,481 | numstat | CONFIRMED; all 116 fixture blobs are byte-identical to Open Packs at `138e9173` |
| Mission record 6,945; shard timings 6,437 | numstat | CONFIRMED |
| `charter_runtime` 4,673; `charter_packs` 2,843 (the counts) | numstat | CONFIRMED (see W1 for the category) |
| B1 added 10,168 | table | CONFIRMED |
| 101 renamed files; 14,029 lines at the result | name-status; `git show $T:<path> \| wc -l` | CONFIRMED |
| Relocation groups 60 / 17 / 15 / 1 / 8 sum to 101 | grouping of the 101 pairs | CONFIRMED as a sum; 60, 17 and 1 confirmed; see I2–I4 |
| `invocation_context.py` → `src/runtime/` | name-status | CONFIRMED (R054) |
| Removal records exist at `$T` (`removed_commands_post_t001.json`, `core-consumes-only.breaking.md`); charter group keeps only `charter context`; profile, glossary, regen removed | `git show $T:…` | CONFIRMED |
| 1,973 entries at `$T`; PR states 1,939; 1,939 at `0aba8445b9` | JSON at both revisions; PR body | CONFIRMED |
| `kind`: 817 `subject_deleted`, 1,156 `retired` | JSON | CONFIRMED |
| Crossroads: "a good *index*" | Wayfinder `operation-crossroads-2026-12` | CONFIRMED verbatim |
| 122 non-Python files deleted outright under `src` | name-status | CONFIRMED |

### chronology.md

| Claim | Source | Result |
|---|---|---|
| Read at `fc3e52318e` | `git rev-parse origin/main` | CONFIRMED |
| 2025-10-29 `bc9ceed9fb`, `3428436757`; quotation; software-dev extracted, research proof of concept | spec.md line 152; commit message | CONFIRMED verbatim |
| 2026-01-12 Mission 011 quotation | `kitty-specs/011-…/spec.md:30` (added `0e4f5b0246`, 2026-01-12) | CONFIRMED verbatim |
| 2026-02-16 `c7202f4d66`, 64 commits in one day | `git log -- src/specify_cli/glossary` by date | CONFIRMED |
| Glossary 5,029 lines by 27 Feb; 13,920 lines of tests; five layers | tree at `25637803c1` | CONFIRMED (18 files; 25 path-named test files) |
| 2026-02-22 four commits and dates; extractor, parser, sync, hashing | `git show --stat 4e6077bb75` | CONFIRMED |
| Doctrine framework 174 files, 18,246 lines; second copy of Mission Type trees | `git show --shortstat e4adfd7c8f`; `ls-tree` | CONFIRMED |
| "doctrine-lite" same day; interview and compiler follow | `7bf4fae1e1`, `117e7de678` | CONFIRMED |
| ADR `2026-02-23-1`: three quotations; option 3 listed, not chosen, no reasoning | ADR at `$B` | CONFIRMED verbatim |
| v2.0.0 (2026-02-24) lineage ≈2,700 | fresh count | CONFIRMED (2,728) |
| PR 348 merged 04-04; reintroduces scope spec 043 excluded; second package beside the first | API; spec 043 non-goals; `ls-tree 623057f978` | CONFIRMED (see I9 for the size) |
| `e4a1c75bac` 2026-04-05, migration for legacy layouts | commit | CONFIRMED (see W2) |
| Issue 461 quotation, opened 2026-04-07 | API | CONFIRMED verbatim |
| `db451b8fe2` 2026-04-14; "no fallback, no backwards compatibility" | Mission spec in that commit | CONFIRMED verbatim (spec line 26; plan C-001) |
| `cb9c4f8d02` 2026-04-18: 16,281 lines, 82 files | `--shortstat` | CONFIRMED |
| `fa80fa0f96` 2026-05-19; issue 832 "fork the CLI"; first ratchets | commit; API; `git grep ratchet` before/after | CONFIRMED |
| `f07bed9b1d` 2026-05-31; "is written but never read" | Mission spec in that commit | CONFIRMED verbatim |
| v3.2.0 (2026-06-16): ≈37,600; 222 | fresh count | CONFIRMED (37,647; 222) |
| 2026-07-01 `4d2cbddf17`, `03d19bb988`; DIRECTIVE_043 title, required; Standing Order 5 "concrete floor" | files at those commits | CONFIRMED |
| Open Packs `4d88f4d` 2026-07-12; five commits in July, none in Aug or Sep | `git log --all` by month | CONFIRMED |
| ADR `2026-07-14-2` quotations | ADR at `$B` | CONFIRMED ("should eventually be **deleted**" carries bold in the source) |
| ADR `2026-07-15-1` Mission Types activatable | ADR at `$B` (status Proposed) | CONFIRMED |
| ADR `2026-07-21-2`: Operator; "provably dead"; last of four Missions | ADR at `$B` (A → D → B → C; C retires the runtime) | CONFIRMED |
| ADR `2026-08-02-1`: "extractable in principle"; cut-over deferred | ADR at `$B` | CONFIRMED |
| ADR `2026-08-16-2`: maintainer; Open Packs source of truth | ADR at `$B` ("Deciders: Maintainer") | CONFIRMED |
| ADR `2026-08-22-2`: Operator; aliases with removal waves; left the tree in a merge on 5 Sep | added `46ad687de0`; deleted in merge `2554bd13ad` (2026-09-05) | CONFIRMED |
| `2b5335cf81` 08-29, `4e8fc05969` 08-30; 261 files relocated; six accommodations and a gate; Python 76 lines smaller | name-status; commit message (CR-02..07, S1); 20,872 → 20,796 | CONFIRMED |
| v4.0.0rc1 (2026-09-13): ≈63,400; 439; 29 of 215 | fresh count | CONFIRMED (63,370) |
| ADR `2026-09-14-1` quotation; floor deleted | ADR at `$B` | CONFIRMED verbatim (itself quoting issue 4315) |
| `f290c7c3af` 2026-09-26: `assert len(packages) > 200` | file at that commit, line 105 | CONFIRMED |
| ADR `2026-09-30-1`: "priced debt"; "when it can start empty" | ADR at `$B` | CONFIRMED verbatim |
| ADR `2026-10-03-1` (proposed) quotation | ADR at `$B` | CONFIRMED verbatim |
| ADR `2026-10-06-2`: repository owner; quotation; `6d3d4dd336`, `b89f353c89` 10-09 | ADR; commits | CONFIRMED verbatim |
| `bad92c8f61` 2026-10-14: seam, two gates, 236-row baseline | `git show --stat`; baseline file (236 entries) | CONFIRMED |
| ADR `2026-10-12-2` operator; Charter `7bd2e4bb7` created 10-13; lineage ≈67,600 | ADR; Charter root commit; count at `d082b18106` | CONFIRMED (67,591) |
| Charter ADR-0008 (10-18), ADR-0010 (10-19), operator; quotation "the Python charter stays in core until it is retired, and nothing Python moves" | Charter ADR front matter; Core ADR `2026-10-12-2` supersession note | CONFIRMED verbatim; the three Core ADRs amended for it are `2026-10-03-1`, `2026-10-12-2`, `2026-10-16-1` |
| `3f6ef61fc3` 2026-10-19: 648 files, 53,179 lines | `--shortstat` | CONFIRMED (+3,365 −53,179) |
| `35436fc779` 2026-10-21: 1,347-line ledger; quotation | numstat; Mission spec line 6 | CONFIRMED verbatim |
| Charter ADR-0055, 2026-11-03, operator; design is the oracle; service first | ADR; ADR-0010 amendment | CONFIRMED |
| v4.0.0rc8 (2026-11-09) ≈77,700 | fresh count | CONFIRMED (77,682) |
| Wayfinder ADR-0004 accepted 1 Dec; ADR-0007 accepted 16 Dec; v4.0.0rc9 16 Dec | ADR files; `docs/context` acceptance records; tag | CONFIRMED |
| 2026-12-08 source record "Purpose before proxy" | `docs/context/architect-direction-2026-12-08-purpose-before-proxy.md` | CONFIRMED |
| 2026-12-12 `6a49ef62ce`, `b5ad5b5cd8`; 102 migrations removed | name-status (102 `m_*.py`) | CONFIRMED |
| 2026-12-18 proposal section 9: deletion first, no compensatory infrastructure | proposal.md §9.1 | CONFIRMED (the page itself notes it is not an Accepted record) |
| 2026-12-19 round 7: glossary leaves Core | Mission spec line 355; `occurrence_map.yaml` | CONFIRMED |
| Base: `src/charter` 77,154 Python lines, 248 files; 632; 47 of 354 | fresh count with T1 rules | CONFIRMED |
| 2026-12-21/22: issues 8394, 8399; PRs 8425, 8429, 8430, 8439; Operator ruling; Shattered Glass | API (issue comment of 21 Dec: "Purpose before proxy already overrides it."; PR bodies) | CONFIRMED |
| Size over time, other rows (`src`, `src/doctrine`, `src/charter`, glossary, `tests`, `tests/architectural`), all seven columns | fresh series | CONFIRMED to truncation (see I11) |
| "about a fifth of `src` at the base" | (96,561 + 6,392) / 539,097 | CONFIRMED (19%) |
| `src/charter` rose from 28k to 73k in August | 28,387 (1 Aug) → 73,455 (1 Sep) | CONFIRMED |
| Post-decision table: added and removed, four rows | `git log --numstat --no-merges` | CONFIRMED exactly |
| Net growth after 4 Nov: 185 lines | 1,817 − 1,632 | CONFIRMED |
| 19 Oct to 3 Nov: ≈12,500 gained, ≈3,600 lost | 12,537 / 3,646 | CONFIRMED |
| 145 fixes, 43 features of 273 | subject prefixes | CONFIRMED |
| rc8 six days after 3 Nov | tag date | CONFIRMED |
| "until it is retired", "temporary", "initially" | Core ADRs `2026-10-12-2`, `2026-10-03-1` | CONFIRMED |
| 5 Aug `8462468daa`: Mission Type data to `packs/built-in` | name-status (193 renames) | CONFIRMED |
| 14 Oct: Open Packs seeded from Core | Open Packs `ab21a1b` | CONFIRMED |
| 21 Dec: pin and fetch removed | `.github/actions/{restore-open-packs,sync-packs}` absent at `$T` | CONFIRMED |
| 229 of 278 gate files survive; named survivors exist | `ls-tree` at `$B` and `$T` | CONFIRMED (49 deleted, 3 added) |
| Seventeen templates paired with Open Packs counterparts, eleven at ≥95% | name-status scores | CONFIRMED |
| 7 / 33 / 82 of 122; list file | blob ids vs Open Packs `rev-list --objects --all --missing=allow-any`; names at head | CONFIRMED; the list file matches my 82 exactly |
| 44 templates, 12 schemas, 11 skill files | grouping of the 82 | CONFIRMED |
| PR: "53 scaffold templates no Core code reads"; Open Packs issue 453 | PR body | CONFIRMED verbatim |
