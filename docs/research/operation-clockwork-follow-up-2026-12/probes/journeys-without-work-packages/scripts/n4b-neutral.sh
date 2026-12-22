#!/usr/bin/env bash
# N4b: after N4 showed that j5's own last step name `publish` is itself a guarded step name, the same four
# types with the last step renamed `conclude` (no Core step guard is keyed on it), to isolate implement / review /
# specify+plan+tasks. One run each.
source "$(cd "$(dirname "$0")" && pwd)/lib-nw.sh"; jinit n4b
sh_ "build pack nw-neutral, pack-doctor, archive" "python3 $NW/scripts/build-nw-neutral-pack.py $NW/packs/nw-neutral && cd $NW && cat packs/nw-neutral/pack.yaml && grep -h '^- id\|^id:' packs/nw-neutral/missions/*/*.yaml | tr '\n' ' '; echo; LC_ALL=C.UTF-8 java -jar tools/pack-doctor-0.1.0-rc.7.jar validate --pack packs/nw-neutral --round-trip --full 2>&1 | grep -v 'Picked up' | sed -n '/problems/,\$p'; tar -czf packs/nw-neutral.tgz -C packs nw-neutral && sha256sum packs/nw-neutral.tgz"
sh_ "own Charter instance" "$NW/scripts/start-own-charter.sh"
use_charter http://127.0.0.1:18082 "$NW/charter2.token"
register_pack nw-neutral "$NW/packs/nw-neutral.tgz"
echo "registration: $REG_STATE" >> "$OUT/state/registration.txt"
ACT=nw-neutral
mk_activation "$ACT" '[{"packId":"built-in"},{"packId":"nw-neutral"}]'
for mt in fs-neutral fs-implement fs-review fs-named fs-neutral-art fs-review-art; do select_art "$ACT" mission_type "$mt"; done
capi "activation-after-select" GET "/activations/$ACT"
sh_ "activation config" "jq -c .config '$C_BODY'"
PKM="$NW/packs/nw-neutral/missions"
RUN_MAX=12; ACCEPT_TWICE=1
run_type fs-neutral n4b-neutral "$PKM"
run_type fs-implement n4b-implement "$PKM"
run_type fs-review n4b-review "$PKM"
run_type fs-named n4b-named "$PKM"
note "(a) pair: identical types with one declared blocking output on the last step; they differ only in the third step name (challenge vs review)"
run_type fs-neutral-art n4b-neutral-art "$PKM"
run_type fs-review-art n4b-review-art "$PKM"
jend
