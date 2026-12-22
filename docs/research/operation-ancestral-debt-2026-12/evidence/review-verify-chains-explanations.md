---
okf_version: "0.2"
title: "Operation Ancestral Debt, evidence: verification of the chains and explanations"
description: "A verifier's check of 237 quotations and figures on the chains and explanations pages of Operation Ancestral Debt. Evidence, kept as returned."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, ancestral-debt, review, verification]
related:
  - research/operation-ancestral-debt-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of a verifier, asked to check every quotation and figure on the chains and explanations pages against its source, 22 December
> 2026. Its text is unchanged; only the front matter and this note are
> added. The reviewer was started by the research session with a written
> task, on the same harness and model family, without the session's context
> or conclusions. It is a structured self-check, not independent review.
>
> It describes the first draft and, in its last pass, the rewrite as it
> stood at 17:51 UTC. The pages changed again afterwards, so some
> quotations and headings no longer match them. What was
> done about each finding is in [reviews](./reviews.md). Paths that begin
> `/tmp/claude-0/s/180076782443/scratchpad/` are the session's scratch
> space, which no longer exists.

# Verification report 2: chains.md and explanations.md (Operation Ancestral Debt)

Verifier run, 22 December 2026 (UTC). Read-only. Nothing in any repository or page was edited.

**Versions verified.** Both pages were rewritten by the research session while I worked (edits at
17:30, 17:38, 17:45, 17:47 and 17:51 UTC), partly in response to an earlier state of this report,
which the session read from the scratchpad and copied into
`evidence/review-verify-chains-explanations.md`. This final state is against the files as they
stood at **17:53 UTC**: `chains.md` 51,084 bytes and `explanations.md` 29,652 bytes (both modified
17:51:45). The first table lists what is still wrong in those versions. The second keeps every
problem found along the way with its status, because several were corrected on the pages after I
found them and the corrections themselves were re-checked.

**Method.** Every item marked CONFIRMED/WRONG/etc. was checked by me against the primary source
named in the row (git object, GitHub API response, CI log, Wayfinder file). Where a row says
"delegate only", I did not reach the primary source and the item is NOT CHECKED. Trees at the base
and the result were exported with `git archive` into the scratchpad (not a checkout) for
whitespace-normalised text search; GitHub was read with plain `curl`, nothing posted.

Shorthand: Core = `/home/user/open-kitty/spec-kitty`; `B` = `eacde182c8`; `T` = `e7ad884e81`.

## Counts

| | Quotations of a source | Numeric, dated and other factual claims | Total |
|---|---:|---:|---:|
| Checked against a primary source (final versions) | 128 | 143 | 271 |
| Confirmed in the final versions | 127 | 140 | 267 |
| Still a problem in the final versions | 1 (plus one unmarked truncation) | 3 | 4 |
| Found wrong or imprecise in an earlier version, since corrected on the page and re-checked | 4 | 11 | 15 |
| Not checked (listed at the end) | 0 | about 35 | about 35 |

About 20 further strings in double quotes are scare quotes, role names, the pages' own labels or
quotations of the research's own first draft; they are not quotations of a source and are not counted.

## Still open in the final versions (17:51:45 UTC)

| # | Claim (page, section) | Source checked | Result | Command that shows it |
|---|---|---|---|---|
| A | "A seeded sample of 43 of the 1,147 removed test files outside the gate suite's deleted 49" (chains §3, What the removed tests asserted); "Of the other 1,147 removed test files, 43 were sampled (3.7%, one reader): 23 asserted behaviour" (explanations, H3) | `git diff -M50% --name-status B T -- tests`; delegate report T3 lines 49–53, 110 | **WRONG.** 1,147 is *all* removed Python files under `tests/` (with rename detection), the gates included; 1,093 lie outside `tests/architectural`. And 13 of the 43 sampled files are themselves among the 49 deleted gates. Outside the gates the sample is 30 files (about 2.7%), of which 20 asserted behaviour | `git -c diff.renameLimit=0 diff -M50% -l0 --name-status eacde182c8 e7ad884e81 -- tests \| awk -F'\t' '$1=="D" && $2 ~ /\.py$/' \| wc -l` → 1147; add `&& $2 !~ /^tests\/architectural\//` → 1093 |
| B | "The replacement checks the listing against what version control lists, which changes with the tree by itself" (chains §4, In hindsight) | `4eaaa7d48b` message; `T:tests/architectural/test_src_reachability_guard.py` lines 111–130; pull request 8393 body | **WRONG for this file.** The replacement checks that the walk's roots equal `pyproject.toml`'s wheel packages and that **named anchors** are listed (still names, kept by hand). The check against `git ls-files` is what the *other* tripped scanned-file floors received (`tests/architectural/_scan_non_vacuity.py`), per the pull request body. The first draft had this right ("named packages the walk must reach, or every wheel package represented") | `git show e7ad884e81:tests/architectural/test_src_reachability_guard.py \| grep -n -i 'ls-files\|pyproject\|anchor'` |
| C | "must either fork the CLI to embed their governance standards, or repeat the same configuration in every project" (April and May; issue 832) (chains §1, Need) | API issue 832 body; `B:kitty-specs/layered-doctrine-org-layer-01KRNPEE/spec.md` | **NOT VERBATIM as attributed.** Those words are the Mission specification's. Issue 832 says: "must either fork the CLI or repeat governance configuration in every `.kittify/` directory" (and, elsewhere, "without forking spec-kitty") | `curl -sS https://api.github.com/repos/open-kitty/spec-kitty/issues/832 \| grep -o 'must either fork[^.]*'`; `git grep -n 'fork the CLI to embed' eacde182c8 -- kitty-specs` |
| D | "In the same file, named anchors had needed three edits in 86 days of ordinary change" (explanations, What the cases suggest 3); "the names needed three edits for ordinary change" (chains §4, For 86 days) | history of `tests/architectural/test_src_reachability_guard.py` | **IMPRECISE.** Three edits to names is right (`f5c15f9f88`, `b89f353c89`, `f7867c1063`), but only the first is to an anchor (the other two are to a data-package name), and the third, on 20 December, is the removal itself, not ordinary change | `git log --format='%h %cs %s' --follow origin/main -- tests/architectural/test_src_reachability_guard.py` |
| E | Blockquote of the opposed reviewer's dissent, cited to `./evidence/reviews.md#the-opposed-reviewers-dissent` (explanations, An opposed reading) | `evidence/review-opposed.md` lines 645–650; `evidence/reviews.md` (created 17:53:16 UTC, after my first check found it missing) | **CONFIRMED, with one mark missing.** The words are verbatim, and the link target now exists. The quotation stops in mid-sentence without an ellipsis: the source continues ", and it puts the lessons in a different place …". The reviewer's random draw (ten files, five outside the two packages) matches `review-opposed.md` § 15 | `sed -n 645,651p …/evidence/review-opposed.md` |
| F | "Mission Type content sat in both for about ten weeks" (explanations, H1) | — | NOT CHECKED (new wording at 17:51; the earlier "68 days" was not checked either) |

## Problems found during verification, with status in the final versions

Status of each numbered row below: **1** corrected (now "141 migration modules"); **2** corrected
(both record texts now quoted, verbatim); **3** corrected ("845 lines to 1,024 that day and was 935
at the base"); **4** corrected on both pages (72 edited, 157 untouched); **5** corrected ("Doctrine
offers, charter activates, runtime consumes"); **6** open (row C above); **7** open (row A);
**8** open (row B); **9** corrected ("about a week"); **10** corrected ("about 150" in all three
places); **11** corrected ("just before it"); **12** corrected ("most of them marked"); **13**
corrected ("21 December", with the note that the charter text was still to be amended);
**14** corrected (now cites the pull request body's "Real violations fixed in this branch's code",
which is in the body, and "Seven architectural cases", which is in `3caa8d8915`); **15** corrected
(48,328 now given beside 48,245); **16** corrected ("Wire"); **17** corrected ("in one case");
**18** open (row D); **19** resolved (row E): `evidence/reviews.md` now exists and the quotation is verbatim.


| # | Claim (page, section) | Source checked | Result | Command that shows it |
|---|---|---|---|---|
| 1 | "154 were in the tree at the eighth release candidate" (chains §7, Need) | Core `v4.0.0rc8:src/specify_cli/upgrade/migrations` | **WRONG.** 154 is the number of *files* in that directory at rc8 (141 migration modules `m_*.py`, `__init__.py`, `base.py`, 9 helper modules, `README.md`, `order_manifest.txt`). Migrations at rc8: **141**. Immediately before the removal (`b5ad5b5cd8~1`): **143** (102 removed + 41 kept) | `git ls-tree -r --name-only v4.0.0rc8 src/specify_cli/upgrade/migrations \| wc -l` → 154; `… \| grep -c '/m_[^/]*\.py$'` → 141; same at `b5ad5b5cd8~1` → 143 |
| 2 | Both `test_deny_list_survives_upgrade` and `test_remediation_effectiveness` "are recorded only as tests whose 'subject is the deleted governance package'" (chains §3, Two guarantees) | `T:tests/architectural/data/removed_tests.json` | **NOT VERBATIM for one of the two.** deny-list: "Its subject is the deleted governance package (charter offering/activation, DRG, packs or pack tiers), removed by WP01 …" (matches). remediation-effectiveness: "**Its subject is the charter runtime (preflight, freshness, lint) deleted with the governance package by WP01/WP02 (FR-001).**" | `git show e7ad884e81:tests/architectural/data/removed_tests.json \| grep -B3 -A3 'test_remediation_effectiveness.py'` |
| 3 | "the loader grew from 845 to 935 lines" on 21 September (chains §5, A retirement that was re-scoped) | Core `src/specify_cli/mission.py` at `7a9c35728c~1`, `7a9c35728c`, `460397d664`, `B` | **WRONG.** 845 → 1,003 (`7a9c35728c`) → **1,024** (`460397d664`) on 21 September. 935 is the file's size at the base, three months later (255 at the result) | `for r in 7a9c35728c~1 7a9c35728c 460397d664 eacde182c8; do git show $r:src/specify_cli/mission.py \| wc -l; done` |
| 4 | "229 of 278 gate files; 141 were neither deleted nor edited" (chains §3, What survived); "141 of 278 gate files were neither deleted nor edited" (explanations, explanation 4); "88 surviving gate files were edited" (chains §3, What made deletion costly) | `git diff --no-renames --name-status B T -- tests/architectural`; blob identity of `test_*.py` at B and T | **WRONG (141) and IMPRECISE (88).** 88 is every modified file under `tests/architectural`, YAML/JSON ledgers and support modules included. Modified gate files (`test_*.py`): **72**. Gate files neither deleted nor edited: 278 − 49 − 72 = **157** (157 have the same blob at B and T) | `comm -12 <(git ls-tree -r eacde182c8 tests/architectural \| awk '$4 ~ /\/test_[^\/]*\.py$/{print $3,$4}' \| sort) <(git ls-tree -r e7ad884e81 tests/architectural \| awk '$4 ~ /\/test_[^\/]*\.py$/{print $3,$4}' \| sort) \| wc -l` → 157 |
| 5 | "offers, activates, consumes" (chains §1, What survived) | Core `B:docs/adr/3.x/2026-07-15-1-doctrine-offers-charter-activates-runtime-consumes.md` and the base tree | **NOT VERBATIM.** No source has those three words alone. The records say "Doctrine offers, charter activates, runtime consumes" (record title: "Doctrine Offers, Charter Activates, Runtime Consumes Only Activated") | `git grep -n -i 'offers, charter activates' eacde182c8 -- docs/adr` |
| 6 | "must either fork the CLI to embed their governance standards, or repeat the same configuration in every project" (April and May; issue 832) (chains §1, Need) | API issue 832 body; `B:kitty-specs/layered-doctrine-org-layer-01KRNPEE/spec.md` | **NOT VERBATIM as attributed.** Those words are the Mission specification's. Issue 832 says: "must either fork the CLI or repeat governance configuration in every `.kittify/` directory" (and, elsewhere, "without forking spec-kitty") | `curl -sS https://api.github.com/repos/open-kitty/spec-kitty/issues/832 \| grep -o 'must either fork[^.]*'`; `git grep -n 'fork the CLI to embed' eacde182c8 -- kitty-specs` |
| 7 | "A seeded sample of 43 of the 1,147 removed test files outside the gate suite's deleted 49" (chains §3, What the removed tests asserted); "Of the other 1,147 removed test files, 43 were sampled (3.7%, one reader): 23 asserted behaviour" (explanations, H3) | `git diff -M50% --name-status B T -- tests`; delegate report T3 lines 49–53, 110 | **WRONG.** 1,147 is *all* removed Python files under `tests/` (with rename detection), the gates included; 1,093 lie outside `tests/architectural`. And 13 of the 43 sampled files are themselves among the 49 deleted gates. Outside the gates the sample is 30 files (about 2.7%), of which 20 asserted behaviour (the figure the earlier version of chains §3 gave) | `git -c diff.renameLimit=0 diff -M50% -l0 --name-status eacde182c8 e7ad884e81 -- tests \| awk -F'\t' '$1=="D" && $2 ~ /\.py$/' \| wc -l` → 1147; add `&& $2 !~ /^tests\/architectural\//` → 1093 |
| 8 | "The replacement checks the listing against what version control lists, which changes with the tree by itself" (chains §4, In hindsight) | `4eaaa7d48b` message; `T:tests/architectural/test_src_reachability_guard.py` lines 111–130; pull request 8393 body | **WRONG for this file.** The replacement checks that the walk's roots equal `pyproject.toml`'s wheel packages and that **named anchors** are listed (still names, kept by hand). The check against `git ls-files` is what the *other* tripped scanned-file floors received (`tests/architectural/_scan_non_vacuity.py`), per the pull request body. The earlier version of the page had this right | `git show e7ad884e81:tests/architectural/test_src_reachability_guard.py \| grep -n -i 'ls-files\|pyproject\|anchor'` |
| 9 | "Authored pack content sat in both Core and Open Packs for five days" (explanations, H1) | Open Packs `ab21a1b`; Core `3f6ef61fc3` | **IMPRECISE / not reproduced.** The built-in pack was seeded in Open Packs on 11 October ("seed the Spec Kitty built-in pack from core"); Core stopped tracking `packs/built-in` and `packs/internal` on 19 October: **eight days**. (The internal pack was homed on 17 October, two days.) No measure I tried gives five. "68 days" for Mission Type content in the same row was not checked | `git -C open-packs log --diff-filter=A --reverse --format='%h %aI %s' -- packs/built-in \| head -1`; `git show -s --format=%aI 3f6ef61fc3` |
| 10 | References field "went from 47 files to 152" (chains §1, April excision) against "grew from 47 files to 151" (chains §2, graph, What enlarged it; explanations, explanation 6) | Core `db451b8fe2`, `v4.0.0rc1`, first-parent tip of 18 Oct | **IMPRECISE (inconsistent).** Both reproduce under different scopes: 152 = `packs/` at rc1; 151 = `packs/built-in` at rc1 and at 18 October. 47 after the excision is right (55 before) | `git grep -l -E '^references:' v4.0.0rc1 -- packs \| grep -cE '\.ya?ml$'` → 152; `… -- packs/built-in` → 151 |
| 11 | "54,130 lines of Python on 28 August" (chains §2, How much of the work was moving) | Core `2b5335cf81~1`; first-parent tip of 28 Aug `fc4acaa897` | **IMPRECISE (date).** 54,130 is `src/doctrine` + `src/charter` at the parent of the move commit, dated **29 August**. The last first-parent commit of 28 August has 53,907. 54,776 and 77,154 are right | `E=$(git hash-object -t tree /dev/null); git diff --numstat $E 2b5335cf81~1 -- src/doctrine src/charter \| awk -F'\t' '$3 ~ /\.py$/{a+=$1} END{print a}'` |
| 12 | "the 19 remaining comparisons against a type identifier are all against research or documentation, each marked a transitional limitation" (chains §5, What survived) | result tree, `src/**/*.py` | **IMPRECISE.** 19 and "none against software-dev" are right. A "Transitional limitation" comment stands within 25 lines of 13 of them; 5 more (`mission.py:230`, `requirement_mapping/grammar.py:199,290,365,382`) are in files that carry one such comment elsewhere; **`doc_analysis/doc_state.py:230` has none in the file** | `git grep -n -E "(==\|!=)\s*[\"'](software-dev\|research\|documentation)[\"']" e7ad884e81 -- 'src/*.py'`; `git grep -n -i transitional e7ad884e81 -- src/specify_cli/doc_analysis` (empty) |
| 13 | "that conclusion was reached on 21 and 22 December, when the Operator ruled that Purpose before proxy overrides the 'concrete floor' wording (Core issue 8399)" (chains §4, Reading) | Core issue 8399 and its three comments; pull requests 8425, 8429, 8430, 8439 | **IMPRECISE.** The ruling is dated **21 December** only (comment of 2026-12-21T19:31Z: "Purpose before proxy already overrides it."). All three comments on issue 8399 are of 21 December. The 22 December rulings I found (in the four pull requests) concern which gates and tooling to retire | `curl -sS 'https://api.github.com/repos/open-kitty/spec-kitty/issues/8399/comments'` |
| 14 | "Kept gates found real defects …: a migration that deleted a copy with a raw unlink outside the destructive guard (`5758a51e82`); non-ASCII paths breaking the path-listing seam (`cf0a9bacad`); … direct imports the status boundary forbids (`3ef14e5ea1`)" (chains §3, What survived; explanations, Useful assurance) | the four commit messages | **IMPRECISE for three of four.** `5758a51e82` and `3ef14e5ea1` describe the defect and the boundary it broke; neither message says a gate found it. `cf0a9bacad` says the raw listing "quoted non-ASCII paths and broke the path-listing **gate**". Only `3caa8d8915` says it in terms: "bypassed three seams", "Seven architectural cases were red" | `git show -s --format=%B 5758a51e82 cf0a9bacad 3caa8d8915 3ef14e5ea1` |
| 15 | "The completion test of the August record reproduces exactly: 48,245 occurrences" (chains §2, The programme's own measure) | record `2026-08-22-2` at `46ad687de0`, `2d146b7fcf`, `2554bd13ad^1`; pull request 3664 comments | **IMPRECISE.** 48,245 / 42,407 / 38,506 all reproduce with the four-root exclusion. But every version of the record's text says **48,328** (one exclusion root); 48,245 is the four-root figure in pull request 3664's comments of 23 August | `git show 2554bd13ad^1:docs/adr/3.x/2026-08-22-2-*.md \| grep -n '48,'` |
| 16 | "wire pipeline into mission execution" (chains §6, Choice) | Core `f0b5172eee` message | **NOT VERBATIM (case only).** "Issue 1 (BLOCKING): **W**ire pipeline into mission execution" | `git show -s --format=%b f0b5172eee \| head -1` |
| 17 | "In November two defects were fixed, with regression tests and a paragraph in the user guide" (chains §6, Repair after the decision to retire) | Core `47091926c2`, `e660f3e99e`, `f4534cce72` (#7065); `45c1e8ffa9` (#7669) | **IMPRECISE.** Only #7065 came with a documentation paragraph (`f4534cce72`). #7669 came with a test and a changelog fragment. Dates and "fifteen and seventeen weeks" are right | `git log --format='%h %aI %s' --grep='#7065' origin/main; git show --stat 45c1e8ffa9` |
| 18 | "In the same file, named anchors had needed three edits in 86 days of ordinary change" (explanations, What the cases suggest 3) | history of `tests/architectural/test_src_reachability_guard.py` | **IMPRECISE.** Three edits to names is right (`f5c15f9f88` an anchor; `b89f353c89` and `f7867c1063` a data-package name), but only the first is an anchor, and the third (20 December) is the removal itself, not ordinary change. chains §4 states it accurately | `git log --format='%h %cs %s' --follow origin/main -- tests/architectural/test_src_reachability_guard.py` |
| 19 | The opposed reviewer's blockquote ("governance was the product direction … not of accreted liability") and "The opposed reviewer drew ten removed source files at random: five lay outside …" (explanations, An opposed reading; Limits) | `./evidence/reviews.md`, which both passages cite | **NOT FOUND.** `evidence/reviews.md` did not exist at 17:50 UTC, so neither the quotation nor the draw could be checked. The figures offered in support of the dissent do check: 703 and 4,438 commits (no merges, committer date UTC), release candidates on 2, 8 and 15 October and 9 November | `ls /home/user/wayfinder/docs/research/operation-ancestral-debt-2026-12/evidence/` |

Smaller notes that I do not count as problems: the Mission `ci-coverage-honesty` was created
on 25 September UTC (`meta.json` `created_at` 2026-09-25T19:14Z) and the guard commit is
26 September; `c2b66f1520`'s 185 files include 3 under `.github` (14 lines), so "lines of tests"
is 23,909 of 23,923; the seam commit `bad92c8f61` is 13 October in UTC (14 October by committer
local date); "gate instead of fix" (explanations, relation table) is this research's own
shorthand and is not a phrase in the architectural-coherence pages; `286ff15b29` says the stale
graph was "caught by regenerate-graph --check" upstream while the blocked command was caused by
missing step contracts, which the page compresses.

## New in the rewritten pages, checked

| Claim | Source | Result |
|---|---|---|
| "106,107 lines of Python when it was removed" (explanations, premises) | `classify.py` rule A1 re-applied to `git diff -M50% --numstat B T -- src` | CONFIRMED (358 files) |
| "One week after it was introduced it was 20% of `src`; at the base it was 19%"; "`src` grew 4.7 times and `tests` 13 times" | `line-series.txt` rows re-derived for 1 Feb and the base: 1 March (15,595 + 2,468 + 5,029) / 115k; base (96,561 + 6,392) / 539,693; 539k/115k; 1,467k/110k | CONFIRMED |
| "about three and a half days (18 December 07:20 UTC to 21 December 20:56 UTC)"; "5 hours 45 minutes" | `6d9b7fca4a` (committer time 07:20:04Z; authored 04:24Z); API `/pulls/8393` created 15:11:45Z, merged 20:56:30Z | CONFIRMED |
| "28% of Core's production Python, 24% of its test Python, 16% of its gate code"; "2.3 lines of test for each line of source, against 2.7" | `git diff --no-renames --numstat B T`: 145,254 / 512,710; 339,492 / 1,406,624; 18,780 / 120,400; 339,492 / 145,254; 1,406,624 / 512,710 | CONFIRMED (gross removals; net is 27%, 23%, 14%) |
| "commits on main rising from 703 in May to 4,438 in November"; release candidates 2, 8, 15 October, 9 November | `TZ=UTC git log --no-merges` by committer month; tag dates rc5 to rc8 | CONFIRMED |
| "from 4 November to the base its net growth was 185 lines"; "kept growing for fifteen days" (chains §1) | `src/charter` Python: 68,078 (before 19 Oct), 76,969 (before 4 Nov), 77,154 (base) | CONFIRMED |
| "Keep governance artifacts local-first and repository-native"; "doctrine selection/generation to an external service"; "written the day after the code landed" | `933849cdd5` record; code `e4adfd7c8f` 22 Feb | CONFIRMED |
| "Constitution should never be a requirement" | `B:kitty-specs/011-…/spec.md:30` | CONFIRMED |
| "has **two authorities for one concept**"; "the graph is largely a **build output** of the surface it was meant to replace" | record `2026-07-26-1` Context and lines 53–54 | CONFIRMED verbatim |
| "surfaced as ~80 failures across ~35 test files" | `T:…/research/tracer-tooling-friction.md` | CONFIRMED verbatim |
| "A **goodness floor** — … so the pin must be chased forever."; "23 value-moving commits in 63 days"; "0" | record `2026-09-14-1` lines 94–97, 126, 124 | CONFIRMED verbatim |
| "pinned within a margin of live" (explanations 6) | same record line 95 | CONFIRMED |
| "does **not** carry built-in path/artifact data equivalent to legacy `mission.yaml`, and the two encode *different concerns*"; "is the **full #2652 epic** … not this slice" | `B:kitty-specs/mission-type-canonical-source-01M302V9/spec.md`, Re-scope section | CONFIRMED, elision marked |
| "until Mission C retires the seed"; "two shims (32 and 33 days)"; "four alias layers after 38 days" | `B:tests/architectural/test_glossary_pack_parity.py`; `58105021db`/`6bb119d0d0`, `ae2f2af540`/`93dcbd7548`; record `2026-10-06-2` (four layers listed), 29 Aug → 6 Oct | CONFIRMED |
| Lane commits `5ffe19a88e` (39 minutes) and `91081bbe17` (69 minutes) after `f7867c1063`; `cb7f953327` retires the tracker on main | commit times 02:35:06Z and 03:05:18Z; `cb7f953327` deletes `src/specify_cli/tracker` | CONFIRMED for the times and the deletions; that each removed exactly one listed package is the reviewer's reconstruction, NOT CHECKED |
| "one broke two days later on a legitimate rename (`f5c15f9f88`), and the named data packages were edited on 9 October and again on 20 December" | diffs of `f5c15f9f88`, `b89f353c89`, `f7867c1063` | CONFIRMED |
| "Nothing in the Mission's record ties the line to `DIRECTIVE_043`" | `git grep -c DIRECTIVE_043 B -- kitty-specs/ci-coverage-honesty-01M3CZVN` (no match) | CONFIRMED |
| Earlier catches `286ff15b29`, `d89b1673f9`, `a8a7b9f853` | commit messages ("Caught by test_builtin_pack_provenance_ratchet"; "Caught by the always-on architectural shard") | CONFIRMED (see note on `286ff15b29`) |
| Candidate tests `test_workflow_software_dev_default_is_byte_stable.py`, `test_softwaredev_roundtrip.py` exist | `git ls-tree -r B tests` | CONFIRMED |
| "ratio of test to source lines rising from 0.8 to 2.7" | 51,879 / 64,814 on 1 Feb; 1,467k / 539k at the base | CONFIRMED |
| "Unattended throughput (CG-MEC-012)" | Common Ground README:176 "Unattended throughput reinforcing liability production" (a hypothesis) | CONFIRMED |
| "Assurance boundary mismatch … nearest CG-PRA-002 and CG-PAT-013" | Common Ground README:302–304 | CONFIRMED |
| "The Operator's note of 21 December on Core issue 8399 already says the gate tactics are to be revisited with the charter amendment" | issue 8399 second comment ("with ADR `2026-09-30-1` and the referenced tactics revisited alongside") | CONFIRMED |
| "nothing reads that file" | `T:…/research/tracer-tooling-friction.md` | CONFIRMED verbatim |

## Chain 4 in full (priority 2)

| Claim | Source checked | Result |
|---|---|---|
| Floor `assert len(packages) > 200` at introduction `f290c7c3af` (26 Sept) | `git show f290c7c3af:tests/architectural/test_src_reachability_guard.py` line 105 | CONFIRMED |
| Unchanged at the base | `git show B:…` line 107; `git log -S'len(packages) > 200'` shows only `f290c7c3af` and the lowering commit | CONFIRMED |
| "For 86 days. The number was never touched." | 26 Sept → 21 Dec = 86 days (85 to the lane commit of 20 Dec, 85.8 to the base) | CONFIRMED |
| Lane commit `f7867c1063` (20 Dec, 01:56 UTC) first lowered the floor; landed as `76775a11e1` | `git show f7867c1063`; `git log --all -S'>= 156'` | CONFIRMED (revised text). `76775a11e1` author time is 09:40 UTC 21 Dec, committer 20:56 UTC |
| Comment quote "Floor lowered from > 200 to the measured count after the cut (core-consumes-only-01MA3P9W, WP05): deleting charter and glossary left 156 enumerated packages" and `>= 156` | diff of `76775a11e1` and `f7867c1063` | CONFIRMED verbatim |
| CI: head `bd4733f76b`, 15:16 UTC, `assert 152 >= 156`, "8 failed, 768 passed", job 156879844855 of run 50831480534 | API `/actions/jobs/156879844855` and its log (lines 1276, 1407) | CONFIRMED (log adds "1 skipped") |
| "about 37 hours"; "replacement authored 22 minutes later" | 20 Dec 01:56 → 21 Dec 15:16 = 37 h; failure 15:16:45, `4eaaa7d48b` authored 15:38:42 | CONFIRMED |
| `4eaaa7d48b` replaces the count; Operator ruling 21 Dec; pull-request-body quote "with wheel-package and named-anchor checks instead of `>= 156`" | commit message; API `/pulls/8393` body | CONFIRMED verbatim |
| FR-002 quote | `B:kitty-specs/ci-coverage-honesty-01M3CZVN/spec.md` line 99 | CONFIRMED verbatim |
| Spec "asks for the baselines and does not mention a count" | same file (SC-002 two baselines; no floor, no "200") | CONFIRMED |
| ADR `2026-09-14-1` accepted twelve days before | ADR front matter; `25aa8b783b` (accept, 14 Sept) | CONFIRMED |
| "punished the behavior it exists to encourage" | ADR line 28; issue 4315 body | CONFIRMED |
| "23 changes of the number in 63 days, no real catch" | ADR "23 value-moving commits in 63 days"; bucket D = 0 | CONFIRMED |
| "has a natural fixed point (zero)"; "has no fixed point … so the pin must be chased forever" | ADR lines 93–97 | CONFIRMED, elision marked |
| "outright"; "do not re-pin it. Re-pinning, even to a low and stable value, keeps the concept, the vocabulary and this ADR alive as load-bearing" | ADR lines 258–262 | CONFIRMED verbatim |
| "no future reviewer reads the deletion below as weakening DIRECTIVE_043" | ADR lines 78–79 | CONFIRMED verbatim |
| Per ratchet, "as the issue that prompted it required" | issue 4315 body ("Not a blanket removal without that adjudication") | CONFIRMED |
| Directive wording "the gate must have a concrete floor" stayed | ADR "changes no doctrine"; Open Packs `c29d6da` directive line 11 | CONFIRMED |
| Second failure "tighten the floor to the honest live census", a count of violations fallen to zero | CI log line 1174: `INLINE_META_READ_FLOOR (2) … above the live count (0)` | CONFIRMED verbatim |
| Fair to call it "the margin clause the September ADR had kept as the gate's real guard"? | ADR lines 276–279: "the inline-read ceiling (`INLINE_META_READ_FLOOR = 7`), its margin (mechanic 2 — the actual non-vacuity guard …)" | CONFIRMED: it is that clause (`test_inline_meta_read_gate.py::test_inline_meta_read_floor`). The ADR's words are "the actual non-vacuity guard" |
| Commission specimen quote | `commission.md` line 186 | CONFIRMED |

## Chain 7 (priority 3)

| Claim | Source | Result |
|---|---|---|
| `6a49ef62ce` "refuse projects below the 3.2.7 upgrade floor" | subject line | CONFIRMED |
| `b5ad5b5cd8`: 124 files, 59 in, 16,689 out; "102 migrations and 6 helper modules"; 12 Dec | `git show --shortstat`; body; 102 `m_*.py` + 6 other deletions | CONFIRMED |
| Two quotes ("A project at the floor …"; "each for a live responsibility named on a comment line") | commit body | CONFIRMED verbatim |
| `c2b66f1520` 185 files, 23,923 removed; "next commit" | shortstat; parent is `b5ad5b5cd8` | CONFIRMED |
| "about 1.4 lines of test for each line of migration" | 23,923 / 16,689 = 1.43 | CONFIRMED |
| `c51ae6b5de` "re-pin the census floor"; a count re-pinned | subject; diff `_FILES_SCANNED_FLOOR = 56` → `55` | CONFIRMED |
| `6e754c4097` "the census no longer derives" | subject | CONFIRMED |
| "nine days before Saving Grace" | 12 Dec → 21 Dec | CONFIRMED |
| "154 were in the tree at the eighth release candidate" | see problem 1 | **WRONG** |
| "imported by 138 files outside it" | Wayfinder `docs/research/operation-bring-down-the-house/findings.md:239` | CONFIRMED |

## Chain 3 (priority 4)

| Claim | Source | Result |
|---|---|---|
| `DIRECTIVE_043` first commit `4d2cbddf17`, 1 July, `enforcement: required` | `git log --diff-filter=A`; file | CONFIRMED |
| "Adding a process rule or documentation reminder … is non-compliant" | `integrity_rules[0]` (source continues "with this directive") | CONFIRMED |
| Standing Order 5 first wording | `03d19bb988:.kittify/charter/charter.md` lines 69–71 (1 July) | CONFIRMED verbatim |
| "The gate must fail if the live count drops below this floor"; "all relevant calls are removed" | tactic at `4d2cbddf17` | CONFIRMED verbatim |
| "Subagent-implemented code may not see this charter" (6 April) | `2c1e8ee5d7`; `B:.kittify/charter/charter.md:819` | CONFIRMED |
| 49 gates deleted; 16 in August, 17 in October; nine after the Charter repository existed | `git diff --no-renames --name-status B T` (49 D); `deleted-gates-intro.txt` (4 rows re-derived with `git log --diff-filter=A --follow`); Charter first commit `7bd2e4bb7` 2026-10-13 | CONFIRMED |
| "229 of 278 gate files"; "82%" | 278 `test_*.py` under `tests/architectural` at B, 49 deleted | CONFIRMED |
| Eight numeric floors re-pinned | `git diff -U0 B T -- 'tests/architectural/*.py'`: 1325→960, 53→33, 3500→3430, 600→489, 2400→1500, 1825→1472, 20→18, 2→0 | CONFIRMED |
| "88 surviving gate files were edited"; "141 were neither deleted nor edited" | see problem 4 | **IMPRECISE / WRONG** |
| 13,787-line record of 1,973 removed tests | `T:tests/architectural/data/removed_tests.json` | CONFIRMED |
| "46 of 1,973 removal records carry all three" | same file | CONFIRMED (46 carry "Guarantee:" with consumers and consequence; 53 carry the "Guarantee:" label; 51 contain all three words) |
| The two guarantees' record text | see problem 2 | **NOT VERBATIM for one** |
| The four catches | see problem 14 | **IMPRECISE for three** |
| "alone reds about 90 CI-wiring tests"; "transcribed across five files" | `T:kitty-specs/core-consumes-only-01MA3P9W/research/tracer-tooling-friction.md` | CONFIRMED verbatim |
| "Never delete a test to make a build pass" | `B:docs/development/reference/quality-and-tech-debt-standing-orders.md` | CONFIRMED |
| "drifting the same way the artifact-kind vocabulary did before #5409" | issue 5825 body | CONFIRMED |
| "clears nothing … and there is no exit" | `f1f701d6e8` message | CONFIRMED, elision marked |
| "durability gates" | `B:kitty-specs/doctrine-charter-split-unification-01KZ0SRB/plan.md` and two gate files | CONFIRMED |
| "up to 174 distinct agent sessions committing in one month" | `git log B --since=2026-04-01` by `Claude-Session` trailer: October = 174 | CONFIRMED |
| 81 landed commits | API `/pulls/8393` `commits: 81` | CONFIRMED |
| "37 of 81 … 28 on a narrow reading"; twenty gate families 9/6/5; sample of 43; 21/7/4/3; 13 of 49 | delegate T3 classification | NOT CHECKED (judgement; page matches the delegate report) |

## Chains 1, 2, 5, 6 (priority 5)

| Chain | Claim | Source | Result |
|---|---|---|---|
| 1 | 77,154 lines of Python in `src/charter` at the base (248 files) | `git diff --numstat <empty> B -- src/charter` | CONFIRMED |
| 1 | Pull request 348: 69,822 lines, 41,384 in one commit | API `/pulls/348` (+69,822, 712 files, merged 4 Apr); `623057f978` (+41,384) | CONFIRMED (revised text) |
| 1 | "rebuild" issue three days later | issue 461 created 7 Apr | CONFIRMED |
| 1 | ADR `2026-02-23-1` quote, option 3, "local-first and repository-native", deciders are teams | `933849cdd5:architecture/adrs/2026-02-23-1-…` ("Deciders: CLI Team, Architecture Team") | CONFIRMED. The base copy says "charter bundles"; the page correctly quotes the original "constitution bundles" |
| 1 | April excision `db451b8fe2`, 14 April; quote "no fallback, no backwards compatibility, just excise it" | commit; `B:kitty-specs/excise-doctrine-curation-…/spec.md` | CONFIRMED |
| 1 | `include_proposed` gone at the excision, back next day (`ec843dd7f8`, 15 Apr), "no effect" at the base | `git grep -o include_proposed`: 22, 0, 20, …, 14; `B:src/charter/activation/catalog.py:237,319,354` | CONFIRMED |
| 1 | Extractor 514 → 2,166; Mission "NOT YET SPECCED" at the base | `8fe5fa24d4`, `B`; `B:kitty-specs/drg-edge-migration-extractor-retirement-01KYFV8C/spec.md` | CONFIRMED |
| 1 | 3,049-line module cut to 632 | `v3.2.0:src/charter/context.py`, `v4.0.0rc1:src/charter/activation/context.py` | CONFIRMED |
| 1 | 53,179 lines in October | `3f6ef61fc3` (648 files, −53,179), 19 Oct | CONFIRMED |
| 1 | 236 list; "Mission work is complete when the 29 failing-first assertions …"; "so that existing users retain …"; "extractable in principle"; "The corpus is the only gate for the later switch-over"; "Constitution should never be a requirement" | `bad92c8f61` (236 rows), record `2026-10-16-1`; specs; record `2026-08-02-1`; issue 6099; Mission 011 spec | CONFIRMED (6 items; the issue 832 quotation is problem 6) |
| 1 | Dated steps: 2 Aug, 16 Aug, 3 Oct, 18–19 Oct, 3 Nov, 16 Dec | ADR files at B; Charter ADR-0008/0010 first commits; Charter ADR-0055 (`decision_date` 2026-11-03); Wayfinder ADR-0007 | CONFIRMED |
| 1 | Two charter packages for thirteen days | 4 Apr → `0781726230` 17 Apr | CONFIRMED |
| 1 | 47 → 152 files | see problem 10 | **IMPRECISE** |
| 1 | Doctrine shim "deleted 32 days after it was added" | authored 29 Aug (`58105021db`), deleted 30 Sep (`6bb119d0d0`); 30 days by commit date | CONFIRMED |
| 2 | 261 renames; +876/−959; 20,872 → 20,796; 349 tests and 35 gate files; M2b 102 renames, 333 and 25 | `git show -M50% 2b5335cf81`, `4e8fc05969` (the +876/−959 needs the delegate's path set `P`) | CONFIRMED |
| 2 | First 4.0 release candidate fifteen days after; no 3.3 | `v4.0.0rc1` 13 Sep; `git tag -l 'v3.3*'` empty | CONFIRMED |
| 2 | ADR `2026-08-22-2` quotes (three), "per operator", deciders | ADR at `46ad687de0`; pull request 3664 comment 2026-08-23 | CONFIRMED |
| 2 | ADR and dossier deleted by merge `2554bd13ad` eight days after landing | `git diff --name-status 2554bd13ad^1 2554bd13ad` (56 D); 28 Aug → 5 Sep | CONFIRMED |
| 2 | ADR `2026-10-06-2`: "no removal milestone, so in practice they are permanent", "is not in the repository", "The old names are removed, not deprecated", "Persisted project state is rewritten once, not shimmed", decider the repository owner | `B:docs/adr/4.x/2026-10-06-2-…` | CONFIRMED |
| 2 | 90 commits; 69 under 100 lines | delegate command re-run | CONFIRMED (the 1/8/7/5 split not re-derived) |
| 2 | 48,245 / 42,407 / 38,506 | `git grep -a -i -o doctrine` with four exclusions | CONFIRMED (see problem 15 for attribution) |
| 2 | 122 edges, 2,223 lines; 11,085 and about 4,500; 365 to 390 files; 943-line migration | `B:src/charter/offering/drg/…`; retirement spec line 38; `m_4_0_0rc6_charter_pack_cutover.py` | CONFIRMED |
| 2 | ADR `2026-07-26-1` quote; "bootstrap-then-authoritative"; "the authoritative source"; spec quotes; "That tax was paid on #3800, #3806, and #3807"; "retargeted, never deleted (…)"; "never built/published"; "This is an architectural refactor, not a term flip"; issue 3732 quote | ADR lines 53–54 and Context; `8fe5fa24d4` message; `drg-phase-zero` spec; issue 3818 comment 2026-08-31; `charter-code-topology` spec and contract; issue 3732 body | CONFIRMED (bold markup dropped in two) |
| 2 | Charter and Open Packs carried the decision out on 5 to 7 November | Charter ADR-0064 (`decision_date` 2026-11-05, `fb87f5162` 6 Nov); Open Packs `b718609` 5 Nov, `b07f21f` 7 Nov | CONFIRMED |
| 2 | 54,130 on 28 August | see problem 11 | **IMPRECISE** |
| 5 | Comparisons 0 / 12 / 19 / 29, 19 at the result | delegate regex at `v0.6.0`, `v2.0.0`, `v3.2.0`, rc1, rc9, B, T (excluding `upgrade/migrations` and tests) | CONFIRMED |
| 5 | 866 Missions, 844 software-dev, no custom type or selected workflow | `git grep` over `kitty-specs/*/meta.json` at B | CONFIRMED |
| 5 | Mission 001 quotes (two); "Software-dev mission extracted from existing templates"; "defined as proof of concept" | `bc9ceed9fb` spec; `3428436757` message | CONFIRMED |
| 5 | CLI bridge quote | `v2.0.0:src/specify_cli/missions/software-dev/mission-runtime.yaml:9` | CONFIRMED (inner double quotes rendered as single) |
| 5 | 21 Sept re-scope: "extend, not retire", "golden shards remain green", operator decision | `B:kitty-specs/mission-type-canonical-source-01M302V9/spec.md` | CONFIRMED |
| 5 | 845 → 935 | see problem 3 | **WRONG** |
| 5 | "each marked a transitional limitation" | see problem 12 | **IMPRECISE** |
| 5 | 22 Oct frozen forks: 19 files, 69 fingerprints, guard test, "frozen in place" | `B:…/m_4_0_0rc8_retire_stale_mission_template_forks.py`; `B:tests/runtime/test_frozen_migration_template_sources.py` | CONFIRMED |
| 5 | "byte-identical action sequence …"; "holds no hardcoded per-type knowledge"; ADR 14 July quote; "at three disjoint points"; "a power user"; 160, 302, 307 days | specs, `docs/architecture/mission-type-resolution.md`, ADR `2026-07-14-2` lines 58–62 | CONFIRMED |
| 6 | 64 commits on 2026-02-16; Mission 041 | `git log -- src/specify_cli/glossary src/glossary`; `meta.json` | CONFIRMED |
| 6 | `execute_with_glossary` has no caller in `src` at v2.0.0, v3.2.0, the base | `git grep` (definition, re-exports, docstrings only) | CONFIRMED (3 of the 13 revisions) |
| 6 | ADR `2026-07-21-2` "provably dead", Accepted 21 July | ADR at B | CONFIRMED |
| 6 | November fixes #7065, #7669; functions reached only from `middleware.py` | `47091926c2`, `45c1e8ffa9`; `git grep` at B | CONFIRMED (see problem 17 for the user-guide detail) |
| 6 | 8,132 lines in eleven test files; `src/glossary` 6,392 lines | base tree | CONFIRMED |
| 6 | Issue 6562 quote; "accept documented-but-unwired as the steady state"; "The successor is not yet delivered"; ruling of 19 December | issue body; `B:…/dead-port-disposition-01M1TZVN/design-notes/WP02-glossary.md`; closing comments on 2727, 5236, 5238; `T:…/core-consumes-only-01MA3P9W/spec.md:355–358` (Round 7 rulings) | CONFIRMED |
| 6 | 64% eleven days after; shim removed in 33 days | 13,920 at `25637803c1` / 21,641 at B; `ae2f2af540` 1 Jun → `93dcbd7548` 4 Jul | CONFIRMED |

## explanations.md (priority 6)

| Claim | Source | Result |
|---|---|---|
| Hypothesis table numbers (13 Oct, about ten weeks; 29 and 19 comparisons; 49 and 28; nine, six, five of twenty; generator "quadrupled"; 32 and 33 days; 102 migrations; 38 days) | as above | CONFIRMED except "five days" (problem 9), "the other 1,147" (problem 7) and the delegate classifications (NOT CHECKED) |
| "`src` as a whole grew about eightfold"; "about a fifth of `src`" | 64,814 lines on 1 Feb → 539,693 at B; `src/charter` 96,561 + `src/glossary` 6,392 | CONFIRMED (revised text) |
| Open Packs observation at `c29d6da` | `git show c29d6da:packs/foundation/directives/043-….yaml` line 11; tactic lines 5, 9, 29, 44 | CONFIRMED |
| "26,861 of the tree's 43,431 files are Mission records and 5,755 are Op records" | `git ls-tree -r --name-only B` by top directory | CONFIRMED (75.1%) |
| ADR-0007 quotation | `docs/adr/0007-core-executes-work-and-consumes-established-governance.md` (the ADR itself quoting the Architect's correction of 16 Dec) | CONFIRMED verbatim |
| "provably dead" 21 July; "should eventually be deleted" 14 July; "until it is retired" 19 October; "until Mission C" | ADRs; `B:docs/adr/4.x/2026-10-12-2-…:21`; `B:tests/architectural/test_glossary_pack_parity.py` | CONFIRMED |
| Open Packs issue 453 cited by the pull request | API `/pulls/8393` body | CONFIRMED |
| "uncorroborated"; "intent, responsibility migration and complexity genealogy"; "How it came to be so was not read"; "a good index" | Wayfinder Ghost Fleet README:90; `plans/research-programme.md`; Clockwork `implementation-archaeology.md`; Crossroads `capital-inventory.md:634` ("a good *index*") | CONFIRMED |
| CG-PAT-011 Content Duplication as Capability Compensation | `patterns-and-anti-patterns.md:566` | CONFIRMED, use consistent |
| CG-PAT-012 The Configurable Monolith (apparent versus actual configurability); "unlocated" specimen; loop a candidate model | lines 620–700; README:194 (CG-MOD-001 "not a demonstrated repeated cycle") | CONFIRMED, use consistent |
| CG-PAT-013 Inverted assurance | line 804 ("built from the mechanism outwards") | CONFIRMED, the page's "not established" reading is consistent with the definition |
| CG-MEC-001 Competing semantic authorities ("defined across components") | `mechanisms-and-models.md:98` ("two or more components each hold their own copy") | CONFIRMED |
| CG-MEC-002 Methodological entanglement | line 185 | CONFIRMED |
| CG-MEC-005 Repair of a superseded responsibility | line 490 | CONFIRMED |
| CG-MEC-017 Incidental-verification rigidity | line 1137 | CONFIRMED (whether the removal "preserved behaviour" is the page's premise, not checked) |
| CG-MEC-018 | — | Not used on either page |
| CG-PRA-001 Responsibility-based retirement | `remediations.md:81` | CONFIRMED, use consistent |
| Glossary terms (structural ossification excludes intended boundaries; Compensatory Complexity Accumulation; Historical Calcification; transitional, vestigial; assurance debt) | `docs/context/glossary.md:541–590` | CONFIRMED |
| "Assurance-Induced Retention" absent from Wayfinder at `a2c93a2` | `git grep -i 'assurance-induced' a2c93a2` (empty); present only in the new untracked research folder | CONFIRMED |
| "Assurance boundary mismatch" and "Administrative Reality Substitution" uncatalogued | neither has a CG identifier; the second is in Common Ground README's leads table, the first only in the handover of 21 Dec and the commission | CONFIRMED |

## Not checked

- chains §2: 39% of churn and "about 126,800 lines moved untouched"; "one file lived at four paths";
  "eleven physical moves"; "six alias layers"; "equality canaries in five test files"; "three of them
  private names"; the residue paragraph (three gates, 55 fixtures); the 1 / 8 / 7 / 5 split of the 90.
- chains §1: "632 dedicated test files and 47 gate files" (my nearest counts: 628 `.py` files under
  `tests/charter`, `tests/charter_offering`, `tests/doctrine`; the definition is not stated);
  "about 2,700 lines" in February; "three whole-tree renames"; "activation state in three homes";
  Missions 043 and 044; the claim that no Core commit read the service before mid-December.
- chains §3: issues 5409, 6006, 6496, 2977, 6388, 6741; the delegate's classifications (37 of 81 and
  28; twenty families; the sample of 43; 21 / 7 / 4 / 3; 13 of 49); "four tests were restored".
- chains §5: "six generations"; `workflow.phases` and `validation.checks` read only by a display
  (I saw readers only in `mission.py` and the `mission`/`mission-type` command at four revisions,
  which is consistent, but did not read the call sites); the April, user and `qa` episodes; "around
  1 September".
- chains §6: ten of the thirteen revisions; "eight homes"; "about 25,000 lines of tests that name it"
  (21,641 path-named confirmed; the 25,285 union of path-named and importing files not re-derived);
  pipeline feature counts (five layers, four scopes, three modes, eight events).
- chains §4: "about 222 packages … and about 239 at the base" (the reviewer's re-implementation);
  "the pull request's first complete run of the fast gates"; "a fourth at closeout".
- explanations: "Mission Type content sat in both for 68 days"; "nine dated records … at least four
  changed the destination"; "34 also name an issue"; "one of them is named in at least five commits";
  statements about other Wayfinder research in the relation table beyond the quotations; Keystone D8;
  the ruling of 22 December on what Core must not infer.
