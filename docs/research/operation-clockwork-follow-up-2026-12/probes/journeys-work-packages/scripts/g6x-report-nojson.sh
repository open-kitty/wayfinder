#!/usr/bin/env bash
# G6x (continues G6 transcript): under on_unavailable: report, `next --json` showed no "Warning:" line in merged stdout+stderr.
# Repeat once WITHOUT --json, and once with --json capturing stderr separately.
source "$(cd "$(dirname "$0")" && pwd)/lib.sh"; jresume g6 "${1:?label}"; W0="$WORK"
M="$(ls kitty-specs | head -1)"
proxy_stop; sleep 1; note "CHARTER UNAVAILABLE again (proxy stopped)"
rm -rf "${W0}-b3"; cp -a "${W0}-s1-planned" "${W0}-b3"; cd "${W0}-b3"
sh_ "switch to on_unavailable: report and commit" "sed -i 's/\"refuse\"/\"report\"/' .kittify/charter/charter-service.json && git add -A && git commit -qm 'on_unavailable: report' && git log --oneline -1"
sk "next --result success under report, human output (no --json)" -- next --agent "$IMPL" --mission "$M" --result success
sh_ "next --result success --json under report, stderr captured separately" "$SK next --agent $IMPL --mission $M --result success --json >/tmp/claude-0/s/948274972839/scratchpad/trials/wp/out/g6/rc10gov/next-report.stdout 2>/tmp/claude-0/s/948274972839/scratchpad/trials/wp/out/g6/rc10gov/next-report.stderr; echo rc=\$?; echo '--- stderr:'; cut -c1-600 /tmp/claude-0/s/948274972839/scratchpad/trials/wp/out/g6/rc10gov/next-report.stderr; echo '--- stdout kind:'; grep '\"kind\"' /tmp/claude-0/s/948274972839/scratchpad/trials/wp/out/g6/rc10gov/next-report.stdout"
jend
