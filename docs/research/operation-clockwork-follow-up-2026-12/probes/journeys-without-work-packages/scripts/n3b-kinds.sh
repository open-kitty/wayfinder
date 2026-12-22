#!/usr/bin/env bash
# N3b: the kind taxonomy read. out/n3 asked /kinds (404: wrong path, runner error); out/n4c's attempt failed in the
# runner's own helper (a "/" in the record name). The path is /offering/kinds.
source "$(cd "$(dirname "$0")" && pwd)/lib-nw.sh"; jinit n3b
use_charter http://127.0.0.1:18082 "$NW/charter2.token"
capi offering-kinds GET /offering/kinds
sh_ "top-level shape" "jq -c 'keys' '$C_BODY'; jq -c '(.kinds // .items // .nodeKinds // [])[] | select((.kind // .id // .name // \"\") | test(\"lifecycle|guard|asset|mission_type\"))' '$C_BODY' | cut -c1-600"
sh_ "all kind names with their flags" "jq -r '(.kinds // .items // .nodeKinds // [])[] | [(.kind // .id // .name), (\"artifact=\" + ((.artifact // .isArtifact // \"?\")|tostring)), (\"selectable=\" + ((.selectable // .activationSelects // .selects // \"?\")|tostring))] | join(\" \")' '$C_BODY' | head -40; echo; head -c 1200 '$C_BODY'"
jend
