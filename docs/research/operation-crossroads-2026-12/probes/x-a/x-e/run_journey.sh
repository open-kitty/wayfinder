#!/usr/bin/env bash
# X-E: run one journey script under subprocess line coverage.
# usage: run_journey.sh <name> <venv root (worktree with .venv and src/)> <command...>
# Coverage data: x-e/cov/<name>/.coverage.* ; combined: x-e/cov/<name>.coverage ; JSON: x-e/cov/<name>.json
set -u
NAME=$1; ROOT=$2; shift 2
XE=/tmp/claude-0/s/766853066813/scratchpad/crossroads/x-a/x-e
export XE_COVDIR=$XE/cov/$NAME XE_SRC=$ROOT/src COVERAGE_PROCESS_START=$XE/coveragerc
export XE_HITDIR=$XE/hits/$NAME; rm -rf "$XE_HITDIR"; mkdir -p "$XE_HITDIR"
export HOME=$XE/home/$NAME; rm -rf "$XE_COVDIR" "$HOME"; mkdir -p "$XE_COVDIR" "$HOME"
git config --global user.name "X-E" ; git config --global user.email "xe@example.invalid"
export XE_REAL_SK=$ROOT/.venv/bin/spec-kitty SK=$XE/skwrap.sh JROOT_OVERRIDE=$XE/jroot
date -u +"start %H:%M:%S"
"$@"
date -u +"end %H:%M:%S"
echo "coverage data files: $(ls $XE_COVDIR | wc -l)"
unset COVERAGE_PROCESS_START; cd $XE_COVDIR && $ROOT/.venv/bin/python -m coverage combine --rcfile=$XE/coveragerc -q --keep . >/dev/null 2>&1
$ROOT/.venv/bin/python -m coverage json --rcfile=$XE/coveragerc --show-contexts -q -o $XE/cov/$NAME.json >/dev/null 2>&1; ls -la $XE/cov/$NAME.json
