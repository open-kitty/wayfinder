#!/usr/bin/env bash
# Lead probe F9: what happens to a Mission in flight when the live activation stops putting its Mission Type in force.
# Composition: Core wheel from fc3e5231 (4.0.0rc10, unreleased) + Charter service-v0.1.0-rc.7 (released jar) + Open Packs v0.3.0 + Events 12.0.0.
set -u
S=/tmp/claude-0/s/948274972839/scratchpad/trials
export HOME=$S/home-lead SK=$S/venv-core/bin/spec-kitty
export SPEC_KITTY_NO_UPGRADE_CHECK=1 SPEC_KITTY_NON_INTERACTIVE=1 NO_COLOR=1 TERM=dumb COLUMNS=200 GIT_TERMINAL_PROMPT=0
export SPEC_KITTY_CHARTER_URL=http://127.0.0.1:18080 SPEC_KITTY_CHARTER_TOKEN_FILE=$S/composition/token
auth="Authorization: Bearer $(cat $S/composition/token)"; api=http://127.0.0.1:18080/api/v1
T=$S/lead/out/f9-transcript.txt; : > $T
run() { printf '\n$ %s\n' "$*" >> $T; o="$("$@" 2>&1)"; rc=$?; printf '%s\n[exit=%s]\n' "$o" "$rc" >> $T; }
rev() { curl -sS -D - -o /dev/null -H "$auth" "$api/activations/cw-flight" | tr -d '\r' | awk -F': ' 'tolower($1)=="etag" {print $2}'; }
W=$S/lead/work/f9; rm -rf $W; mkdir -p $W; cd $W
git init -q -b main; git config user.email j@example.invalid; git config user.name "Journey Runner"; echo "# f9" > README.md; git add .; git commit -qm init
run curl -sS -o /dev/null -w '%{http_code}' -H "$auth" -H 'If-None-Match: *' -H 'Content-Type: application/json' -X PUT "$api/activations/cw-flight" -d '{"schemaVersion": 2, "packs": [{"packId": "built-in"}]}'
run curl -sS -H "$auth" -H "If-Match: $(rev)" -H 'Content-Type: application/json' -X PUT "$api/activations/cw-flight/presets/minimal" -d '{}'
run $SK init --ai claude --non-interactive
mkdir -p .kittify/charter; printf '{\n  "activation_id": "cw-flight",\n  "revision": "adopted",\n  "on_unavailable": "report"\n}\n' > .kittify/charter/charter-service.json; git add -A; git commit -qm connect
run $SK agent mission create flight --mission-type software-dev --json
slug=$(ls kitty-specs | head -1)
run cat kitty-specs/$slug/mission-type/provenance.yaml
run $SK next --agent claude --mission $slug --json
echo "##### now the live activation stops putting software-dev in force (selection removed)" >> $T
run curl -sS -w '\n%{http_code}' -H "$auth" -H "If-Match: $(rev)" -X DELETE "$api/activations/cw-flight/selections/mission_type/software-dev"
run curl -sS -H "$auth" "$api/activations/cw-flight/artifacts?kind=mission_type&state=active"
run $SK next --agent claude --mission $slug --json
run $SK next --agent claude --mission $slug --result success --json
run $SK agent tasks status --mission $slug
run cat kitty-specs/$slug/mission-type/provenance.yaml
echo "##### selection restored" >> $T
run curl -sS -o /dev/null -w '%{http_code}' -H "$auth" -H "If-Match: $(rev)" -H 'Content-Type: application/json' -X PUT "$api/activations/cw-flight/selections/mission_type/software-dev" -d '{}'
run $SK next --agent claude --mission $slug --result success --json
