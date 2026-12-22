#!/usr/bin/env bash
# J5 (B1 sibling of j5-custom-mission-type.sh): project-supplied definitions through B1's supported route
# (`mission-type add` -> `agent mission create` -> `next`). RC9 has no such route; run the original J5 there.
source "$(cd "$(dirname "$0")" && pwd)/lib.sh"; jinit j5-b1 "${1:?label}"
[ "$B1" = 1 ] || { note "not a B1 build; nothing to do"; jend; exit 0; }
DEFS="$JROOT/defs"; X="${XDEFS:-$JROOT/../definitions/packs/crossroads-xdefs/missions}"
sk "init project" -- init --ai claude --non-interactive
note "A. what B1 refuses at supply time"
for d in rc9-format bad-agent-profile bad-contract-ref bad-requires-inputs bad-noprompt; do sk "mission-type add $d" -- mission-type add "$DEFS/$d" --json; done
sk "supply field-study (RC9 custom type converted to the B1 format)" -- mission-type add "$DEFS/field-study" --json
sk "supply impl-study" -- mission-type add "$DEFS/impl-study" --json
for t in architectural-research retirement software-delivery; do sk "supply unfamiliar/control $t" -- mission-type add "$X/$t" --json; done
sk "supply software-dev" -- mission-type add "$OP/foundation/missions/software-dev" --json
sk "supply a duplicate id" -- mission-type add "$DEFS/field-study" --json
sh_ "commit supplied definitions on main" "git add .kittify/mission-types && git commit -qm definitions"
sk "mission-type list" -- mission-type list --json
sk "create an unsupplied type (expect refusal)" -- agent mission create nope --mission-type documentation --json
sk "create with no --mission-type (software-dev is supplied)" -- agent mission create dflt --json
sh_ "back to main, clean" "git add -A; git commit -qm dflt-scaffold; git switch -q main"
for t in field-study impl-study architectural-research retirement software-delivery; do
  note "TYPE $t"
  sh_ "back to main" "git add -A; git commit -qm 'leftovers' >/dev/null; git switch -q main; git status --short | head -3"
  sk "create $t mission" -- agent mission create "m-$t" --mission-type "$t" --json
  M="$(printf '%s' "$LAST_OUT" | python3 -c 'import sys,json
s=sys.stdin.read()
try: print(json.loads(s[s.index("{"):])["mission_slug"])
except Exception: print("")')"
  [ -n "$M" ] || continue
  sh_ "recorded definition in the Mission" "find kitty-specs/$M/mission-type -type f | sort; cat kitty-specs/$M/mission-type/provenance.yaml"
  sh_ "author spec, commit" "printf '# Spec\n\nFixture.\n' > kitty-specs/$M/spec.md; git add -A; git commit -qm 'spec $t'"
  sk "next (query)" -- next --mission "$M" --json
  drive_next "$M" 14
  echo "$t: DRIVE_END=$DRIVE_END" >> "$OUT/state/drive-end.txt"
  sk "status board" -- agent tasks status --mission "$M"
  sk "accept" -- accept --mission "$M" --actor "$REV" --mode local --json
  sk "mission-type close" -- mission-type close --mission "$M"
  sk "lifecycle" -- agent status lifecycle --mission "$M" --json
  sh_ "mission files" "find kitty-specs/$M -type f -not -path '*/mission-type/*' | sort"
  snapshot "after-$t"
done
jend
