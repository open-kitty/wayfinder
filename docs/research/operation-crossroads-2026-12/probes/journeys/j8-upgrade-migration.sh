#!/usr/bin/env bash
# J8: upgrade/migration surface on an RC9-created project. Usage: [SK=...] ./j8-upgrade-migration.sh <label>
# For the cross-build run: create the project with SK=<rc9> (label rc9), then re-run
# the "UPGRADE" section with SK=<merged-core> pointed at the SAME project: set J8_REUSE=<path to rc9 work dir>.
source "$(cd "$(dirname "$0")" && pwd)/lib.sh"; jinit j8 "${1:?label}"
if [ -n "${J8_REUSE:-}" ]; then
  note "REUSING an RC9-created project copy: $J8_REUSE"
  cd "$JROOT/work"; rm -rf "j8-$LABEL"; cp -a "$J8_REUSE" "j8-$LABEL"; cd "j8-$LABEL"
  M="$(ls kitty-specs | head -1)"
else
  bootstrap_mission software-dev
  sk "implement WP01 and leave a Mission in flight (in-flight Mission at upgrade time)" -- agent action implement WP01 --agent "$IMPL" --mission "$M"
fi
snapshot 01-before-upgrade
sk "migrate --help" -- migrate --help
sk "migrate ledger" -- migrate ledger
sk "migrate ledger --json" -- migrate ledger --json
sk "upgrade --dry-run" -- upgrade --dry-run
sk "upgrade --dry-run --verbose" -- upgrade --dry-run --verbose
sk "upgrade --dry-run --plan-json" -- upgrade --dry-run --plan-json
sk "upgrade --cli (guidance only)" -- upgrade --cli
sk "upgrade --project --dry-run" -- upgrade --project --dry-run
sk "doctor channel" -- doctor channel
sk "doctor contracts" -- doctor contracts
sk "doctor identity --json" -- doctor identity --json
sk "doctor cutover" -- doctor cutover
sk "migrate backfill-mission-type --dry-run" -- migrate backfill-mission-type --dry-run
sk "migrate backfill-topology --dry-run" -- migrate backfill-topology --dry-run
sk "migrate normalize-lifecycle --dry-run" -- migrate normalize-lifecycle --dry-run
sk "migrate activation-ledger --dry-run" -- migrate activation-ledger --dry-run
sk "upgrade --yes at the SAME version, on the Mission branch with WP01 in flight (what applies, does it refuse?)" -- upgrade --yes
sk "migrate ledger after upgrade" -- migrate ledger
sk "git status after upgrade" -- git status --short
snapshot 02-after-upgrade-attempt
jend
