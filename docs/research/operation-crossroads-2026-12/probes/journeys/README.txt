[Added on publication] Paths under /tmp/claude-0/... and /home/user/... are the research session's
scratch space and read-only checkouts. They are not kept. Files this text names that are not beside
it (source worktrees, virtual environments, work directories, large raw outputs) were not kept
either. See the README.txt at the top of probes/.

# Crossroads journey scripts

Re-runnable scripts that drive a Spec Kitty CLI through fixed user journeys and record what it did.
Written against the released RC9 (`spec-kitty` 4.0.0rc9) to give the "RC9 column"; meant to be re-run
unchanged against a build of merged Core installed in a separate virtualenv.

Nothing here installs anything. Each journey makes its own fresh scratch git repository under
`work/<journey>-<label>[-<experiment>]/` and never touches any other checkout.

## Run one journey with another build

    SK=/path/to/venv/bin/spec-kitty ./j1-software-delivery.sh merged
    SK=/path/to/venv/bin/spec-kitty ./run-all.sh merged            # all eight
    SK=/path/to/venv/bin/spec-kitty ./run-all.sh merged j1-software-delivery j3-governed-op

`SK` defaults to `spec-kitty` on `PATH`. The label (`rc9`, `merged`, ...) names the output folder.
`SPEC_KITTY_NO_UPGRADE_CHECK=1` is set by `lib.sh`. Requirements: bash, git, python3 (stdlib only), GNU `timeout`.
A full pass takes about 15 minutes (each command is a cold Python start; `init` is the slowest).

## Output

    out/<journey>/<label>/transcript.txt   every command, a one-line purpose, merged stdout+stderr, [exit=N]
    out/<journey>/<label>/state/NN-*.txt   on-disk snapshots: git log --all, branches, worktrees, status,
                                           file listing of .kittify/ kitty-specs/ kitty-ops/ .worktrees/,
                                           one line per event in each status.events.jsonl, status.json lanes
    out/<journey>/<label>/state/drive-end.txt, ids.txt, mission-slug.txt   small facts the scripts note

## Compare two builds

    ./compare.sh j1 rc9 merged         # exit 0 = identical after normalisation
    ./compare.sh j4 rc9 merged         # writes out/j4/diff-rc9-vs-merged.*.diff

`compare.sh` normalises ULIDs and 8-character mission ids, ISO timestamps and dates, git SHAs, absolute scratch and
prompt-file paths, PIDs, run ids, correlation ids, operation ages and table box-drawing, then diffs the transcripts
and every state snapshot. Read the diffs, do not just count them: the first differences usually cascade (one
refused step shifts every later one). Compare the `# summary:` lines in J4 and the `[exit=N]` sequence first
(`grep -n 'exit=' out/j1/<label>/transcript.txt`).

## Journeys

| Script | What it does | Notes |
|---|---|---|
| `j1-software-delivery.sh` | init, create, spec, plan, tasks (WP02 depends on WP01), analysis report, implement WP01 (real commit), for_review, review approve, WP02 likewise, accept, consolidate, post-merge review, close | default topology (single_branch): no worktrees. Agent-authored content is fixed text in the script |
| `j2-refusals-overrides.sh` | dependency refusal; the `blocked` walk-around (#8382); review gates; `--force`; rework; illegal moves; doctor stale-claim advice | experiments run in `cp -a` copies of a pristine planned repo |
| `j3-governed-op.sh` | `dispatch` with/without `--profile`, unknown profile, close, an Op left open, what a new session sees | runs on a topic branch |
| `j4-mission-types.sh` | research, plan, documentation Mission Types driven through `next --result success` | the driver satisfies missing-artifact guards with fixed files; it also hand-appends two gate events (marked PROBE) because no CLI path writes them. `J4_PROBE=0` disables the probe |
| `j5-custom-mission-type.sh` | project-defined type (frame, investigate, challenge, publish), a step named `implement`, refused definitions, built-in id override, run on main | |
| `j6-continuity-recovery.sh` | interrupted WP, "new session" diagnostics, derived-view deletion and `materialize`, truncated and corrupted event log | corruption is done in copies |
| `j7-machine-interface.sh` | `orchestrator-api` calls against a J1-shaped Mission | |
| `j1b-next-loop-software-dev.sh` | software-dev Mission driven only by `next --result success` | shows `next` re-emitting the same WP without claiming it |
| `j1l-lanes-delivery.sh` | LANES topology: 3 WPs (WP01, WP02 parallel; WP03 depends on both), lane worktrees, real commits per lane, review, accept, consolidate. `J1L_CONFLICT=1` (default): WP01 and WP02 edit the same line of `shared.txt`; `J1L_CONFLICT=0`: no overlap (run with label `<label>-clean`) | needs an unprotected target branch (`develop`): `--topology lanes` on `main` is refused |
| `j6l-lanes-interruption.sh` | lanes: uncommitted work in a worktree, a worktree directory deleted by hand, a worktree removed and its lane branch deleted, then a new session and the repair commands | |
| `j5b-main-opwrite.sh` | isolates when a custom-type run on `main` is refused with `OpWriteRefused` | |
| `j8-upgrade-migration.sh` | `upgrade --dry-run`, `migrate ledger`, backfill dry-runs, same-version `upgrade --yes` | To run the later build over an RC9-made project: create it with RC9 (label `rc9`), then `J8_REUSE=$PWD/work/j8-rc9 SK=<merged> ./j8-upgrade-migration.sh merged` (copies the RC9 project and runs the upgrade surface over it) |

## Known limits of the scripts

- J1, J2, J6 use the default `single_branch` topology; J1L and J6L use `lanes` on `develop`. `lanes_with_coord`
  (coordination branch) and `coord` are not exercised.
- `run-all.sh` runs J4 twice (`out/j4/` with PROBE hand-written gate events, `out/j4-noprobe/` without) and J1L twice
  (`out/j1l/<label>` with the conflict, `out/j1l/<label>-clean`).
- Reviewer and implementer identities are `tool:model:profile` strings (`lib.sh`: `IMPL`, `REV`). They are
  asserted by the caller, not authenticated; that is itself a finding.
- `cp -a` copies of a repository are independent in RC9 (checked). If a later build keeps a user-global
  registry of checkouts, the J2/J6 experiment copies may interfere; use `bootstrap_mission` in a fresh repo instead.
- Scripts never edit status event logs by hand except where a step is labelled PROBE or "truncate/corrupt".

## B1 (Saving Grace merged) adaptation

`lib.sh` detects a build with `mission-type add` (sets `B1=1`). Such a build bundles no Mission Type, so each journey supplies
its definition from Open Packs (`$OPEN_PACKS`, default `/home/user/open-kitty/open-packs/packs`) right after `init`. RC9 takes
the original path (`B1=0`). `B1_ADAPT=0` forces the original path on any build. Sibling scripts: `j5-b1-definitions.sh`
(supplied-definition route and refusals, fixtures in `defs/`), `j8-b1-upgrade.sh` (upgrades copies of the RC9 projects kept in
`keep/rc9-j1` and `keep/rc9-j6-inflight`; make those copies from an RC9 run before any later build touches them). The unadapted
originals are in `keep/orig-scripts/`. Raw unadapted B1 runs are under label `b1-raw`, adapted ones under `b1ref`
(label `b1` was left to other delegates who shared this directory). `adapt/` is the staging copy used while raw runs were going.
