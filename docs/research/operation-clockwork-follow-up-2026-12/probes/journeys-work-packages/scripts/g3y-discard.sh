#!/usr/bin/env bash
# G3y (continues G3 transcript): all-WPs-canceled mission. `close --discard` aborted at its confirmation prompt (non-interactive).
# Here: archive attempt first, then `close --discard --force`, then what remains.
source "$(cd "$(dirname "$0")" && pwd)/lib.sh"; jresume g3 "${1:?label}"; W0="$WORK"
M="$(ls kitty-specs | head -1)"; NXN=90
cd "${W0}-cancelall"; note "(e'') in the cancelall copy (all WPs canceled with operator reasons; accept refused delivered_nothing)"
sk "archive create BEFORE discard (is an all-canceled, unaccepted mission 'terminal' for archive?)" -- archive create "$M" --by "operator:human:olga" --reason "undertaking abandoned" --json
sk "lifecycle before discard" -- agent status lifecycle --mission "$M" --json
sk "mission-type close --discard --force --json" -- mission-type close --mission "$M" --discard --force --json
sh_ "git state after discard --force" "git status --short | head; git branch -a; git for-each-ref | grep -v refs/heads | head; ls; ls kitty-specs 2>&1 | head; ls .kittify | head -20"
nx "next (query) after discard" --mission "$M"
sk "lifecycle after discard" -- agent status lifecycle --mission "$M" --json
sk "status board after discard" -- agent tasks status --mission "$M"
sk "archive create AFTER discard" -- archive create "$M" --by "operator:human:olga" --reason "undertaking abandoned" --json
sk "archive list" -- archive list
sh_ "is the event log still reachable? (discarded ref)" "for r in \$(git for-each-ref --format='%(refname)' | grep discarded); do echo \$r; git show \$r:kitty-specs/$M/status.events.jsonl | wc -l; git show \$r:kitty-specs/$M/status.events.jsonl | tail -n 2 | cut -c1-500; done; find .kittify -name '*.json*' -newer .kittify/config.yaml 2>/dev/null | grep -v skills | head"
snapshot 26-cancelall-after-discard-force
jend
