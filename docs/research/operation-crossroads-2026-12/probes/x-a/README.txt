[Added on publication] Paths under /tmp/claude-0/... and /home/user/... are the research session's
scratch space and read-only checkouts. They are not kept. Files this text names that are not beside
it (source worktrees, virtual environments, work directories, large raw outputs) were not kept
either. See the README.txt at the top of probes/.

# X-A: how to re-run each step

Experiment X-A of Operation Crossroads (adaptation: one real step of the surviving Core toward
the D8 model). The record is `RECORD.md`. The change is `x-a.patch`. Nothing here is proposed
for merging.

All paths are absolute. `XA=/tmp/claude-0/s/766853066813/scratchpad/crossroads/x-a`.

## What is here

| Path | What |
|---|---|
| `RECORD.md` | The spike record |
| `x-a.patch` | The whole change against Core `e7ad884e` (B1), 12 files |
| `src/` | A detached git worktree of B1 with the patch applied and its own `.venv` |
| `supplied/` | The three mission-type directories as supplied to Core. `architectural-research` and `retirement` have a `work-unit/` folder added (lifecycle, its guards, their assets), copied unchanged from `../definitions/packs/crossroads-xdefs/` |
| `tools/enumerate_keys.py` | Step 2: the AST count of identifier-keyed sites |
| `tools/setup_research.sh`, `tools/setup_mission.sh` | Make a scratch project, one Mission, two units |
| `tools/journey_research.sh`, `journey_retirement.sh`, `journey_control.sh` | The journeys |
| `enumeration.txt`, `enumeration.json` | Step 2 output on B1 |
| `runs/b1/` | Transcripts on unmodified B1 (`*.before.txt`) and the hand-driven probe projects |
| `runs/xa/` | Transcripts on the changed copy (`*.after.txt`) |
| `testruns/` | pytest output (`after-set1.txt`, `after-set2.txt`, `table-mode-status.txt`), the file list for the second run, the failure classification. `after-set2.truncated-first-attempt.txt` is a run my own time cap cut at 98% |
| `TIMELOG` | Start and stop times (container clock, `date -u`) |

## From a clean shell

```bash
XA=/tmp/claude-0/s/766853066813/scratchpad/crossroads/x-a
B1SK=/tmp/claude-0/s/766853066813/scratchpad/crossroads/builds/b1-build/.venv/bin/spec-kitty   # unmodified B1
XSK=$XA/src/.venv/bin/spec-kitty                                                              # changed copy
```

Rebuild the changed copy from nothing (about two minutes):

```bash
git -C /home/user/open-kitty/spec-kitty worktree add --detach $XA/src-again e7ad884e81fc68688d7131fc9a81c4669f154c2f
cd $XA/src-again && git apply $XA/x-a.patch && uv sync --frozen
```

### Step 1: the definitions through unmodified B1

```bash
$XA/tools/journey_research.sh   $B1SK $XA/runs/b1/journey     # stops at finalize-tasks / move-task: see RECORD 4.1
$XA/tools/journey_control.sh    $B1SK $XA/runs/b1/control
cd $XA/src && .venv/bin/python -m pytest tests/specify_cli/missions/test_unfamiliar_mission_type.py -q -p no:cacheprovider
```

The first B1 probes (a research Mission with no units, then with units) were driven by hand;
the commands are in RECORD 4.1 and the projects are `runs/b1/proj` and `runs/b1/probe-extra`.

### Step 2: the enumeration

```bash
python3 $XA/tools/enumerate_keys.py /home/user/open-kitty/core-b1/src     # B1
python3 $XA/tools/enumerate_keys.py $XA/src/src                           # after the change
```

### Step 3: the journeys on the changed copy

```bash
$XA/tools/journey_research.sh   $XSK $XA/runs/xa/journey      # about 3 minutes on a loaded machine
$XA/tools/journey_retirement.sh $XSK $XA/runs/xa/retirement
$XA/tools/journey_control.sh    $XSK $XA/runs/xa/control      # compare with the B1 transcript
```

Each script deletes and recreates its project directory.

### Step 4: the tests

```bash
cd $XA/src
# (a) the change switched off by construction (no Mission in the suite records a lifecycle)
.venv/bin/python -m pytest tests/status tests/next tests/tasks tests/missions -q -p no:cacheprovider -n 3 -o addopts="--tb=line"
.venv/bin/python -m pytest $(cat $XA/testruns/set2-files.txt) -q -p no:cacheprovider -n 3 -o addopts="--tb=line"
# (b) measurement mode: the nine lanes' table and guards read from the pack's lifecycle file
XA_TABLE_FROM_DEFINITION=/tmp/claude-0/s/766853066813/scratchpad/crossroads/definitions/packs/crossroads-xdefs/lifecycles/work-package.lifecycle.yaml \
  .venv/bin/python -m pytest tests/status tests/specify_cli/status -q -p no:cacheprovider -n 2 -o addopts="--tb=line"
```

The baseline for a failing test is the same test with the patch reversed:
`git -C $XA/src stash; <pytest the failing ids>; git -C $XA/src stash pop`.

## Caveats for whoever re-runs

- The machine was shared with other delegates (load average 15 to 20 on 4 cores). Timings and
  any timeout-shaped failure should be re-checked on a quiet machine.
- `runs/` projects are throwaway git repositories; they hold no remote.
- The worktree is registered in `/home/user/open-kitty/spec-kitty/.git/worktrees/` (the
  baseline note's instruction). Remove it with `git -C /home/user/open-kitty/spec-kitty worktree remove --force $XA/src`.

## X-E (reachability), added later

Everything is under `x-e/`. `x-e/b1src` is a second worktree of B1 with `coverage` installed and a
`xe_coverage.pth` in its site-packages; `src/.venv` (the changed copy) has the same `.pth`.

```bash
XE=/tmp/claude-0/s/766853066813/scratchpad/crossroads/x-a/x-e; cd $XE
python3 ../tools/enumerate_keys.py /home/user/open-kitty/core-b1/src --sites sites-b1.json   # site list, B1
python3 ../tools/enumerate_keys.py ../src/src --sites sites-xa.json                          # site list, changed copy
./run_journey.sh j1-b1        $XE/b1src $XE/jroot/j1-software-delivery.sh xe                  # journey 1 (about 3 minutes)
J1L_CONFLICT=0 ./run_journey.sh j1lclean-b1 $XE/b1src $XE/jroot/j1l-lanes-delivery.sh xe-clean
./run_journey.sh j1l-b1       $XE/b1src $XE/jroot/j1l-lanes-delivery.sh xe
./run_journey.sh j2ref-b1     $XE/b1src $XE/jroot/j2-refusals-overrides.sh xe
./run_journey.sh j6-b1        $XE/b1src $XE/jroot/j6-continuity-recovery.sh xe
./run_journey.sh j2-research-xa $XE/../src $XE/journey2.sh                                    # journey 2
python3 analyze.py sites-b1.json j1=cov/j1-b1.json j1l_clean=cov/j1lclean-b1.json --union j1,j1l_clean
python3 compare_j2.py
```

Run one journey at a time, or check each `cov/<name>.json` parses: two `coverage json` writers on one
file corrupted it once here. Outputs kept: `results-b1-complete.txt`, `results-b1-all.txt`,
`results-j2-vs-j1.txt`, `sample-20.txt`, `misreadings-before-run.md`, transcripts under `jroot/out/`.
The coverage JSON files are large (50 to 370 MB each) and can be deleted; the `.coverage` databases
under `cov/<name>/` regenerate them. To undo the `.pth`: delete `xe_coverage.pth` from each
virtualenv's site-packages. The worktree `x-e/b1src` is registered in
`/home/user/open-kitty/spec-kitty/.git/worktrees/`.

Expression-level step (E.3a): `python3 instrument.py $XE/b1src/src` rewrites the scratch worktree (needs
`xe_hit.py` in its site-packages, already there), then run the two complete journeys with labels
`j1-b1-hits` and `j1lclean-b1-hits`, then `python3 analyze_hits.py hits/j1-b1-hits hits/j1lclean-b1-hits`,
then `git -C $XE/b1src checkout -- src` to restore B1.
