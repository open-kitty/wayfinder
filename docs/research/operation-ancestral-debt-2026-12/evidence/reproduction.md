---
okf_version: "0.2"
title: "Operation Ancestral Debt, evidence: reproduction"
description: "The revisions and commands behind the measurements of Operation Ancestral Debt's census, chronology and count-floor specimen."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, ancestral-debt, core, reproduction]
related:
  - research/operation-ancestral-debt-2026-12
  - research/operation-ancestral-debt-2026-12/census
---

# Operation Ancestral Debt, evidence: reproduction

*Research evidence. The commands the research session ran itself. Each
delegate's report ends with its own.*

## Compositions

| Repository | Revision | Use |
|---|---|---|
| `open-kitty/spec-kitty` (Core) | `fc3e52318e202c16074e7ad3d464f53d13a21107`, main on 22 December 2026 | History; full clone, all blobs |
| Core, base before the removal | `eacde182c899cac434fd64e08293af5fe5b30e51` | "Before" |
| Core, result | `e7ad884e81fc68688d7131fc9a81c4669f154c2f` | "After" |
| Core, pull request head | `0bed5831428fdb9b56ca0c5d5ffe19762c57b8e5` (`refs/pull/8393/head`) | Tree identity with the result |
| `open-kitty/open-packs` | `c29d6da` (21 December 2026) | Preservation check; the directive and tactic text |
| `open-kitty/spec-kitty-charter` | `203b78a47` (22 December 2026) | Dates and decision records only |
| `open-kitty/wayfinder` | `a2c93a25bb6f507560025b1a503fef5429236051` | Prior research and the reference |

Nothing was run from any of them. The released Spec Kitty 4.0.0rc9 was the
instrument for the work itself (one governed Op), not a subject.

## Baseline

```sh
B=eacde182c899cac434fd64e08293af5fe5b30e51; T=e7ad884e81fc68688d7131fc9a81c4669f154c2f
git fetch origin refs/pull/8393/head:refs/remotes/pr/8393
git merge-base pr/8393 origin/main              # eacde182…
git rev-list --count origin/main..pr/8393       # 81
git rev-parse pr/8393^{tree} $T^{tree}          # identical
git log -1 --format='%P' $T                     # one parent
curl -sS https://api.github.com/repos/open-kitty/spec-kitty/pulls/8393   # merged_at, base.sha, head.sha
```

## Census

```sh
git diff --no-renames --shortstat $B $T                       # 3,211 files +87,361 −535,686
git -c diff.renameLimit=0 diff -M50% -l0 --shortstat $B $T    # 3,110 files +73,961 −522,286
git -c diff.renameLimit=0 diff -M50% -l0 --numstat -z $B $T > numstat-M.z
git -c diff.renameLimit=0 diff -M50% -l0 --name-status $B $T > namestatus-M.tsv
```

`numstat-M.z` is parsed into rows of (added, removed, old path, new path,
renamed) and classified by [classify.py](./classify.py), whose path rules are
the definition of the categories. As kept, the script reads a working
file of those rows that is not in this directory, so it documents the
categories and does not run as it stands.

Lines held by renamed files at the result:

```sh
awk -F'\t' '$1 ~ /^R/ {print $3}' namestatus-M.tsv | while read p; do git show $T:"$p" | wc -l; done | awk '{s+=$1} END{print s}'
```

## Line series

For each date, the first-parent commit on main before it, and for each tree
the lines of every file in it:

```sh
E=$(git hash-object -t tree /dev/null)
rev=$(git rev-list -1 --first-parent --before="2026-10-13 00:00:00 +0000" origin/main)
git diff --numstat $E $rev -- src/charter | awk '{a+=$1} END{print a}'
```

Output: [line-series.txt](./line-series.txt) (date, revision, tree, lines,
files).

## The deleted gates

```sh
awk -F'\t' '$1=="D" && $2 ~ /^tests\/architectural\/test_.*\.py$/{print $2}' namestatus-M.tsv   # 49
git log --diff-filter=A --format='%cs|%h|%s' --follow -- <path> | tail -1
```

Output: [deleted-gates-intro.txt](./deleted-gates-intro.txt) (date, commit,
subject, commits touching the file, path).

## The count floor

```sh
F=tests/architectural/test_src_reachability_guard.py
git log --format='%h %cs %s' --follow -- $F
git show f290c7c3af:$F | grep -n 'len(packages)'      # > 200, at introduction
git show $B:$F | grep -n 'len(packages)'              # > 200, at the base
git show 76775a11e1 -- $F                             # lowered to >= 156 (landed series)
git log --format='%h %aI %s' -S'len(packages) >= 156' origin/kitty/mission-core-consumes-only-01MA3P9W-lane-b -- $F   # f7867c1063, 2026-12-20T01:56Z: first written on the lane
git show 4eaaa7d48b -- $F                             # replaced by anchors
git show $B:docs/adr/3.x/2026-09-14-1-census-floor-ratchet-adjudication.md
curl -sS -L https://api.github.com/repos/open-kitty/spec-kitty/actions/jobs/156879844855/logs | grep -n 'assert 152 >= 156'
```

The four packages that separate 156 from 152 were reconstructed by the
opposed reviewer from tree listings, with a re-implementation of the guard's
listing that reproduces both counts; the session did not re-run it. The
commits are `5ffe19a88e` and `91081bbe17` on the lane, `cb7f953327` on main
and `25a1de6d88` in the landed series.

## The comparison retirement

```sh
git show --shortstat --format='%h %s' 6a49ef62ce b5ad5b5cd8 c2b66f1520 c51ae6b5de 6e754c4097
```

## Preservation check

```sh
awk -F'\t' '$1=="D" && $2 ~ /^src\// && $2 !~ /\.py$/ {print $2}' namestatus-M.tsv      # 122 files
git rev-parse $B:<path>                                    # blob id of each, in Core
git -C open-packs rev-list --objects --all --missing=allow-any | awk '{print $1}' | sort -u   # every object id in Open Packs' history
git -C open-packs ls-tree -r --name-only HEAD | awk -F/ '{print $NF}' | sort -u               # file names at its head
```

Output: [the 82 files matching neither](./authored-files-not-found-in-open-packs.txt).

## Tree composition at the base

```sh
git ls-tree -r --name-only $B | awk -F/ '{c[$1]++} END{for(k in c) print c[k], k}' | sort -rn | head
```

## The generating text in Open Packs

```sh
git -C open-packs show c29d6da:packs/foundation/tactics/architectural-gate-non-vacuity.tactic.yaml
git -C open-packs grep -n -i 'concrete floor' c29d6da -- packs
```
