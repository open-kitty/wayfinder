#!/usr/bin/env bash
# Stand up the released Charter service rc.7 with Open Packs v0.3.0 placed, per Charter's run-the-service guide.
set -euo pipefail
cd "$(dirname "$0")"
v=0.1.0-rc.7; opv=0.3.0
jar=../charter-rc7/spec-kitty-charter-service-$v.jar
op=https://github.com/open-kitty/open-packs/releases/download/v$opv
mkdir -p downloads charter/packs
for p in built-in foundation writing testing refactoring architecture planning-analysis; do
  [ -f downloads/$p-v$opv.tar.gz ] || (cd downloads && curl -fsSLO "$op/$p-v$opv.tar.gz" && curl -fsSLO "$op/$p-v$opv.tar.gz.sha256")
done
(cd downloads && sha256sum --check *.sha256)
for a in downloads/*-v$opv.tar.gz; do tar -xzf "$a" -C charter/packs; done
ls charter/packs
[ -f token ] || (umask 077 && openssl rand -hex 32 > token)
CHARTER_TOKEN="$(cat token)" nohup java -jar "$jar" --configRootLocation="$PWD/charter" --server.port=18080 > service.log 2>&1 &
echo $! > service.pid
for i in $(seq 1 60); do
  if curl -fsS -H "Authorization: Bearer $(cat token)" http://127.0.0.1:18080/api/v1/info -o info.json 2>/dev/null; then break; fi; sleep 1
done
jq '{serviceVersion, contractVersion, packsContractVersion}' info.json
