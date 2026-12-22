---
okf_version: "0.2"
title: "Operation Ancestral Debt: the integration baseline and census"
description: "What Saving Grace changed in Core between its base and its result, measured from the repository: gross and net lines, categories, relocations and limits."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, ancestral-debt, core, census, saving-grace]
related:
  - research/operation-ancestral-debt-2026-12
  - research/operation-ancestral-debt-2026-12/chronology
  - context/architect-handover-2026-12-21-crossroads-saving-grace
audience:
  - profile: architect
    guidance_text: The measured size and composition of the removal, with what each number does and does not establish.
  - profile: kitty-maintainer
    guidance_text: Which revisions to compare, how the published figures differ and why, and the commands that reproduce each count.
---

# Operation Ancestral Debt: the integration baseline and census

*Research evidence. Measured on 22 December 2026 in a full-history clone of
Core (`open-kitty/spec-kitty`), with the pull request record read through the
GitHub API. Nothing was run from Core and nothing in Core was changed.*

Every figure here is **[Observed]** unless marked, and each has a command in
[reproduction](./evidence/reproduction.md). Deleted lines measure removal, not
benefit ([Common Ground](../common-ground/README.md#standing)).

## The baseline

| | Value | Source |
|---|---|---|
| Pull request | Core #8393, "Spec Kitty 4.0.0rc10: Core consumes governance and Mission Types, carries none (Operation Saving Grace)" | GitHub API, `pulls/8393` |
| Merged | 2026-12-21T20:56:30Z | same |
| How it landed | **Rebase-merge of 81 commits.** There is no merge commit | `git log`; every commit of the run has one parent and one committer timestamp |
| Integration base | `eacde182c899cac434fd64e08293af5fe5b30e51` (main, 20 December 2026) | API `base.sha`; `git merge-base` of the pull request head and main |
| Result | `e7ad884e81fc68688d7131fc9a81c4669f154c2f`, the last of the 81; its parent is `164801da5c` | API `merge_commit_sha` |
| Pull request head | `0bed5831428fdb9b56ca0c5d5ffe19762c57b8e5` (`refs/pull/8393/head`) | API `head.sha` |
| Head against result | Identical tree, `d8e680d03e`. The rebase changed commit identifiers and nothing else | `git rev-parse <rev>^{tree}` |

The commission calls `e7ad884e` "the reported merge". It is the tip of the
landed run, not a merge commit. The range to compare is
`eacde182..e7ad884e`.

### The lane commits and how they relate to what landed

The three commits the commission lists were verified to the line. They are
not on main.

| Commit | Removed | Added | Subject |
|---|---:|---:|---|
| `bf01d585` | 91,004 | 35 | "delete the governance package and its ring" |
| `f991ba12` | 176,989 | 4,700 | "delete the tests of deleted code, with a removed-test map" |
| `937a51ab` | 7,723 | 124 | "retire the migrations the deletion breaks; registry imports again" |

- They sit on the Mission's lane branches
  (`kitty/mission-core-consumes-only-01MA3P9W-lane-a` and `-lane-b`). Lane b
  contains lane a: 708 commits from base `09c76ee62f`, tip against base
  3,004 files, +65,142 and −506,801 lines.
- The lane's 708 commits were combined into one, then divided into seven,
  one per area, on top of `eacde182`. Another 74 followed: the Mission's own
  records, changes made after review, and fixes for failing checks. The
  first landed commit, `343afa1ac8`, removes 374,264 lines by itself.
- So the three lane commits account for about half of the integrated
  removal. The rest came from later work packages and the closeout.

Earlier published snapshots differ because the branch was still moving: the
[source record of 21 December](../../context/architect-handover-2026-12-21-crossroads-saving-grace.md)
pins head `a277de47` with 59 commits, 3,127 files, +78,099 and −527,179.

## Gross, net and what rename detection changes

The net change is the same however it is counted: **448,325 fewer lines**.
The gross figures depend on how much moved content is recognised as moved.

| Rename detection | Files | Added | Removed |
|---|---:|---:|---:|
| None (`--no-renames`) | 3,211 | 87,361 | 535,686 |
| GitHub's pull request figure | 3,137 | 78,915 | 527,240 |
| Unlimited (`-M50% -l0`) | 3,110 | 73,961 | 522,286 |

The rest of this page uses unlimited detection: 1,838 files deleted, 255
added, 916 modified, 101 renamed. The tree went from 43,431 files to 41,848.

## What was removed, by kind

Categories are assigned by path and file type
([the script](./evidence/classify.py)). A path rule is coarse: a line is
counted where its file lives, not by what it does.

| | Category | Removed | Added | Files | Deleted outright |
|---|---|---:|---:|---:|---:|
| A1 | Governance implementation: `src/charter`, `src/glossary` and the charter modules of the command line, Python | 106,107 | 163 | 358 | 355 |
| A2 | Other production Python touched: the command line, runtime, kernel | 27,332 | 4,288 | 214 | 43 |
| A3 | Migration and upgrade machinery, Python | 11,499 | 930 | 38 | 26 |
| A4 | Authored and data material inside `src`: Markdown, YAML, templates, schemas, skills | 13,111 | 782 | 219 | 122 |
| B1 | Test code outside the gate suite | 314,596 | 10,168 | 1,588 | 1,069 |
| B2 | Architectural gate code, `tests/architectural/*.py` | 18,780 | 1,417 | 138 | 54 |
| B3 | Test support code | 2,001 | 1,215 | 34 | 21 |
| C | Test fixtures, snapshots, golden and data files | 12,175 | 17,299 | 260 | 135 |
| D | Gate baselines, allow-lists and removal records | 1,845 | 21,671 | 18 | 5 |
| E | Continuous integration, build and tool configuration | 10,978 | 6,756 | 39 | 6 |
| F | Documentation and agent guidance | 3,538 | 2,319 | 125 | 0 |
| G | Mission records, `kitty-specs/` | 0 | 6,945 | 75 | 0 |
| H | Other | 324 | 8 | 4 | 2 |
| | **Total** | **522,286** | **73,961** | **3,110** | **1,838** |

Read together:

- **Production code is under a third of the removal.** A1 to A3 are 144,938
  lines of Python, 28% of the gross. Of that, the governance implementation
  proper (A1) is 106,107.
- **Tests are about two thirds.** B1 to B3 are 335,377 lines, 64%. For each
  line of production Python removed, 2.3 lines of test Python went with it.
- **Authored material is small in this diff.** A4 is 13,111 lines. Most of
  the directives, tactics, procedures and Mission Type definitions had
  already left Core for Open Packs before the base; 28 non-Python files
  remained under `src/specify_cli/missions`
  ([chronology](./chronology.md#the-authored-material-left-first)). What
  Saving Grace removed here was mostly machinery.
- **The removal produced records of itself.** Of the 73,961 lines added,
  5,381 are production Python. The larger additions:

  | Added | Lines |
  |---|---:|
  | Records of what was removed (the record of removed tests alone is 13,787) | 14,233 |
  | New stored outputs that tests compare against ("golden" and baseline data) | 12,522 |
  | A pinned copy of Open Packs content, as test fixtures | 10,481 |
  | The Mission's own record | 6,945 |
  | Regenerated timing data used to split tests across parallel jobs | 6,437 |

  Three categories grew: C (fixtures and golden data), D (baselines and
  removal records) and G (the Mission's record).

### What the categories hide

- A1 already includes the command-line packages named for the charter (for
  example `charter_runtime`, 4,673 lines, and `charter_packs`, 2,843). A2
  still mixes two things: code removed because it served the removed
  machinery (for example the Mission Type loader, 1,349 lines), and edits to
  code that stays. The path rule cannot separate them, so A1 understates the
  governance implementation.
- The removal's own test code for new behaviour (B1 added, 10,168) is not
  removal at all.
- No category measures behaviour. A command that disappeared is one line in
  the breaking-changes record whether its implementation was ten lines or
  ten thousand.

## Relocated, not removed

101 files were recognised as moved. They hold 14,029 lines at the result.
Counting them as deletions would overstate the removal; counting them as
remediation would overstate the change.

| From | To | Files | What it is |
|---|---|---:|---|
| `src/charter/offering/` | `src/specify_cli/assets/` | 60 | What Core still ships, moved out of the deleted package: 52 skill files, 7 templates, 1 schema |
| `src/specify_cli/missions/` (templates) | `tests/_support/fixtures/open_packs/138e9173…/` | 17 | Mission Type templates kept as a pinned copy of Open Packs content, for tests |
| `tests/charter*/` | `tests/kernel/`, `tests/runtime/`, `tests/specify_cli/assets/` | 14 | Tests whose subject survived the package they sat under |
| `src/charter/activation/invocation_context.py` | `src/runtime/invocation_context.py` | 1 | A value type the runtime still uses |
| Others | | 9 | Renames of surviving tests, one module kept as a test fixture, and two empty placeholder files the detector paired |

## Responsibility retired, as opposed to lines removed

The removal's own records say what stopped being Core's responsibility.
They are the Mission's statements, not this research's measurement.

- **Commands.** The record of removed commands and the breaking-changes
  entry list the charter command group except `charter context`, and the
  profile, glossary and regeneration commands
  (`tests/architectural/data/removed_commands_post_t001.json`,
  `docs/changelog/unreleased/core-consumes-only.breaking.md` at `e7ad884e`).
- **Tests.** The record of removed tests holds 1,973 entries at `e7ad884e`,
  not the 1,939 the pull request states (that was the count at the closeout
  commit `0aba8445b9`). Its fields are `file`, `kind`, `subject` and
  `reason`, with `test` on 745 entries and `work_package` on 1,195. `kind`
  is `subject_deleted` for 817 and `retired` for 1,156. 53 entries name a
  guarantee; 46 state the guarantee, its consumers and the consequence of
  removal. [Operation Crossroads](../operation-crossroads-2026-12/evidence/x-d-record.md)
  sampled the record, noted the same difference in the count, and called it
  "a good *index*", not a specification; that reading stands.
- **Responsibilities.** Which of Core's governance responsibilities Charter
  and Open Packs now carry was established before the removal, by the
  [governance responsibility transfer](../governance-responsibility-transfer-2026-12/README.md)
  research and [ADR-0007](../../adr/0007-core-executes-work-and-consumes-established-governance.md).
  This research does not repeat it.

## Intellectual capital: a first check

Was authored material lost with the machinery? A bounded check, not an audit:
for each of the 122 non-Python files deleted outright under `src`, look for
the same content, then the same file name, in Open Packs.

The result is in [chronology](./chronology.md#what-survived). Its limit is
stated there: identical bytes and identical names are proxies, and a
rewritten successor under another name is invisible to both.

## Limits

- Lines are not behaviour, cost or value, and categories by path are coarse.
- The census is of one range. It does not measure what earlier changes had
  already removed or moved, which the [chronology](./chronology.md) covers.
- The lane history (708 commits) was measured at its ends, not commit by
  commit.
- Whether each removed test's guarantee has a home was sampled by others
  and not re-examined here.
