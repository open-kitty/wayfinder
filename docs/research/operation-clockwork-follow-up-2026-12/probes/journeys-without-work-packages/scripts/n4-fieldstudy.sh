#!/usr/bin/env bash
# N4: Crossroads j5's project-defined type (frame, investigate, challenge, publish) served through Charter as a
# registered project pack, plus variants that differ only in one step NAME (implement / review / specify+plan+tasks).
source "$(cd "$(dirname "$0")" && pwd)/lib-nw.sh"; jinit n4
note "A. the pack nw-fieldstudy (built by scripts/build-nw-fieldstudy-pack.py); no declared artifacts, no guards"
sh_ "build pack" "python3 $NW/scripts/build-nw-fieldstudy-pack.py $NW/packs/nw-fieldstudy && cd $NW/packs/nw-fieldstudy && cat pack.yaml && find . -type f | sort && cat missions/field-study/field-study.mission-type.yaml"
sh_ "pack-doctor on a copy declared pack_level: org (first attempt of the trial; refused)" "rm -rf $NW/packs/tmp-org && mkdir -p $NW/packs/tmp-org && cp -r $NW/packs/nw-fieldstudy $NW/packs/tmp-org/ && sed -i 's/pack_level: project/pack_level: org/' $NW/packs/tmp-org/nw-fieldstudy/pack.yaml && cd $NW && LC_ALL=C.UTF-8 java -jar tools/pack-doctor-0.1.0-rc.7.jar validate --pack packs/tmp-org/nw-fieldstudy --round-trip --full 2>&1 | grep -v 'Picked up' | sed -n '/problems/,\$p'; rm -rf $NW/packs/tmp-org"
sh_ "pack-doctor on the pack as registered (pack_level: project)" "cd $NW && LC_ALL=C.UTF-8 java -jar tools/pack-doctor-0.1.0-rc.7.jar validate --pack packs/nw-fieldstudy --round-trip --full 2>&1 | grep -v 'Picked up' | sed -n '/problems/,\$p'; tar -czf packs/nw-fieldstudy.tgz -C packs nw-fieldstudy && sha256sum packs/nw-fieldstudy.tgz"
note "B. registration: own second Charter instance (registration is off in the shared one; see out/n3)"
sh_ "own Charter instance" "$NW/scripts/start-own-charter.sh"
use_charter http://127.0.0.1:18082 "$NW/charter2.token"
register_pack nw-fieldstudy "$NW/packs/nw-fieldstudy.tgz"
echo "registration: $REG_STATE" >> "$OUT/state/registration.txt"
ACT=nw-fieldstudy
mk_activation "$ACT" '[{"packId":"built-in"},{"packId":"nw-fieldstudy"}]'
for mt in field-study field-study-implement field-study-review field-study-named; do select_art "$ACT" mission_type "$mt"; done
capi "activation-after-select" GET "/activations/$ACT"
sh_ "activation config" "jq -c .config '$C_BODY'"
capi "effective-mission-type-field-study" GET "/activations/$ACT/artifacts/mission_type/field-study"
PKM="$NW/packs/nw-fieldstudy/missions"
RUN_MAX=12
run_type field-study n4-fieldstudy "$PKM"
run_type field-study-implement n4-fs-implement "$PKM"
run_type field-study-review n4-fs-review "$PKM"
run_type field-study-named n4-fs-named "$PKM"
jend
