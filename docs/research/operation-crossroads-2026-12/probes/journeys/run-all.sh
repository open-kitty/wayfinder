#!/usr/bin/env bash
# run-all.sh <label> [journeys...]  e.g.  SK=/path/to/venv/bin/spec-kitty ./run-all.sh merged
# Runs each journey with the CLI in $SK (default: spec-kitty on PATH). Never installs anything.
# On a B1-style build (has `mission-type add`) lib.sh supplies definitions from Open Packs; j5-b1 and j8-b1 are no-ops on RC9.
# B1_ADAPT=0 runs the unadapted RC9 path. Do not run two CLI versions concurrently: they share ~/.claude/skills.
# J4 runs twice: with the labelled PROBE hand-written gate events (out/j4/) and without (out/j4-noprobe/).
# J1L runs twice: with a same-line conflict between the parallel lanes (out/j1l/<label>) and without (out/j1l/<label>-clean).
cd "$(dirname "$0")" || exit 99
L="${1:?label}"; shift
J="${*:-j1-software-delivery j1b-next-loop-software-dev j2-refusals-overrides j3-governed-op j4-mission-types j4-noprobe j5-custom-mission-type j5b-main-opwrite j6-continuity-recovery j7-machine-interface j8-upgrade-migration j1l-lanes-delivery j1l-clean j6l-lanes-interruption j5-b1-definitions j8-b1-upgrade}"
for j in $J; do echo "== $j ($L)"
  case "$j" in
    j4-noprobe) J4_PROBE=0 J_OVERRIDE=j4-noprobe ./j4-mission-types.sh "$L" >/dev/null 2>&1 || echo "   non-zero exit";;
    j1l-clean)  J1L_CONFLICT=0 ./j1l-lanes-delivery.sh "$L-clean" >/dev/null 2>&1 || echo "   non-zero exit";;
    *) ./$j.sh "$L" >/dev/null 2>&1 || echo "   script exited non-zero (see transcript)";;
  esac
done
