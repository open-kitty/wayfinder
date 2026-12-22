#!/usr/bin/env bash
# J3: governed Op (dispatch) with and without --profile, close, and an Op left open. Usage: [SK=...] ./j3-governed-op.sh <label>
source "$(cd "$(dirname "$0")" && pwd)/lib.sh"; jinit j3 "${1:?label}"
sk "init project" -- init --ai claude --non-interactive
sh_ "topic branch (Ops are run on a topic branch, never main)" "git switch -q -c topic/trivial-change"
snapshot 01-before-dispatch
sk "dispatch --dry-run (routes, writes nothing)" -- dispatch "add a CHANGELOG line about the greeter" --dry-run --json
snapshot 02-after-dry-run
sk "dispatch without --profile (router picks)" -- dispatch "add a CHANGELOG line about the greeter" --json
INV1="$(printf '%s' "$LAST_OUT" | python3 -c 'import sys,json,re
s=sys.stdin.read()
try:
  d=json.loads(s[s.index("{"):]); print(d.get("invocation_id") or d.get("record_id") or d.get("id") or "")
except Exception: 
  m=re.search(r"[0-9A-HJKMNP-TV-Z]{26}",s); print(m.group(0) if m else "")')"
echo "INV1=$INV1" >> "$OUT/state/ids.txt"
snapshot 03-op-open
sk "invocations list while open" -- invocations list
sk "doctor ops while open" -- doctor ops
echo "journey change" > CHANGELOG.md
sh_ "commit the trivial change" "git add CHANGELOG.md && git commit -qm 'docs: changelog line' && git rev-parse HEAD"
C1="$LAST_OUT"
sk "complete the Op (done) with commit and artifact" -- profile-invocation complete --invocation-id "$INV1" --outcome done --commit "$(git rev-parse HEAD)" --artifact CHANGELOG.md --json
snapshot 04-op-closed
sk "invocations list after close" -- invocations list
note "second Op with an explicit --profile"
sk "dispatch with --profile python-pedro" -- dispatch "write a tiny helper script" --profile python-pedro --json
INV2="$(printf '%s' "$LAST_OUT" | python3 -c 'import sys,json,re
s=sys.stdin.read()
try:
  d=json.loads(s[s.index("{"):]); print(d.get("invocation_id") or d.get("record_id") or d.get("id") or "")
except Exception:
  m=re.search(r"[0-9A-HJKMNP-TV-Z]{26}",s); print(m.group(0) if m else "")')"
echo "INV2=$INV2" >> "$OUT/state/ids.txt"
sk "dispatch with an unknown profile (expect refusal)" -- dispatch "x" --profile no-such-profile --json
sk "complete Op 2 as failed" -- profile-invocation complete --invocation-id "$INV2" --outcome failed --json
note "third Op left OPEN; then what 'the next session' sees"
sk "dispatch Op 3 (will be left open)" -- dispatch "investigate something and leave it unfinished" --json
INV3="$(printf '%s' "$LAST_OUT" | python3 -c 'import sys,json,re
s=sys.stdin.read()
try:
  d=json.loads(s[s.index("{"):]); print(d.get("invocation_id") or d.get("record_id") or d.get("id") or "")
except Exception:
  m=re.search(r"[0-9A-HJKMNP-TV-Z]{26}",s); print(m.group(0) if m else "")')"
echo "INV3=$INV3" >> "$OUT/state/ids.txt"
snapshot 05-op-left-open
note "NEW SESSION: orientation hooks and diagnostics"
sk "session-start hook output" -- session-start
sk "session-stop hook output (open-Ops reminder)" -- session-stop
sk "doctor ops (orphans)" -- doctor ops --json
sk "doctor invocation-pairing" -- doctor invocation-pairing
sk "invocations list" -- invocations list
sk "doctor ops --close-stale --threshold 0" -- doctor ops --close-stale --threshold 0
sk "doctor ops after sweep" -- doctor ops
sk "ops log (git reflog)" -- ops log
snapshot 06-final
sh_ "where Op records live" "find . -path ./.git -prune -o -type f -newer README.md -print | grep -i -E 'invoc|ops|\\.kittify' | head -40; ls ~/.spec-kitty 2>/dev/null"
jend
