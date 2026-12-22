#!/usr/bin/env bash
# N2: plan (foundation pack) and documentation (writing pack) Mission Types via the live Charter rc.7.
source "$(cd "$(dirname "$0")" && pwd)/lib-nw.sh"; jinit n2
for MT in plan documentation; do
  ACT="nw-$MT"; NEXT_N=0; PROBE_SRC=""; PROBE_PUB=""
  note "MISSION TYPE $MT: activation $ACT over built-in, select mission_type $MT"
  mk_activation "$ACT" '[{"packId":"built-in"}]'
  select_art "$ACT" mission_type "$MT"
  capi "effective-mission-type-$MT" GET "/activations/$ACT/artifacts/mission_type/$MT"
  sh_ "effective Mission Type: keys, step ids" "python3 -c 'import json,sys; d=json.load(open(sys.argv[1])); m=d[\"missionType\"]; print(d[\"packId\"], sorted(m.keys())); print([(s[\"id\"],s.get(\"onDemand\")) for s in m[\"steps\"]]); print(\"requirementKinds\", json.dumps(m.get(\"requirementKinds\"))); print(\"pathConventions\", m.get(\"pathConventions\"))' '$C_BODY'"
  newrepo "n2-$MT"
  sk "init project" -- init --ai claude --non-interactive
  connect "$ACT"
  sk "create $MT mission" -- agent mission create "study-$MT" --mission-type "$MT" --json
  M="$(slug_of)"
  sh_ "what create recorded" "find kitty-specs/$M -type f | sort; cat kitty-specs/$M/mission-type/provenance.yaml; grep -n '^- id:\|requirement_kinds\|prefix:\|on_demand' kitty-specs/$M/mission-type/*.mission-type.yaml"
  sh_ "PERFORMER (fixed text): spec.md, commit scaffold" "printf '# Spec\n\nFixture question for the $MT mission.\n' > kitty-specs/$M/spec.md; git add -A; git commit -qm 'spec: $MT'; git status --short | head"
  sk "next (query mode) at start" -- next --mission "$M" --json
  drive_next "$M" 25
  echo "$MT: DRIVE_END=$DRIVE_END" >> "$OUT/state/drive-end.txt"
  after_drive "$M"
  snapshot "end-$MT"
done
jend
