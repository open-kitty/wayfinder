#!/usr/bin/env bash
# J1b: drive a software-dev Mission with `next --result success` only (the agent loop), authoring WP content when asked.
# Usage: [SK=...] ./j1b-next-loop-software-dev.sh <label>
source "$(cd "$(dirname "$0")" && pwd)/lib.sh"; jinit j1b "${1:?label}"
bootstrap_mission software-dev
for i in 1 2 3 4 5 6; do
  sk "next advance $i" -- next --agent "$IMPL" --mission "$M" --result success --json
  printf '# summary: %s\n' "$(printf '%s' "$LAST_OUT" | python3 -c '
import sys,json
s=sys.stdin.read()
try:
    d=json.loads(s[s.index("{"):]); print({k:d.get(k) for k in ("kind","mission_state","action","wp_id","workspace_path","guard_failures","reason","error_code")})
except Exception: print("UNPARSEABLE")')" >> "$T"
  snapshot "after-next-$i"
done
jend
