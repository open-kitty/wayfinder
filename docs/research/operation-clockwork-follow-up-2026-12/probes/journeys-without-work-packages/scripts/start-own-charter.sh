#!/usr/bin/env bash
# Start a SECOND instance of the released Charter service jar (rc.7) with registration ON, on port 18082,
# over its own configuration root holding the same Open Packs v0.3.0 archives the shared instance has.
# The shared instance on 18080 runs with registration off (default) and must not be restarted.
set -euo pipefail
TR=/tmp/claude-0/s/948274972839/scratchpad/trials; NW=$TR/nw; C2=$NW/charter2
if [ -f $NW/charter2.pid ] && kill -0 "$(cat $NW/charter2.pid)" 2>/dev/null; then echo "already running pid $(cat $NW/charter2.pid)"; else
  mkdir -p $C2/packs
  for a in $TR/composition/downloads/*-v0.3.0.tar.gz; do tar -xzf "$a" -C $C2/packs; done
  [ -f $NW/charter2.token ] || (umask 077 && openssl rand -hex 32 > $NW/charter2.token)
  CHARTER_TOKEN="$(cat $NW/charter2.token)" nohup java -jar $TR/charter-rc7/spec-kitty-charter-service-0.1.0-rc.7.jar \
    --configRootLocation="$C2" --server.port=18082 --charter.registration.enabled=true > $NW/charter2.log 2>&1 &
  echo $! > $NW/charter2.pid
  echo "started pid $(cat $NW/charter2.pid): java -jar spec-kitty-charter-service-0.1.0-rc.7.jar --configRootLocation=$C2 --server.port=18082 --charter.registration.enabled=true"
fi
for i in $(seq 1 60); do curl -fsS -H "Authorization: Bearer $(cat $NW/charter2.token)" http://127.0.0.1:18082/api/v1/info -o /dev/null 2>/dev/null && break; sleep 1; done
curl -sS -H "Authorization: Bearer $(cat $NW/charter2.token)" http://127.0.0.1:18082/api/v1/info | jq -c '{serviceVersion, contractVersion, packsContractVersion}'
ls $C2/packs | tr '\n' ' '; echo
sha256sum $TR/charter-rc7/spec-kitty-charter-service-0.1.0-rc.7.jar
